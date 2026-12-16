"""Catalogue local, inventaires et dépendances fictifs uniquement."""
import io
import json
import os
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

from ab_intelligence.bootstrap import create_capability_index
from ab_intelligence.core.capability_index import CapabilityIndex, CapabilityIndexError
from test_capability_index import MANIFEST_DIR, sample_manifest


def demo(name, *deps):
    m = sample_manifest()
    m["component_id"] = "pasa." + name
    m["dependencies"] = list(deps)
    m["capabilities"][0].update(capability_id=name + ".check", activation_names=[name + ".check"])
    return m


def binding(name):
    return {"adapter": "coordinator", "agent": "fake", "actions": {name + ".check": "check"}}


class CatalogTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        env = patch.dict(os.environ, {"LOCALAPPDATA": temp.name, "XDG_DATA_HOME": temp.name})
        env.start()
        self.addCleanup(env.stop)
        self.folder = self.root / "pkg" / "manifests"
        self.folder.mkdir(parents=True)
        self.index = self.fresh()
        self.files = json.loads((MANIFEST_DIR / "aaap.files.json").read_bytes())

    def fresh(self):
        return CapabilityIndex(self.root / "index.json", self.root / "inbox")

    def ship(self, manifest, name="demo"):
        path = self.folder / (name + ".json")
        path.write_text(json.dumps(manifest), encoding="utf-8")
        return path

    def sync(self):
        with patch("ab_intelligence.core.capability_index.package_files", return_value=self.folder.parent):
            return self.index.sync_builtin_manifests()

    def add(self, name, *deps):
        self.index.register_manifest(demo(name, *deps), runtime_binding=binding(name))

    def status(self, name):
        return self.index.resolve_activation(name + ".check")["status"]

    def test_dependency_states_all_views_and_restart(self):
        self.add("top", "pasa.mid")
        self.add("mid", "pasa.base")
        self.assertEqual(self.status("top"), "BLOCKED")
        self.add("base")
        for state in ("READY", "OFFLINE", "DISABLED", "BLOCKED", "BUSY", "READY"):
            self.index.set_runtime_state("pasa.base", state)
            expected = "READY" if state in ("BUSY", "READY") else "BLOCKED"
            for index in (self.index, self.fresh()):
                record = index.get_internal_component("pasa.top")
                self.assertEqual(record["runtime_state"], "READY")
                self.assertEqual(record["status"], expected)
                self.assertEqual(index.get_component_details("pasa.top")["status"], expected)
                self.assertEqual(index.resolve_activation("top.check")["status"], expected)
                self.assertEqual(index.resolve_working_targets(["top.check"])[1]["top.check"][0], expected)
                self.assertEqual(index.search_capabilities("top.check")[0]["status"], expected)
                by_id = {r["component_id"]: r for r in index.export_public_catalogue()["components"]}
                self.assertEqual(by_id["pasa.top"]["runtime_ready"], expected == "READY")
                ready = {r["component_id"] for r in index.list_components(available_only=True)}
                self.assertEqual("pasa.top" in ready, expected == "READY")
                self.assertEqual(index.status_summary()["status_counts"].get("READY", 0), len(ready))

    def test_cycle_and_consumers_recover(self):
        self.add("left", "pasa.right")
        self.add("right", "pasa.left")
        self.add("user", "pasa.left")
        self.add("other")
        self.assertEqual({self.status(n) for n in ("left", "right", "user")}, {"BLOCKED"})
        self.assertEqual(self.status("other"), "READY")
        self.index.register_manifest(demo("right"), runtime_binding=binding("right"), replace=True)
        self.assertEqual(self.status("user"), "READY")

    def test_shared_graph(self):
        self.add("seed")
        deps = ["pasa.seed"]
        for level in range(25):
            names = [f"node{level}a", f"node{level}b"]
            for name in names:
                self.add(name, *deps)
            deps = ["pasa." + name for name in names]
        self.assertEqual(len(self.index.list_components(available_only=True)), 51)
        self.index.set_runtime_state("pasa.seed", "OFFLINE")
        self.assertEqual(self.index.list_components(available_only=True), [])

    def test_documentary_dependency_not_bound(self):
        self.index.register_manifest(demo("doc"))
        self.add("user", "pasa.doc")
        self.assertEqual(self.status("doc"), "VALIDATED")
        self.assertEqual(self.status("user"), "READY")
        self.index.register_manifest(demo("doc", "pasa.absent"), replace=True)
        self.assertEqual(self.status("user"), "BLOCKED")

    def test_busy_does_not_hide_unavailable_ancestor(self):
        self.add("middle", "pasa.missing")
        self.add("user", "pasa.middle")
        self.index.set_runtime_state("pasa.middle", "BUSY")
        self.assertEqual(self.status("user"), "BLOCKED")
        self.add("missing")
        self.assertEqual(self.status("middle"), "BUSY")
        self.assertEqual(self.status("user"), "READY")

    def clash(self, field):
        external = demo("external")
        cap = external["capabilities"][0]
        if field == "component_id":
            external.update(component_id="aaap.files", category="AAAP")
        elif field == "capability_id":
            cap["capability_id"] = "files.search"
        else:
            cap["activation_names"] = ["search_files"]
        return external

    def check_conflict(self, field):
        self.ship(self.files)
        self.index.register_manifest(demo("healthy"))
        inbox = self.index.inbox_directory
        inbox.mkdir()
        path = inbox / "PRIVATE.json"
        raw = json.dumps(self.clash(field)).encode()
        path.write_bytes(raw)
        self.assertEqual(self.index.scan_inbox()["results"][0]["result"], "registered")
        report = self.sync()
        self.assertEqual(report["displaced"][0]["conflicts"], [field])
        for _ in range(2):
            self.index = self.fresh()
            self.assertEqual(self.sync()["displaced"], [])
            scan = self.index.scan_inbox()["results"][0]
            self.assertIn(field, scan["error"])
            self.assertEqual(path.read_bytes(), raw)
            self.assertEqual(self.status("healthy"), "VALIDATED")
            self.assertEqual(self.index.resolve_activation("search_files")["component_id"], "aaap.files")
            self.assertEqual(self.index.get_capability_contract("files.search")["component_id"], "aaap.files")
            current = self.index.get_internal_component("aaap.files")
            self.assertEqual(current["manifest"], self.files)
            self.assertEqual(current["source"], "builtin")
            self.assertEqual(current["runtime_binding"]["agent"], "files")
            self.assertEqual(len(self.index.list_components()), 2)

    def test_conflicting_id(self):
        self.check_conflict("component_id")

    def test_conflicting_capability(self):
        self.check_conflict("capability_id")

    def test_conflicting_alias(self):
        self.check_conflict("activation_name")

    def test_builtin_first_even_same_fingerprint(self):
        self.ship(self.files)
        self.sync()
        before = self.index.storage_path.read_bytes()
        for external in [self.files] + [self.clash(field) for field in ("component_id","capability_id","alias")]:
            with self.assertRaisesRegex(CapabilityIndexError, "BUILTIN_CONFLICT"):
                self.index.register_manifest(external, replace=True)
        self.assertEqual(self.index.storage_path.read_bytes(), before)

    def test_two_incompatible_builtins_leave_external(self):
        self.index.register_manifest(self.clash("activation_name"))
        before = self.index.storage_path.read_bytes()
        self.ship(self.files, "a")
        self.ship(self.clash("capability_id"), "b")
        with self.assertRaisesRegex(CapabilityIndexError, "BUILTIN_CONFLICT"):
            self.sync()
        self.assertEqual(self.index.storage_path.read_bytes(), before)
        self.assertEqual(self.index.resolve_activation("search_files")["component_id"], "pasa.external")

    def test_duplicate_builtin_id_rejected(self):
        self.ship(self.files, "a")
        self.ship(dict(self.files, version="9.0.0"), "b")
        with self.assertRaisesRegex(CapabilityIndexError, "BUILTIN_CONFLICT"):
            self.sync()
        self.assertEqual(self.index.list_components(), [])

    def test_binding_rejected_before_publication(self):
        self.index.register_manifest(self.clash("activation_name"))
        before = self.index.storage_path.read_bytes()
        self.files["capabilities"][0]["capability_id"] = "other.action"
        self.ship(self.files)
        with self.assertRaisesRegex(CapabilityIndexError, "BINDING"):
            self.sync()
        self.assertEqual(self.index.storage_path.read_bytes(), before)
        self.assertEqual(self.index.export_public_catalogue(), self.fresh().export_public_catalogue())

    def test_failed_replace_does_not_publish_candidate(self):
        self.index.register_manifest(self.clash("activation_name"))
        self.ship(self.files)
        before = self.index.storage_path.read_bytes()
        snapshot = self.index.export_public_catalogue()
        with patch("ab_intelligence.core.capability_index.os.replace", side_effect=OSError("PRIVATE")):
            with self.assertRaisesRegex(CapabilityIndexError, "IO_ERROR"):
                self.sync()
        self.assertEqual(self.index.storage_path.read_bytes(), before)
        self.assertEqual(self.index.export_public_catalogue(), snapshot)
        self.assertEqual(self.fresh().export_public_catalogue(), snapshot)
        self.assertEqual(list(self.root.glob("*.tmp")), [])
        self.sync()
        self.assertEqual(self.index.resolve_activation("search_files")["component_id"], "aaap.files")

    def test_failed_runtime_write_keeps_previous_state(self):
        self.add("base")
        with patch.object(self.index, "_save", side_effect=OSError):
            with self.assertRaises(OSError):
                self.index.set_runtime_state("pasa.base", "OFFLINE")
        self.assertEqual(self.status("base"), "READY")
        self.assertEqual(self.index.export_public_catalogue(), self.fresh().export_public_catalogue())

    def test_withdrawal_persists_and_return_restores_dependents(self):
        path = self.ship(self.files)
        self.sync()
        self.add("child", "aaap.files")
        self.add("top", "pasa.child")
        self.assertEqual(self.status("top"), "READY")
        path.unlink()
        self.assertEqual(self.sync()["withdrawn"], ["aaap.files"])
        self.index = self.fresh()
        record = self.index.get_internal_component("aaap.files")
        self.assertTrue(record["withdrawn"])
        self.assertIsNone(record["runtime_binding"])
        self.assertEqual(record["runtime_state"], "NOT_BOUND")
        self.assertEqual(self.status("top"), "BLOCKED")
        self.assertEqual(self.index.list_components(available_only=True), [])
        with self.assertRaises(CapabilityIndexError):
            self.index.set_runtime_state("aaap.files", "READY")
        before = self.index.storage_path.read_bytes()
        self.assertEqual(self.sync()["withdrawn"], [])
        self.assertEqual(self.index.storage_path.read_bytes(), before)
        self.ship(self.files)
        self.sync()
        self.index = self.fresh()
        self.assertEqual(self.status("top"), "READY")
        self.assertNotIn("withdrawn", self.index.get_internal_component("aaap.files"))

    def check_failed_inventory(self, code):
        before = self.index.storage_path.read_bytes()
        with self.assertRaisesRegex(CapabilityIndexError, code):
            self.sync()
        self.assertEqual(self.index.storage_path.read_bytes(), before)
        self.assertFalse(self.index.resolve_activation("files.search")["runtime_ready"])
        self.assertEqual(self.status("child"), "BLOCKED")
        self.assertEqual(self.status("healthy"), "READY")
        stored = self.fresh().get_internal_component("aaap.files")
        self.assertNotIn("withdrawn", stored)
        self.assertIsNotNone(stored["runtime_binding"])

    def prepare_inventory(self):
        path = self.ship(self.files)
        self.sync()
        self.add("child", "aaap.files")
        self.add("healthy")
        self.assertEqual(self.status("child"), "READY")
        return path

    def test_invalid_is_not_absent(self):
        path = self.prepare_inventory()
        for content in (b"{", b"[]", b"\xff", b'{"component_id":"aaap.files"}'):
            path.write_bytes(content)
            self.check_failed_inventory("INVALID")
        self.ship(self.files)
        self.sync()
        self.assertEqual(self.status("child"), "READY")

    def test_interrupted_inventory(self):
        path = self.prepare_inventory()

        def interrupted(_):
            yield path
            raise PermissionError("PRIVATE")

        with patch.object(Path, "iterdir", interrupted):
            self.check_failed_inventory("INVENTORY_IO_ERROR")
        self.sync()
        self.assertEqual(self.status("child"), "READY")

    def test_unreadable_manifest(self):
        self.prepare_inventory()
        with patch.object(Path, "read_text", side_effect=PermissionError("PRIVATE")):
            self.check_failed_inventory("INVENTORY_IO_ERROR")

    def test_diagnostics_only_on_stderr(self):
        self.ship(self.files)
        self.index.register_manifest(self.clash("activation_name"))
        self.index.inbox_directory.mkdir()
        (self.index.inbox_directory / "PRIVATE.json").write_text("{PRIVATE", encoding="utf-8")
        out, err = io.StringIO(), io.StringIO()
        with (patch("ab_intelligence.bootstrap.CapabilityIndex", return_value=self.index),
              patch("ab_intelligence.core.capability_index.package_files", return_value=self.folder.parent),
              redirect_stdout(out), redirect_stderr(err)):
            create_capability_index()
            self.ship(self.files).unlink()
            create_capability_index()
            self.ship({"PRIVATE": "SECRET"})
            with self.assertRaises(CapabilityIndexError):
                create_capability_index()
        self.assertEqual(out.getvalue(), "")
        for word in ("activation_name", "INVALID_INBOX_ENTRY", "retiré", "INVALID_BUILTIN"):
            self.assertIn(word, err.getvalue())
        for word in ("PRIVATE", "SECRET", str(self.root)):
            self.assertNotIn(word, err.getvalue())

    def test_duplicate_identity_in_inventory_is_not_a_withdrawal(self):
        path = self.prepare_inventory()
        raw = path.read_bytes()
        path.write_bytes(b'{"component_id":"aaap.other",' + raw[1:])
        self.check_failed_inventory("duplicate_key")

    def test_same_fingerprint_external_is_replaced_as_a_record(self):
        self.index.register_manifest(self.files)
        self.assertIsNone(self.index.get_internal_component("aaap.files")["runtime_binding"])
        self.ship(self.files)
        report = self.sync()
        self.assertEqual(len(report["displaced"]), 1)
        record = self.fresh().get_internal_component("aaap.files")
        self.assertEqual(record["source"], "builtin")
        self.assertEqual(record["runtime_binding"]["agent"], "files")
        self.assertTrue(self.index.resolve_activation("files.search")["authorization_required"])

    def test_late_binding_rejection_keeps_entire_previous_table(self):
        self.index.register_manifest(self.clash("activation_name"))
        self.ship(self.files, "a")
        system = json.loads((MANIFEST_DIR / "aaap.system.json").read_bytes())
        system["capabilities"][0]["capability_id"] = "other.action"
        self.ship(system, "z")
        previous = self.index.export_public_catalogue()
        with self.assertRaisesRegex(CapabilityIndexError, "BINDING"):
            self.sync()
        self.assertEqual(self.index.export_public_catalogue(), previous)
        self.assertEqual(self.fresh().export_public_catalogue(), previous)
