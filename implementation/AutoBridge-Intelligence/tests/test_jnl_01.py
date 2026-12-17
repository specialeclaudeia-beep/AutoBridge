"""JNL-01 — READY ou PASSED ne prouvent pas la santé du journal (F04 N-a / N-b)."""
import copy
import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from ab_intelligence.core.capability_index import CapabilityIndex
from ab_intelligence.core.component_manifest import load_component_manifest
from ab_intelligence.core.event_system import DAREventSystem, EventSystemError
from ab_intelligence.core.execution_readiness import pre_dem_readiness, working_journal_readiness
from ab_intelligence.core.working_manager import WorkingManager

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "src" / "ab_intelligence" / "manifests" / "aaap.files.json"


def _manifest(cid, deps=()):
    manifest = copy.deepcopy(load_component_manifest(MANIFEST))
    short = cid.split(".", 1)[1]
    manifest.update(component_id=cid, category="PASA", name=f"Demo {short}", dependencies=list(deps))
    cap = manifest["capabilities"][0]
    cap["capability_id"] = f"demo.{short}.run"
    cap["activation_names"] = [f"demo.{short}.run"]
    cap["description"] = f"Capacité fictive {short}."
    return manifest


def _binding(cid):
    short = cid.split(".", 1)[1]
    return {"adapter": "coordinator", "agent": f"fake_{short}", "actions": {f"demo.{short}.run": "run"}}


def _plan(activation, missing=()):
    task = {
        "task_id": "T01", "type": "EXECUTION", "description": "x", "required_activation": activation,
        "component": None, "resolution_status": "UNRESOLVED", "priority": 1, "depends_on": [],
        "inputs": {}, "task_status": "PLANNED",
    }
    return {
        "plan_protocol": "AB_IPOS_PLAN_1.0", "status": "WAITING_FOR_CAPABILITIES",
        "execution_mode": "PLAN_ONLY", "tasks": [task], "task_order": ["T01"],
        "unresolved_tasks": ["T01"], "missing_information": list(missing), "execution_started": False,
    }


def _reasons(result):
    return sorted(item["reason"] for item in result["blockers"])


class JournalHealthTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.base = Path(self.temp.name)
        self.index = CapabilityIndex(storage_path=self.base / "ci.json", inbox_directory=self.base / "inbox")
        self.index.register_manifest(_manifest("pasa.ok"), runtime_binding=_binding("pasa.ok"))
        self.events = DAREventSystem(self.base / "ev")
        self.manager = WorkingManager(self.index, self.base / "w", event_system=self.events)

    def tearDown(self):
        self.temp.cleanup()

    def create(self, request_id="REQ-1", activation="demo.ok.run", missing=()):
        record = self.manager.create_from_plan(
            request_id=request_id, goal="g", original_request="r",
            analysis={"intent": "test", "parameters": {}, "missing_information": list(missing)},
            plan=_plan(activation, missing),
        )
        return record["working_id"]

    def journal(self, working_id):
        return self.base / "ev" / f"{working_id}.jsonl"

    def append(self, working_id, data):
        with self.journal(working_id).open("ab") as handle:
            handle.write(data)

    def snapshot(self):
        return sorted(
            (str(path), hashlib.sha256(path.read_bytes()).hexdigest())
            for path in self.base.rglob("*") if path.is_file()
        )

    def test_healthy_working_is_ready_on_journal_side(self):
        working_id = self.create()
        health = self.events.journal_health(working_id)
        self.assertEqual((health["healthy"], health["reason"], health["event_count"]), (True, None, 1))
        result = working_journal_readiness(self.events, self.manager.get_working(working_id))
        self.assertTrue(result["executable"])
        self.assertFalse(result["execution_enabled"])
        self.assertTrue(result["authorization_required"])

    def test_corrupt_journal_without_pending_is_listed_ready_but_not_executable(self):
        working_id = self.create()
        self.append(working_id, b'{"x": 1}\n')
        working = self.manager.get_working(working_id)
        self.assertEqual(working["status"], "READY_FOR_REVIEW")  # N-a inchangé
        self.assertEqual(self.events.journal_health(working_id)["reason"], "INVALID_JOURNAL_LINE")
        self.assertEqual(_reasons(working_journal_readiness(self.events, working)), ["INVALID_JOURNAL_LINE"])

    def test_duplicate_id_gap_and_foreign_line(self):
        working_id = self.create()
        other_id = self.create("REQ-2")
        first = json.loads(self.journal(working_id).read_bytes())
        foreign = json.loads(self.journal(other_id).read_bytes())
        for variant in (
            dict(first, sequence=2),
            dict(first, sequence=5, event_id="EVT-" + "0" * 32),
            dict(foreign, sequence=2),
        ):
            original = self.journal(working_id).read_bytes()
            self.append(working_id, json.dumps(variant).encode() + b"\n")
            self.assertEqual(self.events.journal_health(working_id)["reason"], "INVALID_JOURNAL_LINE")
            self.journal(working_id).write_bytes(original)
        self.assertTrue(self.events.journal_health(working_id)["healthy"])

    def test_incomplete_tail_is_reported_and_never_repaired(self):
        working_id = self.create()
        self.append(working_id, b'{"incomplet"')
        before = self.journal(working_id).read_bytes()
        self.assertEqual(self.events.journal_health(working_id)["reason"], "INCOMPLETE_TAIL")
        self.assertEqual(before, self.journal(working_id).read_bytes())

    def test_missing_and_unreadable_journal(self):
        working_id = self.create()
        working = self.manager.get_working(working_id)
        self.journal(working_id).unlink()
        self.assertEqual(_reasons(working_journal_readiness(self.events, working)), ["NO_JOURNAL"])
        self.journal(working_id).mkdir()
        self.assertEqual(self.events.journal_health(working_id)["reason"], "STORAGE_ERROR")

    def test_pending_events_and_status_block(self):
        working_id = self.create()
        real = self.events.storage_directory
        blocker = self.base / "bloque"
        blocker.write_text("x")
        self.events.storage_directory = blocker
        paused = self.manager.pause(working_id)
        self.events.storage_directory = real
        self.assertEqual((paused["status"], paused["event_delivery_status"]), ("PAUSED", "PENDING"))
        stored = json.loads((self.base / "w" / f"{working_id}.json").read_text(encoding="utf-8"))
        self.assertEqual(
            _reasons(working_journal_readiness(self.events, stored)), ["EVENTS_PENDING", "WORKING_STATUS"]
        )
        self.manager.resume(working_id)
        self.assertTrue(working_journal_readiness(self.events, self.manager.get_working(working_id))["executable"])

    def test_waiting_for_input_is_never_executable(self):
        working_id = self.create(missing=["root"])
        working = self.manager.get_working(working_id)
        self.assertEqual(working["status"], "WAITING_FOR_INPUT")
        self.assertEqual(_reasons(working_journal_readiness(self.events, working)), ["WORKING_STATUS"])

    def test_read_only_no_path_leak_and_invalid_input(self):
        working_id = self.create()
        working = self.manager.get_working(working_id)
        before = self.snapshot()
        for _ in range(3):
            working_journal_readiness(self.events, working)
        self.assertEqual(before, self.snapshot())
        self.assertNotIn(str(self.base), json.dumps(self.events.journal_health(working_id)))
        with self.assertRaises(EventSystemError):
            self.events.journal_health("../../etc/passwd")
        for value in (None, {}, {"working_id": 3}):
            with self.assertRaises(ValueError):
                working_journal_readiness(self.events, value)

    def test_pre_dem_readiness_combines_dependencies_and_journal(self):
        self.index.register_manifest(_manifest("pasa.nb"))
        self.index.register_manifest(_manifest("pasa.a", ["pasa.nb"]), runtime_binding=_binding("pasa.a"))
        working_id = self.create("REQ-3", "demo.a.run")
        healthy = pre_dem_readiness(self.index, self.events, self.manager.get_working(working_id))
        self.assertFalse(healthy["executable"])
        self.assertTrue(healthy["journal"]["executable"])
        self.assertFalse(healthy["dependencies"]["executable"])
        ok_id = self.create("REQ-4")
        both = pre_dem_readiness(self.index, self.events, self.manager.get_working(ok_id))
        self.assertTrue(both["executable"])
        self.assertFalse(both["execution_enabled"])
        self.assertTrue(both["authorization_required"])


if __name__ == "__main__":
    unittest.main()
