"""Point unique d'autorisation : Coordinator.dispatch, CLI stdin et accès Python par le registre.

PROPOSAL — NOT APPROVED. Aucune action réelle n'est rendue possible par défaut :
sans canal d'approbation de confiance, toute route protégée est refusée.
"""
from __future__ import annotations

import hashlib
import json
import time
from dataclasses import dataclass
from typing import Any, Callable

from ab_intelligence.core.contracts import AgentRequest, AgentResponse
from ab_intelligence.core.coordinator import Coordinator
from ab_intelligence.core.invocation import refusal

from auth_proto import canonical
from auth_proto.approval import ApprovalDecision, ApprovalRequest, NoTrustedChannel
from auth_proto.errors import Deny
from auth_proto.options import RECOMMENDED, AuthOptions
from auth_proto.owners import OwnershipStore
from auth_proto.paths import Target, resolve_target
from auth_proto.policy import DEFAULT_POLICY, TrustedPolicy, required_permissions
from auth_proto.principal import PrincipalContext, capture_os_principal
from auth_proto.tickets import BooleanAuthorizationStore, ClockGuard, PersistentGrantStore, SingleUseTicketStore

_WORKING_BY_ID = {
    ("working", "get_working"), ("working", "get_schedule"), ("working", "pause_working"),
    ("working", "resume_working"), ("working", "cancel_working"), ("aavp", "validate_historical_contract"),
}
_DISPLAYED_PARAMETERS = ("query", "limit", "expected_sha256", "expected_size_bytes", "max_file_size_bytes")


@dataclass(frozen=True)
class Prepared:
    ticket_id: str
    request_digest: str
    approval: ApprovalRequest | None
    via: str


@dataclass(frozen=True)
class _Binding:
    digest: str
    frozen_input: dict
    targets: tuple[tuple[str, Target], ...]
    capability_id: str
    component_id: str
    manifest_digest: str
    permissions: tuple[str, ...]


def index_manifest_lookup(index) -> Callable[[str, str], tuple[str, frozenset[str]] | None]:
    """Lit la déclaration du manifeste dans le Capability Index (lecture seule)."""
    def lookup(component_id: str, capability_id: str):
        try:
            details = index.get_component_details(component_id)
        except Exception:
            return None
        if details.get("status") != "READY":
            raise Deny("DENY_BINDING_NOT_READY")
        for capability in details["capabilities"]:
            if capability["capability_id"] == capability_id:
                text = json.dumps(details, sort_keys=True, ensure_ascii=False).encode("utf-8")
                return hashlib.sha256(text).hexdigest(), frozenset(capability["required_permissions"])
        return None
    return lookup


class AuthorizationBoundary:
    def __init__(
        self,
        agents: dict[str, Any],
        *,
        options: AuthOptions = RECOMMENDED,
        policy: TrustedPolicy = DEFAULT_POLICY,
        channel: Any = None,
        principal_provider: Callable[[], PrincipalContext] = capture_os_principal,
        manifest_lookup: Callable[[str, str], tuple[str, frozenset[str]] | None] | None = None,
        ownership: OwnershipStore | None = None,
        clock: Callable[[], float] = time.monotonic,
        wall_clock: Callable[[], float] = time.time,
    ) -> None:
        self._agents = dict(agents)
        self.options = options
        self.policy = policy
        self.channel = channel if channel is not None else NoTrustedChannel()
        self._principal_provider = principal_provider
        self._manifest_lookup = manifest_lookup
        self._ownership = ownership
        if options.d8_working == "OWNER_PRIVATE" and ownership is None:
            raise ValueError("D8 OWNER_PRIVATE exige un magasin de propriété.")
        store = SingleUseTicketStore if options.d5_authorization == "SINGLE_USE_TICKET" else BooleanAuthorizationStore
        self._tickets = store(clock, ClockGuard(wall_clock))
        self._grants = PersistentGrantStore(clock)
        self._prepared_targets: dict[str, tuple] = {}
        self.audit: list[dict[str, Any]] = []

    # ------------------------------------------------------------ entrées
    def agent_names(self) -> list[str]:
        return sorted(self._agents)

    def invoke(self, agent: object, action: object, data: object) -> AgentResponse:
        try:
            if type(agent) is str and type(action) is str and (agent, action) in self.policy.protected_routes:
                if type(data) is not dict:
                    return self._deny(agent, action, "INVALID_REQUEST")
                prepared = self.prepare(agent, action, data)
                return self.commit(prepared.ticket_id, agent, action, data)
            denied = refusal(agent, action, data)
            if denied is not None:
                self._log(None, agent, action, denied.error)
                return denied
            return self._call_allowed(agent, action, data)
        except Deny as exc:
            return self._deny(agent, action, exc.code)

    def revoke_persistent_grants(self) -> None:
        self._grants.revoke_all()

    def prepare(self, agent: str, action: str, data: dict) -> Prepared:
        """Phase 1 : décision humaine puis émission d'un ticket. Le ticket ne transite jamais par l'IA."""
        principal = self._principal()
        binding = self._binding(principal, (agent, action), data)
        grant_key = canonical.digest([principal.principal_id, binding.capability_id,
                                      [[n, t.final_path, list(t.identity or [])] for n, t in binding.targets],
                                      self._policy_ref()])
        approval = None
        if self.options.d3_approval == "PERSISTENT" and self._grants.match(grant_key):
            via = "PERSISTENT_GRANT"
        else:
            if getattr(self.channel, "trusted", False) is not True:
                raise Deny("DENY_NO_TRUSTED_CHANNEL")
            approval = ApprovalRequest(
                request_digest=binding.digest, principal_id=principal.principal_id, agent=agent, action=action,
                capability_id=binding.capability_id, permissions=binding.permissions,
                targets=tuple(t.final_path for _, t in binding.targets),
                parameters=tuple((k, binding.frozen_input[k]) for k in _DISPLAYED_PARAMETERS
                                 if k in binding.frozen_input),
                implementation=f"{binding.component_id}@{binding.manifest_digest[:16]}",
                policy=str(self._policy_ref()), valid_for_s=self.options.d3_approval_ttl_s,
                single_use=self.options.d5_authorization == "SINGLE_USE_TICKET",
            )
            try:
                decision = self.channel.ask(approval)
            except Exception:
                raise Deny("DENY_APPROVAL_UNAVAILABLE") from None
            if type(decision) is not ApprovalDecision or decision.approved is not True:
                raise Deny("DENY_NOT_APPROVED")
            if decision.request_digest != binding.digest:
                raise Deny("DENY_APPROVAL_MISMATCH")
            if self.options.d3_approval == "PERSISTENT" and decision.persist is True:
                self._grants.add(grant_key, self.options.d3_persistent_grant_ttl_s)
            via = "ONE_SHOT_APPROVAL"
        ticket = self._tickets.issue(binding.digest, self.options.d3_approval_ttl_s)
        self._prepared_targets[canonical.digest(ticket)] = self._identities(binding.targets)
        self._log(principal, agent, action, "TICKET_ISSUED", via=via, digest=binding.digest)
        return Prepared(ticket, binding.digest, approval, via)

    def commit(self, ticket_id: str, agent: str, action: str, data: dict) -> AgentResponse:
        """Phase 2 : tout est recalculé ; le ticket est consommé avant l'unique appel."""
        try:
            principal = self._principal()
            if (agent, action) not in self.policy.protected_routes or type(data) is not dict:
                raise Deny("DENY_TICKET_SCOPE_MISMATCH")
            try:
                binding = self._binding(principal, (agent, action), data)
            except Deny:
                self._tickets.burn(ticket_id) if type(ticket_id) is str else None
                raise
            try:
                self._tickets.consume(ticket_id, binding.digest)
            except Deny as exc:
                before = self._prepared_targets.get(canonical.digest(ticket_id)) if type(ticket_id) is str else None
                if exc.code == "DENY_TICKET_SCOPE_MISMATCH" and before is not None:
                    now = self._identities(binding.targets)
                    if [p for p, _ in before] == [p for p, _ in now] and before != now:
                        raise Deny("DENY_TARGET_CHANGED") from None
                raise
            result = self._agents[agent].handle(action, binding.frozen_input)
            after = self._recheck(binding)
            if after != self._identities(binding.targets):
                self._log(principal, agent, action, "DENY_TARGET_CHANGED_DURING_CALL")
                return AgentResponse(False, agent, action, error="DENY_TARGET_CHANGED_DURING_CALL")
            self._log(principal, agent, action, "ALLOW_CONSUMED", digest=binding.digest)
            return AgentResponse(True, agent, action, result=result)
        except Deny as exc:
            return self._deny(agent, action, exc.code)
        except Exception as exc:
            return AgentResponse(False, agent, action, error=f"{type(exc).__name__}: {exc}")

    # ------------------------------------------------------------ interne
    def _principal(self) -> PrincipalContext:
        try:
            principal = self._principal_provider()
        except Exception:
            raise Deny("DENY_PRINCIPAL_UNKNOWN") from None
        if type(principal) is not PrincipalContext or not principal.principal_id:
            raise Deny("DENY_PRINCIPAL_UNKNOWN")
        return principal

    def _policy_ref(self):
        if self.options.d4_permissions == "MANIFEST_ONLY":
            return None
        return [self.policy.policy_id, self.policy.revision]

    def _binding(self, principal: PrincipalContext, route: tuple[str, str], data: dict) -> _Binding:
        spec = self.policy.protected_routes[route]
        try:
            frozen = canonical.frozen_copy(data)
        except canonical.CanonicalError:
            raise Deny("DENY_INVALID_PARAMETERS") from None
        if self._manifest_lookup is None:
            raise Deny("DENY_BINDING_MISSING")
        declared = self._manifest_lookup(spec.component_id, spec.capability_id)
        if declared is None:
            raise Deny("DENY_BINDING_MISSING")
        manifest_digest, manifest_permissions = declared
        permissions = required_permissions(self.options.d4_permissions, self.policy, spec.capability_id,
                                           manifest_permissions)
        if not permissions <= self.options.granted_permission_universe():
            raise Deny("DENY_PERMISSION_OUT_OF_SCOPE")
        targets: dict[str, Target] = {}
        for name, kind, parent in spec.path_params:
            targets[name] = resolve_target(frozen.get(name), kind, self.options,
                                           targets.get(parent) if parent else None)
        ordered = tuple(targets.items())
        material = {
            "v": 1, "principal": principal.principal_id, "route": list(route),
            "capability": spec.capability_id, "component": spec.component_id,
            "manifest": manifest_digest, "policy": self._policy_ref(),
            "permissions": sorted(permissions), "input": frozen,
            "targets": [[n, t.final_path, list(t.identity) if t.identity else None] for n, t in ordered],
        }
        return _Binding(canonical.digest(material), frozen, ordered, spec.capability_id, spec.component_id,
                         manifest_digest, tuple(sorted(permissions)))

    @staticmethod
    def _identities(targets) -> list:
        return [(t.final_path, t.identity) for _, t in targets]

    def _recheck(self, binding: _Binding) -> list:
        try:
            current: dict[str, Target] = {}
            for name, target in binding.targets:
                current[name] = resolve_target(target.final_path, target.kind, self.options)
            return self._identities(tuple(current.items()))
        except Deny:
            return []

    def _call_allowed(self, agent: str, action: str, data: dict) -> AgentResponse:
        route = (agent, action)
        private = self.options.d8_working == "OWNER_PRIVATE"
        principal = self._principal() if private else None
        try:
            if private and route in _WORKING_BY_ID and type(data.get("working_id")) is str:
                if self._ownership.owner_of(data["working_id"]) != principal.principal_id:
                    raise Deny("DENY_WORKING_NOT_FOUND")  # identique pour inexistant et étranger
            if private and route == ("ipos", "create_working"):
                self._ownership.check_writable()
            if private and route == ("working", "list_workings"):
                return self._list_owned(principal, data)
            result = self._agents[agent].handle(action, data)
            if private and route == ("ipos", "create_working"):
                self._ownership.record(result["working"]["working_id"], principal.principal_id)
            self._log(principal, agent, action, "ALLOW_UNPROTECTED")
            return AgentResponse(True, agent, action, result=result)
        except Deny:
            raise
        except Exception as exc:
            return AgentResponse(False, agent, action, error=f"{type(exc).__name__}: {exc}")

    def _list_owned(self, principal: PrincipalContext, data: dict) -> AgentResponse:
        limit = data.get("limit", 50)
        if isinstance(limit, bool) or not isinstance(limit, int) or not 1 <= limit <= 200:
            return AgentResponse(False, "working", "list_workings",
                                 error="WorkingError: 'limit' doit être compris entre 1 et 200.")
        owned = self._ownership.owned_by(principal.principal_id)
        result = self._agents["working"].handle("list_workings", {**data, "limit": 200})
        visible = [item for item in result["workings"] if item.get("working_id") in owned][:limit]
        return AgentResponse(True, "working", "list_workings", result={"workings": visible})

    def _deny(self, agent: object, action: object, code: str) -> AgentResponse:
        self._log(None, agent, action, code)
        if code in {"INVALID_REQUEST", "DENY_UNKNOWN_ROUTE"} or type(agent) is not str or type(action) is not str:
            return AgentResponse(False, "", "", error=code)
        return AgentResponse(False, agent, action, error=code)

    def _log(self, principal, agent, action, outcome, **extra) -> None:
        # Journal sans chemin ni paramètre en clair : seulement des empreintes.
        self.audit.append({
            "principal": principal.principal_id if principal else None,
            "route": [agent, action] if type(agent) is str and type(action) is str else None,
            "outcome": outcome, **extra,
        })


class _GuardedAgent:
    """Ce que rend ``registry.get(nom)`` : toute action repasse par la frontière."""
    __slots__ = ("_boundary", "name")

    def __init__(self, boundary: AuthorizationBoundary, name: str) -> None:
        object.__setattr__(self, "_boundary", boundary)
        object.__setattr__(self, "name", name)

    def __setattr__(self, key, value):
        raise AttributeError("Agent protégé en lecture seule.")

    def handle(self, action: str, data: dict) -> Any:
        response = self._boundary.invoke(self.name, action, data)
        if not response.ok:
            raise PermissionError(response.error)
        return response.result


class GuardedRegistry:
    """Remplace l'AgentRegistry exposé : pas d'enregistrement après coup, pas d'agent brut."""

    def __init__(self, boundary: AuthorizationBoundary) -> None:
        self._boundary = boundary

    def register(self, agent: Any) -> None:
        raise PermissionError("DENY_REGISTRY_FROZEN")

    def get(self, name: str) -> _GuardedAgent:
        if type(name) is not str or name not in self._boundary.agent_names():
            raise KeyError(f"Agent inconnu : {name}")
        return _GuardedAgent(self._boundary, name)

    def names(self) -> list[str]:
        return self._boundary.agent_names()


class GuardedCoordinator(Coordinator):
    def __init__(self, boundary: AuthorizationBoundary) -> None:
        super().__init__(GuardedRegistry(boundary))
        self._boundary = boundary

    def dispatch(self, request: AgentRequest) -> AgentResponse:
        if type(request) is not AgentRequest:
            return AgentResponse(False, "", "", error="INVALID_REQUEST")
        return self._boundary.invoke(request.agent, request.action, request.input)


def create_guarded_coordinator(*, options: AuthOptions = RECOMMENDED, channel: Any = None,
                               working_directory=None, ownership_path=None,
                               principal_provider=capture_os_principal, policy: TrustedPolicy = DEFAULT_POLICY,
                               clock=time.monotonic, wall_clock=time.time) -> GuardedCoordinator:
    """Construit le coordinateur officiel puis le referme derrière la frontière."""
    from pathlib import Path

    from ab_intelligence.bootstrap import create_coordinator
    from ab_intelligence.core.capability_index import default_data_directory

    official = create_coordinator(working_directory=working_directory)
    agents = {name: official.registry.get(name) for name in official.registry.names()}
    index = agents["catalog"].index
    if ownership_path is None:
        ownership_path = (Path(working_directory).parent if working_directory else default_data_directory()) \
            / "auth-proto" / "working-owners.json"
    boundary = AuthorizationBoundary(
        agents, options=options, policy=policy, channel=channel, principal_provider=principal_provider,
        manifest_lookup=index_manifest_lookup(index), ownership=OwnershipStore(ownership_path), clock=clock,
        wall_clock=wall_clock,
    )
    return GuardedCoordinator(boundary)
