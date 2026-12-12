"""Construction de plans IPOS non exécutables à partir des intentions reconnues."""
from __future__ import annotations

from typing import Any

from ab_intelligence.core.capability_index import CapabilityIndex, CapabilityIndexError


class PlanBuilder:
    """Construit un graphe de tâches et résout les capacités exactes dans l'index."""

    def __init__(self, index: CapabilityIndex) -> None:
        self.index = index

    def build(self, analysis: dict[str, Any]) -> dict[str, Any]:
        intent = analysis.get("intent")
        params = analysis.get("parameters", {})
        missing = analysis.get("missing_information", [])

        if not intent:
            return self._empty_plan("NEEDS_CLARIFICATION", missing)

        if intent == "files.search":
            tasks = [
                self._task(
                    "T01", "EXECUTION", "files.search", "Recherche les noms de fichiers et dossiers.",
                    [], 1, {"root": params.get("root"), "query": params.get("query")},
                ),
                self._task(
                    "V01", "VERIFICATION", "aavp.contract.validate", "Vérifie la structure du résultat de recherche.",
                    ["T01"], 2, {"capability_id": "files.search", "result_from": "T01"},
                    target_task="T01", gate="BLOCKING",
                ),
            ]
        elif intent == "software.install":
            tasks = [
                self._task(
                    "T01", "EXECUTION", "browser.find_official_source", "Trouver et vérifier la source officielle.",
                    [], 1, {"software_name": params.get("software_name"), "source_hint": params.get("source_hint"), "source_policy": params.get("source_policy", "OFFICIAL_SOURCE_ONLY")},
                ),
                self._task(
                    "T02", "EXECUTION", "browser.find_installer", "Identifier l'installateur correspondant à la version et au système.",
                    ["T01"], 2, {"software_name": params.get("software_name"), "version": params.get("software_version")},
                ),
                self._task(
                    "T03", "EXECUTION", "downloads.download", "Télécharger l'installateur sélectionné.",
                    ["T02"], 3, {"installer_from": "T02"},
                ),
                self._task(
                    "V01", "VERIFICATION", "aavp.file_integrity", "Contrôler le fichier téléchargé avant toute installation.",
                    ["T03"], 4, {
                        "root": {"from_task": "T03", "output": "directory"},
                        "file_path": {"from_task": "T03", "output": "file_path"},
                        "expected_sha256": {"from_task": "T02", "output": "expected_sha256"},
                    }, target_task="T03", gate="BLOCKING",
                ),
                self._task(
                    "T04", "EXECUTION", "installer.install", "Lancer l'installation dans le dossier demandé.",
                    ["V01"], 5, {"installer_from": "T03", "destination": params.get("destination")},
                ),
                self._task(
                    "V02", "VERIFICATION", "aavp.installation.verify", "Vérifier que l'installation correspond à la demande.",
                    ["T04"], 6, {"software_name": params.get("software_name"), "version": params.get("software_version"), "destination": params.get("destination")},
                    target_task="T04", gate="BLOCKING",
                ),
            ]
        else:
            return self._empty_plan("UNSUPPORTED_INTENT", missing)

        unresolved = [task["task_id"] for task in tasks if task["resolution_status"] != "RESOLVED"]
        if missing:
            status = "WAITING_FOR_INPUT"
        elif unresolved:
            status = "WAITING_FOR_CAPABILITIES"
        else:
            status = "READY_FOR_REVIEW"

        return {
            "plan_protocol": "AB_IPOS_PLAN_1.0",
            "status": status,
            "execution_mode": "PLAN_ONLY",
            "tasks": tasks,
            "task_order": [task["task_id"] for task in tasks],
            "unresolved_tasks": unresolved,
            "missing_information": missing,
            "execution_started": False,
        }

    def _task(
        self, task_id: str, task_type: str, activation_name: str, description: str,
        depends_on: list[str], priority: int, inputs: dict[str, Any],
        *, target_task: str | None = None, gate: str | None = None,
    ) -> dict[str, Any]:
        component = None
        resolution_status = "UNRESOLVED"
        try:
            resolved = self.index.resolve_activation(activation_name)
            matched = resolved.get("matched_capability", {})
            if resolved.get("runtime_ready") and resolved.get("status") == "READY":
                component = {
                    "component_id": resolved["component_id"],
                    "category": resolved["category"],
                    "capability_id": matched.get("capability_id"),
                    "activation_name": activation_name,
                    "required_permissions": matched.get("required_permissions", []),
                    "authorization_required": resolved.get("authorization_required", True),
                }
                resolution_status = "RESOLVED"
            else:
                component = {
                    "component_id": resolved["component_id"],
                    "category": resolved["category"],
                    "capability_id": matched.get("capability_id"),
                    "activation_name": activation_name,
                    "status": resolved.get("status"),
                }
                resolution_status = "NOT_READY"
        except CapabilityIndexError:
            pass

        result: dict[str, Any] = {
            "task_id": task_id,
            "type": task_type,
            "description": description,
            "required_activation": activation_name,
            "component": component,
            "resolution_status": resolution_status,
            "priority": priority,
            "depends_on": depends_on,
            "inputs": inputs,
            "task_status": "PLANNED",
        }
        if target_task:
            result["target_task"] = target_task
        if gate:
            result["gate"] = gate
        return result

    @staticmethod
    def _empty_plan(status: str, missing: list[dict[str, Any]]) -> dict[str, Any]:
        return {
            "plan_protocol": "AB_IPOS_PLAN_1.0",
            "status": status,
            "execution_mode": "PLAN_ONLY",
            "tasks": [],
            "task_order": [],
            "unresolved_tasks": [],
            "missing_information": missing,
            "execution_started": False,
        }
