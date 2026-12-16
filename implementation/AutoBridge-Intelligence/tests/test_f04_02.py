"""E-01, E-02 et témoins F04-02. Journaux et plans temporaires uniquement."""
import json
from contextlib import contextmanager
from pathlib import Path
from unittest.mock import patch

from ab_intelligence.core.contracts import AgentRequest
from ab_intelligence.core.event_system import DAREventSystem, EventSystemError, JournalStorageError
from ab_intelligence.core.working_manager import WorkingJournalError, WorkingManager
from test_f04 import RecoveryFixture, encode


class JournalIsolationTests(RecoveryFixture):
    def setUp(self):
        super().setUp()
        self.journal = self.des.storage_directory / f"{self.wid}.jsonl"
        self.journal.parent.mkdir()
        self.manager = WorkingManager(self.index, self.storage, event_system=self.des)

    def publish(self, position, **changes):
        item = {**self.record["event_outbox"][position], **changes}
        return self.des.publish(self.wid, **item)["event"]

    def check_local(self, reason):
        original = self.journal.read_bytes()
        for attempt in range(2):
            c = self.start()
            manager = c.registry.get("working").manager
            summary = manager.last_recovery
            self.assertEqual(summary["events_recovered"], 6 if attempt == 0 else 0)
            self.assertEqual(summary["events_pending"], 3)
            self.assertEqual(summary["delivery_pending"], [self.wid])
            issue, = summary["unavailable_workings"]
            self.assertEqual(issue["working_id"], self.wid)
            self.assertEqual(issue["reason"], reason)
            self.assertIn(self.wid, issue["detail"])
            for status, expected in ((None, self.originals), ("READY_FOR_REVIEW", self.neighbors),
                                     ("UNAVAILABLE", [self.wid]), ("PAUSED", [])):
                query = {"status": status} if status else {}
                response = c.dispatch(AgentRequest("working", "list_workings", query))
                self.assertTrue(response.ok, response.error)
                rows = {r["working_id"]: r for r in response.result["workings"]}
                self.assertEqual(set(rows), set(expected))
                if self.wid in rows:
                    self.assertEqual({k: rows[self.wid][k] for k in issue}, issue)
                    self.assertEqual(rows[self.wid]["pending_event_count"], 3)
            for action in ("get_working", "get_schedule", "pause_working", "resume_working", "cancel_working"):
                response = c.dispatch(AgentRequest("working", action, {"working_id": self.wid}))
                self.assertFalse(response.ok)
                self.assertIsNone(response.result)
                self.assertIn(reason, response.error)
                self.assertIn(self.wid, response.error)
            for neighbor in self.neighbors:
                self.check_journal(neighbor)
                self.assertEqual(manager.get_schedule(neighbor)["parallel_candidates"], ["T1"])
            self.assertEqual(self.file.read_bytes(), self.valid)
            self.assertEqual(self.journal.read_bytes(), original)

        # Restauration contrôlée par le test, journal vide avant incident.
        self.journal.write_bytes(b"")
        for recovered in (3, 0):
            manager = self.start().registry.get("working").manager
            self.assertEqual(manager.last_recovery["events_recovered"], recovered)
            self.assertEqual(manager.last_recovery["unavailable_workings"], [])
            self.assertEqual(manager.get_schedule(self.wid)["parallel_candidates"], ["T1"])
            for wid in self.originals:
                self.check_journal(wid)

    def test_s1_completed_bad_line(self):
        self.journal.write_bytes(b"broken\n")
        self.check_local("INVALID_JOURNAL_LINE")

    def test_s2_existing_id_with_different_payload(self):
        self.publish(0, payload={"changed": True})
        self.check_local("EVENT_ID_CONFLICT")

    def test_conflict_after_unpublished_prefix_does_not_publish_prefix(self):
        self.publish(2, source="other")
        self.check_local("EVENT_ID_CONFLICT")

    def test_conflict_after_matching_prefix_does_not_ack_prefix(self):
        self.publish(0)
        self.publish(1, event_type="working.other")
        self.check_local("EVENT_ID_CONFLICT")

    def test_type_change_is_a_conflict_even_if_python_values_compare_equal(self):
        self.publish(0, payload={**self.record["event_outbox"][0]["payload"], "revision": True})
        self.check_local("EVENT_ID_CONFLICT")

    def test_invalid_line_before_incomplete_tail_is_preserved(self):
        self.journal.write_bytes(b"\xff\npartial")
        self.check_local("INVALID_JOURNAL_LINE")

    def test_invalid_envelopes_and_utf8_in_single_entry_replay(self):
        first = self.publish(0)
        record = {**self.record, "event_outbox": self.record["event_outbox"][:1]}
        raw = encode(record)
        self.file.write_bytes(raw)
        for line in (b"\xff", b"[]", b'{"a":1,"a":2}', encode({**first, "sequence": True}),
                     encode({**first, "working_id": self.neighbors[0]}), encode({**first, "payload": []}),
                     encode({**first, "source": ""}), encode({**first, "event_protocol": "FUTURE"})):
            with self.subTest(line=line):
                self.journal.write_bytes(line + b"\n")
                with self.assertRaisesRegex(WorkingJournalError, "INVALID_JOURNAL_LINE"):
                    self.manager.get_working(self.wid)
                self.assertEqual(self.journal.read_bytes(), line + b"\n")
                self.assertEqual(self.file.read_bytes(), raw)

    def test_partial_tail_after_valid_line_replays_once(self):
        self.publish(0)
        with self.journal.open("ab") as stream:
            stream.write(b'{"unfinished":"\xff')
        received = []
        self.des.subscribe(received.append)
        for _ in range(2):
            self.manager.get_working(self.wid)
            self.check_journal(self.wid)
        self.assertEqual([e["sequence"] for e in received], [2, 3])

    def test_paused_plan_with_conflict_cannot_be_resumed(self):
        self.publish(0, payload={})
        raw = encode({**self.record, "status": "PAUSED"})
        self.file.write_bytes(raw)
        with self.assertRaisesRegex(WorkingJournalError, "EVENT_ID_CONFLICT"):
            self.manager.resume(self.wid)
        self.assertEqual(self.file.read_bytes(), raw)

    def test_c01_d1_remains_blocked_before_des(self):
        raw = encode({**self.record, "tasks": [], "dependency_waves": []})
        self.file.write_bytes(raw)
        for _ in range(2):
            manager = self.start().registry.get("working").manager
            issue, = manager.last_recovery["unavailable_workings"]
            self.assertEqual(issue["reason"], "INVALID_WORKING_STRUCTURE")
            self.assertFalse(self.journal.exists())
            self.assertEqual(self.file.read_bytes(), raw)
            for wid in self.neighbors:
                self.check_journal(wid)

    def test_s4_actual_directory_scan_failure_propagates(self):
        original = Path.iterdir

        def fail_storage(path):
            if path == self.storage:
                raise PermissionError("storage unavailable")
            return original(path)

        with patch.object(Path, "iterdir", fail_storage):
            for operation in (self.start, self.manager.list_workings, self.manager.recover_pending_events):
                with self.assertRaisesRegex(PermissionError, "storage unavailable"):
                    operation()

    def test_unknown_des_error_is_not_classified_by_message(self):
        error = EventSystemError("Ligne 1 du journal invalide")
        with patch.object(self.des, "publish_idempotent", side_effect=error):
            for operation in (self.manager.list_workings, self.manager.recover_pending_events):
                with self.assertRaises(EventSystemError) as caught:
                    operation()
                self.assertIs(caught.exception, error)

    def test_journal_read_denied_propagates(self):
        self.publish(0)
        original = Path.open

        def fail_read(path, *args, **kwargs):
            if path == self.journal:
                raise PermissionError("journal inaccessible")
            return original(path, *args, **kwargs)

        with patch.object(Path, "open", fail_read):
            for operation in (self.manager.list_workings, self.manager.recover_pending_events):
                with self.assertRaisesRegex(JournalStorageError, "journal inaccessible"):
                    operation()

    def test_s5_second_delivery_interrupted_then_recovered(self):
        publish = self.des.publish_idempotent
        attempts = []

        def interrupt(*args, **kwargs):
            attempts.append(kwargs["event_id"])
            if len(attempts) == 2:
                raise OSError("interruption")
            return publish(*args, **kwargs)

        with patch.object(self.des, "publish_idempotent", side_effect=interrupt):
            result = self.manager.get_working(self.wid)
        self.assertEqual(result["event_delivery_status"], "PENDING")
        self.assertEqual(result["event_outbox"], self.record["event_outbox"][1:])
        self.assertEqual(len(self.des.read_events(self.wid)), 1)
        self.start()
        self.check_journal(self.wid)


class TransitionTests(RecoveryFixture):
    def setUp(self):
        super().setUp()
        self.c = self.start()
        self.manager = self.c.registry.get("working").manager

    def request(self, action):
        return self.c.dispatch(AgentRequest("working", action, {"working_id": self.wid}))

    @contextmanager
    def unavailable_des(self):
        directory = self.des.storage_directory
        backup = directory.with_name("saved-events")
        directory.rename(backup)
        try:
            directory.write_bytes(b"not a directory")
            yield
        finally:
            directory.unlink()
            backup.rename(directory)

    def check_pending(self, result, status, revision, event_type, code="DES_STORAGE_ERROR"):
        disk = json.loads(self.path(result["working_id"]).read_bytes())
        for obj in (result, disk):
            self.assertEqual(obj["status"], status)
            self.assertEqual(obj["revision"], revision)
            self.assertEqual(obj["event_delivery_status"], "PENDING")
        error = result["event_delivery_error"]
        self.assertEqual(error["code"], code)
        self.assertEqual(error["scope"], "GLOBAL")
        self.assertTrue(error["detail"])
        self.assertNotIn("event_delivery_error", disk)
        item, = disk["event_outbox"]
        self.assertEqual(item["event_type"], event_type)
        self.assertEqual(item["payload"]["revision"], revision)
        if "event_outbox" in result:
            self.assertEqual(result["event_outbox"], [item])
        else:
            self.assertEqual(result["pending_event_count"], 1)
        return item

    def check_restored(self, wid, item):
        for _ in range(2):
            manager = self.start().registry.get("working").manager
            record = manager.get_working(wid)
            self.assertEqual(record["revision"], item["payload"]["revision"])
            self.assertEqual(record["status"], item["payload"]["status"])
            self.assertEqual(record["event_delivery_status"], "DELIVERED")
            self.assertNotIn("event_delivery_error", record)
            self.assertEqual(record["event_outbox"], [])
            events = self.des.read_events(wid)
            self.assertEqual(len(events), record["revision"])
            self.assertEqual([e["event_id"] for e in events].count(item["event_id"]), 1)
            self.assertEqual({k: events[-1][k] for k in item}, item)

    def check_action(self, action, status, revision, event_type):
        with self.unavailable_des():
            response = self.request(action)
            self.assertTrue(response.ok, response.error)
            self.assertIsNone(response.error)
            item = self.check_pending(response.result, status, revision, event_type)
            raw = self.file.read_bytes()
            for operation in (self.start, self.manager.list_workings, self.manager.recover_pending_events):
                with self.assertRaises(JournalStorageError):
                    operation()
            self.assertEqual(self.file.read_bytes(), raw)
        self.check_restored(self.wid, item)

    def test_s3_pause_committed_des_unavailable(self):
        self.check_action("pause_working", "PAUSED", 4, "working.paused")

    def test_resume_committed_des_unavailable(self):
        self.manager.pause(self.wid)
        self.check_action("resume_working", "READY_FOR_REVIEW", 5, "working.resumed")

    def test_cancel_committed_des_unavailable(self):
        self.check_action("cancel_working", "CANCELLED", 4, "working.cancelled")

    def test_schedule_update_committed_des_unavailable(self):
        record = json.loads(self.file.read_bytes())
        record["capability_index_revision"] = -1
        self.file.write_bytes(encode(record))
        self.check_action("get_schedule", "READY_FOR_REVIEW", 4, "working.schedule.updated")

    def test_creation_committed_des_unavailable(self):
        with self.unavailable_des():
            result = self.manager.create_from_plan(
                request_id="REQ-NEW", goal="test", original_request="test",
                analysis={}, plan=self.record["plan_snapshot"],
            )
            item = self.check_pending(result, "READY_FOR_REVIEW", 1, "working.created")
        self.check_restored(result["working_id"], item)

    def test_initial_save_failure_has_no_transition_or_delivery(self):
        raw = self.file.read_bytes()
        with patch("ab_intelligence.core.working_manager.os.replace", side_effect=PermissionError("save")):
            response = self.request("pause_working")
        self.assertFalse(response.ok)
        self.assertIsNone(response.result)
        self.assertIn("PermissionError", response.error)
        self.assertEqual(self.file.read_bytes(), raw)
        self.check_journal(self.wid)

    def test_s6_ack_failure_reports_durable_pending_without_renotification(self):
        save = self.manager._save

        def fail_ack(record):
            if not record["event_outbox"]:
                raise PermissionError("ack")
            save(record)

        received = []
        self.manager.event_system.subscribe(received.append)
        with patch.object(self.manager, "_save", side_effect=fail_ack):
            response = self.request("pause_working")
        self.assertTrue(response.ok, response.error)
        item = self.check_pending(response.result, "PAUSED", 4, "working.paused", "WORKING_ACK_ERROR")
        self.assertEqual(self.des.read_events(self.wid)[-1]["event_id"], item["event_id"])
        self.manager.recover_pending_events()
        self.assertEqual([e["event_id"] for e in received], [item["event_id"]])
        self.check_restored(self.wid, item)

    def test_successful_delivery_and_repeated_pause(self):
        for _ in range(2):
            response = self.request("pause_working")
            self.assertTrue(response.ok, response.error)
            self.assertEqual(response.result["status"], "PAUSED")
            self.assertEqual(response.result["revision"], 4)
            self.assertEqual(response.result["event_delivery_status"], "DELIVERED")
            self.assertNotIn("event_delivery_error", response.result)
            self.assertEqual(len(self.des.read_events(self.wid)), 4)

    def test_repeated_pause_during_outage_has_the_same_durable_event(self):
        with self.unavailable_des():
            for attempt in range(2):
                response = self.request("pause_working")
                self.assertTrue(response.ok, response.error)
                item = self.check_pending(response.result, "PAUSED", 4, "working.paused")
                if attempt == 0:
                    first = self.file.read_bytes()
            self.assertEqual(self.file.read_bytes(), first)
        self.check_restored(self.wid, item)

    def test_local_damage_after_schedule_save_does_not_expose_candidates(self):
        record = json.loads(self.file.read_bytes())
        record["capability_index_revision"] = -1
        self.file.write_bytes(encode(record))
        path = self.des.storage_directory / f"{self.wid}.jsonl"
        before = path.read_bytes()
        save = self.manager._save

        def corrupt_after_save(updated):
            save(updated)
            with path.open("ab") as stream:
                stream.write(b"broken\n")

        with patch.object(self.manager, "_save", side_effect=corrupt_after_save):
            response = self.request("get_schedule")
        self.assertTrue(response.ok, response.error)
        result = response.result
        self.assertEqual(result["status"], "UNAVAILABLE")
        self.assertEqual(result["persisted_status"], "READY_FOR_REVIEW")
        self.assertEqual(result["currently_available"], [])
        self.assertEqual(result["parallel_candidates"], [])
        self.assertEqual(result["event_delivery_error"]["code"], "INVALID_JOURNAL_LINE")
        self.assertEqual(result["event_delivery_status"], "PENDING")
        self.assertFalse(self.request("pause_working").ok)
        item, = json.loads(self.file.read_bytes())["event_outbox"]
        path.write_bytes(before)
        self.check_restored(self.wid, item)
