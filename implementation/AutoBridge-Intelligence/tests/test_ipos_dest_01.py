"""DEST-01 — la destination (ou la source) ne doit pas avaler la fin de phrase.

PROPOSAL — NOT APPROVED (prototype Claude, relecture indépendante requise).
"""
import unittest

from ab_intelligence.ipos.analyzer import RequestAnalyzer


class DestinationTrailingClauseTests(unittest.TestCase):
    def setUp(self):
        self.analyzer = RequestAnalyzer()

    def _clause(self, text):
        result = self.analyzer.analyze(text)
        self.assertIsNone(result["intent"], text)
        keys = [item["key"] for item in result["missing_information"]]
        self.assertIn("request_constraint", keys, text)
        return result

    def test_politeness_and_punctuation_are_dropped(self):
        cases = [
            (r"Peux-tu installer VLC 3.0 depuis videolan.org dans D:\Apps ?", "destination", r"D:\Apps"),
            (r"Install Python 3.12 from python.org in C:\Outils, please.", "destination", r"C:\Outils"),
            (r"Installe Python 3.12 depuis python.org dans C:\Outils s'il te plaît", "destination", r"C:\Outils"),
            (r"Installe Python 3.12 depuis python.org dans C:\Outils. Merci !", "destination", r"C:\Outils"),
            (r"Install Python 3.12 in C:\Outils from python.org please", "source_hint", "python.org"),
            (r"Cherche les fichiers nommés rapport.pdf dans C:\Docs ?", "root", r"C:\Docs"),
            ('Install Python 3.12 from python.org in "C:\\Outils" please', "destination", r"C:\Outils"),
        ]
        for text, key, expected in cases:
            with self.subTest(text=text):
                result = self.analyzer.analyze(text)
                self.assertEqual(result["missing_information"], [])
                self.assertEqual(result["parameters"][key], expected)

    def test_trailing_constraint_asks_instead_of_planning(self):
        cases = [
            (r"Install Python 3.12 from python.org in C:\Outils if it is not already installed", r"C:\Outils"),
            (r"Installe Python 3.12 depuis python.org dans C:\Outils sauf si elle est déjà présente", r"C:\Outils"),
            (r"Install Python 3.12 from python.org in C:\Outils without asking me again", r"C:\Outils"),
            (r"Installe Python 3.12 depuis python.org dans C:\Outils sans redémarrer", r"C:\Outils"),
            (r"Install Python 3.12 from python.org in C:\Outils, then reboot", r"C:\Outils"),
            (r"Installe Python 3.12 depuis python.org dans C:\Outils et redémarre", r"C:\Outils"),
            (r"Install Python 3.12 in /opt/outils if missing", "/opt/outils"),
        ]
        for text, value in cases:
            with self.subTest(text=text):
                result = self._clause(text)
                item = result["missing_information"][0]
                self.assertEqual(item["parameter"], "destination")
                self.assertEqual(item["candidates"][0], value)
                self.assertNotIn("destination", result["parameters"])

    def test_source_and_root_clauses(self):
        result = self._clause(r"Installe Python 3.12 dans C:\Outils depuis python.org sans redémarrer")
        self.assertEqual(result["missing_information"][0]["parameter"], "source_hint")
        result = self._clause(r"Search for files named report.pdf in C:\Docs without opening them")
        self.assertEqual(result["missing_information"][0]["parameter"], "root")
        self.assertEqual(result["missing_information"][0]["candidates"][0], r"C:\Docs")

    def test_legitimate_paths_are_preserved(self):
        cases = [
            r"C:\Program Files\7-Zip",
            r"C:\Program Files (x86)\Python",
            r"C:\Outils sans nom\bin",
            r"C:\Documents and Settings\Ana",
            r"C:\Folder\in progress\release",
            r"C:\Users\Ana\Projets 2026",
            r"C:\Apps\Python-3.12.1",
            r"C:\Then",
            r"\\serveur\partage\Outils",
        ]
        for path in cases:
            with self.subTest(path=path):
                result = self.analyzer.analyze(f"Install Python 3.12 from python.org in {path}")
                self.assertEqual(result["missing_information"], [])
                self.assertEqual(result["parameters"]["destination"], path)

    def test_quoted_value_is_never_cut(self):
        result = self.analyzer.analyze('Installe Python 3.12 depuis python.org dans "C:\\Outils sans redémarrer"')
        self.assertEqual(result["missing_information"], [])
        self.assertEqual(result["parameters"]["destination"], r"C:\Outils sans redémarrer")

    def test_explicit_parameter_is_not_cut(self):
        result = self.analyzer.analyze(
            "Install Python 3.12 from python.org", parameters={"destination": r"C:\Outils sans redémarrer"}
        )
        self.assertEqual(result["parameters"]["destination"], r"C:\Outils sans redémarrer")

    def test_invalid_parameters_still_rejected_with_clause(self):
        with self.assertRaises(ValueError):
            self.analyzer.analyze(r"Install Python 3.12 from python.org in C:\Outils sans redémarrer",
                                  parameters={"bogus": "x"})
        with self.assertRaises(ValueError):
            self.analyzer.analyze(r"Install Python 3.12 from python.org in C:\Outils ?",
                                  parameters={"destination": 5})


if __name__ == "__main__":
    unittest.main()
