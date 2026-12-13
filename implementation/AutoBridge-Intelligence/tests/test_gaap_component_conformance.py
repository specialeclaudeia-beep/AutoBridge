import hashlib
import tempfile
import unittest
from pathlib import Path

from ab_intelligence.agents.aavp_agent import AAVPAgent
from ab_intelligence.agents.files_agent import FilesAgent
from ab_intelligence.agents.system_agent import SystemAgent
from ab_intelligence.core.capability_index import CapabilityIndex


class GAAPBuiltinInputConformanceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.index = CapabilityIndex(
            storage_path=self.root / "index" / "capability-index.json",
            inbox_directory=self.root / "inbox",
        )
        self.index.sync_builtin_manifests()
        self.aavp = AAVPAgent(self.index)

    def tearDown(self):
        self.temp.cleanup()

    def test_files_search_rejects_fields_not_declared_by_manifest(self):
        with self.assertRaisesRegex(ValueError, "Paramètres inconnus"):
            FilesAgent().handle("search", {
                "root": str(self.root),
                "query": "sample",
                "recursive": True,
            })

    def test_files_search_rejects_non_object_input(self):
        with self.assertRaisesRegex(ValueError, "doivent être un objet"):
            FilesAgent().handle("search", None)

    def test_system_info_rejects_fields_not_declared_by_manifest(self):
        with self.assertRaisesRegex(ValueError, "Aucun paramètre n'est accepté"):
            SystemAgent().handle("info", {"detail": "extended"})

    def test_system_list_actions_rejects_fields_not_declared_by_manifest(self):
        with self.assertRaisesRegex(ValueError, "Aucun paramètre n'est accepté"):
            SystemAgent().handle("list_agents", {"include_internal": True})

    def test_system_rejects_non_object_input(self):
        with self.assertRaisesRegex(ValueError, "doivent être un objet"):
            SystemAgent().handle("info", None)

    def test_aavp_validate_contract_rejects_non_object_input(self):
        for invalid in (None, [], "invalid"):
            with self.subTest(value=invalid):
                with self.assertRaisesRegex(ValueError, "doivent être un objet"):
                    self.aavp.handle("validate_contract", invalid)

    def test_aavp_verify_file_rejects_non_object_input(self):
        for invalid in (None, [], "invalid"):
            with self.subTest(value=invalid):
                with self.assertRaisesRegex(ValueError, "doivent être un objet"):
                    self.aavp.handle("verify_file", invalid)


class GAAPBuiltinOutputConformanceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.index = CapabilityIndex(
            storage_path=self.root / "index" / "capability-index.json",
            inbox_directory=self.root / "inbox",
        )
        self.index.sync_builtin_manifests()
        self.aavp = AAVPAgent(self.index)

    def tearDown(self):
        self.temp.cleanup()

    def test_malformed_numeric_schema_bounds_are_inconclusive(self):
        malformed_manifests = [
            ("pasa.bad_string_bound", {"minimum": "not-a-number"}),
            ("pasa.bad_boolean_bound", {"maximum": True}),
            ("pasa.bad_range", {"minimum": 10, "maximum": 1}),
        ]
        for component_id, bounds in malformed_manifests:
            capability_id = component_id + ".validate"
            activation_name = capability_id
            manifest = {
                "manifest_version": "1.0",
                "component_id": component_id,
                "name": "Malformed Numeric Bound Test",
                "category": "PASA",
                "version": "1.0.0",
                "description": "Manifest de test pour bornes numériques invalides.",
                "capabilities": [{
                    "capability_id": capability_id,
                    "activation_names": [activation_name],
                    "description": "Capacité utilisée pour tester un schéma invalide.",
                    "inputs": {
                        "type": "object",
                        "properties": {},
                        "additionalProperties": False,
                    },
                    "outputs": {
                        "type": "object",
                        "properties": {
                            "value": {"type": "number", **bounds},
                        },
                        "required": ["value"],
                        "additionalProperties": False,
                    },
                    "required_permissions": [],
                }],
                "dependencies": [],
                "limitations": ["Composant de test uniquement."],
                "tags": ["test"],
            }
            self.index.register_manifest(manifest)
            with self.subTest(component_id=component_id):
                checked = self.aavp.validate_contract({
                    "capability_id": capability_id,
                    "result": {"value": 2},
                })
                self.assertEqual(checked["status"], "INCONCLUSIVE")
                self.assertEqual(checked["result_code"], "SCHEMA_UNSUPPORTED")
                self.assertFalse(checked["valid"])

    def test_all_builtin_capability_outputs_match_their_registered_contracts(self):
        sample_file = self.root / "sample-report.txt"
        payload = b"DARA GAAP contract conformance test\n"
        sample_file.write_bytes(payload)

        files_result = FilesAgent().handle("search", {
            "root": str(self.root),
            "query": "sample-report",
            "limit": 10,
        })
        system_info_result = SystemAgent().handle("info", {})
        system_actions_result = SystemAgent().handle("list_agents", {})
        file_integrity_result = self.aavp.handle("verify_file", {
            "root": str(self.root),
            "file_path": str(sample_file),
            "expected_sha256": hashlib.sha256(payload).hexdigest(),
        })
        contract_validation_result = self.aavp.handle("validate_contract", {
            "capability_id": "files.search",
            "result": files_result,
        })

        results_by_capability = {
            "files.search": files_result,
            "system.info": system_info_result,
            "system.list_actions": system_actions_result,
            "aavp.file_integrity": file_integrity_result,
            "aavp.contract.validate": contract_validation_result,
        }

        for capability_id, actual_result in results_by_capability.items():
            with self.subTest(capability_id=capability_id):
                checked = self.aavp.validate_contract({
                    "capability_id": capability_id,
                    "result": actual_result,
                })
                self.assertEqual(
                    checked["status"],
                    "PASSED",
                    msg=f"{capability_id}: {checked['result_code']} {checked['errors']}",
                )
                self.assertEqual(checked["result_code"], "CONTRACT_VALID")

    def _register_output_schema(self, component_id, outputs):
        capability_id = component_id + ".validate"
        manifest = {
            "manifest_version": "1.0",
            "component_id": component_id,
            "name": "Nested Schema Validation Test",
            "category": "PASA",
            "version": "1.0.0",
            "description": "Manifeste de test pour la validation récursive des schémas.",
            "capabilities": [{
                "capability_id": capability_id,
                "activation_names": [capability_id],
                "description": "Capacité utilisée uniquement pour tester AAVP.",
                "inputs": {
                    "type": "object",
                    "properties": {},
                    "additionalProperties": False,
                },
                "outputs": outputs,
                "required_permissions": [],
            }],
            "dependencies": [],
            "limitations": ["Composant de test uniquement."],
            "tags": ["test"],
        }
        self.index.register_manifest(manifest)
        return capability_id

    def test_invalid_array_item_schema_is_inconclusive_even_for_empty_array(self):
        capability_id = self._register_output_schema(
            "pasa.empty_array_bad_item_schema",
            {
                "type": "object",
                "properties": {
                    "entries": {
                        "type": "array",
                        "items": {"type": ["made_up_type"]},
                    },
                },
                "required": ["entries"],
                "additionalProperties": False,
            },
        )

        checked = self.aavp.validate_contract({
            "capability_id": capability_id,
            "result": {"entries": []},
        })

        self.assertEqual(checked["status"], "INCONCLUSIVE")
        self.assertEqual(checked["result_code"], "SCHEMA_UNSUPPORTED")
        self.assertFalse(checked["valid"])
        self.assertTrue(any(
            error["code"] == "UNSUPPORTED_SCHEMA_TYPE"
            for error in checked["errors"]
        ))

    def test_invalid_optional_nested_schema_is_inconclusive_when_field_is_absent(self):
        capability_id = self._register_output_schema(
            "pasa.absent_optional_bad_schema",
            {
                "type": "object",
                "properties": {
                    "metadata": {
                        "type": "object",
                        "properties": {
                            "revision": {"type": "integer", "minimum": "not-a-number"},
                        },
                        "additionalProperties": False,
                    },
                },
                "required": [],
                "additionalProperties": False,
            },
        )

        checked = self.aavp.validate_contract({
            "capability_id": capability_id,
            "result": {},
        })

        self.assertEqual(checked["status"], "INCONCLUSIVE")
        self.assertEqual(checked["result_code"], "SCHEMA_UNSUPPORTED")
        self.assertFalse(checked["valid"])
        self.assertTrue(any(
            error["code"] == "INVALID_SCHEMA_BOUND"
            for error in checked["errors"]
        ))

    def test_nested_required_reference_is_checked_even_when_array_is_empty(self):
        capability_id = self._register_output_schema(
            "pasa.empty_array_bad_required",
            {
                "type": "object",
                "properties": {
                    "entries": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {"name": {"type": "string"}},
                            "required": ["missing_name"],
                            "additionalProperties": False,
                        },
                    },
                },
                "required": ["entries"],
                "additionalProperties": False,
            },
        )

        checked = self.aavp.validate_contract({
            "capability_id": capability_id,
            "result": {"entries": []},
        })

        self.assertEqual(checked["status"], "INCONCLUSIVE")
        self.assertEqual(checked["result_code"], "SCHEMA_UNSUPPORTED")
        self.assertFalse(checked["valid"])
        self.assertTrue(any(
            error["code"] == "UNKNOWN_SCHEMA_REQUIRED"
            for error in checked["errors"]
        ))

    def test_valid_nested_array_schema_checks_each_item(self):
        capability_id = self._register_output_schema(
            "pasa.valid_nested_array_schema",
            {
                "type": "object",
                "properties": {
                    "entries": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {"name": {"type": "string"}},
                            "required": ["name"],
                            "additionalProperties": False,
                        },
                    },
                },
                "required": ["entries"],
                "additionalProperties": False,
            },
        )

        valid = self.aavp.validate_contract({
            "capability_id": capability_id,
            "result": {"entries": [{"name": "entry"}]},
        })
        invalid = self.aavp.validate_contract({
            "capability_id": capability_id,
            "result": {"entries": [{"name": 42}]},
        })

        self.assertEqual(valid["status"], "PASSED")
        self.assertEqual(valid["result_code"], "CONTRACT_VALID")
        self.assertEqual(invalid["status"], "FAILED")
        self.assertEqual(invalid["result_code"], "CONTRACT_INVALID")



    def test_files_search_contract_validates_match_items_and_empty_results(self):
        valid_match = {
            "name": "report.pdf",
            "path": str(self.root / "report.pdf"),
            "type": "file",
        }
        cases = [
            {"root": str(self.root), "query": "report", "matches": [valid_match], "count": 1},
            {"root": str(self.root), "query": "missing", "matches": [], "count": 0},
        ]

        for result in cases:
            with self.subTest(matches=result["matches"]):
                checked = self.aavp.validate_contract({
                    "capability_id": "files.search",
                    "result": result,
                })
                self.assertEqual(checked["status"], "PASSED")
                self.assertEqual(checked["result_code"], "CONTRACT_VALID")
                self.assertTrue(checked["valid"])

    def test_files_search_contract_rejects_malformed_match_items(self):
        valid_base = {
            "name": "report.pdf",
            "path": str(self.root / "report.pdf"),
            "type": "file",
        }
        malformed_matches = [
            {"name": "report.pdf", "path": str(self.root / "report.pdf")},
            {**valid_base, "type": 42},
            {**valid_base, "unexpected": True},
        ]

        for match in malformed_matches:
            result = {
                "root": str(self.root),
                "query": "report",
                "matches": [match],
                "count": 1,
            }
            with self.subTest(match=match):
                checked = self.aavp.validate_contract({
                    "capability_id": "files.search",
                    "result": result,
                })
                self.assertEqual(checked["status"], "FAILED")
                self.assertEqual(checked["result_code"], "CONTRACT_INVALID")
                self.assertFalse(checked["valid"])
                self.assertTrue(any(
                    error["path"].startswith("$.matches[0]")
                    for error in checked["errors"]
                ))

if __name__ == "__main__":
    unittest.main()
