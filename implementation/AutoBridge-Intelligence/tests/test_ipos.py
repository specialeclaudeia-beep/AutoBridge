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



    def test_install_extracts_mult_word_software_name(self):
        result = self.analyzer.analyze(
            r"Install Microsoft Visual C++ Redistributable 14.38 in C:\Tools"
        )
        self.assertEqual(result["parameters"]["software_name"], "Microsoft Visual C++ Redistributable")
        self.assertEqual(result["parameters"]["software_version"], "14.38")

    def test_integer_suffix_of_multi_word_product_is_not_guessed_as_version(self):
        result = self.analyzer.analyze(r"Install Visual Studio 2022 in C:\Tools")
        self.assertEqual(result["parameters"]["software_name"], "Visual Studio 2022")
        self.assertIsNone(result["parameters"]["software_version"])
        self.assertIn("visual_studio_2022_version", [x["key"] for x in result["missing_information"]])

    def test_explicit_version_marker_allows_integer_version_for_multi_word_product(self):
        result = self.analyzer.analyze(r"Install Visual Studio 2022 version 17 in C:\Tools")
        self.assertEqual(result["parameters"]["software_name"], "Visual Studio 2022")
        self.assertEqual(result["parameters"]["software_version"], "17")

    def test_install_preserves_quoted_name_and_path_with_spaces(self):
        result = self.analyzer.analyze(
            'Install "Visual Studio Code" 1.90 in "C:\\Program Files\\Tools"'
        )
        self.assertEqual(result["parameters"]["software_name"], "Visual Studio Code")
        self.assertEqual(result["parameters"]["destination"], r"C:\Program Files\Tools")

    def test_install_extracts_source_and_destination_in_either_order(self):
        requests = [
            (r"Installe Python 3.12 depuis python.org dans C:\Tools", "python.org", r"C:\Tools"),
            (r"Installe Python 3.12 dans C:\Tools depuis python.org", "python.org", r"C:\Tools"),
        ]
        for text, expected_source, expected_destination in requests:
            with self.subTest(text=text):
                result = self.analyzer.analyze(text)
                self.assertEqual(result["parameters"]["source_hint"], expected_source)
                self.assertEqual(result["parameters"]["destination"], expected_destination)
                self.assertEqual(result["missing_information"], [])

    def test_source_after_windows_destination_is_recognized_when_unambiguous(self):
        result = self.analyzer.analyze(
            r"Install Python 3.12 in C:\Tools from python.org"
        )
        self.assertEqual(result["intent"], "software.install")
        self.assertEqual(result["parameters"]["destination"], r"C:\Tools")
        self.assertEqual(result["parameters"]["source_hint"], "python.org")
        self.assertEqual(result["missing_information"], [])

    def test_forward_slash_segment_inside_windows_destination_requires_clarification(self):
        request = "Install Python 3.12 in C:/Folder from archive/release"
        analysis = self.analyzer.analyze(request)
        self.assertIsNone(analysis["intent"])
        self.assertIsNone(analysis["goal"])
        ambiguity = analysis["missing_information"][0]
        self.assertEqual(ambiguity["key"], "destination")
        self.assertEqual(ambiguity["category"], "AMBIGUOUS")
        self.assertNotIn("destination", analysis["parameters"])
        self.assertNotIn("source_hint", analysis["parameters"])

        plan = PlanBuilder(create_capability_index()).build(analysis)
        self.assertEqual(plan["tasks"], [])
        self.assertFalse(plan["execution_started"])

    def test_explicit_https_source_after_slash_windows_destination_remains_recognized(self):
        result = self.analyzer.analyze(
            "Install Python 3.12 in C:/Tools from https://python.org/downloads"
        )
        self.assertEqual(result["intent"], "software.install")
        self.assertEqual(result["parameters"]["destination"], "C:/Tools")
        self.assertEqual(result["parameters"]["source_hint"], "https://python.org/downloads")
        self.assertEqual(result["missing_information"], [])

    def test_from_segment_inside_windows_destination_requires_clarification(self):
        request = r"Install Python 3.12 in C:\Folder from archive\release"
        analysis = self.analyzer.analyze(request)
        self.assertIsNone(analysis["intent"])
        self.assertEqual(analysis["goal"], None)
        ambiguity = analysis["missing_information"][0]
        self.assertEqual(ambiguity["key"], "destination")
        self.assertEqual(ambiguity["category"], "AMBIGUOUS")
        self.assertIn("chemin Windows", ambiguity["reason"])
        self.assertNotIn("destination", analysis["parameters"])
        self.assertNotIn("source_hint", analysis["parameters"])

        plan = PlanBuilder(create_capability_index()).build(analysis)
        self.assertEqual(plan["tasks"], [])
        self.assertFalse(plan["execution_started"])

    def test_file_search_preserves_quoted_markers_inside_query_and_root(self):
        result = self.analyzer.analyze(
            'Find files named "report in folder.pdf" in "C:\\Program Files\\Tools"'
        )
        self.assertEqual(result["parameters"]["query"], "report in folder.pdf")
        self.assertEqual(result["parameters"]["root"], r"C:\Program Files\Tools")

    def test_action_words_inside_quoted_values_do_not_create_extra_intents(self):
        result = self.analyzer.analyze(
            'Find files named "install files.pdf" in "C:\\Docs"'
        )
        self.assertEqual(result["intent"], "files.search")
        self.assertEqual(result["parameters"]["query"], "install files.pdf")

    def test_multiple_objectives_require_clarification_and_create_no_tasks(self):
        requests = [
            r"Install Python 3.12 in C:\Tools and find files named report.pdf in C:\Docs",
            r"Find files named a.txt in C:\A and find files named b.txt in C:\B",
            "Install Python and install Git",
        ]
        builder = PlanBuilder(create_capability_index())
        for text in requests:
            with self.subTest(text=text):
                analysis = self.analyzer.analyze(text)
                self.assertIsNone(analysis["intent"])
                self.assertEqual(analysis["missing_information"][0]["category"], "AMBIGUOUS")
                plan = builder.build(analysis)
                self.assertEqual(plan["tasks"], [])
                self.assertFalse(plan["execution_started"])

    def test_unclosed_quote_requires_clarification(self):
        result = self.analyzer.analyze('Find files named "report.pdf in C:\\Docs')
        self.assertIsNone(result["intent"])
        self.assertEqual(result["missing_information"][0]["key"], "request_text")

    def test_single_quoted_values_are_preserved(self):
        result = self.analyzer.analyze(
            "Find files named 'report in folder.pdf' in 'C:\\Program Files\\Tools'"
        )
        self.assertEqual(result["parameters"]["query"], "report in folder.pdf")
        self.assertEqual(result["parameters"]["root"], r"C:\Program Files\Tools")

    def test_quoted_destination_preserves_trailing_backslash_with_double_quotes(self):
        request = 'Install Python 3.12 in "C:\\Tools\\"'
        result = self.analyzer.analyze(request)
        self.assertEqual(result["parameters"]["destination"], "C:\\Tools\\")

    def test_quoted_destination_preserves_trailing_backslash_with_single_quotes(self):
        request = "Install Python 3.12 in 'C:\\Tools\\'"
        result = self.analyzer.analyze(request)
        self.assertEqual(result["parameters"]["destination"], "C:\\Tools\\")

    def test_unterminated_quoted_path_remains_ambiguous(self):
        result = self.analyzer.analyze('Install Python 3.12 in "C:\\Tools\\')
        self.assertIsNone(result["intent"])
        self.assertEqual(result["missing_information"][0]["key"], "request_text")

    def test_unquoted_destination_path_keeps_in_segment_as_path_content(self):
        request = r"Install Python 3.12 in C:\Folder\in progress\release"
        result = self.analyzer.analyze(request)
        self.assertEqual(result["parameters"]["destination"], r"C:\Folder\in progress\release")
        self.assertEqual(result["missing_information"], [])

    def test_unquoted_destination_path_keeps_to_segment_as_path_content(self):
        request = r"Install Python 3.12 in C:\Folder\to archive\release"
        result = self.analyzer.analyze(request)
        self.assertEqual(result["parameters"]["destination"], r"C:\Folder\to archive\release")
        self.assertEqual(result["missing_information"], [])

    def test_quoted_destination_path_keeps_in_and_to_segments(self):
        requests = [
            ('Install Python 3.12 in "C:\\Folder\\in progress\\release"', r"C:\Folder\in progress\release"),
            ('Install Python 3.12 in "C:\\Folder\\to archive\\release"', r"C:\Folder\to archive\release"),
        ]
        for request, expected in requests:
            with self.subTest(request=request):
                result = self.analyzer.analyze(request)
                self.assertEqual(result["parameters"]["destination"], expected)
                self.assertEqual(result["missing_information"], [])

    def test_multi_objective_request_rejects_invalid_explicit_parameters(self):
        request = (
            r"Install Python 3.12 in C:\Tools and "
            r"find files named report.pdf in C:\Docs"
        )
        invalid_parameters = [
            {"unexpected": "value"},
            {"version": 3.12},
            {"version": None},
            {"version": ""},
            {"version": "   "},
        ]
        for parameters in invalid_parameters:
            with self.subTest(parameters=parameters):
                with self.assertRaises(ValueError):
                    self.analyzer.analyze(request, parameters=parameters)

    def test_multi_objective_request_keeps_valid_parameters_unbound(self):
        request = (
            r"Install Python 3.12 in C:\Tools and "
            r"find files named report.pdf in C:\Docs"
        )
        parameters = {"version": "3.13", "directory": r"C:\Other"}
        analysis = self.analyzer.analyze(request, parameters=parameters)
        self.assertIsNone(analysis["intent"])
        self.assertEqual(analysis["parameters"], parameters)
        self.assertEqual(analysis["missing_information"][0]["category"], "AMBIGUOUS")
        plan = PlanBuilder(create_capability_index()).build(analysis)
        self.assertEqual(plan["tasks"], [])
        self.assertFalse(plan["execution_started"])

    def test_unknown_wrong_typed_and_empty_parameters_are_rejected(self):
        invalid_parameters = [
            {"unexpected": "value"},
            {"version": 3.12},
            {"version": None},
            {"version": "   "},
        ]
        for parameters in invalid_parameters:
            with self.subTest(parameters=parameters):
                with self.assertRaises(ValueError):
                    self.analyzer.analyze("Install Python", parameters=parameters)

    def test_alias_conflicts_are_reported_independently_of_mapping_order(self):
        first = self.analyzer.analyze(
            r"Install Python in C:\Tools",
            parameters={"version": "3.12", "software_version": "3.13"},
        )
        second = self.analyzer.analyze(
            r"Install Python in C:\Tools",
            parameters={"software_version": "3.13", "version": "3.12"},
        )
        first_conflict = next(x for x in first["missing_information"] if x["key"] == "software_version")
        second_conflict = next(x for x in second["missing_information"] if x["key"] == "software_version")
        self.assertEqual(first_conflict, second_conflict)
        self.assertEqual(first_conflict["candidates"], ["3.12", "3.13"])

    def test_text_parameter_conflict_does_not_overwrite_extracted_value(self):
        result = self.analyzer.analyze(
            r"Install Python 3.2 in C:\Tools",
            parameters={"version": "3.12"},
        )
        self.assertEqual(result["parameters"]["software_version"], "3.2")
        conflict = next(x for x in result["missing_information"] if x["key"] == "software_version")
        self.assertEqual(conflict["category"], "AMBIGUOUS")
        self.assertEqual(conflict["candidates"], ["3.2", "3.12"])

    def test_repeated_analysis_is_functionally_deterministic(self):
        text = r"Install Visual Studio Code 1.90 in C:\Tools"
        first = self.analyzer.analyze(text)
        second = self.analyzer.analyze(text)
        self.assertEqual(first, second)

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



    def test_install_plan_propagates_official_source_policy(self):
        analysis = self.analyzer.analyze(
            r"Install Python 3.12 from python.org in C:\Tools"
        )
        plan = self.builder.build(analysis)
        self.assertEqual(
            plan["tasks"][0]["inputs"]["source_policy"],
            "OFFICIAL_SOURCE_ONLY",
        )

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
