"""Politique locale commune à stdin JSON et Coordinator.dispatch."""
from __future__ import annotations

from ab_intelligence.core.contracts import AgentResponse


_ALLOWED = frozenset({
    ("system", "info"), ("system", "list_agents"),
    ("catalog", "index_status"), ("catalog", "list_components"),
    ("catalog", "search_capabilities"), ("catalog", "get_component_details"),
    ("catalog", "resolve_activation"), ("catalog", "export_public_catalogue"),
    ("ipos", "supported_intents"), ("ipos", "analyze_request"), ("ipos", "create_working"),
    ("working", "list_workings"), ("working", "get_working"), ("working", "get_schedule"),
    ("working", "pause_working"), ("working", "resume_working"), ("working", "cancel_working"),
    ("aavp", "validate_contract"), ("aavp", "validate_historical_contract"),
})
_PROTECTED = frozenset({("files", "search"), ("aavp", "verify_file")})


def refusal(agent: object, action: object, data: object) -> AgentResponse | None:
    """Aucune donnée métier ne peut autoriser une invocation."""
    if type(agent) is not str or type(action) is not str:
        return AgentResponse(False, "", "", error="INVALID_REQUEST")
    route = (agent, action)
    if type(data) is not dict:
        if route in _ALLOWED:
            return AgentResponse(False, agent, action, error="ValueError: INVALID_REQUEST")
        return AgentResponse(False, "", "", error="INVALID_REQUEST")
    if route in _PROTECTED:
        return AgentResponse(False, agent, action, error="DENY_AUTHORIZATION_REQUIRED")
    if route not in _ALLOWED:
        return AgentResponse(False, "", "", error="DENY_UNKNOWN_ROUTE")
    return None
