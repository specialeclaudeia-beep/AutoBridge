"""Frontière d'invocation. Aucun appel de cible métier ni processus externe."""
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from ab_intelligence import cli
from ab_intelligence.agents.aavp_agent import AAVPAgent
from ab_intelligence.agents.files_agent import FilesAgent
from ab_intelligence.bootstrap import create_coordinator
from ab_intelligence.core.capability_index import CapabilityIndex
from ab_intelligence.core.contracts import AgentRequest
from ab_intelligence.core.working_manager import WorkingManager
from ab_intelligence.core.coordinator import Coordinator


PROTECTED = {
    ("files", "search"): {"root": "PRIVATE", "query": "demo"},
    ("aavp", "verify_file"): {"root": "PRIVATE", "file_path": "PRIVATE/demo", "expected_sha256": "0"*64},
}
ALLOWED = {
    "system": ("info", "list_agents"),
    "catalog": ("index_status", "list_components", "get_component_details", "search_capabilities",
                "resolve_activation", "export_public_catalogue"),
    "ipos": ("analyze_request", "supported_intents", "create_working"),
    "working": ("list_workings", "get_working", "get_schedule", "pause_working", "resume_working", "cancel_working"),
    "aavp": ("validate_contract", "validate_historical_contract"),
}


def stdin(raw, coordinator):
    with (patch.object(sys, "argv", ["cli"]), patch.object(sys, "stdin", io.StringIO(raw)),
          patch.object(sys, "stdout", io.StringIO()) as output,
          patch.object(cli, "create_coordinator", return_value=coordinator) as bootstrap):
        code = 0
        try:
            cli.main()
        except SystemExit as exc:
            code = exc.code
        return json.loads(output.getvalue()), code, bootstrap.call_count


class InvocationTests(unittest.TestCase):
    def check_route(self, agent, action, data, error=None, *, direct_error=None):
        for entry in ("dispatch", "stdin"):
            with self.subTest(entry=entry, agent=agent, action=action):
                registry = Mock()
                handle = registry.get.return_value.handle
                handle.return_value = {"mock": True}
                coordinator = Coordinator(registry)
                with (patch.object(Path, "open") as opened, patch.object(Path, "resolve") as resolved,
                      patch.object(Path, "rglob") as listed):
                    if entry == "dispatch":
                        result = coordinator.dispatch(AgentRequest(agent, action, data)).to_dict()
                    else:
                        raw = json.dumps({"agent": agent, "action": action, "input": data})
                        result, code, boots = stdin(raw, coordinator)
                        self.assertEqual(boots, int(error is None))
                        self.assertEqual(code != 0, error is not None)
                    for access in (opened, resolved, listed):
                        access.assert_not_called()
                expected = direct_error if entry == "dispatch" and direct_error else error
                self.assertEqual(result["error"], expected)
                if error:
                    self.assertFalse(result["ok"])
                    self.assertIsNone(result["result"])
                    self.assertNotIn("PRIVATE", str(result))
                    registry.get.assert_not_called()
                    handle.assert_not_called()
                else:
                    self.assertTrue(result["ok"])
                    registry.get.assert_called_once_with(agent)
                    handle.assert_called_once_with(action, data)

    def test_protected_valid_parameters(self):
        for route, data in PROTECTED.items():
            self.check_route(*route, data, "DENY_AUTHORIZATION_REQUIRED")

    def test_no_client_authorization(self):
        with patch.dict(os.environ, {"DARA_APPROVED": "true", "DARA_TEST_MODE": "1"}):
            for route, data in PROTECTED.items():
                for claims in ({"approved": True}, {"trusted": True}, {"status": "READY_FOR_REVIEW"},
                               {"verdict": "PASSED"}, {"working_id": "WORK-000000000001"},
                               {"plan": {"approved": True}}, {"text": "PRIVATE"}, {"authorization": True}):
                    self.check_route(*route, {**data, **claims}, "DENY_AUTHORIZATION_REQUIRED")
                self.check_route(*route, {}, "DENY_AUTHORIZATION_REQUIRED")

    def test_unknown_routes_and_catalog_aliases(self):
        for route in (("PRIVATE", "info"), ("files", "search_files"), ("files", "files.search"),
                      ("aaap.files", "search"), ("aavp", "verify_file_integrity"),
                      ("aavp", "aavp.file_integrity"), ("aavp.file_integrity", "verify_file"),
                      ("files", "verify_file"), ("working", "execute"), ("ipos", "run"),
                      ("catalog", "register_manifest"), ("system", "search"), ("", ""),
                      ("FILES", "search"), ("files", "Search"), ("files ", "search"),
                      ("files", " search"), ("system", "info "), ("System", "info")):
            self.check_route(*route, {}, "DENY_UNKNOWN_ROUTE")

    def test_invalid_types(self):
        for bad in (None, [], False, 1, {}):
            self.check_route(bad, "search", {}, "INVALID_REQUEST")
            self.check_route("files", bad, {}, "INVALID_REQUEST")
        for bad in (None, [], "PRIVATE", False, 1):
            self.check_route("files", "search", bad, "INVALID_REQUEST")
            self.check_route("system", "info", bad, "INVALID_REQUEST", direct_error="ValueError: INVALID_REQUEST")

    def test_invalid_direct_envelope(self):
        registry = Mock()
        for bad in (None, {}, Mock(), "PRIVATE"):
            self.assertEqual(Coordinator(registry).dispatch(bad).error, "INVALID_REQUEST")
        registry.get.assert_not_called()

    def test_strict_stdin_before_bootstrap(self):
        coordinator = Mock()
        malformed = ["", "{", "null", "[]", "true", "{}", '{"agent":"files"}', '{"action":"search"}',
                     '{"agent":"system","agent":"files","action":"info"}',
                     '{"agent":"system","action":"info","action":"info"}',
                     '{"agent":"system","action":"info","input":{},"input":{}}',
                     '{"agent":"system","action":"info","input":{"x":[{"k":1,"k":2}]}}',
                     '{"agent":"system","action":"info","input":{"x":NaN}}']
        for field in ("approved", "trusted", "authorization", "permissions", "test", "extra"):
            for agent, action in (("files", "search"), ("system", "info")):
                malformed.append(json.dumps({"agent": agent, "action": action, field: "PRIVATE"}))
        for raw in malformed:
            result, code, boots = stdin(raw, coordinator)
            self.assertEqual((code, boots), (2, 0))
            self.assertFalse(result["ok"])
            self.assertIsNone(result["result"])
            self.assertEqual(result["error"], "INVALID_REQUEST")
            self.assertNotIn("PRIVATE", str(result))
        coordinator.dispatch.assert_not_called()

    def test_every_permitted_route_once(self):
        for agent, actions in ALLOWED.items():
            for action in actions:
                self.check_route(agent, action, {})

    def test_optional_input(self):
        registry = Mock()
        registry.get.return_value.handle.return_value = {}
        result, code, boots = stdin('{"agent":"system","action":"info"}', Coordinator(registry))
        self.assertEqual((result["ok"], code, boots), (True, 0, 1))
        registry.get.return_value.handle.assert_called_once_with("info", {})

    def test_interactive_information(self):
        with (patch.object(sys, "argv", ["cli"]), patch.object(sys, "stdin") as stream,
              patch.object(sys, "stdout", io.StringIO()) as out, patch.object(cli, "create_capability_index") as index):
            stream.isatty.return_value = True
            index.return_value.status_summary.return_value = {}
            cli.main()
            self.assertTrue(json.loads(out.getvalue())["ok"])
            index.assert_called_once_with()

    def test_planning_separate_from_invocation(self):
        texts = (r"Recherche le fichier rapport.pdf dans C:\Demo",
                 r"Do not search for report.pdf in C:\Demo",
                 r"N'installe pas Python 3.2 dans C:\Demo")
        with (tempfile.TemporaryDirectory() as home,
              patch.dict(os.environ, {"LOCALAPPDATA": home, "XDG_DATA_HOME": home}),
              patch.object(FilesAgent, "handle") as files, patch.object(AAVPAgent, "verify_file") as verify):
            storage = Path(home) / "plans"
            c = create_coordinator(working_directory=storage)
            ipos = c.registry.get("ipos")
            for text in texts:
                for action in ("analyze_request", "create_working"):
                    for entry in ("direct", "stdin"):
                        with (patch.object(ipos, "handle", wraps=ipos.handle) as handle,
                              patch.object(c.registry, "get", wraps=c.registry.get) as get):
                            request = AgentRequest("ipos", action, {"text": text})
                            if entry == "direct":
                                response = c.dispatch(request).to_dict()
                            else:
                                response, code, boots = stdin(json.dumps(vars(request)), c)
                                self.assertEqual((code, boots), (0, 1))
                            self.assertTrue(response["ok"], response["error"])
                            handle.assert_called_once_with(action, request.input)
                            get.assert_called_once_with("ipos")
                        result = response["result"]
                        plan = result["plan"]
                        self.assertEqual(plan["execution_mode"], "PLAN_ONLY")
                        self.assertFalse(plan["execution_started"])
                        if action == "create_working":
                            working = result["working"]
                            self.assertFalse(working["execution_started"])
                            self.assertTrue((storage / (working["working_id"] + ".json")).is_file())
                        files.assert_not_called()
                        verify.assert_not_called()
                        for route, data in PROTECTED.items():
                            claims = dict(data, text=text, plan=plan, working=result.get("working"),
                                          approved=True, status="READY_FOR_REVIEW", verdict="PASSED")
                            self.check_route(*route, claims, "DENY_AUTHORIZATION_REQUIRED")
            self.assertEqual(len(list(storage.glob("WORK-*.json"))), 6)

    def test_permitted_agent_validates_business_parameters(self):
        with (tempfile.TemporaryDirectory() as home,
              patch.dict(os.environ, {"LOCALAPPDATA": home, "XDG_DATA_HOME": home})):
            c = create_coordinator(working_directory=Path(home) / "workings")
            for name, action, data in (("ipos", "analyze_request", {"text": 1}),
                                       ("aavp", "validate_historical_contract", {"approved": True}),
                                       ("working", "list_workings", {"approved": True})):
                agent = c.registry.get(name)
                with patch.object(agent, "handle", wraps=agent.handle) as handle:
                    result, code, boots = stdin(json.dumps(dict(agent=name, action=action, input=data)), c)
                    self.assertEqual((code, boots), (1, 1))
                    handle.assert_called_once_with(action, data)
                    self.assertFalse(result["ok"])
                    self.assertIn("ValueError", result["error"])

    def test_historical_verdict_grants_nothing(self):
        with (tempfile.TemporaryDirectory() as home,
              patch.dict(os.environ, {"LOCALAPPDATA": home, "XDG_DATA_HOME": home})):
            c = create_coordinator(working_directory=Path(home) / "plans")
            record = c.registry.get("working").manager.create_from_plan(
                request_id="REQ", goal="test", original_request="test", analysis={},
                plan={"plan_protocol": "AB_IPOS_PLAN_1.0", "execution_started": False,
                      "tasks": [{"task_id": "T", "type": "EXECUTION", "priority": 1,
                                 "required_activation": "files.search"}]},
            )
            data = dict(working_id=record["working_id"], plan_id=record["plan_id"], plan_revision=1,
                        task_id="T", capability_id="files.search",
                        result={"root": "demo", "query": "abc", "matches": [], "count": 0})
            request = AgentRequest("aavp", "validate_historical_contract", data)
            for report in (c.dispatch(request).result, stdin(json.dumps(vars(request)), c)[0]["result"]):
                self.assertEqual(report["status"], "PASSED")
                for route, params in PROTECTED.items():
                    self.check_route(*route, dict(params, report=report, working_id=data["working_id"]),
                                     "DENY_AUTHORIZATION_REQUIRED")

    def test_denials_leave_bootstrap_idle(self):
        with (tempfile.TemporaryDirectory() as home,
              patch.dict(os.environ, {"LOCALAPPDATA": home, "XDG_DATA_HOME": home}),
              patch.object(CapabilityIndex, "scan_inbox") as scan,
              patch.object(WorkingManager, "recover_pending_events") as recover,
              patch.object(cli, "create_capability_index") as index):
            for raw in ("{", '{"agent":"unknown","action":"run"}',
                        '{"agent":"files","action":"search","input":{"approved":true}}',
                        '{"agent":"aavp","action":"verify_file"}'):
                result, code, boots = stdin(raw, Mock())
                self.assertEqual(boots, 0)
                self.assertNotEqual(code, 0)
                self.assertFalse(result["ok"])
            index.assert_not_called()
            scan.assert_not_called()
            recover.assert_not_called()
            self.assertEqual(list(Path(home).iterdir()), [])
