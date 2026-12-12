from ab_intelligence.core.contracts import AgentRequest, AgentResponse
from ab_intelligence.core.registry import AgentRegistry


class Coordinator:
    """Distribue les demandes aux agents enregistrés, sans exécuter de code arbitraire."""

    def __init__(self, registry: AgentRegistry) -> None:
        self.registry = registry

    def dispatch(self, request: AgentRequest) -> AgentResponse:
        try:
            agent = self.registry.get(request.agent)
            result = agent.handle(request.action, request.input)
            return AgentResponse(True, request.agent, request.action, result=result)
        except Exception as exc:
            return AgentResponse(
                False, request.agent, request.action,
                error=f"{type(exc).__name__}: {exc}"
            )
