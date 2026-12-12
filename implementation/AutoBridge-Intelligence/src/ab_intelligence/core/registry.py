from ab_intelligence.core.contracts import Agent


class AgentRegistry:
    def __init__(self) -> None:
        self._agents: dict[str, Agent] = {}

    def register(self, agent: Agent) -> None:
        if not agent.name or agent.name in self._agents:
            raise ValueError(f"Nom d'agent vide ou déjà utilisé : {agent.name!r}")
        self._agents[agent.name] = agent

    def get(self, name: str) -> Agent:
        try:
            return self._agents[name]
        except KeyError as exc:
            raise KeyError(f"Agent inconnu : {name}") from exc

    def names(self) -> list[str]:
        return sorted(self._agents)
