"""Négation IPOS — cas issus du prototype V2 et contrôles de planification."""
import unittest
from ab_intelligence.ipos.analyzer import RequestAnalyzer

S = r" Python 3.12 from python.org in C:\Outils"
NEGATIVE = ["Do not install", "Don't install", "Don\u2019t install", "Never install", "Please do not install",
            "I don't want you to install", "N'installez pas", "N\u2019installez pas", "Ne pas installer",
            "N'installe surtout pas", "Pas question d'installer", "Hors de question d'installer", "Je m'oppose à installer",
            "Interdiction pour tous les utilisateurs d'installer", "Interdiction absolue et formelle d'installer",
            "Défense d'installer", "Évitez d'installer", "Il est interdit d'installer", "Jamais installer",
            "Installez pas", "Sans installer"]
AFFIRMATIVE = ["Install", "Installez", "Please install", "Peux-tu installer", "N'oublie pas d'installer",
               "N'oubliez pas d'installer", "Don't forget to install", "Ne manquez pas d'installer"]


class NegationTests(unittest.TestCase):
    def setUp(self):
        self.a = RequestAnalyzer()

    def test_negations_never_plan(self):
        for prefix in NEGATIVE:
            with self.subTest(prefix=prefix):
                r = self.a.analyze(prefix + S)
                self.assertIsNone(r["intent"])
                self.assertEqual(r["missing_information"][0]["key"], "request_polarity")

    def test_negative_search(self):
        for text in ["Do not search for files named report.pdf in C:\\Docs",
                     "Ne recherche pas les fichiers nommés rapport.pdf dans C:\\Docs",
                     "Never find files named a.txt in C:\\A"]:
            with self.subTest(text=text):
                self.assertIsNone(self.a.analyze(text)["intent"])

    def test_affirmatives_unchanged(self):
        for prefix in AFFIRMATIVE:
            with self.subTest(prefix=prefix):
                self.assertEqual(self.a.analyze(prefix + S)["intent"], "software.install")
        self.assertEqual(self.a.analyze("Recherche le fichier rapport.pdf dans C:\\Docs")["intent"], "files.search")

    def test_quoted_negation_is_a_value(self):
        r = self.a.analyze('Install "Do Not Disturb" 2.0 in C:\\Tools')
        self.assertEqual(r["intent"], "software.install")

    def test_negation_after_destination_is_not_polarity(self):
        r = self.a.analyze(r"Install Python 3.12 in C:\Not Here")
        self.assertEqual(r["intent"], "software.install")

    def test_known_false_positive_asks(self):
        # Coût accepté : une question plutôt qu'une action non voulue.
        self.assertIsNone(self.a.analyze("De plus, installe" + S)["intent"])

    def test_negative_parameters_still_validated(self):
        for text, args in [
            ("Do not install" + S, {"root": "bad"}),
            ("Ne pas installer" + S, {"version": False}),
            ("Never find files named a.txt", {"software": "bad"}),
        ]:
            with self.subTest(text=text), self.assertRaises(ValueError):
                self.a.analyze(text, parameters=args)

    def test_prohibited_actions_produce_empty_plans(self):
        from unittest.mock import Mock
        from ab_intelligence.ipos.planner import PlanBuilder
        index = Mock()
        for text in [p + S for p in NEGATIVE + ["Installe surtout pas"]] + [
            "Do not search for files named report.pdf",
            "Ne cherche pas le fichier rapport.pdf",
            "Do not install Python and find files named report.pdf",
        ]:
            with self.subTest(text=text):
                plan = PlanBuilder(index).build(self.a.analyze(text))
                self.assertEqual(plan["tasks"], [])
                self.assertEqual(plan["execution_mode"], "PLAN_ONLY")
                self.assertEqual(plan["status"], "NEEDS_CLARIFICATION")
        index.resolve_activation.assert_not_called()

    def test_indirect_prohibitions(self):
        for prefix in ("I didn't ask you to install", "We wouldn’t install",
                       "Nobody should install", "Neither install", "Inutile d’installer",
                       "Abstiens-toi d’installer", "Oublie l’idée d’installer",
                       "No one should install", "Abstenez-vous d'installer"):
            with self.subTest(prefix=prefix):
                self.assertIsNone(self.a.analyze(prefix + S)["intent"])

    def test_final_retractions(self):
        for suffix in (", actually no, don't.", " ? Non, surtout pas.", " : interdit.",
                       " is forbidden.", "; finalement, annule", " est strictement interdit"):
            with self.subTest(suffix=suffix):
                r = self.a.analyze("Install" + S + suffix)
                self.assertIsNone(r["intent"])
                self.assertEqual(r["missing_information"][0]["key"], "request_polarity")
        self.assertIsNone(self.a.analyze(r"Find files named report.pdf in C:\Docs, cancel")["intent"])

    def test_affirmative_idioms_keep_intent(self):
        for prefix in ("N’hésitez pas à installer", "Don't hesitate to install",
                       "No problem, install", "Plus tard dans la journée, installe",
                       "Without delay, install", "Le logiciel dont j'ai besoin : installe",
                       r"Dans C:\No, installe"):
            with self.subTest(prefix=prefix):
                self.assertEqual(self.a.analyze(prefix + S)["intent"], "software.install")
        self.assertEqual(self.a.analyze(r"Install Plus 2.0 in C:\Tools")["intent"], "software.install")

    def test_affirmative_exception_does_not_cancel_another_cue(self):
        for prefix in ("No problem, do not install", "Plus tard, ne pas installer",
                       r"Dans C:\No, jamais installer", "Don't hesitate to never install"):
            with self.subTest(prefix=prefix):
                self.assertIsNone(self.a.analyze(prefix + S)["intent"])

    def test_quoted_retraction_is_data(self):
        self.assertEqual(self.a.analyze(r'Install "Demo, actually no" in C:\Tools')["intent"],
                         "software.install")
