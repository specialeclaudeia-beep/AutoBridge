"""D3 : canal d'approbation distinct du flux de l'IA."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable, Protocol


@dataclass(frozen=True)
class ApprovalRequest:
    """Ce que l'écran d'approbation doit montrer en clair."""
    request_digest: str
    principal_id: str
    agent: str
    action: str
    capability_id: str
    permissions: tuple[str, ...]
    targets: tuple[str, ...]          # chemins finaux réels
    parameters: tuple[tuple[str, Any], ...]
    implementation: str               # composant + empreinte du manifeste
    policy: str
    valid_for_s: int
    single_use: bool


@dataclass(frozen=True)
class ApprovalDecision:
    approved: bool
    request_digest: str
    operator_ref: str
    persist: bool = False            # utile seulement si D3 = PERSISTENT


class ApprovalChannel(Protocol):
    trusted: bool

    def ask(self, request: ApprovalRequest) -> ApprovalDecision: ...


class NoTrustedChannel:
    """État actuel : aucun canal résistant à un programme du même compte n'existe."""
    trusted = False

    def ask(self, request: ApprovalRequest) -> ApprovalDecision:
        raise RuntimeError("Aucun canal d'approbation de confiance.")


@dataclass
class SimulatedOperator:
    """Opérateur SIMULÉ pour les tests. Ne représente aucun canal réel (UAC, Windows Hello…)."""
    answer: Callable[[ApprovalRequest], ApprovalDecision] | None = None
    trusted: bool = True
    seen: list[ApprovalRequest] = field(default_factory=list)

    def ask(self, request: ApprovalRequest) -> ApprovalDecision:
        self.seen.append(request)
        if self.answer is not None:
            return self.answer(request)
        return ApprovalDecision(True, request.request_digest, "operator:simulated")

    @staticmethod
    def refusing(request: ApprovalRequest) -> ApprovalDecision:
        return ApprovalDecision(False, request.request_digest, "operator:simulated")

    @staticmethod
    def persisting(request: ApprovalRequest) -> ApprovalDecision:
        return ApprovalDecision(True, request.request_digest, "operator:simulated", persist=True)
