"""O2 : cohérence des tâches, sur des plans fictifs sans exécution."""
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from ab_intelligence.bootstrap import create_coordinator
from ab_intelligence.core.capability_index import CapabilityIndex
from ab_intelligence.core.contracts import AgentRequest
from ab_intelligence.core.event_system import DAREventSystem
from ab_intelligence.core.working_manager import WorkingManager, WorkingStructureError
from ab_intelligence.ipos.planner import PlanBuilder
from test_f04 import Offline, encode


class TaskIntegrityTests(unittest.TestCase):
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
        self.manager = WorkingManager(self.index, self.storage, event_system=self.des)
        plan = PlanBuilder(self.index).build({
            "intent": "files.search", "parameters": {"root": "demo", "query": "abc"},
        })
        first, verifier = plan["tasks"]
        first["inputs"]["options"] = [{"folder": "PRIVATE_ORIGINAL", "flags": [True, 1, None]}]
        second = {"task_id": "T02", "type": "EXECUTION", "priority": 2, "required_activation": "system.info"}
        verifier.update(depends_on=["T01", "T02"], priority=3)
        plan.update(tasks=[first, second, verifier], task_order=["T01", "T02", "V01"])
        offline = WorkingManager(self.index, self.storage, event_system=Offline())
        self.originals = {}
        for i in range(3):
            record = offline.create_from_plan(
                request_id=f"REQ-{i}", goal="test", original_request="test", analysis={}, plan=plan,
            )
            wid = record["working_id"]
            offline.pause(wid)
            offline.resume(wid)
            self.originals[wid] = self.path(wid).read_bytes()
        left, self.wid, right = sorted(self.originals)
        self.neighbors = [left, right]
        self.file = self.path(self.wid)
        self.valid = self.originals[self.wid]
        self.record = json.loads(self.valid)
        self.first, self.second, self.verifier = self.record["tasks"]
        self.journal = self.des.storage_directory / f"{self.wid}.jsonl"

    def path(self, wid):
        return self.storage / f"{wid}.json"

    def start(self):
        return create_coordinator(working_directory=self.storage)

    def history(self, coordinator, wid):
        reference = {
            "working_id": wid, "plan_id": json.loads(self.originals[wid])["plan_id"], "plan_revision": 1,
            "task_id": "T01", "capability_id": "files.search",
            "result": {"root": "demo", "query": "abc", "matches": [], "count": 0},
        }
        response = coordinator.dispatch(AgentRequest("aavp", "validate_historical_contract", reference))
        self.assertTrue(response.ok, response.error)
        return response.result["status"]

    def check_journal(self, wid):
        expected = json.loads(self.originals[wid])["event_outbox"]
        events = self.des.read_events(wid)
        self.assertEqual([e["sequence"] for e in events], [1, 2, 3])
        self.assertEqual([{k: e[k] for k in expected[0]} for e in events], expected)
        self.assertEqual(json.loads(self.path(wid).read_bytes())["event_outbox"], [])

    def check_isolation(self, tid, field):
        raw = encode(self.record)
        self.file.write_bytes(raw)
        stamp = self.file.stat().st_mtime_ns
        for expected_count in (6, 0):
            c = self.start()
            manager = c.registry.get("working").manager
            summary = manager.last_recovery
            self.assertEqual(summary["events_recovered"], expected_count)
            issue, = summary["unavailable_workings"]
            self.assertEqual(issue["working_id"], self.wid)
            self.assertEqual(issue["reason"], "TASK_CONTENT_MISMATCH")
            self.assertEqual(issue["status"], "UNAVAILABLE")
            for token in (self.wid, tid, field):
                self.assertIn(token, issue["detail"])
            if field == "required_activation" and tid == "T01":
                self.assertIn("TARGET_UNPROVEN", issue["detail"])
            for status, expected in ((None, self.originals), ("READY_FOR_REVIEW", self.neighbors),
                                     ("UNAVAILABLE", [self.wid]), ("REVISION_REQUIRED", [])):
                query = {"status": status} if status else {}
                reply = c.dispatch(AgentRequest("working", "list_workings", query))
                self.assertTrue(reply.ok, reply.error)
                rows = {r["working_id"]: r for r in reply.result["workings"]}
                self.assertEqual(set(rows), set(expected))
                if self.wid in rows:
                    self.assertEqual({k: rows[self.wid][k] for k in issue}, issue)
                    self.assertNotIn("PRIVATE_", str(rows[self.wid]))
            with patch.object(manager.index, "resolve_working_targets") as resolve:
                for action in ("get_working", "get_schedule", "pause_working", "resume_working", "cancel_working"):
                    reply = c.dispatch(AgentRequest("working", action, {"working_id": self.wid}))
                    self.assertFalse(reply.ok, action)
                    self.assertIsNone(reply.result)
                    self.assertIn(issue["detail"], reply.error)
                    self.assertNotIn("PRIVATE_", reply.error)
                self.assertEqual(self.history(c, self.wid), "INCONCLUSIVE")
                resolve.assert_not_called()
            for neighbor in self.neighbors:
                self.assertEqual(self.history(c, neighbor), "PASSED")
                self.assertEqual(manager.get_schedule(neighbor)["parallel_candidates"], ["T01", "T02"])
                self.check_journal(neighbor)
            self.assertFalse(self.journal.exists())
            self.assertEqual(self.file.read_bytes(), raw)
            self.assertEqual(self.file.stat().st_mtime_ns, stamp)

        self.file.write_bytes(self.valid)
        for expected_count in (3, 0):
            c = self.start()
            manager = c.registry.get("working").manager
            self.assertEqual(manager.last_recovery["events_recovered"], expected_count)
            self.assertEqual(manager.last_recovery["unavailable_workings"], [])
            self.assertEqual(self.history(c, self.wid), "PASSED")
            self.assertEqual(manager.get_schedule(self.wid)["parallel_candidates"], ["T01", "T02"])
            for wid in self.originals:
                self.check_journal(wid)

    def test_nested_folder(self):
        self.first["inputs"]["options"][0]["folder"] = "PRIVATE_NEW"
        self.check_isolation("T01", "inputs")

    def test_boolean_to_integer(self):
        self.first["inputs"]["options"][0]["flags"][0] = 1
        self.check_isolation("T01", "inputs")

    def test_integer_to_float_in_snapshot(self):
        self.record["plan_snapshot"]["tasks"][0]["inputs"]["options"][0]["flags"][1] = 1.0
        self.check_isolation("T01", "inputs")

    def test_list_order_is_significant(self):
        self.first["inputs"]["options"][0]["flags"].reverse()
        self.check_isolation("T01", "inputs")

    def test_extra_null_key_is_not_absence(self):
        self.first["inputs"]["options"][0]["PRIVATE_KEY"] = None
        self.check_isolation("T01", "inputs")

    def test_removed_dependency_leaves_valid_waves(self):
        self.verifier["depends_on"].remove("T02")
        self.check_isolation("V01", "depends_on")

    def test_verifier_converted_to_ordinary_task(self):
        self.verifier.update(type="EXECUTION", depends_on=[])
        del self.verifier["gate"], self.verifier["target_task"]
        self.check_isolation("V01", "type")

    def test_target_is_another_valid_dependency(self):
        self.verifier["target_task"] = "T02"
        self.check_isolation("V01", "target_task")

    def test_non_blocking_gate(self):
        self.verifier["gate"] = "NON_BLOCKING"
        self.check_isolation("V01", "gate")

    def test_priorities_swapped(self):
        self.first["priority"], self.second["priority"] = 2, 1
        self.check_isolation("T01", "priority")

    def test_activation_change_on_pinned_task(self):
        self.first["required_activation"] = "PRIVATE_ACTIVATION"
        self.check_isolation("T01", "required_activation")

    def test_snapshot_activation_changed(self):
        self.record["plan_snapshot"]["tasks"][1]["required_activation"] = "PRIVATE_ACTIVATION"
        self.check_isolation("T02", "required_activation")

    def test_absence_and_null_are_distinct_for_optional_fields(self):
        for field in ("target_task", "gate"):
            with self.subTest(field=field):
                record = json.loads(self.valid)
                record["tasks"][1][field] = None
                self.file.write_bytes(encode(record))
                with self.assertRaisesRegex(WorkingStructureError, f"T02.*{field}"):
                    self.manager.get_working(self.wid)
                record["plan_snapshot"]["tasks"][1][field] = None
                self.file.write_bytes(encode(record))
                self.assertEqual(self.manager.get_working(self.wid)["status"], "READY_FOR_REVIEW")

    def test_default_empty_inputs_and_dependencies(self):
        self.assertNotIn("inputs", self.second)
        self.assertNotIn("depends_on", self.second)
        self.second.update(inputs={}, depends_on=[])
        self.file.write_bytes(encode(self.record))
        self.assertEqual(self.manager.get_schedule(self.wid)["parallel_candidates"], ["T01", "T02"])

    def test_missing_nonempty_inputs(self):
        del self.first["inputs"]
        self.check_isolation("T01", "inputs")

    def test_structural_errors_are_not_normalized(self):
        for field, value in (("inputs", None), ("depends_on", None), ("priority", True),
                             ("depends_on", ["T01", "T01"]), ("depends_on", ["PRIVATE_UNKNOWN"]),
                             ("gate", "PRIVATE_GATE"), ("required_activation", [])):
            for snapshot in (True, False):
                with self.subTest(field=field, value=value, snapshot=snapshot):
                    record = json.loads(self.valid)
                    tasks = (record["plan_snapshot"] if snapshot else record)["tasks"]
                    tasks[2][field] = value
                    raw = encode(record)
                    self.file.write_bytes(raw)
                    with self.assertRaises(WorkingStructureError) as caught:
                        self.manager.get_working(self.wid)
                    self.assertEqual(caught.exception.reason, "INVALID_WORKING_STRUCTURE")
                    self.assertIn("V01", str(caught.exception))
                    self.assertIn(field, str(caught.exception))
                    self.assertNotIn("PRIVATE_", str(caught.exception))
                    self.assertEqual(self.file.read_bytes(), raw)
                    self.assertFalse(self.journal.exists())

    def test_valid_permutations_and_transitions(self):
        self.record["tasks"].reverse()
        self.record["dependency_waves"][0].reverse()
        self.verifier["depends_on"].reverse()
        self.first["inputs"] = dict(reversed(self.first["inputs"].items()))
        options = self.first["inputs"]["options"]
        options[0] = dict(reversed(options[0].items()))
        self.file.write_bytes(encode(self.record))
        c = self.start()
        manager = c.registry.get("working").manager
        self.assertEqual(manager.last_recovery["unavailable_workings"], [])
        self.check_journal(self.wid)
        self.assertEqual(manager.pause(self.wid)["status"], "PAUSED")
        self.assertEqual(manager.resume(self.wid)["status"], "READY_FOR_REVIEW")
        self.assertEqual(manager.get_schedule(self.wid)["parallel_candidates"], ["T01", "T02"])
        self.assertEqual(self.history(c, self.wid), "PASSED")

    def test_reordered_snapshot_does_not_hide_changed_field(self):
        self.record["plan_snapshot"]["tasks"].reverse()
        self.verifier["gate"] = None
        self.check_isolation("V01", "gate")

    def test_derived_state_and_snapshot_resolution_are_not_frozen(self):
        self.first["working_task_status"] = "WAITING_FOR_COMPONENT"
        self.record["capability_index_revision"] = -1
        self.record["plan_snapshot"]["tasks"][0].update(component=None, resolution_status="UNRESOLVED")
        self.file.write_bytes(encode(self.record))
        self.assertEqual(self.manager.get_schedule(self.wid)["parallel_candidates"], ["T01", "T02"])
        self.assertEqual(self.manager.get_working(self.wid)["revision"], 4)
        self.assertEqual(self.history(self.start(), self.wid), "PASSED")

    def test_empty_plan_and_clarification(self):
        for missing, status in (([], "READY_FOR_REVIEW"), (["question"], "WAITING_FOR_INPUT")):
            plan = PlanBuilder(self.index).build({"missing_information": missing})
            created = self.manager.create_from_plan(
                request_id="REQ", goal="test", original_request="test", analysis={}, plan=plan,
            )
            wid = created["working_id"]
            self.assertEqual(self.manager.get_working(wid)["status"], status)
            self.assertEqual(self.manager.get_schedule(wid)["currently_available"], [])
            self.manager.pause(wid)
            self.assertEqual(self.manager.resume(wid)["status"], status)

    def test_late_resolution_then_catalog_change(self):
        task = {"task_id": "T", "type": "EXECUTION", "priority": 1, "required_activation": "future.search"}
        created = self.manager.create_from_plan(
            request_id="REQ", goal="test", original_request="test", analysis={},
            plan={"plan_protocol": "AB_IPOS_PLAN_1.0", "tasks": [task], "execution_started": False},
        )
        wid = created["working_id"]
        self.assertEqual(created["tasks"][0]["pin_status"], "PENDING")
        files = self.index.get_internal_component("aaap.files")
        manifest = files["manifest"]
        manifest["component_id"] = "aaap.future"
        manifest["capabilities"][0].update(capability_id="future.search", activation_names=["future.search"])
        binding = files["runtime_binding"]
        binding["actions"] = {"future.search": "search"}
        self.index.register_manifest(manifest, source="builtin", runtime_binding=binding)
        self.assertEqual(self.manager.get_schedule(wid)["parallel_candidates"], ["T"])
        pinned = self.manager.get_working(wid)["tasks"][0]
        self.assertEqual(pinned["pin_status"], "PINNED_NOT_APPROVED")
        manifest["version"] = "2.0.0"
        self.index.register_manifest(manifest, source="builtin", runtime_binding=binding, replace=True)
        schedule = self.manager.get_schedule(wid)
        self.assertEqual(schedule["status"], "REVISION_REQUIRED")
        self.assertEqual(schedule["blocked_tasks"][0]["reason"], "VERSION_CHANGED")
        self.assertEqual(self.manager.get_working(wid)["tasks"][0]["component"], pinned["component"])

    def test_journal_alone_keeps_history_but_task_mismatch_blocks_it(self):
        self.journal.parent.mkdir()
        self.journal.write_bytes(b"broken\n")
        for raw, reason, verdict in (
            (self.valid, "INVALID_JOURNAL_LINE", "PASSED"),
            (self.valid.replace(b"PRIVATE_ORIGINAL", b"PRIVATE_NEW", 1), "TASK_CONTENT_MISMATCH", "INCONCLUSIVE"),
            (self.valid, "INVALID_JOURNAL_LINE", "PASSED"),
        ):
            self.file.write_bytes(raw)
            c = self.start()
            issue, = c.registry.get("working").manager.last_recovery["unavailable_workings"]
            self.assertEqual(issue["reason"], reason)
            self.assertEqual(self.history(c, self.wid), verdict)
            self.assertEqual(self.file.read_bytes(), raw)
            self.assertEqual(self.journal.read_bytes(), b"broken\n")

    def test_old_plan_without_proof_keeps_legacy_reason(self):
        del self.record["plan_revision"]
        for task in self.record["tasks"]:
            for key in ("pin_status", "target_sha256", "pinned_at"):
                del task[key]
            task.update(component=None, resolution_status="UNRESOLVED")
        self.file.write_bytes(encode(self.record))
        schedule = self.manager.get_schedule(self.wid)
        self.assertEqual(schedule["status"], "REVISION_REQUIRED")
        self.assertEqual({t["reason"] for t in schedule["blocked_tasks"]}, {"LEGACY_UNPROVEN"})

    def test_damage_to_pin_keeps_target_diagnostic(self):
        self.first["target_sha256"] = "0" * 64
        self.file.write_bytes(encode(self.record))
        schedule = self.manager.get_schedule(self.wid)
        self.assertEqual(schedule["status"], "REVISION_REQUIRED")
        self.assertEqual(schedule["blocked_tasks"][0]["reason"], "TARGET_UNPROVEN")
        self.assertEqual(self.history(self.start(), self.wid), "INCONCLUSIVE")

    def test_paused_plan_cannot_resume_after_divergence(self):
        self.manager.pause(self.wid)
        before = self.journal.read_bytes()
        record = json.loads(self.file.read_bytes())
        record["tasks"][0]["priority"] = 10
        raw = encode(record)
        self.file.write_bytes(raw)
        with self.assertRaisesRegex(WorkingStructureError, "T01.*priority"):
            self.manager.resume(self.wid)
        self.assertEqual(self.file.read_bytes(), raw)
        self.assertEqual(self.journal.read_bytes(), before)

    def test_matching_edits_are_outside_the_consistency_check(self):
        for obj in (self.record, self.record["plan_snapshot"]):
            obj["tasks"][0]["inputs"]["root"] = "same-change"
        self.file.write_bytes(encode(self.record))
        self.assertEqual(self.manager.get_working(self.wid)["status"], "READY_FOR_REVIEW")

    def test_pending_activation_cannot_be_substituted_on_resolution(self):
        plan = {"plan_protocol": "AB_IPOS_PLAN_1.0", "execution_started": False, "tasks": [
            {"task_id": "P", "type": "EXECUTION", "priority": 1, "required_activation": "future.search"},
        ]}
        offline = WorkingManager(self.index, self.storage, event_system=Offline())
        record = offline.create_from_plan(
            request_id="REQ", goal="test", original_request="test", analysis={}, plan=plan,
        )
        self.assertEqual(record["tasks"][0]["pin_status"], "PENDING")
        wid = record["working_id"]
        path = self.path(wid)
        changed = json.loads(path.read_bytes())
        changed["tasks"][0]["required_activation"] = "files.search"
        raw = encode(changed)
        path.write_bytes(raw)
        with self.assertRaisesRegex(WorkingStructureError, "P.*required_activation"):
            self.manager.get_schedule(wid)
        self.assertEqual(self.des.read_events(wid), [])
        self.assertEqual(path.read_bytes(), raw)

    def test_list_length_and_nested_types(self):
        for changed in ([True, 1], [True, 1, None, None], [True, 1, {}], [True, 1, []], [True, "1", None]):
            with self.subTest(changed=changed):
                self.first["inputs"]["options"][0]["flags"] = changed
                self.file.write_bytes(encode(self.record))
                with self.assertRaisesRegex(WorkingStructureError, "T01.*inputs"):
                    self.manager.get_working(self.wid)
                self.assertFalse(self.journal.exists())
