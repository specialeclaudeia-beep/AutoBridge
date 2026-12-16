from ab_intelligence.core.contracts import AgentRequest, AgentResponse
from ab_intelligence.core.invocation import refusal
from ab_intelligence.core.registry import AgentRegistry


class Coordinator:
    """Distribue les demandes aux agents enregistrés, sans exécuter de code arbitraire."""

    def __init__(self, registry: AgentRegistry) -> None:
        self.registry = registry

    def dispatch(self, request: AgentRequest) -> AgentResponse:
        if type(request) is not AgentRequest:
            return AgentResponse(False, "", "", error="INVALID_REQUEST")
        name, action, data = request.agent, request.action, request.input
        denied = refusal(name, action, data)
        if denied is not None:
            return denied
        try:
            agent = self.registry.get(name)
            result = agent.handle(action, data)
            return AgentResponse(True, name, action, result=result)
        except Exception as exc:
            return AgentResponse(False, name, action, error=f"{type(exc).__name__}: {exc}")
