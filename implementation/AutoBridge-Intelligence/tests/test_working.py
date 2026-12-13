import json
import tempfile
import unittest
from pathlib import Path

from ab_intelligence.bootstrap import create_capability_index, create_coordinator
from ab_intelligence.core.contracts import AgentRequest
from ab_intelligence.core.event_system import DAREventSystem
from ab_intelligence.core.working_manager import WorkingError, WorkingManager


def _task(task_id, activation, task_type="EXECUTION", depends_on=None, priority=1, **extra):
    value = {
        "task_id": task_id,
        "type": task_type,
        "description": f"Tâche {task_id}",
        "required_activation": activation,
        "component": None,
        "resolution_status": "UNRESOLVED",
        "priority": priority,
        "depends_on": list(depends_on or []),
        "inputs": {},
        "task_status": "PLANNED",
    }
    value.update(extra)
    return value


def _plan(tasks, missing=None):
    return {
        "plan_protocol": "AB_IPOS_PLAN_1.0",
        "status": "WAITING_FOR_CAPABILITIES" if any(t["resolution_status"] != "RESOLVED" for t in tasks) else "READY_FOR_REVIEW",
        "execution_mode": "PLAN_ONLY",
        "tasks": tasks,
        "task_order": [t["task_id"] for t in tasks],
        "unresolved_tasks": [t["task_id"] for t in tasks if t["resolution_status"] != "RESOLVED"],
        "missing_information": list(missing or []),
        "execution_started": False,
    }


class WorkingManagerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.storage = Path(self.temp.name) / "workings"
        self.index = create_capability_index()
        self.events = DAREventSystem(Path(self.temp.name) / "events")
        self.manager = WorkingManager(self.index, self.storage, event_system=self.events)

    def tearDown(self):
        self.temp.cleanup()

    def create_record(self, plan=None, request_id="REQ-1"):
        analysis = {"intent": "test", "parameters": {}, "missing_information": []}
        return self.manager.create_from_plan(
            request_id=request_id,
            goal="Tester la planification parallèle",
            original_request="Demande de test",
            analysis=analysis,
            plan=plan or _plan([
                _task("T01", "files.search", priority=1),
                _task("T02", "system.info", priority=2),
                _task("V01", "aavp.file_integrity", "VERIFICATION", ["T01"], 3, target_task="T01", gate="BLOCKING"),
            ]),
        )

    def test_create_persists_working_and_returns_unique_id(self):
        created = self.create_record()
        self.assertRegex(created["working_id"], r"^WORK-[A-F0-9]{12}$")
        self.assertTrue((self.storage / f"{created['working_id']}.json").is_file())
        self.assertEqual(self.manager.get_working(created["working_id"]), created)
        restarted_manager = WorkingManager(self.index, self.storage)
        self.assertEqual(restarted_manager.get_working(created["working_id"]), created)
        self.assertEqual(created["event_delivery_status"], "DELIVERED")
        self.assertEqual(created["event_outbox"], [])
        events = self.events.read_events(created["working_id"])
        self.assertEqual([event["event_type"] for event in events], ["working.created"])
        self.assertFalse(created["execution_started"])
        self.assertFalse(created["execution_enabled"])

    def test_multiple_workings_are_isolated(self):
        first = self.create_record(request_id="REQ-1")
        second = self.create_record(request_id="REQ-2")
        self.assertNotEqual(first["working_id"], second["working_id"])
        self.assertEqual(len(self.manager.list_workings()), 2)
        self.manager.pause(first["working_id"])
        self.assertEqual(self.manager.get_working(first["working_id"])["status"], "PAUSED")
        self.assertEqual(self.manager.get_working(second["working_id"])["status"], "READY_FOR_REVIEW")

    def test_parallel_wave_groups_independent_tasks(self):
        created = self.create_record()
        schedule = self.manager.get_schedule(created["working_id"])
        self.assertEqual(schedule["dependency_waves"][0]["task_ids"], ["T01", "T02"])
        self.assertTrue(schedule["dependency_waves"][0]["can_run_in_parallel"])
        self.assertEqual(schedule["dependency_waves"][1]["task_ids"], ["V01"])
        self.assertEqual(schedule["parallel_candidates"], ["T01", "T02"])
        self.assertFalse(schedule["execution_enabled"])
        self.assertFalse(schedule["execution_started"])

    def test_blocking_aavp_is_a_separate_task_and_depends_on_target(self):
        created = self.create_record()
        schedule = self.manager.get_schedule(created["working_id"])
        verification_wave = schedule["dependency_waves"][1]
        self.assertEqual(verification_wave["task_ids"], ["V01"])
        saved = self.manager.get_working(created["working_id"])
        verifier = next(task for task in saved["tasks"] if task["task_id"] == "V01")
        self.assertEqual(verifier["type"], "VERIFICATION")
        self.assertEqual(verifier["gate"], "BLOCKING")
        self.assertEqual(verifier["target_task"], "T01")

    def test_unresolved_capability_is_blocked_not_dispatched(self):
        created = self.create_record(_plan([_task("T01", "browser.open", priority=1)]))
        schedule = self.manager.get_schedule(created["working_id"])
        self.assertEqual(created["status"], "WAITING_FOR_CAPABILITIES")
        self.assertEqual(schedule["currently_available"], [])
        self.assertEqual(schedule["blocked_tasks"][0]["reason"], "CAPABILITY_NOT_REGISTERED")

    def test_missing_information_blocks_all_tasks(self):
        missing = [{"key": "python_version", "category": "REQUIRED"}]
        created = self.create_record(_plan([_task("T01", "system.info")], missing=missing))
        schedule = self.manager.get_schedule(created["working_id"])
        self.assertEqual(created["status"], "WAITING_FOR_INPUT")
        self.assertEqual(schedule["blocked_tasks"][0]["reason"], "WAITING_FOR_INPUT")

    def test_known_capability_is_resolved_for_the_schedule(self):
        created = self.create_record(_plan([_task("T01", "files.search")]))
        schedule = self.manager.get_schedule(created["working_id"])
        self.assertEqual(schedule["currently_available"][0]["component"]["component_id"], "aaap.files")

    def test_pause_resume_and_cancel_lifecycle(self):
        created = self.create_record()
        working_id = created["working_id"]
        self.assertEqual(self.manager.pause(working_id)["status"], "PAUSED")
        resumed = self.manager.resume(working_id)
        self.assertEqual(resumed["status"], "READY_FOR_REVIEW")
        self.assertEqual(self.manager.cancel(working_id)["status"], "CANCELLED")
        with self.assertRaises(WorkingError):
            self.manager.resume(working_id)
        event_types = [
            event["event_type"] for event in self.events.read_events(working_id)
        ]
        self.assertEqual(event_types, [
            "working.created", "working.paused", "working.resumed", "working.cancelled"
        ])

    def test_repeated_lifecycle_commands_do_not_emit_duplicate_transitions(self):
        created = self.create_record()
        working_id = created["working_id"]
        self.manager.pause(working_id)
        self.manager.pause(working_id)
        self.manager.resume(working_id)
        self.manager.resume(working_id)
        self.manager.cancel(working_id)
        self.manager.cancel(working_id)

        events = self.events.read_events(working_id)
        self.assertEqual(
            [event["event_type"] for event in events],
            ["working.created", "working.paused", "working.resumed", "working.cancelled"],
        )
        self.assertEqual([event["sequence"] for event in events], [1, 2, 3, 4])

    def test_outbox_recovers_when_des_is_unavailable_before_persisting(self):
        class FailingPublisher:
            def publish_idempotent(self, *_args, **_kwargs):
                raise OSError("simulated DES outage")

        failing_manager = WorkingManager(
            self.index, self.storage, event_system=FailingPublisher()
        )
        analysis = {"intent": "test", "parameters": {}, "missing_information": []}
        created = failing_manager.create_from_plan(
            request_id="REQ-OUTBOX-BEFORE",
            goal="Test recovery",
            original_request="Test",
            analysis=analysis,
            plan=_plan([_task("T01", "files.search")]),
        )
        self.assertEqual(created["event_delivery_status"], "PENDING")
        self.assertEqual(len(created["event_outbox"]), 1)
        self.assertEqual(self.events.read_events(created["working_id"]), [])

        recovered_manager = WorkingManager(
            self.index, self.storage, event_system=self.events
        )
        summary = recovered_manager.recover_pending_events()
        recovered = recovered_manager.get_working(created["working_id"])
        self.assertEqual(summary["events_recovered"], 1)
        self.assertEqual(summary["events_pending"], 0)
        self.assertEqual(recovered["event_outbox"], [])
        self.assertEqual(
            [event["event_type"] for event in self.events.read_events(created["working_id"])],
            ["working.created"],
        )

    def test_outbox_recovery_is_idempotent_after_des_persisted_before_ack(self):
        received = []
        self.events.subscribe(received.append)

        class PersistThenRaise:
            def __init__(self, delegate):
                self.delegate = delegate

            def publish_idempotent(self, *args, **kwargs):
                self.delegate.publish_idempotent(*args, **kwargs)
                raise OSError("simulated stop before outbox acknowledgement")

        interrupted_manager = WorkingManager(
            self.index, self.storage, event_system=PersistThenRaise(self.events)
        )
        analysis = {"intent": "test", "parameters": {}, "missing_information": []}
        created = interrupted_manager.create_from_plan(
            request_id="REQ-OUTBOX-AFTER",
            goal="Test idempotent recovery",
            original_request="Test",
            analysis=analysis,
            plan=_plan([_task("T01", "files.search")]),
        )
        self.assertEqual(created["event_delivery_status"], "PENDING")
        self.assertEqual(len(created["event_outbox"]), 1)
        self.assertEqual(len(self.events.read_events(created["working_id"])), 1)
        self.assertEqual(len(received), 1)

        recovered_manager = WorkingManager(
            self.index, self.storage, event_system=self.events
        )
        summary = recovered_manager.recover_pending_events()
        recovered = recovered_manager.get_working(created["working_id"])
        events = self.events.read_events(created["working_id"])
        self.assertEqual(summary["events_recovered"], 1)
        self.assertEqual(recovered["event_outbox"], [])
        self.assertEqual(len(events), 1)
        self.assertEqual(len(received), 1)

    def test_list_can_filter_by_status(self):
        first = self.create_record()
        second = self.create_record(request_id="REQ-2")
        self.manager.pause(second["working_id"])
        self.assertEqual(len(self.manager.list_workings(status="PAUSED")), 1)
        self.assertEqual(len(self.manager.list_workings(status="READY_FOR_REVIEW")), 1)

    def test_unknown_working_is_rejected(self):
        with self.assertRaises(WorkingError):
            self.manager.get_working("WORK-000000000000")

    def test_dependency_to_unknown_task_is_rejected(self):
        bad = _plan([_task("T01", "system.info", depends_on=["T99"])])
        with self.assertRaises(WorkingError):
            self.create_record(bad)

    def test_dependency_cycle_is_rejected(self):
        bad = _plan([
            _task("T01", "system.info", depends_on=["T02"]),
            _task("T02", "files.search", depends_on=["T01"]),
        ])
        with self.assertRaises(WorkingError):
            self.create_record(bad)

    def test_verification_must_depend_on_target(self):
        bad = _plan([
            _task("T01", "files.search"),
            _task("V01", "aavp.file_integrity", "VERIFICATION", [], target_task="T01", gate="BLOCKING"),
        ])
        with self.assertRaises(WorkingError):
            self.create_record(bad)

    def test_already_executed_plan_is_rejected(self):
        bad = _plan([_task("T01", "system.info")])
        bad["execution_started"] = True
        with self.assertRaises(WorkingError):
            self.create_record(bad)


class WorkingAgentAndIPOSTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.coordinator = create_coordinator(working_directory=Path(self.temp.name) / "workings")

    def tearDown(self):
        self.temp.cleanup()

    def test_ipos_can_create_a_persistent_working_from_a_request(self):
        response = self.coordinator.dispatch(AgentRequest("ipos", "create_working", {
            "text": r"Find files named report.pdf in C:\Docs",
            "request_id": "REQ-IPOS-WORK-1",
        }))
        self.assertTrue(response.ok, response.error)
        working = response.result["working"]
        self.assertEqual(working["request_id"], "REQ-IPOS-WORK-1")
        self.assertEqual(working["status"], "READY_FOR_REVIEW")
        self.assertFalse(working["execution_started"])

    def test_coordinator_startup_recovers_pending_outbox_events(self):
        storage = Path(self.temp.name) / "workings"
        event_directory = Path(self.temp.name) / "events"

        class FailingPublisher:
            def publish_idempotent(self, *_args, **_kwargs):
                raise OSError("simulated DES outage")

        original_manager = WorkingManager(
            create_capability_index(), storage, event_system=FailingPublisher()
        )
        analysis = {"intent": "test", "parameters": {}, "missing_information": []}
        pending = original_manager.create_from_plan(
            request_id="REQ-BOOTSTRAP-RECOVERY",
            goal="Test startup recovery",
            original_request="Test",
            analysis=analysis,
            plan=_plan([_task("T01", "files.search")]),
        )
        self.assertEqual(pending["event_delivery_status"], "PENDING")

        coordinator = create_coordinator(working_directory=storage)
        events = DAREventSystem(event_directory)
        journal = events.read_events(pending["working_id"])
        self.assertEqual([event["event_type"] for event in journal], ["working.created"])

        loaded = coordinator.dispatch(AgentRequest(
            "working", "get_working", {"working_id": pending["working_id"]}
        ))
        self.assertTrue(loaded.ok, loaded.error)
        self.assertEqual(loaded.result["event_outbox"], [])
        self.assertEqual(loaded.result["event_delivery_status"], "DELIVERED")

    def test_working_agent_lists_and_reads_schedule(self):
        response = self.coordinator.dispatch(AgentRequest("ipos", "create_working", {
            "text": r"Find files named report.pdf in C:\Docs",
        }))
        self.assertTrue(response.ok, response.error)
        working_id = response.result["working"]["working_id"]
        listed = self.coordinator.dispatch(AgentRequest("working", "list_workings", {}))
        self.assertTrue(listed.ok, listed.error)
        self.assertEqual(listed.result["workings"][0]["working_id"], working_id)
        schedule = self.coordinator.dispatch(AgentRequest("working", "get_schedule", {"working_id": working_id}))
        self.assertTrue(schedule.ok, schedule.error)
        self.assertFalse(schedule.result["execution_enabled"])

    def test_working_agent_rejects_unknown_fields(self):
        response = self.coordinator.dispatch(AgentRequest("working", "get_working", {
            "working_id": "WORK-000000000000", "run": True,
        }))
        self.assertFalse(response.ok)

    def test_working_agent_rejects_unknown_actions(self):
        response = self.coordinator.dispatch(AgentRequest("working", "execute", {}))
        self.assertFalse(response.ok)

    def test_working_schedule_resolves_file_search_and_contract_aavp(self):
        response = self.coordinator.dispatch(AgentRequest("ipos", "create_working", {
            "text": r"Find files named report.pdf in C:\Docs",
        }))
        self.assertTrue(response.ok, response.error)
        working_id = response.result["working"]["working_id"]
        schedule = self.coordinator.dispatch(AgentRequest("working", "get_schedule", {"working_id": working_id}))
        self.assertTrue(schedule.ok, schedule.error)
        self.assertEqual([item["required_activation"] for item in schedule.result["currently_available"]], ["files.search"])
        self.assertEqual(schedule.result["blocked_tasks"][0]["reason"], "WAITING_FOR_DEPENDENCIES")
        self.assertEqual(schedule.result["blocked_tasks"][0]["task_id"], "V01")
        self.assertEqual(schedule.result["blocked_tasks"][0]["waiting_for"], ["T01"])


if __name__ == "__main__":
    unittest.main()
