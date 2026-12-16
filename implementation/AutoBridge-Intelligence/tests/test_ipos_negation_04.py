"""NEG04 (prototype Claude, PROPOSAL — NOT APPROVED) : contre-ordres tardifs, interdiction indirecte, source exclue."""
import unittest
from ab_intelligence.ipos.analyzer import RequestAnalyzer

S = r" Python 3.12 from python.org in C:\Outils"
SF = r" Python 3.12 depuis python.org dans C:\Outils"
REVOKED = ["Install" + S + " - scratch that.", "Install" + S + ", or rather don't.",
           "Installe" + SF + ". Finalement, ne fais rien.", "Installe" + SF + " ; je retire ma demande.",
           "Garde-toi bien d'installer" + SF, "Install" + S + " \u2014 scratch that.", "Install" + S + "; forget it.",
           "Install" + S + ". Abort.", "Installe" + SF + ", ou plutôt n'installe rien.", "Installe" + SF + ". Laisse tomber.",
           "Installe" + SF + ". Je renonce.", "Gardez-vous d'installer" + SF,
           "Cherche les fichiers nommés rapport.pdf dans C:\\Docs ; je retire ma demande."]
EXCLUDED_SOURCE = ["Install" + S + ", but not from python.org", "Installe Python 3.12 dans C:\\Outils, mais pas depuis python.org",
                   "Install Python 3.12 in C:\\Outils, not from example.com", "Installe" + SF + ", sauf depuis python.org"]
KEPT = ["Installe" + SF + ", rien d'autre.", "Install" + S + ", nothing else.", "Install" + S + ". Abort if the checksum fails.",
        "Installe" + SF + ", ne redémarre pas", "Install" + S + " - no rush", "Installe" + SF + " ; je renonce à l'ancienne version.",
        r"Install Python 3.12 from python.org in C:\Abort", r"Search for files named scratch_that.txt in C:\Docs"]


class Negation04Tests(unittest.TestCase):
    def setUp(self):
        self.a = RequestAnalyzer()

    def test_late_revocation_and_indirect_ban_plan_nothing(self):
        for text in REVOKED:
            with self.subTest(text=text):
                r = self.a.analyze(text)
                self.assertIsNone(r["intent"])
                # Deux verbes d'installation : la clarification multi-intention suffit (zéro tâche).
                self.assertIn(r["missing_information"][0]["key"], {"request_polarity", "request_intent"})

    def test_excluded_source_is_never_chosen(self):
        for text in EXCLUDED_SOURCE:
            with self.subTest(text=text):
                r = self.a.analyze(text)
                self.assertIsNone(r["intent"])
                self.assertEqual(r["missing_information"][0]["key"], "source_hint")

    def test_neutral_suffixes_keep_the_plan(self):
        for text in KEPT:
            with self.subTest(text=text):
                r = self.a.analyze(text)
                self.assertIsNotNone(r["intent"])
                self.assertNotIn("request_polarity", [m["key"] for m in r["missing_information"]])

    def test_strict_parameters_on_revocation_and_exclusion(self):
        with self.assertRaises(ValueError):
            self.a.analyze("Install" + S + " - scratch that.", parameters={"bogus": 1})
        with self.assertRaises(ValueError):
            self.a.analyze("Install" + S + ", but not from python.org", parameters={"source": 5})


if __name__ == "__main__":
    unittest.main()
