"""Interface de consultation en lecture seule du Capability Index."""
from __future__ import annotations

from typing import Any

from ab_intelligence.core.capability_index import CapabilityIndex


class CatalogAgent:
    name = "catalog"

    def __init__(self, index: CapabilityIndex) -> None:
        self.index = index

    def handle(self, action: str, data: dict[str, Any]) -> dict[str, Any]:
        if action == "index_status":
            return self.index.status_summary()
        if action == "list_components":
            category = data.get("category")
            status = data.get("status")
            available_only = data.get("available_only", False)
            if category is not None and not isinstance(category, str):
                raise ValueError("'category' doit être une chaîne.")
            if status is not None and not isinstance(status, str):
                raise ValueError("'status' doit être une chaîne.")
            if not isinstance(available_only, bool):
                raise ValueError("'available_only' doit être booléen.")
            return {"components": self.index.list_components(
                category=category, status=status, available_only=available_only
            )}
        if action == "search_capabilities":
            query = data.get("query")
            category = data.get("category")
            if not isinstance(query, str):
                raise ValueError("'query' doit être une chaîne.")
            if category is not None and not isinstance(category, str):
                raise ValueError("'category' doit être une chaîne.")
            return {"matches": self.index.search_capabilities(query, category=category)}
        if action == "get_component_details":
            component_id = data.get("component_id")
            if not isinstance(component_id, str):
                raise ValueError("'component_id' doit être une chaîne.")
            return self.index.get_component_details(component_id)
        if action == "resolve_activation":
            activation_name = data.get("activation_name")
            if not isinstance(activation_name, str):
                raise ValueError("'activation_name' doit être une chaîne.")
            return self.index.resolve_activation(activation_name)
        if action == "export_public_catalogue":
            return self.index.export_public_catalogue()
        raise ValueError(f"Action de catalogue inconnue : {action}")
