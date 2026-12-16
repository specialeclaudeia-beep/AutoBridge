"""STRICT-DIAG-01 : nombres non finis (O2-N1) et diagnostics du catalogue (CAT-O1 à O3).

Données fictives, dossiers temporaires, aucun réseau ni processus externe.
"""
import io
import json
import os
import sys
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path
from unittest.mock import Mock, patch

from ab_intelligence import cli
from ab_intelligence.bootstrap import create_capability_index
from ab_intelligence.core import capability_index as ci
from ab_intelligence.core.capability_index import CapabilityIndex, CapabilityIndexError
from ab_intelligence.core.working_manager import WorkingError, WorkingManager
from ab_intelligence.ipos.planner import PlanBuilder
from test_capability_index import sample_manifest

ENOSPC = OSError(28, "No space left on device")
TEXT = r"Search for files named a.txt in C:\Docs"
ABSENT = object()


class Recorder:
    def __init__(self):
        self.published = []

    def publish_idempotent(self, *args, **kwargs):
        self.published.append((args, kwargs))
        return {"published": True}

    def check_pending(self, *args, **kwargs):
        return []


def run_cli(raw):
    """Lance la CLI stdin en processus courant et capture sorties et code."""
    with (patch.object(sys, "argv", ["cli"]), patch.object(sys, "stdin", io.StringIO(raw)),
          patch.object(sys, "stdout", io.StringIO()) as out, patch.object(sys, "stderr", io.StringIO()) as err):
        code = 0
        try:
            cli.main()
        except SystemExit as exc:
            code = exc.code
        return code, json.loads(out.getvalue()), err.getvalue()


class TemporaryData(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        env = patch.dict(os.environ, {"LOCALAPPDATA": temp.name, "XDG_DATA_HOME": temp.name})
        env.start()
        self.addCleanup(env.stop)


class NonFiniteNumberTests(TemporaryData):
    def setUp(self):
        super().setUp()
        self.index = create_capability_index()
        self.storage = self.root / "workings"
        self.des = Recorder()
        self.manager = WorkingManager(self.index, self.storage, event_system=self.des)

    def plan(self, value=ABSENT):
        plan = PlanBuilder(self.index).build(
            {"intent": "files.search", "parameters": {"root": "C:\\Docs", "query": "a.txt"}})
        if value is not ABSENT:
            plan["tasks"][0]["inputs"]["x"] = value
        return plan

    def create(self, plan, analysis=None, missing=None):
        if missing is not None:
            plan["missing_information"] = missing
        return self.manager.create_from_plan(
            request_id="R1", goal="g", original_request="o", analysis=analysis or {}, plan=plan)

    def files(self):
        return sorted(p.name for p in self.storage.glob("*")) if self.storage.exists() else []

    def test_creation_refused_before_write_and_des(self):
        nan, inf = float("nan"), float("inf")
        values = [nan, inf, -inf, [1, {"y": nan}], {"a": {"b": {"c": -inf}}}, [[[[inf]]]]]
        for value in values:
            with self.subTest(value=repr(value)):
                with self.assertRaisesRegex(WorkingError, "NON_FINITE_NUMBER"):
                    self.create(self.plan(value))
        for where in ("analysis", "missing"):
            with self.subTest(where=where):
                kwargs = {"analysis": {"score": nan}} if where == "analysis" else {"missing": [{"v": -inf}]}
                with self.assertRaisesRegex(WorkingError, "NON_FINITE_NUMBER"):
                    self.create(self.plan(), **kwargs)
        snapshot_only = self.plan()
        snapshot_only["notes"] = {"weight": inf}
        with self.assertRaisesRegex(WorkingError, "NON_FINITE_NUMBER"):
            self.create(snapshot_only)
        self.assertEqual((self.files(), self.des.published), ([], []))

    def test_finite_and_o2_witnesses_accepted(self):
        values = [0, -1.5, 1e308, -1e308, 5e-324, 2 ** 70, "NaN", "Infinity", "-Infinity", "1e999",
                  None, True, False, [], {}, {"NaN": None}]
        for value in values:
            with self.subTest(value=repr(value)):
                created = self.create(self.plan(value))
                stored = self.manager.get_working(created["working_id"])
                self.assertEqual(stored["status"], created["status"])
                kept = stored["tasks"][0]["inputs"]["x"]
                self.assertIs(type(kept), type(value))
                self.assertEqual(kept, value)

    def old_file(self, poison):
        bad = self.create(self.plan(1.5))["working_id"]
        good = self.create(self.plan(2.5))["working_id"]
        path = self.storage / f"{bad}.json"
        raw = path.read_text(encoding="utf-8")
        self.assertGreaterEqual(raw.count("1.5"), 2)
        path.write_text(raw.replace("1.5", poison), encoding="utf-8")
        return bad, good, path

    def test_old_files_isolated_without_rewrite(self):
        for poison in ("NaN", "Infinity", "-Infinity", "1e999", "-1e999", "[1, {\"z\": 1e999}]"):
            with self.subTest(poison=poison):
                bad, good, path = self.old_file(poison)
                before = path.read_bytes()
                published = len(self.des.published)
                manager = WorkingManager(self.index, self.storage, event_system=self.des)
                recovery = manager.recover_pending_events()
                self.assertIn(bad, {item["working_id"] for item in recovery["unavailable_workings"]})
                listed = {item["working_id"]: item for item in manager.list_workings(limit=200)}
                self.assertEqual((listed[bad]["status"], listed[bad]["reason"]), ("UNAVAILABLE", "NON_FINITE_NUMBER"))
                self.assertNotEqual(listed[good]["status"], "UNAVAILABLE")
                for action in (manager.get_working, manager.get_schedule, manager.pause,
                               manager.resume, manager.cancel):
                    with self.assertRaisesRegex(WorkingError, "non fini"):
                        action(bad)
                self.assertEqual(manager.get_working(good)["working_id"], good)
                self.assertEqual(path.read_bytes(), before)
                self.assertEqual(len(self.des.published), published)
                path.unlink()

    def test_finite_lookalike_strings_in_old_file_are_not_isolated(self):
        created = self.create(self.plan("NaN Infinity 1e999"))
        listed = {item["working_id"]: item for item in self.manager.list_workings()}
        self.assertNotEqual(listed[created["working_id"]]["status"], "UNAVAILABLE")

    def test_stdin_non_finite_refused_before_bootstrap(self):
        coordinator = Mock()
        for number in ("NaN", "Infinity", "-Infinity", "1e999", "-1e999", "1E400", "[1, {\"z\": 1e999}]"):
            raw = json.dumps({"agent": "ipos", "action": "analyze_request", "input": {"text": TEXT}})
            raw = raw[:-2] + ', "parameters": {"root": %s}}}' % number
            with self.subTest(number=number), patch.object(cli, "create_coordinator", return_value=coordinator) as boot:
                code, result, _ = run_cli(raw)
                self.assertEqual((code, result["error"], boot.call_count), (2, "INVALID_REQUEST", 0))
        coordinator.dispatch.assert_not_called()

    def test_stdin_large_finite_numbers_still_pass_format(self):
        raw = json.dumps({"agent": "ipos", "action": "analyze_request", "input": {"text": TEXT}})
        code, result, _ = run_cli(raw[:-2] + ', "x": 1e308, "y": -5e-324}}')
        self.assertEqual((code, result["ok"]), (0, True))


class CatalogDiagnosticTests(TemporaryData):
    def setUp(self):
        super().setUp()
        self.index = CapabilityIndex(self.root / "index.json", self.root / "inbox")
        self.index.sync_builtin_manifests()

    def manifest(self, name):
        manifest = sample_manifest()
        manifest["component_id"] = "pasa." + name
        manifest["capabilities"][0].update(capability_id=name + ".check", activation_names=[name + ".check"])
        return manifest

    def disk(self):
        return (self.root / "index.json").read_bytes()

    def test_sync_publish_failure(self):
        fresh = CapabilityIndex(self.root / "other.json", self.root / "inbox")
        fresh.register_manifest(self.manifest("ext"))
        memory, disk = deepcopy(fresh._data), (self.root / "other.json").read_bytes()
        for target in ("replace", "mkdir"):
            with self.subTest(target=target):
                if target == "replace":
                    failure = patch.object(ci.os, "replace", side_effect=ENOSPC)
                else:
                    failure = patch.object(ci.tempfile, "mkstemp", side_effect=ENOSPC)
                with failure, self.assertRaisesRegex(CapabilityIndexError, "^PUBLISH_IO_ERROR$"):
                    fresh.sync_builtin_manifests()
                self.assertEqual((fresh._data, (self.root / "other.json").read_bytes()), (memory, disk))
                self.assertEqual(sorted(p.name for p in self.root.glob("*.tmp")), [])
        self.assertEqual(fresh.sync_builtin_manifests()["count"], 4)

    def test_register_publish_failure(self):
        before = self.disk()
        with patch.object(ci.os, "replace", side_effect=ENOSPC):
            with self.assertRaisesRegex(CapabilityIndexError, "^PUBLISH_IO_ERROR$"):
                self.index.register_manifest(self.manifest("x"))
        self.assertEqual(self.disk(), before)
        self.assertNotIn("pasa.x", self.index._data["components"])

    def test_inventory_and_invalid_entries_keep_their_codes(self):
        with patch.object(ci, "package_files", side_effect=OSError("boom")):
            with self.assertRaisesRegex(CapabilityIndexError, "^INVENTORY_IO_ERROR$"):
                self.index.sync_builtin_manifests()
        inbox = self.index.inbox_directory
        inbox.mkdir(parents=True, exist_ok=True)
        (inbox / "a-bad.json").write_text("{ cassé", encoding="utf-8")
        (inbox / "b-ok.json").write_text(json.dumps(self.manifest("ok")), encoding="utf-8")
        results = {r["file"]: (r["result"], r.get("reason")) for r in self.index.scan_inbox()["results"]}
        self.assertEqual(results, {"a-bad.json": ("error", "INVALID_INBOX_ENTRY"), "b-ok.json": ("registered", None)})

    def test_inbox_publish_failure_is_isolated(self):
        inbox = self.index.inbox_directory
        inbox.mkdir(parents=True, exist_ok=True)
        source = inbox / "new.json"
        source.write_text(json.dumps(self.manifest("new")), encoding="utf-8")
        content, table = source.read_bytes(), deepcopy(self.index._data["components"])
        with patch.object(ci.os, "replace", side_effect=ENOSPC):
            result = self.index.scan_inbox()["results"][0]
        self.assertEqual((result["result"], result["reason"], result["error"]),
                         ("error", "PUBLISH_IO_ERROR", "PUBLISH_IO_ERROR"))
        self.assertEqual((source.read_bytes(), self.index._data["components"]), (content, table))
        self.assertEqual(self.index.scan_inbox()["results"][0]["result"], "registered")


class CatalogExitCodeTests(TemporaryData):
    INFO = '{"agent": "system", "action": "info", "input": {}}'

    def assert_bounded(self, result, stderr):
        text = json.dumps(result) + stderr
        self.assertNotIn("Traceback", text)
        self.assertNotIn(str(self.root), text)
        self.assertNotIn("No space", text)
        self.assertIsNone(result["result"])

    def broken_package(self):
        folder = self.root / "pkg" / "manifests"
        folder.mkdir(parents=True)
        (folder / "bad.json").write_text("{ " + str(self.root), encoding="utf-8")
        return folder.parent

    def test_fatal_catalog_failures_exit_3(self):
        cases = {
            "INVENTORY_IO_ERROR": patch.object(ci, "package_files", side_effect=OSError(str(self.root))),
            "PUBLISH_IO_ERROR": patch.object(ci.os, "replace", side_effect=ENOSPC),
            "INVALID_BUILTIN_MANIFEST": patch.object(ci, "package_files", return_value=self.broken_package()),
        }
        for code, failure in cases.items():
            with self.subTest(code=code), failure:
                exit_code, result, stderr = run_cli(self.INFO)
                self.assertEqual((exit_code, result["ok"], result["error"]), (3, False, f"CATALOG_UNAVAILABLE: {code}"))
                self.assertEqual((result["agent"], result["action"]), ("system", "info"))
                self.assertIn(f"[catalogue] inventaire refusé : {code}", stderr)
                self.assert_bounded(result, stderr)

    def test_unreadable_index_exit_3_without_path(self):
        path = CapabilityIndex().storage_path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("{ cassé", encoding="utf-8")
        exit_code, result, stderr = run_cli(self.INFO)
        self.assertEqual((exit_code, result["error"]), (3, "CATALOG_UNAVAILABLE: INDEX_UNREADABLE"))
        self.assertIn("[catalogue] index refusé : INDEX_UNREADABLE", stderr)
        self.assert_bounded(result, stderr)

    def test_refusals_before_bootstrap_unchanged(self):
        with patch.object(ci, "package_files", side_effect=OSError("boom")):
            denied = run_cli('{"agent": "files", "action": "search", "input": {"root": "C:\\\\D", "query": "a"}}')
            malformed = run_cli('{"agent": "system", "action": "info", "input": {}, "x": 1}')
        self.assertEqual((denied[0], denied[1]["error"], denied[2]), (1, "DENY_AUTHORIZATION_REQUIRED", ""))
        self.assertEqual((malformed[0], malformed[1]["error"], malformed[2]), (2, "INVALID_REQUEST", ""))

    def test_isolated_inbox_failure_is_not_fatal_and_repair_recovers(self):
        with patch.object(ci.os, "replace", side_effect=ENOSPC):
            self.assertEqual(run_cli(self.INFO)[0], 3)
        self.assertEqual(run_cli(self.INFO)[0], 0)
        inbox = CapabilityIndex().inbox_directory
        inbox.mkdir(parents=True, exist_ok=True)
        (inbox / "broken.json").write_text("{", encoding="utf-8")
        exit_code, result, stderr = run_cli(self.INFO)
        self.assertEqual((exit_code, result["ok"]), (0, True))
        self.assertIn("[catalogue] entrée refusée : INVALID_INBOX_ENTRY", stderr)
        self.assert_bounded({"result": None}, stderr)
        manifest = sample_manifest()
        manifest["component_id"] = "pasa.late"
        manifest["capabilities"][0].update(capability_id="late.check", activation_names=["late.check"])
        (inbox / "late.json").write_text(json.dumps(manifest), encoding="utf-8")
        with patch.object(ci.os, "replace", side_effect=ENOSPC):
            exit_code, result, stderr = run_cli(self.INFO)
        self.assertEqual((exit_code, result["ok"]), (0, True))
        self.assertIn("[catalogue] entrée refusée : PUBLISH_IO_ERROR", stderr)
        self.assertTrue((inbox / "late.json").exists())
        self.assertEqual(run_cli(self.INFO)[0], 0)
        self.assertEqual(CapabilityIndex().get_component_details("pasa.late")["component_id"], "pasa.late")


if __name__ == "__main__":
    unittest.main()
