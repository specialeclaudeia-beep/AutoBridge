"""Contrats simples et stables entre le coordinateur et les agents."""
from dataclasses import dataclass, asdict
from typing import Any, Protocol


@dataclass
class AgentRequest:
    agent: str
    action: str
    input: dict[str, Any]


@dataclass
class AgentResponse:
    ok: bool
    agent: str
    action: str
    result: Any = None
    error: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


class Agent(Protocol):
    name: str

    def handle(self, action: str, data: dict[str, Any]) -> Any:
        """Exécute une action autorisée et retourne un résultat sérialisable."""
        ...
