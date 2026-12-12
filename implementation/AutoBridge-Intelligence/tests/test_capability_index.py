import copy
import json
import tempfile
import unittest
from pathlib import Path

from ab_intelligence.agents.catalog_agent import CatalogAgent
from ab_intelligence.core.capability_index import CapabilityIndex, CapabilityIndexError
from ab_intelligence.core.component_manifest import load_component_manifest

ROOT = Path(__file__).resolve().parents[1]
MANIFEST_DIR = ROOT / "src" / "ab_intelligence" / "manifests"


def sample_manifest():
    manifest = load_component_manifest(MANIFEST_DIR / "aaap.files.json")
    manifest = copy.deepcopy(manifest)
    manifest["component_id"] = "pasa.demo_vision"
    manifest["category"] = "PASA"
    manifest["name"] = "Demo Vision"
    manifest["capabilities"][0]["capability_id"] = "vision.demo.classify"
    manifest["capabilities"][0]["activation_names"] = ["vision.demo.classify", "classify_demo_image"]
    manifest["capabilities"][0]["description"] = "Classifie une image de démonstration."
    manifest["dependencies"] = []
    return manifest


class CapabilityIndexTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        base = Path(self.temp.name)
        self.index = CapabilityIndex(
            storage_path=base / "index" / "capability-index.json",
            inbox_directory=base / "inbox",
        )

    def tearDown(self):
        self.temp.cleanup()

    def test_builtin_manifests_are_registered_and_bound(self):
        result = self.index.sync_builtin_manifests()
        self.assertEqual(result["count"], 4)
        components = self.index.list_components()
        self.assertEqual(len(components), 4)
        self.assertTrue(all(item["status"] == "READY" for item in components))
        self.assertTrue(all(item["runtime_ready"] for item in components))
        self.assertIn("aavp.file_integrity", {item["component_id"] for item in components})
        self.assertIn("aavp.contract", {item["component_id"] for item in components})

    def test_external_manifest_is_validated_but_not_ready(self):
        result = self.index.register_manifest(sample_manifest())
        self.assertEqual(result["result"], "registered")
        component = self.index.get_component_details("pasa.demo_vision")
        self.assertEqual(component["status"], "VALIDATED")
        self.assertFalse(component["runtime_ready"])
        self.assertTrue(component["authorization_required"])

    def test_duplicate_activation_names_across_components_are_rejected(self):
        self.index.sync_builtin_manifests()
        manifest = sample_manifest()
        manifest["capabilities"][0]["activation_names"] = ["files.search"]
        with self.assertRaises(CapabilityIndexError):
            self.index.register_manifest(manifest)

    def test_duplicate_component_with_changed_manifest_requires_explicit_update(self):
        manifest = sample_manifest()
        self.index.register_manifest(manifest)
        changed = copy.deepcopy(manifest)
        changed["description"] = "Description mise à jour."
        with self.assertRaises(CapabilityIndexError):
            self.index.register_manifest(changed)
        result = self.index.register_manifest(changed, replace=True)
        self.assertEqual(result["result"], "updated")

    def test_same_manifest_registration_is_idempotent(self):
        manifest = sample_manifest()
        self.index.register_manifest(manifest)
        revision = self.index.status_summary()["revision"]
        result = self.index.register_manifest(manifest)
        self.assertEqual(result["result"], "unchanged")
        self.assertEqual(self.index.status_summary()["revision"], revision)

    def test_capability_search_uses_names_and_descriptions(self):
        self.index.sync_builtin_manifests()
        matches = self.index.search_capabilities("search files")
        self.assertEqual(len(matches), 1)
        self.assertEqual(matches[0]["component_id"], "aaap.files")

    def test_activation_resolution_returns_public_details(self):
        self.index.sync_builtin_manifests()
        result = self.index.resolve_activation("files.search")
        self.assertEqual(result["component_id"], "aaap.files")
        self.assertEqual(result["matched_capability"]["capability_id"], "files.search")
        self.assertNotIn("runtime_binding", result)

    def test_inbox_is_scanned_automatically_and_persisted(self):
        self.index.inbox_directory.mkdir(parents=True)
        manifest_path = self.index.inbox_directory / "pasa.demo.json"
        manifest_path.write_text(json.dumps(sample_manifest()), encoding="utf-8")
        scan = self.index.scan_inbox()
        self.assertEqual(scan["scanned"], 1)
        self.assertEqual(self.index.get_component_details("pasa.demo_vision")["status"], "VALIDATED")
        restored = CapabilityIndex(
            storage_path=self.index.storage_path,
            inbox_directory=self.index.inbox_directory,
        )
        self.assertEqual(len(restored.list_components()), 1)

    def test_invalid_inbox_manifest_is_reported_not_executed(self):
        self.index.inbox_directory.mkdir(parents=True)
        (self.index.inbox_directory / "bad.json").write_text("{nope", encoding="utf-8")
        result = self.index.scan_inbox()
        self.assertEqual(result["results"][0]["result"], "error")
        self.assertEqual(self.index.list_components(), [])

    def test_runtime_state_cannot_be_set_without_trusted_binding(self):
        self.index.register_manifest(sample_manifest())
        with self.assertRaises(CapabilityIndexError):
            self.index.set_runtime_state("pasa.demo_vision", "READY")

    def test_catalog_agent_is_read_only(self):
        self.index.sync_builtin_manifests()
        agent = CatalogAgent(self.index)
        result = agent.handle("list_components", {})
        self.assertEqual(len(result["components"]), 4)
        public_status = agent.handle("index_status", {})
        self.assertNotIn("storage_path", public_status)
        self.assertNotIn("inbox_directory", public_status)
        with self.assertRaises(ValueError):
            agent.handle("register_component", {"manifest": sample_manifest()})

    def test_public_catalogue_does_not_expose_internal_runtime_binding_or_paths(self):
        self.index.sync_builtin_manifests()
        catalogue = self.index.export_public_catalogue()
        serialized = json.dumps(catalogue)
        self.assertNotIn("runtime_binding", serialized)
        self.assertNotIn(str(self.index.storage_path), serialized)

    def test_missing_dependency_blocks_runtime_availability(self):
        manifest = sample_manifest()
        manifest["dependencies"] = ["aaap.missing"]
        trusted = {
            "adapter": "coordinator",
            "agent": "demo",
            "actions": {"vision.demo.classify": "classify"},
        }
        self.index.register_manifest(manifest, runtime_binding=trusted)
        component = self.index.get_component_details("pasa.demo_vision")
        self.assertEqual(component["status"], "BLOCKED")
        self.assertFalse(component["runtime_ready"])
        self.assertTrue(component["authorization_required"])


if __name__ == "__main__":
    unittest.main()
