import json
import copy
import tempfile
import unittest
from pathlib import Path

from ab_intelligence.core.component_manifest import (
    ManifestValidationError,
    load_component_manifest,
    validate_component_manifest,
)

ROOT = Path(__file__).resolve().parents[1]
MANIFEST_DIR = ROOT / "src" / "ab_intelligence" / "manifests"


class ComponentManifestTests(unittest.TestCase):
    def test_existing_system_manifest_is_valid(self):
        manifest = load_component_manifest(MANIFEST_DIR / "aaap.system.json")
        self.assertEqual(manifest["category"], "AAAP")
        self.assertEqual(manifest["component_id"], "aaap.system")

    def test_existing_files_manifest_is_valid(self):
        manifest = load_component_manifest(MANIFEST_DIR / "aaap.files.json")
        self.assertEqual(manifest["capabilities"][0]["capability_id"], "files.search")

    def test_all_component_categories_are_supported(self):
        original = load_component_manifest(MANIFEST_DIR / "aaap.files.json")
        categories = {
            "AAAP": "aaap.example",
            "PASA": "pasa.example",
            "AAVP": "aavp.example",
            "AI_AGENT": "ai_agent.example",
        }
        for category, component_id in categories.items():
            with self.subTest(category=category):
                manifest = copy.deepcopy(original)
                manifest["category"] = category
                manifest["component_id"] = component_id
                self.assertEqual(validate_component_manifest(manifest)["category"], category)

    def test_category_prefix_must_match(self):
        manifest = load_component_manifest(MANIFEST_DIR / "aaap.files.json")
        manifest["category"] = "PASA"
        with self.assertRaises(ManifestValidationError):
            validate_component_manifest(manifest)

    def test_duplicate_activation_names_are_rejected(self):
        manifest = load_component_manifest(MANIFEST_DIR / "aaap.files.json")
        manifest["capabilities"].append(dict(manifest["capabilities"][0]))
        manifest["capabilities"][1]["capability_id"] = "files.search_again"
        with self.assertRaises(ManifestValidationError):
            validate_component_manifest(manifest)

    def test_required_input_must_exist_in_properties(self):
        manifest = load_component_manifest(MANIFEST_DIR / "aaap.files.json")
        manifest["capabilities"][0]["inputs"]["required"].append("missing")
        with self.assertRaises(ManifestValidationError):
            validate_component_manifest(manifest)

    def test_unknown_fields_are_rejected(self):
        manifest = load_component_manifest(MANIFEST_DIR / "aaap.files.json")
        manifest["is_trusted"] = True
        with self.assertRaises(ManifestValidationError):
            validate_component_manifest(manifest)

    def test_invalid_json_file_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "broken.json"
            path.write_text("{not-json", encoding="utf-8")
            with self.assertRaises(ManifestValidationError):
                load_component_manifest(path)


if __name__ == "__main__":
    unittest.main()
