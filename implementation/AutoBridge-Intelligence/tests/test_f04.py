"""F04 et O1 : reprise du coordinateur, données fictives et DES local temporaire."""
import hashlib
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from ab_intelligence.bootstrap import create_coordinator
from ab_intelligence.core.capability_index import CapabilityIndex
from ab_intelligence.core.contracts import AgentRequest
from ab_intelligence.core.event_system import DAREventSystem, EventSystemError
from ab_intelligence.core.working_manager import WorkingError, WorkingManager


def encode(value):
    return json.dumps(value, ensure_ascii=False).encode("utf-8")


class Offline:
    def publish_idempotent(self, *args, **kwargs):
        raise OSError("DES indisponible")


class RecoveryFixture(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        home = Path(temp.name)
        env = patch.dict(os.environ, {"LOCALAPPDATA": str(home), "XDG_DATA_HOME": str(home)})
        env.start()
        self.addCleanup(env.stop)
        self.storage = home / "workings"
        self.des = DAREventSystem(home / "events")
        self.index = CapabilityIndex(home / "index.json", home / "inbox")
        self.index.sync_builtin_manifests()
        manager = WorkingManager(self.index, self.storage, event_system=Offline())
        self.originals = {}
        for i in range(3):
            record = manager.create_from_plan(
                request_id=f"REQ-{i}", goal="test", original_request="test", analysis={},
                plan={"plan_protocol": "AB_IPOS_PLAN_1.0", "execution_started": False,
                      "tasks": [{"task_id": "T1", "type": "EXECUTION", "priority": 1,
                                 "required_activation": "files.search"}]},
            )
            wid = record["working_id"]
            manager.pause(wid)
            manager.resume(wid)
            self.originals[wid] = self.path(wid).read_bytes()
        left, self.wid, right = sorted(self.originals)
        self.neighbors = [left, right]
        self.file = self.path(self.wid)
        self.valid = self.originals[self.wid]
        self.record = json.loads(self.valid)
        self.reference = {
            "working_id": self.wid, "plan_id": self.record["plan_id"], "plan_revision": 1,
            "task_id": "T1", "capability_id": "files.search",
            "result": {"root": "demo", "query": "abc", "matches": [], "count": 0},
        }

    def path(self, wid):
        return self.storage / f"{wid}.json"

    def start(self):
        return create_coordinator(working_directory=self.storage)

    def corruption(self, case):
        first = self.record["event_outbox"][0]
        if case in ("truncated", "empty", "last_brace", "invalid_utf8"):
            return {"truncated": self.valid[:50], "empty": b"",
                    "last_brace": self.valid.rstrip()[:-1], "invalid_utf8": b"\xff\xfe"}[case]
        if case == "non_object":
            return b"[]"
        if case == "wrong_id":
            return encode({**self.record, "working_id": self.neighbors[0]})
        if case == "protocol":
            return encode({**self.record, "working_protocol": "AB_WORKING_999.0"})
        bad = {"null": None, "text": "invalid", "strings": ["invalid"], "incomplete": [{}],
               "mixed": [first, "invalid"]}[case]
        return encode({**self.record, "event_outbox": bad})

    def check_journal(self, wid):
        events = self.des.read_events(wid)
        expected = json.loads(self.originals[wid])["event_outbox"]
        self.assertEqual([e["sequence"] for e in events], [1, 2, 3])
        self.assertEqual([e["event_type"] for e in events],
                         ["working.created", "working.paused", "working.resumed"])
        self.assertEqual([{k: e[k] for k in ("event_type", "source", "payload", "event_id")}
                          for e in events], expected)
        self.assertEqual(json.loads(self.path(wid).read_bytes())["event_outbox"], [])


class RecoveryTests(RecoveryFixture):
    def check_isolation(self, case, reason):
        raw = self.corruption(case)
        self.file.write_bytes(raw)
        digest = hashlib.sha256(raw).digest()
        original_stat = self.file.stat()
        for attempt in range(2):
            c = self.start()
            manager = c.registry.get("working").manager
            summary = manager.last_recovery
            self.assertEqual(summary["workings_scanned"], 3)
            self.assertEqual(summary["events_recovered"], 6 if attempt == 0 else 0)
            self.assertEqual(summary["delivery_pending"], [])
            self.assertEqual(len(summary["unavailable_workings"]), 1)
            diagnostic = summary["unavailable_workings"][0]
            self.assertEqual(diagnostic["working_id"], self.wid)
            self.assertEqual(diagnostic["reason"], reason)
            self.assertIn(self.wid, diagnostic["detail"])

            def listed(**filters):
                response = c.dispatch(AgentRequest("working", "list_workings", filters))
                self.assertTrue(response.ok, response.error)
                return {item["working_id"]: item for item in response.result["workings"]}

            rows = listed()
            self.assertEqual(set(rows), set(self.originals))
            row = rows[self.wid]
            self.assertEqual(row["status"], "UNAVAILABLE")
            self.assertEqual(row["reason"], reason)
            self.assertEqual(row["detail"], diagnostic["detail"])
            self.assertEqual(listed(status="UNAVAILABLE"), {self.wid: row})
            self.assertEqual(set(listed(status="READY_FOR_REVIEW")), set(self.neighbors))
            self.assertEqual(listed(status="REVISION_REQUIRED"), {})
            for wid in self.neighbors:
                self.check_journal(wid)
                self.assertEqual(manager.get_working(wid)["status"], "READY_FOR_REVIEW")
                self.assertEqual(manager.get_schedule(wid)["parallel_candidates"], ["T1"])
            for action in ("get_working", "get_schedule", "pause_working", "resume_working", "cancel_working"):
                response = c.dispatch(AgentRequest("working", action, {"working_id": self.wid}))
                self.assertFalse(response.ok, action)
                self.assertIsNone(response.result)
                self.assertIn("WorkingStructureError", response.error)
                self.assertIn(self.wid, response.error)
            verdict = c.dispatch(AgentRequest("aavp", "validate_historical_contract", self.reference))
            self.assertTrue(verdict.ok, verdict.error)
            self.assertEqual(verdict.result["status"], "INCONCLUSIVE")
            self.assertFalse(verdict.result["contract_found"])
            self.assertEqual(self.des.read_events(self.wid), [])
            self.assertFalse((self.des.storage_directory / f"{self.wid}.jsonl").exists())
            self.assertEqual(hashlib.sha256(self.file.read_bytes()).digest(), digest)
            self.assertEqual(self.file.stat().st_mtime_ns, original_stat.st_mtime_ns)
            self.assertEqual(set(self.storage.iterdir()), {self.path(wid) for wid in self.originals})

        # Seul le test restaure les octets sauvegardés, sans toucher aux voisins.
        self.file.write_bytes(self.valid)
        restored = self.start()
        manager = restored.registry.get("working").manager
        self.assertEqual(manager.last_recovery["unavailable_workings"], [])
        self.assertEqual(manager.last_recovery["events_recovered"], 3)
        self.assertEqual(manager.get_schedule(self.wid)["parallel_candidates"], ["T1"])
        verdict = restored.dispatch(AgentRequest("aavp", "validate_historical_contract", self.reference))
        self.assertEqual(verdict.result["status"], "PASSED")
        self.assertEqual(manager.recover_pending_events()["events_recovered"], 0)
        for wid in self.originals:
            self.check_journal(wid)

    def test_truncated(self):
        self.check_isolation("truncated", "INVALID_WORKING_JSON")

    def test_empty(self):
        self.check_isolation("empty", "INVALID_WORKING_JSON")

    def test_missing_last_brace(self):
        self.check_isolation("last_brace", "INVALID_WORKING_JSON")

    def test_invalid_utf8(self):
        self.check_isolation("invalid_utf8", "INVALID_WORKING_UTF8")

    def test_non_object(self):
        self.check_isolation("non_object", "INVALID_WORKING_STRUCTURE")

    def test_wrong_working_id(self):
        self.check_isolation("wrong_id", "INVALID_WORKING_STRUCTURE")

    def test_unknown_protocol(self):
        self.check_isolation("protocol", "INCOMPATIBLE_PROTOCOL")

    def test_outbox_null(self):
        self.check_isolation("null", "INVALID_EVENT_OUTBOX")

    def test_outbox_text(self):
        self.check_isolation("text", "INVALID_EVENT_OUTBOX")

    def test_outbox_strings(self):
        self.check_isolation("strings", "INVALID_EVENT_OUTBOX")

    def test_outbox_incomplete(self):
        self.check_isolation("incomplete", "INVALID_EVENT_OUTBOX")

    def test_outbox_valid_then_invalid(self):
        self.check_isolation("mixed", "INVALID_EVENT_OUTBOX")

    def test_outbox_checks_all_des_fields_before_any_publication(self):
        first, second = self.record["event_outbox"][:2]
        invalid = [{k: v for k, v in second.items() if k != field} for field in second]
        invalid.extend({**second, **change} for change in (
            {"event_id": first["event_id"]}, {"event_id": None}, {"event_id": "x"},
            {"event_type": []}, {"event_type": "bad type"}, {"source": ""}, {"source": 1},
            {"payload": None}, {"payload": {"v": float("nan")}}, {"payload": {"v": "a" * 65536}},
        ))
        for i, bad in enumerate(invalid):
            with self.subTest(case=i):
                raw = encode({**self.record, "event_outbox": [first, bad]})
                self.file.write_bytes(raw)
                with patch.object(self.des, "publish_idempotent") as publish:
                    manager = WorkingManager(self.index, self.storage, event_system=self.des)
                    with self.assertRaisesRegex(WorkingError, r"event_outbox\[1\]"):
                        manager.resume(self.wid)
                    publish.assert_not_called()
                self.assertEqual(self.file.read_bytes(), raw)

    def test_unknown_plan_protocol(self):
        self.file.write_bytes(encode({**self.record, "plan_protocol": "FUTURE"}))
        c = self.start()
        issue = c.registry.get("working").manager.last_recovery["unavailable_workings"][0]
        self.assertEqual(issue["reason"], "INCOMPATIBLE_PROTOCOL")
        self.assertEqual(self.des.read_events(self.wid), [])

    def test_missing_outbox_and_empty_outbox_remain_usable(self):
        old = self.record.copy()
        del old["event_outbox"], old["event_delivery_status"]
        for record in (old, {**old, "event_outbox": []}):
            self.file.write_bytes(encode(record))
            manager = self.start().registry.get("working").manager
            self.assertEqual(manager.last_recovery["unavailable_workings"], [])
            self.assertEqual(manager.get_schedule(self.wid)["parallel_candidates"], ["T1"])
            self.assertEqual(self.des.read_events(self.wid), [])

    def test_legacy_record_without_outbox_stays_unproven(self):
        old = self.record
        del old["event_outbox"], old["event_delivery_status"], old["plan_revision"]
        task = old["tasks"][0]
        del task["target_sha256"], task["pin_status"], task["pinned_at"]
        task.update(component=None, resolution_status="UNRESOLVED")
        self.file.write_bytes(encode(old))
        manager = self.start().registry.get("working").manager
        self.assertEqual(manager.last_recovery["unavailable_workings"], [])
        self.assertEqual(manager.get_schedule(self.wid)["blocked_tasks"][0]["reason"], "LEGACY_UNPROVEN")

    def test_invalid_task_graph_cannot_publish_its_pending_outbox(self):
        raw = encode({**self.record, "tasks": [], "dependency_waves": []})
        self.file.write_bytes(raw)
        manager = self.start().registry.get("working").manager
        self.assertEqual(manager.last_recovery["unavailable_workings"][0]["reason"], "INVALID_WORKING_STRUCTURE")
        self.assertEqual(self.des.read_events(self.wid), [])
        self.assertEqual(self.file.read_bytes(), raw)

    def test_healthy_plans_recover_once(self):
        for recovered in (9, 0):
            manager = self.start().registry.get("working").manager
            self.assertEqual(manager.last_recovery["events_recovered"], recovered)
            self.assertEqual(manager.last_recovery["unavailable_workings"], [])
            for wid in self.originals:
                self.check_journal(wid)

    def test_delivery_interrupted_is_pending_not_invalid(self):
        manager = WorkingManager(self.index, self.storage, event_system=Offline())
        result = manager.recover_pending_events()
        self.assertEqual(result["events_pending"], 9)
        self.assertEqual(result["unavailable_workings"], [])
        self.assertEqual(result["delivery_pending"], sorted(self.originals))
        for wid, raw in self.originals.items():
            self.assertEqual(self.path(wid).read_bytes(), raw)
        self.start()
        for wid in self.originals:
            self.check_journal(wid)

    def test_storage_errors_are_not_local_corruption(self):
        with patch.object(Path, "iterdir", side_effect=PermissionError("stockage")):
            manager = WorkingManager(self.index, self.storage, event_system=self.des)
            for operation in (manager.list_workings, manager.recover_pending_events):
                with self.assertRaisesRegex(PermissionError, "stockage"):
                    operation()
        with patch.object(Path, "open", side_effect=PermissionError("lecture")):
            with self.assertRaisesRegex(WorkingError, "lecture"):
                manager.recover_pending_events()

    def test_completed_corrupt_journal_line_is_not_hidden(self):
        self.des.storage_directory.mkdir()
        path = self.des.storage_directory / f"{self.wid}.jsonl"
        path.write_bytes(b"broken\n")
        manager = self.start().registry.get("working").manager
        issue, = manager.last_recovery["unavailable_workings"]
        self.assertEqual(issue["working_id"], self.wid)
        self.assertEqual(issue["reason"], "INVALID_JOURNAL_LINE")
        self.assertIn("journal", issue["detail"])
        self.assertEqual(manager.last_recovery["events_recovered"], 6)
        for neighbor in self.neighbors:
            self.check_journal(neighbor)
            self.assertEqual(manager.get_working(neighbor)["status"], "READY_FOR_REVIEW")
        with self.assertRaisesRegex(EventSystemError, "journal"):
            self.des.read_events(self.wid)
        self.assertEqual(path.read_bytes(), b"broken\n")
        self.assertEqual(self.file.read_bytes(), self.valid)

    def test_unexpected_publisher_error_is_not_swallowed(self):
        with patch.object(DAREventSystem, "publish_idempotent", side_effect=RuntimeError("incident")):
            with self.assertRaisesRegex(RuntimeError, "incident"):
                self.start()
        for wid, raw in self.originals.items():
            self.assertEqual(self.path(wid).read_bytes(), raw)

    def test_journal_storage_failure_is_not_a_bad_working(self):
        self.des.storage_directory.write_text("not a directory", encoding="utf-8")
        with self.assertRaises(EventSystemError) as error:
            self.start()
        self.assertIsInstance(error.exception.__cause__, OSError)
        for wid, raw in self.originals.items():
            self.assertEqual(self.path(wid).read_bytes(), raw)

    def test_ack_failure_propagates_and_idempotent_retry_delivers_once(self):
        manager = WorkingManager(self.index, self.storage, event_system=self.des)
        first = self.neighbors[0]
        with patch.object(manager, "_save", side_effect=PermissionError("ack")):
            with self.assertRaisesRegex(PermissionError, "ack"):
                manager.recover_pending_events()
        self.assertEqual(len(self.des.read_events(first)), 1)
        self.assertEqual(self.originals[first], self.path(first).read_bytes())
        self.start()
        for wid in self.originals:
            self.check_journal(wid)

    def test_duplicate_outbox_key_cannot_hide_pending_events(self):
        raw = self.valid.rstrip()[:-1] + b', "event_outbox": []}'
        self.file.write_bytes(raw)
        manager = self.start().registry.get("working").manager
        issue = manager.last_recovery["unavailable_workings"][0]
        self.assertEqual(issue["reason"], "INVALID_EVENT_OUTBOX")
        self.assertEqual(self.des.read_events(self.wid), [])
        self.assertEqual(self.file.read_bytes(), raw)

    def test_invalid_fresh_entry_cannot_commit_or_publish_existing_prefix(self):
        record = {**self.record, "request_id": "x" * 65536}
        raw = encode(record)
        self.file.write_bytes(raw)
        manager = WorkingManager(self.index, self.storage, event_system=self.des)
        with self.assertRaisesRegex(WorkingError, "event_outbox"):
            manager.pause(self.wid)
        self.assertEqual(self.des.read_events(self.wid), [])
        self.assertEqual(self.file.read_bytes(), raw)
