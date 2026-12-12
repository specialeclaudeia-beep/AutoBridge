"""Agent IPOS : analyse et planification déterministes, sans exécution."""
from __future__ import annotations

from typing import Any

from ab_intelligence.core.capability_index import CapabilityIndex
from ab_intelligence.ipos.analyzer import RequestAnalyzer
from ab_intelligence.ipos.planner import PlanBuilder
from ab_intelligence.core.working_manager import WorkingManager


class IPOSAgent:
    name = "ipos"

    def __init__(self, index: CapabilityIndex, working_manager: WorkingManager | None = None) -> None:
        self.index = index
        self.analyzer = RequestAnalyzer()
        self.planner = PlanBuilder(index)
        self.working_manager = working_manager

    def handle(self, action: str, data: dict[str, Any]) -> dict[str, Any]:
        if action == "supported_intents":
            return {
                "analysis_method": "DETERMINISTIC_RULES",
                "intents": [
                    {"intent": "software.install", "description": "Installer un logiciel dans un dossier choisi.", "examples": ["Installe Python 3.2 dans C:\\Outils"]},
                    {"intent": "files.search", "description": "Rechercher un nom de fichier ou de dossier dans un répertoire.", "examples": ["Recherche le fichier rapport.pdf dans C:\\Documents"]},
                ],
            }
        if action not in {"analyze_request", "create_working"}:
            raise ValueError(f"Action IPOS inconnue : {action}")
        text = data.get("text")
        parameters = data.get("parameters", {})
        request_id = data.get("request_id")
        if not isinstance(text, str):
            raise ValueError("'text' doit être une chaîne.")
        if not isinstance(parameters, dict):
            raise ValueError("'parameters' doit être un objet.")
        if request_id is not None and not isinstance(request_id, str):
            raise ValueError("'request_id' doit être une chaîne.")

        if action == "create_working" and self.working_manager is None:
            raise RuntimeError("Le gestionnaire Working n'est pas configuré.")
        if action == "create_working" and not request_id:
            import uuid
            request_id = f"REQ-{uuid.uuid4().hex[:12].upper()}"

        analysis = self.analyzer.analyze(text, parameters=parameters, request_id=request_id)
        plan = self.planner.build(analysis)
        result = {
            "request_id": request_id,
            "analysis": analysis,
            "plan": plan,
            "notes": [
                "Analyse réalisée par des règles déterministes ; aucun modèle d'IA n'a été appelé.",
                "Le plan est une proposition uniquement : aucune tâche n'a été exécutée.",
                "Les composants absents du Capability Index restent non attribués.",
            ],
        }
        if action == "create_working":
            working = self.working_manager.create_from_plan(
                request_id=request_id,
                goal=analysis.get("goal") or "Demande à clarifier",
                original_request=text,
                analysis=analysis,
                plan=plan,
            )
            result["working"] = working
        return result
