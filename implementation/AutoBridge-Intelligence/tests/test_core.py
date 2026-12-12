import unittest

from ab_intelligence.core.registry import AgentRegistry
from ab_intelligence.core.coordinator import Coordinator
from ab_intelligence.core.contracts import AgentRequest
from ab_intelligence.agents.system_agent import SystemAgent
from ab_intelligence.agents.files_agent import FilesAgent


class CoreTests(unittest.TestCase):
    def setUp(self):
        registry = AgentRegistry()
        registry.register(SystemAgent())
        registry.register(FilesAgent())
        self.coordinator = Coordinator(registry)

    def test_system_info(self):
        response = self.coordinator.dispatch(AgentRequest("system", "info", {}))
        self.assertTrue(response.ok)
        self.assertIn("python", response.result)

    def test_unknown_agent(self):
        response = self.coordinator.dispatch(AgentRequest("unknown", "run", {}))
        self.assertFalse(response.ok)
        self.assertIn("Agent inconnu", response.error)

    def test_unknown_system_action_rejected(self):
        response = self.coordinator.dispatch(AgentRequest("system", "powershell", {"command": "anything"}))
        self.assertFalse(response.ok)

    def test_files_requires_explicit_root(self):
        response = self.coordinator.dispatch(AgentRequest("files", "search", {"query": "abc"}))
        self.assertFalse(response.ok)


if __name__ == "__main__":
    unittest.main()
