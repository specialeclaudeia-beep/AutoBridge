import unittest

from ab_intelligence.bootstrap import create_capability_index, create_coordinator
from ab_intelligence.core.contracts import AgentRequest
from ab_intelligence.ipos.analyzer import RequestAnalyzer
from ab_intelligence.ipos.planner import PlanBuilder


class RequestAnalyzerTests(unittest.TestCase):
    def setUp(self):
        self.analyzer = RequestAnalyzer()

    def test_install_request_extracts_software_version_source_and_destination(self):
        result = self.analyzer.analyze(
            r"Install Python 3.2 from python.com in C:\Users\Example\Documents\AutoBridge-Intelligence",
            request_id="REQ-1",
        )
        self.assertEqual(result["intent"], "software.install")
        self.assertEqual(result["parameters"]["software_name"], "Python")
        self.assertEqual(result["parameters"]["software_version"], "3.2")
        self.assertEqual(result["parameters"]["source_hint"], "python.com")
        self.assertEqual(result["parameters"]["destination"], r"C:\Users\Example\Documents\AutoBridge-Intelligence")
        self.assertEqual(result["missing_information"], [])

    def test_install_missing_version_is_reported_with_software_specific_key(self):
        result = self.analyzer.analyze("Installe Python dans C:\\Outils")
        keys = [item["key"] for item in result["missing_information"]]
        self.assertIn("python_version", keys)
        self.assertNotIn("destination", keys)

    def test_install_missing_destination_is_reported(self):
        result = self.analyzer.analyze("Install Python 3.2")
        keys = [item["key"] for item in result["missing_information"]]
        self.assertIn("destination", keys)

    def test_explicit_parameters_can_fill_missing_slots(self):
        result = self.analyzer.analyze(
            "Install Python",
            parameters={"version": "3.12", "destination": r"C:\\Tools"},
        )
        self.assertEqual(result["parameters"]["software_version"], "3.12")
        self.assertEqual(result["parameters"]["destination"], r"C:\\Tools")
        self.assertEqual(result["missing_information"], [])

    def test_conflicting_explicit_parameter_is_not_silently_overwritten(self):
        result = self.analyzer.analyze(
            "Install Python 3.2 in C:\\Tools",
            parameters={"version": "3.12"},
        )
        self.assertTrue(any(x["category"] == "AMBIGUOUS" for x in result["missing_information"]))

    def test_file_search_extracts_query_and_root(self):
        result = self.analyzer.analyze(r"Recherche le fichier rapport.pdf dans C:\Users\Example\Documents")
        self.assertEqual(result["intent"], "files.search")
        self.assertEqual(result["parameters"]["query"], "rapport.pdf")
        self.assertEqual(result["parameters"]["root"], r"C:\Users\Example\Documents")
        self.assertEqual(result["missing_information"], [])

    def test_file_search_reports_missing_root(self):
        result = self.analyzer.analyze("Find files named rapport.pdf")
        self.assertEqual(result["intent"], "files.search")
        self.assertIn("root", [x["key"] for x in result["missing_information"]])

    def test_unknown_intent_requires_clarification(self):
        result = self.analyzer.analyze("Fais quelque chose d'utile")
        self.assertIsNone(result["intent"])
        self.assertEqual(result["missing_information"][0]["key"], "request_intent")

    def test_empty_text_rejected(self):
        with self.assertRaises(ValueError):
            self.analyzer.analyze("  ")


class PlanBuilderTests(unittest.TestCase):
    def setUp(self):
        self.index = create_capability_index()
        self.builder = PlanBuilder(self.index)
        self.analyzer = RequestAnalyzer()

    def test_files_search_plan_resolves_aaap_and_contract_aavp(self):
        analysis = self.analyzer.analyze(r"Find files named report.pdf in C:\\Docs")
        plan = self.builder.build(analysis)
        self.assertEqual(plan["status"], "READY_FOR_REVIEW")
        self.assertEqual(plan["tasks"][0]["component"]["component_id"], "aaap.files")
        self.assertEqual(plan["tasks"][0]["resolution_status"], "RESOLVED")
        self.assertEqual(plan["tasks"][1]["type"], "VERIFICATION")
        self.assertEqual(plan["tasks"][1]["required_activation"], "aavp.contract.validate")
        self.assertEqual(plan["tasks"][1]["component"]["component_id"], "aavp.contract")
        self.assertEqual(plan["tasks"][1]["resolution_status"], "RESOLVED")
        self.assertEqual(plan["tasks"][1]["gate"], "BLOCKING")
        self.assertFalse(plan["execution_started"])

    def test_install_plan_lists_dependencies_and_missing_components(self):
        analysis = self.analyzer.analyze("Install Python 3.2 from python.com in C:\\Tools")
        plan = self.builder.build(analysis)
        self.assertEqual(plan["status"], "WAITING_FOR_CAPABILITIES")
        self.assertEqual(len(plan["tasks"]), 6)
        self.assertEqual(plan["tasks"][3]["type"], "VERIFICATION")
        self.assertEqual(plan["tasks"][3]["gate"], "BLOCKING")
        self.assertEqual(plan["tasks"][3]["required_activation"], "aavp.file_integrity")
        self.assertEqual(plan["tasks"][3]["resolution_status"], "RESOLVED")
        self.assertEqual(plan["tasks"][3]["component"]["component_id"], "aavp.file_integrity")
        self.assertEqual(plan["tasks"][3]["inputs"]["file_path"]["from_task"], "T03")
        self.assertEqual(plan["tasks"][3]["inputs"]["expected_sha256"]["from_task"], "T02")
        self.assertEqual(plan["tasks"][4]["depends_on"], ["V01"])
        self.assertTrue(plan["unresolved_tasks"])
        self.assertFalse(plan["execution_started"])

    def test_missing_information_blocks_plan_before_capability_resolution(self):
        analysis = self.analyzer.analyze("Install Python in C:\\Tools")
        plan = self.builder.build(analysis)
        self.assertEqual(plan["status"], "WAITING_FOR_INPUT")
        self.assertIn("python_version", [x["key"] for x in plan["missing_information"]])


class IPOSAgentTests(unittest.TestCase):
    def test_ipos_agent_is_registered_and_uses_deterministic_rules(self):
        coordinator = create_coordinator()
        response = coordinator.dispatch(AgentRequest(
            "ipos", "analyze_request", {"text": "Install Python 3.2 in C:\\Tools"}
        ))
        self.assertTrue(response.ok)
        self.assertEqual(response.result["analysis"]["analysis_method"], "DETERMINISTIC_RULES")
        self.assertFalse(response.result["plan"]["execution_started"])

    def test_supported_intents_are_discoverable(self):
        coordinator = create_coordinator()
        response = coordinator.dispatch(AgentRequest("ipos", "supported_intents", {}))
        self.assertTrue(response.ok)
        self.assertEqual(len(response.result["intents"]), 2)

    def test_unknown_ipos_action_is_rejected(self):
        coordinator = create_coordinator()
        response = coordinator.dispatch(AgentRequest("ipos", "execute", {}))
        self.assertFalse(response.ok)


if __name__ == "__main__":
    unittest.main()
