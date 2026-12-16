import hashlib
import tempfile
import unittest
from pathlib import Path

from ab_intelligence.agents.aavp_agent import AAVPAgent
from ab_intelligence.bootstrap import create_capability_index, create_coordinator
from ab_intelligence.core.contracts import AgentRequest


class AAVPFileIntegrityTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.file = self.root / "sample.bin"
        self.content = b"AutoBridge Intelligence AAVP test\x00\x01"
        self.file.write_bytes(self.content)
        self.agent = AAVPAgent()

    def tearDown(self):
        self.temp.cleanup()

    def test_matching_sha256_passes(self):
        result = self.agent.handle("verify_file", {
            "root": str(self.root),
            "file_path": str(self.file),
            "expected_sha256": hashlib.sha256(self.content).hexdigest(),
        })
        self.assertEqual(result["status"], "PASSED")
        self.assertEqual(result["result_code"], "SHA256_MATCH")
        self.assertEqual(result["verification_level"], "SHA256_MATCH")
        self.assertEqual(result["computed_sha256"], hashlib.sha256(self.content).hexdigest())
        self.assertTrue(result["expected_sha256_match"])

    def test_hash_mismatch_fails(self):
        result = self.agent.verify_file({
            "root": str(self.root), "file_path": str(self.file), "expected_sha256": "0" * 64
        })
        self.assertEqual(result["status"], "FAILED")
        self.assertEqual(result["result_code"], "SHA256_MISMATCH")

    def test_missing_reference_hash_is_inconclusive(self):
        result = self.agent.verify_file({"root": str(self.root), "file_path": str(self.file)})
        self.assertEqual(result["status"], "INCONCLUSIVE")
        self.assertEqual(result["result_code"], "REFERENCE_HASH_MISSING")
        self.assertTrue(result["computed_sha256"])
        self.assertFalse(result["expected_sha256_provided"])

    def test_expected_size_mismatch_fails(self):
        result = self.agent.verify_file({
            "root": str(self.root), "file_path": str(self.file), "expected_size_bytes": 1
        })
        self.assertEqual(result["status"], "FAILED")
        self.assertEqual(result["result_code"], "SIZE_MISMATCH")

    def test_missing_file_fails(self):
        result = self.agent.verify_file({
            "root": str(self.root), "file_path": str(self.root / "missing.bin")
        })
        self.assertEqual(result["status"], "FAILED")
        self.assertEqual(result["result_code"], "FILE_NOT_FOUND")

    def test_directory_is_not_accepted_as_file(self):
        result = self.agent.verify_file({"root": str(self.root), "file_path": str(self.root)})
        self.assertEqual(result["status"], "FAILED")
        self.assertEqual(result["result_code"], "NOT_REGULAR_FILE")

    def test_path_outside_authorized_root_is_rejected(self):
        outside = self.root.parent / (self.root.name + "-outside.bin")
        outside.write_bytes(b"outside")
        try:
            result = self.agent.verify_file({"root": str(self.root), "file_path": str(outside)})
            self.assertEqual(result["status"], "FAILED")
            self.assertEqual(result["result_code"], "PATH_OUTSIDE_ROOT")
        finally:
            outside.unlink(missing_ok=True)

    def test_file_over_configured_limit_is_inconclusive(self):
        result = self.agent.verify_file({
            "root": str(self.root), "file_path": str(self.file), "max_file_size_bytes": 2
        })
        self.assertEqual(result["status"], "INCONCLUSIVE")
        self.assertEqual(result["result_code"], "FILE_TOO_LARGE")

    def test_invalid_hash_is_rejected(self):
        with self.assertRaises(ValueError):
            self.agent.verify_file({
                "root": str(self.root), "file_path": str(self.file), "expected_sha256": "not-a-hash"
            })

    def test_unknown_input_is_rejected(self):
        with self.assertRaises(ValueError):
            self.agent.verify_file({
                "root": str(self.root), "file_path": str(self.file), "delete_after_check": True
            })

    def test_symlink_is_rejected_when_supported(self):
        link = self.root / "sample-link.bin"
        try:
            link.symlink_to(self.file)
        except (OSError, NotImplementedError):
            self.skipTest("Création de liens symboliques non autorisée sur cet environnement.")
        result = self.agent.verify_file({"root": str(self.root), "file_path": str(link)})
        self.assertEqual(result["status"], "FAILED")
        self.assertEqual(result["result_code"], "SYMLINK_NOT_ALLOWED")

    def test_agent_is_registered_and_bound_in_capability_index(self):
        index = create_capability_index()
        component = index.get_component_details("aavp.file_integrity")
        self.assertEqual(component["category"], "AAVP")
        self.assertEqual(component["status"], "READY")
        resolved = index.resolve_activation("aavp.file_integrity")
        self.assertEqual(resolved["component_id"], "aavp.file_integrity")

    def test_coordinator_denies_verification_without_modifying_file(self):
        coordinator = create_coordinator()
        expected = hashlib.sha256(self.content).hexdigest()
        response = coordinator.dispatch(AgentRequest("aavp", "verify_file", {
            "root": str(self.root),
            "file_path": str(self.file),
            "expected_sha256": expected,
        }))
        self.assertFalse(response.ok)
        self.assertEqual(response.error, "DENY_AUTHORIZATION_REQUIRED")
        self.assertIsNone(response.result)
        self.assertEqual(self.file.read_bytes(), self.content)
        direct = self.agent.handle("verify_file", {
            "root": str(self.root), "file_path": str(self.file), "expected_sha256": expected,
        })
        self.assertEqual(direct["status"], "PASSED")
        self.assertEqual(self.file.read_bytes(), self.content)

    def test_unknown_aavp_action_is_rejected(self):
        coordinator = create_coordinator()
        response = coordinator.dispatch(AgentRequest("aavp", "delete_file", {}))
        self.assertFalse(response.ok)


class AAVPContractValidationTests(unittest.TestCase):
    def setUp(self):
        self.index = create_capability_index()
        self.agent = AAVPAgent(self.index)

    def valid_files_search_result(self):
        return {
            "root": "C:\\Docs",
            "query": "rapport.pdf",
            "matches": [{
                "name": "rapport.pdf",
                "path": "C:\\Docs\\rapport.pdf",
                "type": "file",
            }],
            "count": 1,
        }

    def test_valid_result_matches_registered_output_contract(self):
        result = self.agent.handle("validate_contract", {
            "capability_id": "files.search",
            "result": self.valid_files_search_result(),
        })
        self.assertEqual(result["status"], "PASSED")
        self.assertEqual(result["result_code"], "CONTRACT_VALID")
        self.assertEqual(result["component_id"], "aaap.files")
        self.assertTrue(result["contract_found"])
        self.assertEqual(result["errors"], [])

    def test_missing_required_output_field_fails(self):
        result = self.agent.validate_contract({
            "capability_id": "files.search",
            "result": {"root": "C:\\Docs", "query": "rapport.pdf", "matches": []},
        })
        self.assertEqual(result["status"], "FAILED")
        self.assertEqual(result["result_code"], "CONTRACT_INVALID")
        self.assertTrue(any(error["code"] == "REQUIRED_FIELD_MISSING" for error in result["errors"]))

    def test_wrong_output_type_fails(self):
        payload = self.valid_files_search_result()
        payload["count"] = "one"
        result = self.agent.validate_contract({"capability_id": "files.search", "result": payload})
        self.assertEqual(result["status"], "FAILED")
        self.assertTrue(any(error["path"] == "$.count" and error["code"] == "TYPE_MISMATCH" for error in result["errors"]))

    def test_additional_output_field_fails_when_contract_forbids_it(self):
        payload = self.valid_files_search_result()
        payload["unexpected"] = True
        result = self.agent.validate_contract({"capability_id": "files.search", "result": payload})
        self.assertEqual(result["status"], "FAILED")
        self.assertTrue(any(error["code"] == "ADDITIONAL_PROPERTY" for error in result["errors"]))

    def test_unknown_capability_contract_is_inconclusive(self):
        result = self.agent.validate_contract({
            "capability_id": "unknown.capability",
            "result": {"anything": True},
        })
        self.assertEqual(result["status"], "INCONCLUSIVE")
        self.assertEqual(result["result_code"], "CONTRACT_NOT_FOUND")
        self.assertFalse(result["contract_found"])

    def test_unsupported_schema_keyword_returns_inconclusive(self):
        custom_manifest = {
            "manifest_version": "1.0",
            "component_id": "pasa.pattern_demo",
            "name": "Pattern Demo",
            "category": "PASA",
            "version": "1.0.0",
            "description": "Composant de test pour un mot-clé de schéma non pris en charge.",
            "capabilities": [{
                "capability_id": "demo.pattern_output",
                "activation_names": ["demo.pattern_output"],
                "description": "Produit un objet de test.",
                "inputs": {"type": "object", "properties": {}, "additionalProperties": False},
                "outputs": {
                    "type": "object",
                    "properties": {"name": {"type": "string", "pattern": "^(a+)+$"}},
                    "required": ["name"],
                    "additionalProperties": False,
                },
                "required_permissions": [],
            }],
            "dependencies": [],
            "limitations": [],
            "tags": ["test"],
        }
        self.index.register_manifest(custom_manifest)
        result = self.agent.validate_contract({
            "capability_id": "demo.pattern_output",
            "result": {"name": "aaaa"},
        })
        self.assertEqual(result["status"], "INCONCLUSIVE")
        self.assertEqual(result["result_code"], "SCHEMA_UNSUPPORTED")

    def test_contract_action_is_available_through_coordinator(self):
        coordinator = create_coordinator()
        response = coordinator.dispatch(AgentRequest("aavp", "validate_contract", {
            "capability_id": "files.search",
            "result": self.valid_files_search_result(),
        }))
        self.assertTrue(response.ok, response.error)
        self.assertEqual(response.result["status"], "PASSED")

    def test_contract_validator_checks_actual_files_agent_result(self):
        from ab_intelligence.agents.files_agent import FilesAgent

        with tempfile.TemporaryDirectory() as folder:
            Path(folder, "rapport.pdf").write_bytes(b"test")
            files_result = FilesAgent().handle("search", {"root": folder, "query": "rapport.pdf"})
            checked = self.agent.validate_contract({
                "capability_id": "files.search",
                "result": files_result,
            })
        self.assertEqual(checked["status"], "PASSED")
        self.assertEqual(checked["component_id"], "aaap.files")

    def test_contract_action_rejects_caller_supplied_schema(self):
        with self.assertRaises(ValueError):
            self.agent.validate_contract({
                "capability_id": "files.search",
                "result": self.valid_files_search_result(),
                "schema": {"type": "object"},
            })


if __name__ == "__main__":
    unittest.main()
