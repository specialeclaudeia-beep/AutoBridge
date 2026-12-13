import tempfile
import threading
import unittest
from pathlib import Path

from ab_intelligence.core.event_system import DAREventSystem, EventSystemError


WORKING_ID = "WORK-0123456789AB"


class DAREventSystemTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.events = DAREventSystem(Path(self.temp.name) / "events")

    def tearDown(self):
        self.temp.cleanup()

    def test_publish_persists_sequenced_event(self):
        first = self.events.publish(WORKING_ID, "working.created", {"goal": "test"}, source="working.manager")
        second = self.events.publish(WORKING_ID, "working.paused", {"reason": "user"}, source="working.manager")
        self.assertEqual(first["event"]["sequence"], 1)
        self.assertEqual(second["event"]["sequence"], 2)
        self.assertEqual([e["event_type"] for e in self.events.read_events(WORKING_ID)], [
            "working.created", "working.paused"
        ])

    def test_read_supports_cursor_and_limit(self):
        for index in range(3):
            self.events.publish(WORKING_ID, "task.planned", {"index": index}, source="ipos")
        result = self.events.read_events(WORKING_ID, after_sequence=1, limit=1)
        self.assertEqual([event["sequence"] for event in result], [2])

    def test_subscription_filters_and_unsubscribe(self):
        received = []
        token = self.events.subscribe(received.append, event_type="working.created")
        self.events.publish(WORKING_ID, "working.paused", {}, source="working")
        self.events.publish(WORKING_ID, "working.created", {}, source="working")
        self.assertEqual(len(received), 1)
        self.assertEqual(received[0]["event_type"], "working.created")
        self.assertTrue(self.events.unsubscribe(token))
        self.assertFalse(self.events.unsubscribe(token))

    def test_handler_failure_does_not_remove_persisted_event(self):
        def broken(_event):
            raise RuntimeError("consumer failure")
        self.events.subscribe(broken)
        result = self.events.publish(WORKING_ID, "working.created", {}, source="working")
        self.assertEqual(result["delivery_errors"], ["RuntimeError"])
        self.assertEqual(len(self.events.read_events(WORKING_ID)), 1)

    def test_duplicate_event_id_is_rejected(self):
        self.events.publish(WORKING_ID, "working.created", {}, source="working", event_id="event-0001")
        with self.assertRaises(EventSystemError):
            self.events.publish(WORKING_ID, "working.updated", {}, source="working", event_id="event-0001")

    def test_idempotent_publication_does_not_duplicate_or_renotify(self):
        received = []
        self.events.subscribe(received.append)
        first = self.events.publish_idempotent(
            WORKING_ID,
            "working.created",
            {"request_id": "REQ-1"},
            source="working.manager",
            event_id="stable-event-0001",
        )
        retry = self.events.publish_idempotent(
            WORKING_ID,
            "working.created",
            {"request_id": "REQ-1"},
            source="working.manager",
            event_id="stable-event-0001",
        )

        self.assertFalse(first["duplicate"])
        self.assertTrue(retry["duplicate"])
        self.assertEqual(first["event"], retry["event"])
        self.assertEqual(len(self.events.read_events(WORKING_ID)), 1)
        self.assertEqual(len(received), 1)

    def test_idempotent_publication_rejects_changed_content(self):
        self.events.publish_idempotent(
            WORKING_ID,
            "working.created",
            {"request_id": "REQ-1"},
            source="working.manager",
            event_id="stable-event-0002",
        )
        with self.assertRaises(EventSystemError):
            self.events.publish_idempotent(
                WORKING_ID,
                "working.created",
                {"request_id": "REQ-2"},
                source="working.manager",
                event_id="stable-event-0002",
            )

    def test_idempotent_retry_discards_an_incomplete_final_jsonl_line(self):
        self.events.publish(WORKING_ID, "working.created", {"request_id": "REQ-1"}, source="working")
        journal_path = Path(self.temp.name) / "events" / f"{WORKING_ID}.jsonl"
        with journal_path.open("ab") as handle:
            handle.write(b'{"event_protocol":"DARA_EVENT_1.0","event_id":"partial')

        self.events.publish_idempotent(
            WORKING_ID,
            "working.paused",
            {"request_id": "REQ-1"},
            source="working.manager",
            event_id="stable-replay-0001",
        )
        events = self.events.read_events(WORKING_ID)
        self.assertEqual([event["sequence"] for event in events], [1, 2])
        self.assertEqual([event["event_type"] for event in events], [
            "working.created", "working.paused"
        ])

    def test_invalid_working_id_and_event_type_are_rejected(self):
        with self.assertRaises(EventSystemError):
            self.events.publish("../escape", "working.created", {}, source="working")
        with self.assertRaises(EventSystemError):
            self.events.publish(WORKING_ID, "Working Created", {}, source="working")

    def test_non_json_and_oversized_payloads_are_rejected(self):
        with self.assertRaises(EventSystemError):
            self.events.publish(WORKING_ID, "working.created", {"bad": object()}, source="working")
        with self.assertRaises(EventSystemError):
            self.events.publish(WORKING_ID, "working.created", {"data": "x" * 70000}, source="working")

    def test_concurrent_publications_keep_unique_sequences(self):
        errors = []
        def emit(index):
            try:
                self.events.publish(WORKING_ID, "task.updated", {"index": index}, source="test")
            except Exception as exc:
                errors.append(exc)
        threads = [threading.Thread(target=emit, args=(i,)) for i in range(20)]
        for thread in threads: thread.start()
        for thread in threads: thread.join()
        self.assertEqual(errors, [])
        sequences = [event["sequence"] for event in self.events.read_events(WORKING_ID)]
        self.assertEqual(sequences, list(range(1, 21)))


if __name__ == "__main__":
    unittest.main()
