"""BAR-01 — aucun chemin connu ne contourne la barrière d'invocation (analyse statique)."""
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fence_bar01 import audit  # noqa: E402

SRC = Path(__file__).resolve().parents[1] / "src" / "ab_intelligence"


class InvocationFenceTests(unittest.TestCase):
    def test_current_source_has_no_bypass(self):
        self.assertEqual(audit(SRC), [])

    def _mutant(self, rel, old, new):
        with tempfile.TemporaryDirectory() as temp:
            copy = Path(temp) / "ab_intelligence"
            shutil.copytree(SRC, copy, ignore=shutil.ignore_patterns("__pycache__"))
            target = copy / rel
            text = target.read_text(encoding="utf-8")
            self.assertIn(old, text)
            target.write_text(text.replace(old, new, 1), encoding="utf-8")
            return {fence for fence, _, _ in audit(copy)}

    def test_direct_handle_call_is_detected(self):
        found = self._mutant(
            "agents/working_agent.py", '        if action == "list_workings":',
            '        if action == "x":\n            return data.handle("search", {})\n'
            '        if action == "list_workings":',
        )
        self.assertIn("F1", found)

    def test_protected_route_made_free_is_detected(self):
        found = self._mutant(
            "core/invocation.py", '    ("aavp", "validate_contract"),',
            '    ("aavp", "validate_contract"), ("files", "search"),',
        )
        self.assertIn("F6", found)

    def test_execution_api_is_detected(self):
        self.assertIn("F4", self._mutant("agents/system_agent.py", "import platform", "import platform\nimport subprocess"))

    def test_dispatchable_true_is_detected(self):
        self.assertIn(
            "F9", self._mutant("core/working_manager.py", '"dispatchable": False', '"dispatchable": True')
        )

    def test_refusal_order_in_dispatch_is_detected(self):
        found = self._mutant(
            "core/coordinator.py", "        denied = refusal(name, action, data)",
            "        self.registry.get(name)\n        denied = refusal(name, action, data)",
        )
        self.assertIn("F10", found)


if __name__ == "__main__":
    unittest.main()
