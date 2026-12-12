"""Agent de consultation et de gestion des espaces Working (sans exécution)."""
from __future__ import annotations

from typing import Any

from ab_intelligence.core.working_manager import WorkingManager


class WorkingAgent:
    name = "working"

    def __init__(self, manager: WorkingManager) -> None:
        self.manager = manager

    def handle(self, action: str, data: dict[str, Any]) -> dict[str, Any]:
        if action == "list_workings":
            allowed = {"status", "limit"}
            self._reject_unknown(data, allowed)
            return {"workings": self.manager.list_workings(
                status=data.get("status"), limit=data.get("limit", 50)
            )}
        if action in {"get_working", "get_schedule", "pause_working", "resume_working", "cancel_working"}:
            self._reject_unknown(data, {"working_id"})
            working_id = data.get("working_id")
            if not isinstance(working_id, str) or not working_id:
                raise ValueError("'working_id' doit être une chaîne non vide.")
            if action == "get_working":
                return self.manager.get_working(working_id)
            if action == "get_schedule":
                return self.manager.get_schedule(working_id)
            if action == "pause_working":
                return self.manager.pause(working_id)
            if action == "resume_working":
                return self.manager.resume(working_id)
            return self.manager.cancel(working_id)
        raise ValueError(f"Action Working inconnue : {action}")

    @staticmethod
    def _reject_unknown(data: dict[str, Any], allowed: set[str]) -> None:
        unknown = set(data) - allowed
        if unknown:
            raise ValueError(f"Paramètres inconnus : {sorted(unknown)}")
