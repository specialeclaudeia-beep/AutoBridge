"""NEG-05 (prototype Claude, PROPOSAL — NOT APPROVED) : négations hors action, lexique de renoncement, refus tardifs."""
import unittest
from ab_intelligence.ipos.analyzer import RequestAnalyzer

S = r" Python 3.12 from python.org in C:\Outils"
SF = r" Python 3.12 depuis python.org dans C:\Outils"
EXPECTED = {"software_name": "Python", "software_version": "3.12", "source_hint": "python.org", "destination": "C:\\Outils"}

# La négation porte sur autre chose que l'action : le plan doit être conservé.
KEPT = ["Je ne sais pas pourquoi, mais installe" + SF, "I don't know why, but install" + S,
        "Not sure it is needed, but install" + S, "Don't worry, install" + S, "Ne t'inquiète pas, installe" + SF,
        "Never mind the documentation, install" + S, "No matter what, install" + S, "Sans attendre, installe" + SF,
        "Pas besoin de me demander, installe" + SF, "No need to ask me, install" + S, "Pas de souci, installe" + SF,
        "N'hésitez surtout pas à installer" + SF, "Hésite pas à installer" + SF, "N'oublie surtout pas d'installer" + SF,
        "Il ne faut pas oublier d'installer" + SF, "Don't be afraid to install" + S, "Never hesitate to install" + S]
# Négations à reconnaître : aucune tâche.
BLOCKED = ["Inutile d'installer" + SF, "Pas la peine d'installer" + SF, "No need to install" + S,
           "Skip the install of" + S, "Cancel the install of" + S, "Annule l'install de" + SF,
           "Laisse tomber l'idée d'installer" + SF, "Drop the idea to install" + S, "Dispense-toi d'installer" + SF,
           "Je déconseille d'installer" + SF, r"Install none of the packages: Python 3.12 from python.org in C:\Outils",
           "Install" + S + "? Absolutely not.", "Installe" + SF + " ? Bien sûr que non.", "Install" + S + ". Please don't.",
           "Installe" + SF + ". Ne le fais pas.", "Install" + S + ": that is what you must not do.",
           r"Install Python 3.12 (no, actually don't) from python.org in C:\Outils",
           # Pièges : la neutralisation ne doit jamais avaler une vraie interdiction.
           "Do not, under any circumstances, install" + S, "Never, ever install" + S, "Don't worry and don't install" + S,
           "Je ne sais pas pourquoi, mais n'installe pas" + SF, "Ne fais rien d'autre, mais surtout n'installe pas" + SF,
           "Pas maintenant, mais installe" + SF + " demain", "Forbidden: install" + S, "Don't, but install" + S]
NAMES = [r"Install Python 3.12 from python.org in C:\Cancel", r"Installe Python 3.12 depuis python.org dans D:\Sans_attendre",
         r"Install Python 3.12 (no admin rights) from python.org in C:\Outils"]


class Negation05Tests(unittest.TestCase):
    def setUp(self):
        self.a = RequestAnalyzer()

    def test_negation_outside_action_keeps_plan(self):
        for text in KEPT:
            with self.subTest(text=text):
                r = self.a.analyze(text)
                self.assertEqual(r["intent"], "software.install")
                self.assertEqual(r["missing_information"], [])
                self.assertEqual({k: r["parameters"][k] for k in EXPECTED}, EXPECTED)

    def test_new_negations_and_traps_plan_nothing(self):
        for text in BLOCKED:
            with self.subTest(text=text):
                r = self.a.analyze(text)
                self.assertIsNone(r["intent"])
                self.assertIn(r["missing_information"][0]["key"], {"request_polarity", "request_intent"})

    def test_names_and_paths_are_not_negations(self):
        for text in NAMES:
            with self.subTest(text=text):
                r = self.a.analyze(text)
                self.assertEqual(r["intent"], "software.install")
                self.assertNotIn("request_polarity", [m["key"] for m in r["missing_information"]])

    def test_invalid_parameters_still_rejected(self):
        for text, params in (("Don't worry, install" + S, {"version": 3.12}),
                             ("Skip the install of" + S, {"destination": ""}),
                             ("Install" + S + "? Absolutely not.", {"inconnu": "x"})):
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    self.a.analyze(text, parameters=params)
