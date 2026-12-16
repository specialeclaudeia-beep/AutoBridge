"""Témoins C-15/C-16 sans exécuter de tâche, sur un index local temporaire."""
import copy
import hashlib
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from ab_intelligence.agents.aavp_agent import AAVPAgent
from ab_intelligence.bootstrap import create_coordinator
from ab_intelligence.core.capability_index import CapabilityIndex
from ab_intelligence.core.contracts import AgentRequest
from ab_intelligence.core.event_system import DAREventSystem
from ab_intelligence.core.working_manager import WorkingError, WorkingManager


VALID_V1 = {"root": "demo", "query": "abc", "matches": [], "count": 0}
INVALID_V1 = {"total": 0}
V2_OUTPUTS = {
    "type": "object", "properties": {"total": {"type": "integer"}},
    "required": ["total"], "additionalProperties": False,
}


def digest(value):
    encoded = json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


class WorkingContractTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.restart()
        self.index.sync_builtin_manifests()
        files = self.index.get_internal_component("aaap.files")
        self.manifest = files["manifest"]
        self.cap = self.manifest["capabilities"][0]
        self.binding = files["runtime_binding"]
        self.created = self.create("files.search", "system.info")
        self.wid = self.created["working_id"]
        self.path = self.manager.storage_directory / f"{self.wid}.json"

    def restart(self):
        self.index = CapabilityIndex(self.root / "index.json", self.root / "inbox")
        self.events = DAREventSystem(self.root / "events")
        self.manager = WorkingManager(self.index, self.root / "workings", event_system=self.events)

    def create(self, *activations):
        tasks = [
            {"task_id": f"T{i}", "type": "EXECUTION", "priority": i,
             "required_activation": name, "depends_on": [], "resolution_status": "UNRESOLVED"}
            for i, name in enumerate(activations, 1)
        ]
        return self.manager.create_from_plan(
            request_id="REQ", goal="test", original_request="test", analysis={},
            plan={"plan_protocol": "AB_IPOS_PLAN_1.0", "tasks": tasks, "execution_started": False},
        )

    def replace(self):
        self.index.register_manifest(
            self.manifest, source="builtin", runtime_binding=self.binding, replace=True,
        )

    def upgrade(self):
        self.manifest["version"] = "2.0.0"
        self.cap["outputs"] = V2_OUTPUTS
        self.replace()

    def current(self):
        return [
            AAVPAgent(self.index).validate_contract({"capability_id": "files.search", "result": value})["status"]
            for value in (VALID_V1, INVALID_V1)
        ]

    def test_control_restart_and_current_contract(self):
        self.assertEqual(self.current(), ["PASSED", "FAILED"])
        self.restart()
        self.assertEqual(self.manager.get_working(self.wid), self.created)
        self.assertEqual(self.manager.get_schedule(self.wid)["revision"], 1)
        self.assertEqual(self.current(), ["PASSED", "FAILED"])
        self.upgrade()
        self.assertEqual(self.current(), ["FAILED", "PASSED"])

    def test_incompatible_upgrade_blocks_whole_plan(self):
        self.upgrade()
        self.restart()
        schedule = self.manager.get_schedule(self.wid)
        self.assertEqual(schedule["currently_available"], [])
        self.assertEqual(schedule["parallel_candidates"], [])
        self.assertEqual(schedule["status"], "REVISION_REQUIRED")
        self.assertEqual(self.historical()["status"], "PASSED")
        self.assertEqual(self.historical(result=INVALID_V1)["status"], "FAILED")

    def test_permissions_only_cannot_rewrite_target(self):
        self.cap["required_permissions"].append("filesystem.write")
        self.replace()
        schedule = self.manager.get_schedule(self.wid)
        task = self.manager.get_working(self.wid)["tasks"][0]
        self.assertEqual(task["component"]["required_permissions"], ["filesystem.read"])
        self.assertEqual(schedule["currently_available"], [])

    def reference(self, result=VALID_V1):
        return {
            "working_id": self.wid, "plan_id": self.created["plan_id"], "plan_revision": 1,
            "task_id": "T1", "capability_id": "files.search", "result": result,
        }

    def historical(self, **changes):
        return AAVPAgent(self.index, working_manager=self.manager).handle(
            "validate_historical_contract", {**self.reference(), **changes},
        )

    def save(self, record):
        self.path.write_text(json.dumps(record), encoding="utf-8")

    def test_target_is_complete_canonical_and_not_a_grant(self):
        target = self.created["tasks"][0]["component"]
        self.assertEqual(self.created["plan_revision"], 1)
        self.assertEqual(target["format_version"], "AB_WORKING_TARGET_1.1")
        self.assertEqual(target["version"], "1.0.1")
        self.assertEqual(target["component_id"], "aaap.files")
        self.assertEqual(target["category"], "AAAP")
        self.assertEqual(target["activation_name"], "files.search")
        self.assertEqual(target["capability_id"], "files.search")
        self.assertEqual(target["manifest_fingerprint"], digest(self.manifest))
        self.assertEqual(target["outputs"], self.cap["outputs"])
        self.assertEqual(target["outputs_sha256"], digest(self.cap["outputs"]))
        self.assertEqual(target["required_permissions"], ["filesystem.read"])
        self.assertIs(target["authorization_required"], True)
        self.assertNotIn("runtime_binding", target)
        schedule = self.manager.get_schedule(self.wid)
        self.assertFalse(schedule["execution_enabled"])
        self.assertFalse(schedule["currently_available"][0]["dispatchable"])
        self.assertEqual(schedule["plan_revision"], 1)
        target["outputs"].clear()
        self.assertEqual(self.historical()["status"], "PASSED")

    def test_manifest_only_same_version_detected_even_on_read(self):
        self.manifest["description"] += " modifié"
        self.replace()
        before = self.path.read_bytes()
        self.restart()
        self.manager.recover_pending_events()
        self.assertEqual(self.manager.list_workings(status="READY_FOR_REVIEW"), [])
        self.assertEqual(self.manager.list_workings(status="REVISION_REQUIRED")[0]["working_id"], self.wid)
        record = self.manager.get_working(self.wid)
        self.assertEqual(record["status"], "REVISION_REQUIRED")
        self.assertEqual(record["tasks"][0]["resolution_status"], "MANIFEST_CHANGED")
        self.assertEqual(record["tasks"][1]["working_task_status"], "REVISION_REQUIRED")
        self.assertEqual(self.path.read_bytes(), before)
        self.assertEqual(self.manager.get_schedule(self.wid)["currently_available"], [])

    def test_no_aliases_to_mutable_registry_data(self):
        self.upgrade()
        self.manifest["capabilities"].clear()
        public = self.index.resolve_activation("files.search")["matched_capability"]
        public["outputs"]["required"].clear()
        self.assertEqual(self.index.get_capability_contract("files.search")["outputs"]["required"], ["total"])
        self.assertEqual(self.current(), ["FAILED", "PASSED"])

    def test_binding_only_change_is_not_silently_adopted(self):
        self.binding["actions"]["files.search"] = "other"
        self.replace()
        self.assertEqual(self.manager.get_schedule(self.wid)["blocked_tasks"][0]["reason"], "BINDING_CHANGED")

    def test_source_only_change_blocks_same_binding_and_manifest(self):
        index = CapabilityIndex(self.root / "other.json", self.root / "inbox")
        index.register_manifest(self.manifest, source="external", runtime_binding=self.binding)
        manager = WorkingManager(index, self.manager.storage_directory)
        self.assertEqual(manager.get_schedule(self.wid)["blocked_tasks"][0]["reason"], "SOURCE_CHANGED")

    def test_unresolved_task_cannot_supply_a_current_contract_as_proof(self):
        record = self.create("future.search")
        self.assertEqual(self.historical(
            working_id=record["working_id"], plan_id=record["plan_id"],
        )["status"], "INCONCLUSIVE")
        self.assertEqual(self.current()[0], "PASSED")

    def test_damaged_plan_revision_blocks_even_when_python_equality_would_match(self):
        for revision in (True, 1.0, "1", None, 2):
            with self.subTest(revision=revision):
                self.save({**self.created, "plan_revision": revision})
                self.assertEqual(self.historical()["status"], "INCONCLUSIVE")
                self.assertEqual(self.manager.get_schedule(self.wid)["status"], "REVISION_REQUIRED")

    def test_exact_ready_return_records_transition_without_replacing_proof(self):
        original = copy.deepcopy(self.manifest)
        self.upgrade()
        self.manager.get_schedule(self.wid)
        self.manifest = original
        self.replace()
        self.assertEqual(self.manager.get_schedule(self.wid)["status"], "READY_FOR_REVIEW")
        self.assertEqual(self.manager.get_working(self.wid)["tasks"], self.created["tasks"])
        event = self.events.read_events(self.wid)[-1]
        self.assertEqual(event["payload"]["previous_status"], "REVISION_REQUIRED")
        self.assertEqual(event["payload"]["status"], "READY_FOR_REVIEW")

    def test_new_working_rejects_stale_ipos_metadata_and_imported_proof(self):
        plan = self.created["plan_snapshot"]
        first = plan["tasks"][0]
        first.update(resolution_status="RESOLVED", component={
            key: self.created["tasks"][0]["component"][key] for key in (
                "component_id", "category", "capability_id", "activation_name",
                "required_permissions", "authorization_required",
            )
        })
        self.cap["required_permissions"].append("filesystem.write")
        self.replace()
        for task in (first, self.created["tasks"][0]):
            plan["tasks"][0] = task
            with self.assertRaises(WorkingError):
                self.manager.create_from_plan(
                    request_id="REQ", goal="test", original_request="test", analysis={}, plan=plan,
                )
        self.assertEqual(len(self.manager.list_workings()), 1)

    def test_temporarily_offline_target_with_missing_digest_cannot_be_replaced(self):
        self.index.set_runtime_state("aaap.files", "OFFLINE")
        self.manager.get_schedule(self.wid)
        record = self.manager.get_working(self.wid)
        record["tasks"][0]["target_sha256"] = None
        self.save(record)
        self.upgrade()
        self.assertEqual(self.manager.get_schedule(self.wid)["status"], "REVISION_REQUIRED")
        self.assertEqual(self.historical()["status"], "INCONCLUSIVE")

    def test_disappearance_blocks_schedule_but_not_historical_verification(self):
        self.index = CapabilityIndex(self.root / "empty.json", self.root / "inbox")
        self.manager = WorkingManager(self.index, self.manager.storage_directory)
        schedule = self.manager.get_schedule(self.wid)
        self.assertEqual(schedule["currently_available"], [])
        self.assertEqual(schedule["blocked_tasks"][0]["reason"], "TARGET_MISSING")
        self.assertEqual(self.current(), ["INCONCLUSIVE", "INCONCLUSIVE"])
        self.assertEqual(self.historical()["status"], "PASSED")
        self.assertEqual(self.historical(result=INVALID_V1)["status"], "FAILED")

    def test_new_owner_of_activation_cannot_replace_target(self):
        self.index = CapabilityIndex(self.root / "other.json", self.root / "inbox")
        self.manifest["component_id"] = "aaap.other"
        self.replace()
        self.manager = WorkingManager(self.index, self.manager.storage_directory)
        record = self.manager.get_working(self.wid)
        self.assertEqual(record["tasks"][0]["resolution_status"], "TARGET_CHANGED")
        self.assertEqual(record["tasks"][0]["component"]["component_id"], "aaap.files")

    def test_e2_legacy_record_without_proof_is_never_backfilled(self):
        old = copy.deepcopy(self.created)
        old.pop("plan_revision")
        for task in old["tasks"]:
            task.pop("target_sha256")
            task.pop("pin_status")
            task.pop("pinned_at")
            task["component"] = {key: task["component"][key] for key in (
                "component_id", "category", "capability_id", "activation_name",
                "required_permissions", "authorization_required",
            )}
        self.save(old)
        self.assertEqual(self.manager.get_working(self.wid)["status"], "REVISION_REQUIRED")
        schedule = self.manager.get_schedule(self.wid)
        self.assertEqual(schedule["blocked_tasks"][0]["reason"], "LEGACY_UNPROVEN")
        self.assertIn("Recréez", schedule["execution_reason"])
        self.assertNotIn("outputs", self.manager.get_working(self.wid)["tasks"][0]["component"])
        self.assertEqual(self.historical()["status"], "INCONCLUSIVE")

    def test_e2_first_resolution_after_unknown_then_not_ready_is_persisted_once(self):
        record = self.create("future.search")
        wid = record["working_id"]
        self.assertEqual(record["tasks"][0]["resolution_status"], "UNRESOLVED")
        self.assertEqual(record["tasks"][0]["pin_status"], "PENDING")
        self.manifest["component_id"] = "aaap.future"
        self.cap.update(capability_id="future.search", activation_names=["future.search"])
        self.index.register_manifest(self.manifest)
        self.assertEqual(self.manager.get_schedule(wid)["blocked_tasks"][0]["reason"], "COMPONENT_NOT_READY")
        self.binding["actions"] = {"future.search": "search"}
        self.replace()
        self.restart()
        self.assertEqual(self.manager.get_working(wid)["tasks"][0]["pin_status"], "PENDING")
        self.assertIsNone(self.manager.get_working(wid)["tasks"][0]["target_sha256"])
        schedule = self.manager.get_schedule(wid)
        self.assertEqual(schedule["parallel_candidates"], ["T1"])
        self.assertEqual(schedule["plan_revision"], 1)
        self.assertEqual(self.historical(
            working_id=wid, plan_id=record["plan_id"], capability_id="future.search",
        )["status"], "PASSED")
        self.upgrade()
        self.assertEqual(self.manager.get_schedule(wid)["status"], "REVISION_REQUIRED")

    def test_temporary_unavailability_preserves_target(self):
        self.index.set_runtime_state("aaap.files", "OFFLINE")
        self.assertEqual(self.manager.get_schedule(self.wid)["blocked_tasks"][0]["reason"], "COMPONENT_NOT_READY")
        self.index.set_runtime_state("aaap.files", "READY")
        self.assertEqual(self.manager.get_schedule(self.wid)["status"], "READY_FOR_REVIEW")
        self.assertEqual(self.manager.get_working(self.wid)["tasks"], self.created["tasks"])

    def test_historical_verdicts_survive_upgrade_and_working_transitions(self):
        def verdicts():
            return [self.historical(result=value)["status"] for value in (VALID_V1, INVALID_V1)]

        self.assertEqual(verdicts(), ["PASSED", "FAILED"])
        self.manager.pause(self.wid)
        self.upgrade()
        self.restart()
        self.assertEqual(self.manager.get_schedule(self.wid)["status"], "PAUSED")
        resumed = self.manager.resume(self.wid)
        self.assertEqual(resumed["status"], "REVISION_REQUIRED")
        self.assertEqual(resumed["plan_revision"], 1)
        self.assertEqual(resumed["revision"], 3)
        self.assertEqual(resumed["tasks"][0]["component"], self.created["tasks"][0]["component"])
        self.assertEqual(self.current(), ["FAILED", "PASSED"])
        with patch.object(self.index, "get_capability_contract", side_effect=AssertionError):
            self.assertEqual(verdicts(), ["PASSED", "FAILED"])
        self.assertEqual(self.historical(plan_revision=3)["status"], "INCONCLUSIVE")

    def test_e1_unknown_reference_or_invalid_proof_is_inconclusive(self):
        coordinator = self.coordinator()
        ref = self.reference()
        self.assertEqual(AAVPAgent(self.index).validate_historical_contract(ref)["status"], "INCONCLUSIVE")
        changes = [
            {"plan_revision": 2}, {"plan_id": "other"},
            {"working_id": "../outside"}, {"working_id": "WORK-000000000000"},
            {"task_id": "T2"}, {"capability_id": "system.info"},
        ]
        changes.extend({key: " " + ref[key]} for key in ("working_id", "plan_id", "task_id", "capability_id"))
        for change in [*changes, {}]:
            with self.subTest(change=change):
                if not change:
                    self.save({**self.created, "plan_revision": True})
                data = {**ref, **change}
                response = coordinator.dispatch(AgentRequest("aavp", "validate_historical_contract", data))
                self.assertTrue(response.ok, response.error)
                self.assertIsNone(response.error)
                result = response.result
                self.assertEqual(result["status"], "INCONCLUSIVE")
                self.assertEqual(result["result_code"], "HISTORICAL_CONTRACT_UNPROVEN")
                self.assertEqual(result["scope"], "STRUCTURE_ONLY")
                self.assertFalse(result["provenance_verified"])
                for key in data.keys() - {"result"}:
                    self.assertEqual(result[key], data[key])
                self.assertFalse(result["valid"])
                self.assertFalse(result["contract_found"])
                self.assertEqual(result["checked_fields"], 0)

    def test_e1_malformed_requests_fail_before_lookup(self):
        coordinator = self.coordinator()
        manager = coordinator.registry.get("working").manager
        ref = self.reference()
        invalid = [None, [], "text", {}, {**ref, "schema": V2_OUTPUTS},
                   {**ref, "outputs": V2_OUTPUTS, "outputs_sha256": digest(V2_OUTPUTS)}]
        invalid.extend({k: v for k, v in ref.items() if k != missing} for missing in ref)
        invalid.extend({**ref, "plan_revision": value}
                       for value in (True, False, 1.0, 1.5, "1", None, 0, -1, [], {}))
        invalid.extend({**ref, "result": value} for value in (None, False, 1, [], "text"))
        for key in ("working_id", "plan_id", "task_id", "capability_id"):
            invalid.extend({**ref, key: value} for value in (None, 42, False, [], {}, "", " \t\n"))
        with patch.object(manager, "get_historical_contract") as lookup:
            for data in invalid:
                with self.subTest(data=data):
                    response = coordinator.dispatch(AgentRequest("aavp", "validate_historical_contract", data))
                    self.assertFalse(response.ok)
                    self.assertIsNone(response.result)
                    self.assertEqual(response.agent, "aavp")
                    self.assertEqual(response.action, "validate_historical_contract")
                    self.assertRegex(response.error, r"^ValueError: .+")
            lookup.assert_not_called()

    def test_missing_and_corrupt_evidence_never_falls_back(self):
        for field in ("outputs", "outputs_sha256", "version", "manifest_fingerprint", "format_version"):
            with self.subTest(missing=field):
                record = copy.deepcopy(self.created)
                del record["tasks"][0]["component"][field]
                self.save(record)
                self.assertEqual(self.historical()["status"], "INCONCLUSIVE")
                self.assertEqual(self.manager.get_schedule(self.wid)["currently_available"], [])
        for change in (
            {"outputs": V2_OUTPUTS},
            {"outputs": V2_OUTPUTS, "outputs_sha256": digest(V2_OUTPUTS)},
            {"format_version": "unknown"}, {"authorization_required": False},
            {"required_permissions": []}, {"manifest_fingerprint": "0" * 64},
        ):
            with self.subTest(change=change):
                record = copy.deepcopy(self.created)
                record["tasks"][0]["component"].update(change)
                self.save(record)
                self.assertEqual(self.historical(result=INVALID_V1)["status"], "INCONCLUSIVE")
                self.assertEqual(self.manager.get_schedule(self.wid)["status"], "REVISION_REQUIRED")

    def test_proof_cannot_be_transplanted_between_tasks_or_workings(self):
        other = self.create("files.search")
        for donor in (other["tasks"][0], self.created["tasks"][1]):
            record = copy.deepcopy(self.created)
            record["tasks"][0].update(component=donor["component"], target_sha256=donor["target_sha256"])
            self.save(record)
            self.assertEqual(self.historical()["status"], "INCONCLUSIVE")
            self.assertEqual(self.manager.get_working(self.wid)["status"], "REVISION_REQUIRED")
        record = copy.deepcopy(self.created)
        record["plan_revision"] = 2
        self.save(record)
        self.assertEqual(self.historical(plan_revision=2)["status"], "INCONCLUSIVE")

    def test_duplicate_keys_block_proof_without_preventing_recovery(self):
        self.path.write_bytes(b'{"revision":2,' + self.path.read_bytes()[1:])
        self.assertEqual(self.manager.recover_pending_events()["workings_scanned"], 1)
        self.assertEqual(self.historical()["status"], "INCONCLUSIVE")
        self.assertEqual(self.manager.get_schedule(self.wid)["status"], "REVISION_REQUIRED")

    def test_des_transition_survives_outage_without_duplicate_or_rebinding(self):
        self.upgrade()
        with patch.object(self.events, "publish_idempotent", side_effect=OSError):
            schedule = self.manager.get_schedule(self.wid)
            self.assertEqual(schedule["pending_event_count"], 1)
        self.restart()
        self.assertEqual(self.historical()["status"], "PASSED")
        self.assertEqual(self.manager.recover_pending_events()["events_recovered"], 1)
        self.assertEqual(self.manager.get_schedule(self.wid)["revision"], 2)
        events = self.events.read_events(self.wid)
        self.assertEqual([e["event_type"] for e in events], ["working.created", "working.schedule.updated"])
        self.assertEqual(events[1]["payload"]["status"], "REVISION_REQUIRED")
        self.assertEqual(events[1]["payload"]["changed_task_ids"], ["T1", "T2"])
        self.assertEqual(self.manager.get_working(self.wid)["tasks"][0]["component"],
                         self.created["tasks"][0]["component"])

    def coordinator(self):
        with patch.dict(os.environ, {"LOCALAPPDATA": str(self.root), "XDG_DATA_HOME": str(self.root)}):
            return create_coordinator(working_directory=self.manager.storage_directory)

    def test_coordinator_routes_both_declared_contracts_and_validates_reports(self):
        coordinator = self.coordinator()
        agent = coordinator.registry.get("aavp")
        self.assertIs(agent.working_manager, coordinator.registry.get("working").manager)
        cap_id = "aavp.contract.validate_plan_result"
        component = agent.index.get_internal_component("aavp.contract")
        actions = component["runtime_binding"]["actions"]
        self.assertEqual(actions[cap_id], "validate_historical_contract")
        self.assertEqual(actions["aavp.contract.validate"], "validate_contract")
        cap = agent.index.resolve_activation(cap_id)["matched_capability"]
        self.assertEqual(set(cap["inputs"]["required"]), set(self.reference()))
        self.assertFalse(cap["inputs"]["additionalProperties"])
        self.assertFalse(cap["outputs"]["additionalProperties"])
        self.assertEqual(cap["required_permissions"], ["working.read"])
        self.upgrade()
        # Le coordinateur utilise son propre index temporaire et son vrai gestionnaire.
        agent.index.register_manifest(
            self.manifest, source="builtin", runtime_binding=self.binding, replace=True,
        )
        self.assertEqual(coordinator.dispatch(AgentRequest(
            "working", "get_schedule", {"working_id": self.wid},
        )).result["status"], "REVISION_REQUIRED")
        for data, expected in (
            (self.reference(), "PASSED"), (self.reference(INVALID_V1), "FAILED"),
            ({**self.reference(), "task_id": "T2"}, "INCONCLUSIVE"),
        ):
            with self.subTest(expected=expected, data=data):
                response = coordinator.dispatch(AgentRequest("aavp", actions[cap_id], data))
                self.assertTrue(response.ok, response.error)
                report = response.result
                self.assertEqual(report["status"], expected)
                self.assertEqual(report["scope"], "STRUCTURE_ONLY")
                self.assertIs(report["provenance_verified"], False)
                if expected != "INCONCLUSIVE":
                    for key in ("working_id", "plan_id", "plan_revision", "task_id", "capability_id"):
                        self.assertEqual(report[key], data[key])
                    self.assertEqual(report["result_sha256"], digest(data["result"]))
                    self.assertEqual(report["outputs_sha256"], self.created["tasks"][0]["component"]["outputs_sha256"])
                checked = coordinator.dispatch(AgentRequest("aavp", "validate_contract", {
                    "capability_id": cap_id, "result": report,
                }))
                self.assertEqual(checked.result["status"], "PASSED", checked.result)
        current = coordinator.dispatch(AgentRequest("aavp", "validate_contract", {
            "capability_id": "files.search", "result": INVALID_V1,
        }))
        self.assertEqual(current.result["status"], "PASSED")

    def test_readable_broken_proof_allows_coordinator_startup_without_repinning(self):
        for bad in (None, [], {"format_version": "unknown"}, "corrupt"):
            with self.subTest(bad=bad):
                record = copy.deepcopy(self.created)
                record["tasks"][0]["component"] = bad
                self.save(record)
                coordinator = self.coordinator()
                for _ in range(2):
                    schedule = coordinator.dispatch(AgentRequest("working", "get_schedule", {"working_id": self.wid}))
                    self.assertTrue(schedule.ok, schedule.error)
                    self.assertEqual(schedule.result["blocked_tasks"][0]["reason"], "TARGET_UNPROVEN")
                    verdict = coordinator.dispatch(AgentRequest("aavp", "validate_historical_contract", self.reference()))
                    self.assertEqual(verdict.result["status"], "INCONCLUSIVE")
                self.assertEqual(self.manager.get_working(self.wid)["tasks"][0]["component"], bad)

    def test_permission_order_is_neutral_but_raw_evidence_is_preserved(self):
        self.cap["required_permissions"] = ["filesystem.write", "filesystem.read"]
        self.replace()
        record = self.create("files.search")
        task = record["tasks"][0]
        self.assertEqual(task["pin_status"], "PINNED_NOT_APPROVED")
        self.assertTrue(task["pinned_at"])
        target = task["component"]
        self.assertEqual(target["inputs_sha256"], digest(self.cap["inputs"]))
        self.assertEqual(target["source"], "builtin")
        self.assertEqual(target["binding_sha256"], digest(self.binding))
        self.cap["required_permissions"].reverse()
        self.replace()
        self.assertNotEqual(digest(self.manifest), target["manifest_fingerprint"])
        schedule = self.manager.get_schedule(record["working_id"])
        self.assertEqual(schedule["status"], "READY_FOR_REVIEW")
        self.assertEqual(schedule["currently_available"][0]["component"], target)
        self.assertEqual(schedule["currently_available"][0]["pin_status"], "PINNED_NOT_APPROVED")
        self.assertFalse(schedule["currently_available"][0]["dispatchable"])
        self.manifest["description"] += " texte"
        self.replace()
        self.assertEqual(self.manager.get_schedule(record["working_id"])["blocked_tasks"][0]["reason"],
                         "MANIFEST_CHANGED")

    def test_permissions_removal_or_replacement_is_a_change(self):
        for permissions in ([], ["filesystem.write"]):
            self.cap["required_permissions"] = permissions
            self.replace()
            schedule = self.manager.get_schedule(self.wid)
            self.assertEqual(schedule["blocked_tasks"][0]["reason"], "PERMISSIONS_CHANGED")
            self.assertEqual(self.manager.get_working(self.wid)["tasks"][0]["component"]["required_permissions"],
                             ["filesystem.read"])

    def test_version_input_and_output_only_have_specific_reasons(self):
        original = copy.deepcopy(self.manifest)
        for expected in ("VERSION_CHANGED", "INPUT_CONTRACT_CHANGED", "OUTPUT_CONTRACT_CHANGED"):
            self.manifest = copy.deepcopy(original)
            cap = self.manifest["capabilities"][0]
            if expected == "VERSION_CHANGED":
                self.manifest["version"] = "2.0.0"
            elif expected == "INPUT_CONTRACT_CHANGED":
                cap["inputs"]["required"].append("limit")
            else:
                cap["outputs"] = V2_OUTPUTS
            self.replace()
            self.assertEqual(self.manager.get_schedule(self.wid)["blocked_tasks"][0]["reason"], expected)

    def test_repeated_reads_and_resume_keep_original_until_exact_return_with_trace(self):
        original = copy.deepcopy(self.manifest)
        self.upgrade()
        for _ in range(2):
            self.restart()
            self.assertEqual(self.manager.list_workings()[0]["status"], "REVISION_REQUIRED")
            self.assertEqual(self.manager.get_working(self.wid)["status"], "REVISION_REQUIRED")
            self.assertEqual(self.manager.get_schedule(self.wid)["currently_available"], [])
            self.manager.pause(self.wid)
            record = self.manager.resume(self.wid)
            self.assertEqual(record["status"], "REVISION_REQUIRED")
            self.assertEqual(record["tasks"][0]["target_sha256"], self.created["tasks"][0]["target_sha256"])
        self.manifest = original
        self.replace()
        self.index.set_runtime_state("aaap.files", "DISABLED")
        self.assertEqual(self.manager.get_schedule(self.wid)["blocked_tasks"][0]["reason"], "COMPONENT_NOT_READY")
        self.index.set_runtime_state("aaap.files", "READY")
        schedule = self.manager.get_schedule(self.wid)
        self.assertEqual(schedule["status"], "READY_FOR_REVIEW")
        self.assertEqual(schedule["plan_revision"], 1)
        self.assertEqual(self.manager.get_working(self.wid)["tasks"], self.created["tasks"])
        event = self.events.read_events(self.wid)[-1]
        self.assertEqual(event["event_type"], "working.schedule.updated")
        self.assertEqual(event["payload"]["status"], "READY_FOR_REVIEW")
        self.assertFalse(schedule["execution_enabled"])

    def test_cancelled_working_is_not_reactivated_on_return(self):
        original = copy.deepcopy(self.manifest)
        self.upgrade()
        self.manager.get_schedule(self.wid)
        self.manager.cancel(self.wid)
        self.manifest = original
        self.replace()
        self.assertEqual(self.manager.get_schedule(self.wid)["status"], "CANCELLED")
        self.assertEqual(self.historical()["status"], "PASSED")

    def test_d1_list_isolates_bad_structure_and_preserves_filters_and_proof(self):
        healthy = self.create("system.info")["working_id"]
        coordinator = self.coordinator()
        index = coordinator.registry.get("working").manager.index

        def listed(**filters):
            response = coordinator.dispatch(AgentRequest("working", "list_workings", filters))
            self.assertTrue(response.ok, response.error)
            return {item["working_id"]: item for item in response.result["workings"]}

        task = self.created["tasks"][0]
        for tasks in (
            [{k: v for k, v in task.items() if k != "required_activation"}],
            [{**task, "required_activation": []}], ["text"], None,
            [{**task, "required_activation": "   "}], [{**task, "depends_on": [{}]}],
        ):
            with self.subTest(tasks=tasks):
                self.save({**self.created, "tasks": tasks})
                before = self.path.read_bytes()
                with patch.object(index, "resolve_working_targets", wraps=index.resolve_working_targets) as resolve:
                    rows = listed()
                    self.assertEqual(resolve.call_count, 1)
                self.assertEqual(rows[healthy]["status"], "READY_FOR_REVIEW")
                self.assertEqual(rows[self.wid]["status"], "UNAVAILABLE")
                self.assertEqual(rows[self.wid]["reason"], "INVALID_WORKING_STRUCTURE")
                self.assertIsNone(rows[self.wid]["task_count"])
                self.assertEqual(listed(), rows)
                self.assertEqual(listed(status="READY_FOR_REVIEW"), {healthy: rows[healthy]})
                self.assertEqual(listed(status="UNAVAILABLE"), {self.wid: rows[self.wid]})
                self.assertEqual(listed(status="REVISION_REQUIRED"), {})
                self.assertEqual(listed(limit=1), {healthy: rows[healthy]})
                self.assertEqual(self.path.read_bytes(), before)

    def test_d1_malformed_envelope_does_not_break_sorting(self):
        healthy = self.create("system.info")["working_id"]
        for bad in ([], {}, {**self.created, "created_at": []}, {**self.created, "status": {}}):
            with self.subTest(bad=bad):
                self.save(bad)
                rows = self.manager.list_workings()
                self.assertEqual([row["working_id"] for row in rows], [healthy, self.wid])
                self.assertEqual(rows[1]["reason"], "INVALID_WORKING_STRUCTURE")

    def test_d1_general_errors_still_propagate(self):
        with patch.object(self.index, "resolve_working_targets", side_effect=TypeError("index")):
            with self.assertRaisesRegex(TypeError, "index"):
                self.manager.list_workings()
        with patch.object(self.manager, "_read", side_effect=WorkingError("lecture")):
            with self.assertRaisesRegex(WorkingError, "lecture"):
                self.manager.list_workings()

    def test_e2_legacy_single_unresolved_task_stays_blocked_after_arrival(self):
        old = self.create("future.search")
        wid = old["working_id"]
        path = self.manager.storage_directory / f"{wid}.json"
        del old["plan_revision"]
        task = old["tasks"][0]
        del task["pin_status"], task["target_sha256"]
        self.assertEqual((old["revision"], task["resolution_status"]), (1, "UNRESOLVED"))
        path.write_text(json.dumps(old), encoding="utf-8")
        self.assertEqual(self.manager.get_working(wid)["tasks"][0]["resolution_status"], "LEGACY_UNPROVEN")
        self.assertEqual(self.manager.get_schedule(wid)["status"], "REVISION_REQUIRED")
        self.cap["activation_names"].append("future.search")
        self.replace()
        self.restart()
        self.manager.pause(wid)
        self.assertEqual(self.manager.resume(wid)["status"], "REVISION_REQUIRED")
        for _ in range(2):
            schedule = self.manager.get_schedule(wid)
            self.assertEqual(schedule["blocked_tasks"][0]["reason"], "LEGACY_UNPROVEN")
            self.assertEqual(schedule["currently_available"], [])
            saved = self.manager.get_working(wid)
            self.assertNotIn("plan_revision", saved)
            self.assertNotIn("target_sha256", saved["tasks"][0])
            self.assertIsNone(saved["tasks"][0]["component"])
        self.assertEqual(self.historical(working_id=wid, plan_id=old["plan_id"])["status"], "INCONCLUSIVE")

    def test_e2_legacy_mixed_plan_with_resolved_verifier_is_blocked(self):
        # N15 mixte, distinct du témoin historique à une seule tâche.
        plan = copy.deepcopy(self.created["plan_snapshot"])
        plan["tasks"][0]["required_activation"] = "future.search"
        plan["tasks"][1].update(type="VERIFICATION", required_activation="aavp.contract.validate",
                                depends_on=["T1"], target_task="T1", gate="BLOCKING")
        old = self.manager.create_from_plan(
            request_id="REQ", goal="test", original_request="test", analysis={}, plan=plan,
        )
        self.assertEqual([t["resolution_status"] for t in old["tasks"]], ["UNRESOLVED", "RESOLVED"])
        del old["plan_revision"]
        for task in old["tasks"]:
            del task["pin_status"], task["target_sha256"]
            task.pop("pinned_at", None)
        verifier = old["tasks"][1]
        verifier["component"] = {key: verifier["component"][key] for key in (
            "component_id", "category", "capability_id", "activation_name",
            "required_permissions", "authorization_required",
        )}
        wid = old["working_id"]
        (self.manager.storage_directory / f"{wid}.json").write_text(json.dumps(old), encoding="utf-8")
        schedule = self.manager.get_schedule(wid)
        self.assertEqual(schedule["status"], "REVISION_REQUIRED")
        self.assertEqual([t["reason"] for t in schedule["blocked_tasks"]], ["LEGACY_UNPROVEN"] * 2)

    def test_e2_modern_damage_never_becomes_legacy_or_pending(self):
        empty = CapabilityIndex(self.root / "empty.json", self.root / "inbox")
        unavailable = WorkingManager(empty, self.manager.storage_directory)
        for missing in ("plan_revision", "pin_status", "target_sha256", "component"):
            with self.subTest(missing=missing):
                record = copy.deepcopy(self.created)
                del (record if missing == "plan_revision" else record["tasks"][0])[missing]
                self.save(record)
                for manager in (unavailable, self.manager):
                    schedule = manager.get_schedule(self.wid)
                    self.assertEqual(schedule["status"], "REVISION_REQUIRED")
                    self.assertEqual(schedule["blocked_tasks"][0]["reason"], "TARGET_UNPROVEN")
                    self.assertEqual(schedule["currently_available"], [])
                self.assertEqual(self.historical()["status"], "INCONCLUSIVE")

    def assert_structure_rejected(self, coordinator, record):
        self.save(record)
        before = self.path.read_bytes()
        ref = {"working_id": self.wid}
        for action in ("get_working", "get_schedule", "resume_working", "pause_working"):
            response = coordinator.dispatch(AgentRequest("working", action, ref))
            self.assertFalse(response.ok, (action, response.result))
            self.assertIsNone(response.result)
            self.assertRegex(response.error, r"^WorkingStructureError: .+")
        for _ in range(2):
            listed = coordinator.dispatch(AgentRequest("working", "list_workings", {}))
            self.assertTrue(listed.ok, listed.error)
            item = next(row for row in listed.result["workings"] if row["working_id"] == self.wid)
            self.assertEqual(item["status"], "UNAVAILABLE")
            self.assertEqual(item["reason"], "INVALID_WORKING_STRUCTURE")
            self.assertTrue(item["detail"])
        self.assertNotIn(self.wid, [row["working_id"] for row in self.manager.list_workings(status="READY_FOR_REVIEW")])
        self.assertEqual(self.historical()["status"], "INCONCLUSIVE")
        self.assertEqual(self.path.read_bytes(), before)

    def test_d1_extended_empty_dict_and_erased_tasks(self):
        healthy = self.create("system.info")["working_id"]
        for tasks in ({}, []):
            with self.subTest(tasks=tasks):
                record = {**self.created, "tasks": tasks}
                self.save(record)
                coordinator = self.coordinator()
                self.assert_structure_rejected(coordinator, record)
                ready = self.manager.list_workings(status="READY_FOR_REVIEW")
                self.assertEqual([row["working_id"] for row in ready], [healthy])

    def test_d1_extended_snapshot_detects_double_erasure_and_partial_removal(self):
        coordinator = self.coordinator()
        for remaining in (0, 1):
            with self.subTest(remaining=remaining):
                self.assert_structure_rejected(coordinator, {
                    **self.created, "tasks": self.created["tasks"][:remaining],
                    "dependency_waves": [["T1"]] if remaining else [],
                })

    def test_d1_extended_malformed_snapshot_or_different_identifiers(self):
        coordinator = self.coordinator()
        first, second = self.created["plan_snapshot"]["tasks"]
        for snapshot in (None, {}, {"tasks": {}}, {"tasks": []}, {"tasks": [first, first]},
                         {"tasks": [first, {**second, "task_id": "T3"}]}):
            with self.subTest(snapshot=snapshot):
                self.assert_structure_rejected(coordinator, {**self.created, "plan_snapshot": snapshot})

    def test_d1_extended_invalid_or_duplicate_task_ids(self):
        coordinator = self.coordinator()
        for value in (None, [], {}, True, 1, "", "  ", "a" * 65, "T2"):
            with self.subTest(value=value):
                record = copy.deepcopy(self.created)
                record["tasks"][0]["task_id"] = value
                self.assert_structure_rejected(coordinator, record)
        for key in ("task_id", "priority", "type", "required_activation"):
            with self.subTest(missing=key):
                record = copy.deepcopy(self.created)
                del record["tasks"][0][key]
                self.assert_structure_rejected(coordinator, record)

    def test_d1_extended_waves_require_exactly_one_occurrence(self):
        coordinator = self.coordinator()
        for waves in (None, {}, [], ["T1", "T2"], [None], [[]], [["T1", "T2"], []],
                      [["T1"]], [["T1", "T2", "T3"]], [["T1", "T1", "T2"]],
                      [["T1"], ["T2", "T1"]], [["T1", []]], [["T1", {}]], [["T1", 2]]):
            with self.subTest(waves=waves):
                self.assert_structure_rejected(coordinator, {**self.created, "dependency_waves": waves})
        record = self.created.copy()
        del record["dependency_waves"]
        self.assert_structure_rejected(coordinator, record)

    def test_d1_extended_paused_plan_is_not_repaired_on_resume(self):
        paused = self.manager.pause(self.wid)
        paused["dependency_waves"] = [["T1"]]
        self.save(paused)
        self.assert_structure_rejected(self.coordinator(), paused)
        events = self.events.read_events(self.wid)
        self.assertEqual([event["event_type"] for event in events], ["working.created", "working.paused"])

    def test_d1_extended_permutations_preserve_valid_waves(self):
        record = copy.deepcopy(self.created)
        record["tasks"].reverse()
        self.save(record)
        self.assertEqual(self.manager.get_schedule(self.wid)["parallel_candidates"], ["T1", "T2"])
        record["tasks"].reverse()
        record["dependency_waves"] = [["T2", "T1"]]
        self.save(record)
        schedule = self.manager.get_schedule(self.wid)
        self.assertEqual(schedule["status"], "READY_FOR_REVIEW")
        self.assertEqual(schedule["dependency_waves"][0]["task_ids"], ["T2", "T1"])

    def test_d1_extended_original_empty_and_clarification_plans_are_preserved(self):
        for missing, expected in (([], "READY_FOR_REVIEW"), (["question"], "WAITING_FOR_INPUT")):
            with self.subTest(expected=expected):
                record = self.manager.create_from_plan(
                    request_id="REQ", goal="test", original_request="test", analysis={},
                    plan={"plan_protocol": "AB_IPOS_PLAN_1.0", "tasks": [],
                          "missing_information": missing, "execution_started": False},
                )
                wid = record["working_id"]
                self.restart()
                self.assertEqual(self.manager.get_working(wid)["status"], expected)
                self.assertIn(wid, [row["working_id"] for row in self.manager.list_workings(status=expected)])
                schedule = self.manager.get_schedule(wid)
                self.assertEqual(schedule["status"], expected)
                self.assertEqual(schedule["dependency_waves"], [])
                self.assertEqual(schedule["currently_available"], [])
                self.manager.pause(wid)
                self.assertEqual(self.manager.resume(wid)["status"], expected)
