"""DEP-01 — une dépendance sans implémentation utilisable ne suffit pas pour exécuter."""
import copy
import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from ab_intelligence.core.capability_index import CapabilityIndex, CapabilityIndexError
from ab_intelligence.core.component_manifest import load_component_manifest
from ab_intelligence.core.event_system import DAREventSystem
from ab_intelligence.core.execution_readiness import plan_execution_readiness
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


def _task(task_id, activation):
    return {
        "task_id": task_id, "type": "EXECUTION", "description": task_id,
        "required_activation": activation, "component": None, "resolution_status": "UNRESOLVED",
        "priority": 1, "depends_on": [], "inputs": {}, "task_status": "PLANNED",
    }


def _plan(tasks):
    return {
        "plan_protocol": "AB_IPOS_PLAN_1.0", "status": "WAITING_FOR_CAPABILITIES",
        "execution_mode": "PLAN_ONLY", "tasks": tasks, "task_order": [t["task_id"] for t in tasks],
        "unresolved_tasks": [t["task_id"] for t in tasks], "missing_information": [],
        "execution_started": False,
    }


def _reasons(result):
    return sorted((item["component_id"], item["reason"]) for item in result["blockers"])


class ExecutionReadinessTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.base = Path(self.temp.name)
        self.storage = self.base / "index" / "ci.json"
        self.index = CapabilityIndex(storage_path=self.storage, inbox_directory=self.base / "inbox")

    def tearDown(self):
        self.temp.cleanup()

    def add(self, cid, deps=(), bound=True, state=None):
        self.index.register_manifest(_manifest(cid, deps), runtime_binding=_binding(cid) if bound else None)
        if state:
            self.index.set_runtime_state(cid, state)

    def test_not_bound_dependency_blocks_execution_but_not_planning(self):
        self.add("pasa.b", bound=False)
        self.add("pasa.a", ["pasa.b"])
        self.assertEqual(self.index.get_component_details("pasa.a")["status"], "READY")
        result = self.index.execution_readiness("pasa.a")
        self.assertFalse(result["executable"])
        self.assertEqual(_reasons(result), [("pasa.b", "NOT_BOUND")])
        self.assertEqual(result["blockers"][0]["path"], ["pasa.a", "pasa.b"])

    def test_busy_dependency_and_busy_self_are_not_executable_now(self):
        self.add("pasa.b", state="BUSY")
        self.add("pasa.a", ["pasa.b"])
        self.assertEqual(_reasons(self.index.execution_readiness("pasa.a")), [("pasa.b", "BUSY")])
        self.assertEqual(_reasons(self.index.execution_readiness("pasa.b")), [("pasa.b", "BUSY")])

    def test_ready_chain_and_diamond_are_executable(self):
        self.add("pasa.d")
        self.add("pasa.b", ["pasa.d"])
        self.add("pasa.c", ["pasa.d"])
        self.add("pasa.a", ["pasa.b", "pasa.c"])
        result = self.index.execution_readiness("pasa.a")
        self.assertTrue(result["executable"])
        self.assertEqual(result["checked_components"], ["pasa.a", "pasa.b", "pasa.c", "pasa.d"])

    def test_transitive_blocker_is_reported_once_with_its_path(self):
        self.add("pasa.d", bound=False)
        self.add("pasa.b", ["pasa.d"])
        self.add("pasa.c", ["pasa.d"])
        self.add("pasa.a", ["pasa.b", "pasa.c"])
        result = self.index.execution_readiness("pasa.a")
        self.assertEqual(_reasons(result), [("pasa.d", "NOT_BOUND")])
        self.assertEqual(result["blockers"][0]["path"], ["pasa.a", "pasa.b", "pasa.d"])

    def test_missing_offline_disabled_and_unknown(self):
        self.add("pasa.off", state="OFFLINE")
        self.add("pasa.a", ["pasa.off", "pasa.absent"])
        self.assertEqual(
            _reasons(self.index.execution_readiness("pasa.a")),
            [("pasa.absent", "MISSING"), ("pasa.off", "OFFLINE")],
        )
        self.add("pasa.e")
        self.index.set_runtime_state("pasa.e", "DISABLED")
        self.assertEqual(_reasons(self.index.execution_readiness("pasa.e")), [("pasa.e", "DISABLED")])
        self.assertEqual(_reasons(self.index.execution_readiness("pasa.inconnu")), [("pasa.inconnu", "MISSING")])

    def test_cycle_is_reported(self):
        self.add("pasa.b", ["pasa.a"])
        self.add("pasa.a", ["pasa.b"])
        result = self.index.execution_readiness("pasa.a")
        self.assertFalse(result["executable"])
        self.assertIn("CYCLE", [reason for _, reason in _reasons(result)])

    def test_long_chain_does_not_use_python_recursion(self):
        # Chaîne construite dans la table privée : une inscription par fichier serait trop lente.
        self.add("pasa.n0000")
        template = self.index._data["components"]["pasa.n0000"]
        components = self.index._data["components"]
        for number in range(1, 1500):
            record = copy.deepcopy(template)
            record["manifest"]["component_id"] = f"pasa.n{number:04d}"
            record["manifest"]["dependencies"] = [f"pasa.n{number - 1:04d}"]
            components[f"pasa.n{number:04d}"] = record
        result = self.index.execution_readiness("pasa.n1499")
        self.assertTrue(result["executable"])
        self.assertEqual(len(result["checked_components"]), 1500)

    def test_withdrawn_and_inventory_failure(self):
        self.index.sync_builtin_manifests()
        self.assertTrue(self.index.execution_readiness("aaap.files")["executable"])
        self.index._inventory_failed = True
        self.assertEqual(
            _reasons(self.index.execution_readiness("aaap.files")), [("aaap.files", "INVENTORY_FAILED")]
        )
        self.index._inventory_failed = False
        self.add("pasa.b")
        self.index._data["components"]["pasa.b"] = dict(self.index._data["components"]["pasa.b"], withdrawn=True)
        self.assertEqual(_reasons(self.index.execution_readiness("pasa.b")), [("pasa.b", "WITHDRAWN")])

    def test_read_only_never_an_authorization_and_no_binding_leak(self):
        self.add("pasa.b")
        self.add("pasa.a", ["pasa.b"])
        before = hashlib.sha256(self.storage.read_bytes()).hexdigest()
        result = self.index.execution_readiness("pasa.a")
        self.assertEqual(before, hashlib.sha256(self.storage.read_bytes()).hexdigest())
        self.assertFalse(result["execution_enabled"])
        self.assertTrue(result["authorization_required"])
        text = json.dumps(result)
        for secret in ("fake_a", "fake_b", "coordinator", "adapter", str(self.storage)):
            self.assertNotIn(secret, text)

    def test_invalid_identifier(self):
        for value in (42, None, "", "  "):
            with self.assertRaises(CapabilityIndexError):
                self.index.execution_readiness(value)


class PlanExecutionReadinessTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.base = Path(self.temp.name)
        self.index = CapabilityIndex(storage_path=self.base / "ci.json", inbox_directory=self.base / "inbox")
        self.manager = WorkingManager(self.index, self.base / "w", event_system=DAREventSystem(self.base / "ev"))

    def tearDown(self):
        self.temp.cleanup()

    def add(self, cid, deps=(), bound=True):
        self.index.register_manifest(_manifest(cid, deps), runtime_binding=_binding(cid) if bound else None)

    def create(self, request_id, *activations):
        tasks = [_task(f"T{number:02d}", act) for number, act in enumerate(activations, 1)]
        record = self.manager.create_from_plan(
            request_id=request_id, goal="g", original_request="r",
            analysis={"intent": "test", "parameters": {}, "missing_information": []}, plan=_plan(tasks),
        )
        return self.manager.get_working(record["working_id"])

    def test_plan_reports_task_whose_dependency_is_not_bound(self):
        self.add("pasa.b", bound=False)
        self.add("pasa.a", ["pasa.b"])
        self.add("pasa.ok")
        working = self.create("REQ-1", "demo.a.run", "demo.ok.run")
        schedule = self.manager.get_schedule(working["working_id"])
        self.assertEqual(sorted(t["task_id"] for t in schedule["currently_available"]), ["T01", "T02"])
        files = sorted(p.read_bytes() for p in (self.base / "w").rglob("*") if p.is_file())
        result = plan_execution_readiness(self.index, working)
        self.assertEqual(files, sorted(p.read_bytes() for p in (self.base / "w").rglob("*") if p.is_file()))
        by_id = {item["task_id"]: item for item in result["tasks"]}
        self.assertEqual(_reasons(by_id["T01"]), [("pasa.b", "NOT_BOUND")])
        self.assertTrue(by_id["T02"]["executable"])
        self.assertFalse(result["executable"])
        self.assertFalse(result["execution_enabled"])
        self.assertTrue(result["authorization_required"])

    def test_unresolved_task_and_empty_plan_are_not_executable(self):
        working = self.create("REQ-2", "demo.inexistant.run")
        result = plan_execution_readiness(self.index, working)
        self.assertEqual(_reasons(result["tasks"][0]), [("-", "TASK_NOT_RESOLVED")])
        self.assertFalse(plan_execution_readiness(self.index, {"tasks": []})["executable"])

    def test_invalid_working_is_refused(self):
        for value in (None, {}, {"tasks": "x"}, {"tasks": [{}]}):
            with self.assertRaises(ValueError):
                plan_execution_readiness(self.index, value)


if __name__ == "__main__":
    unittest.main()
