"""DEP-01 — contrôle strict des dépendances d'un plan avant un futur DEM.

Ce module ne fait que lire. Il ne modifie ni le Working ni le registre, ne démarre
rien et n'accorde aucune autorisation. Il répond à une seule question : chaque tâche
résolue vise-t-elle un composant dont toute la chaîne de dépendances est liée à une
implémentation et READY à cet instant ?

La planification (Working, catalogue) garde sa règle actuelle : une fiche BUSY ou
NOT_BOUND peut y satisfaire une dépendance (CAT-O4). Le futur DEM devra appeler ce
contrôle, en plus de l'autorisation, juste avant toute exécution.
"""
from __future__ import annotations

from typing import Any

from .capability_index import CapabilityIndex
from .event_system import DAREventSystem

READINESS_PROTOCOL = "AB_EXECUTION_READINESS_0.1"

# Liste blanche : seul un Working complet et revu peut un jour passer au DEM.
# WAITING_FOR_INPUT, PAUSED, UNAVAILABLE, etc. bloquent toujours.
_EXECUTABLE_STATUSES = {"READY_FOR_REVIEW"}


def plan_execution_readiness(index: CapabilityIndex, working: dict[str, Any]) -> dict[str, Any]:
    """Évalue, tâche par tâche, la chaîne de dépendances des composants épinglés."""
    if not isinstance(working, dict) or not isinstance(working.get("tasks"), list):
        raise ValueError("Working invalide : liste de tâches absente.")
    results = []
    for task in working["tasks"]:
        if not isinstance(task, dict) or not isinstance(task.get("task_id"), str):
            raise ValueError("Working invalide : tâche sans identifiant.")
        component = task.get("component")
        component_id = component.get("component_id") if isinstance(component, dict) else None
        if task.get("resolution_status") != "RESOLVED" or not isinstance(component_id, str):
            results.append({
                "task_id": task["task_id"],
                "component_id": component_id,
                "executable": False,
                "blockers": [{"component_id": "-", "reason": "TASK_NOT_RESOLVED", "path": []}],
            })
            continue
        readiness = index.execution_readiness(component_id)
        results.append({
            "task_id": task["task_id"],
            "component_id": component_id,
            "executable": readiness["executable"],
            "blockers": readiness["blockers"],
        })
    return {
        "readiness_protocol": READINESS_PROTOCOL,
        "working_id": working.get("working_id"),
        "working_status": working.get("status"),
        "executable": bool(results) and all(item["executable"] for item in results),
        "tasks": results,
        "execution_enabled": False,
        "authorization_required": True,
    }


def working_journal_readiness(events: DAREventSystem, working: dict[str, Any]) -> dict[str, Any]:
    """JNL-01 (F04 N-a / N-b) : journal relu en entier, rien en attente, état normal.

    READY ou une validation PASSED ne prouvent ni la santé du journal ni que les
    événements du Working ont été publiés. Lecture seule : aucune réparation.
    """
    if not isinstance(working, dict) or not isinstance(working.get("working_id"), str):
        raise ValueError("Working invalide : identifiant absent.")
    blockers = []
    status = working.get("status")
    if status not in _EXECUTABLE_STATUSES:
        blockers.append({"reason": "WORKING_STATUS", "detail": str(status)})
    outbox = working.get("event_outbox", [])
    if not isinstance(outbox, list) or outbox or working.get("event_delivery_status") == "PENDING":
        blockers.append({
            "reason": "EVENTS_PENDING",
            "detail": str(len(outbox)) if isinstance(outbox, list) else "invalid",
        })
    health = events.journal_health(working["working_id"])
    if not health["healthy"]:
        blockers.append({"reason": health["reason"], "detail": "journal"})
    return {
        "readiness_protocol": READINESS_PROTOCOL,
        "working_id": working["working_id"],
        "executable": not blockers,
        "blockers": blockers,
        "journal_event_count": health["event_count"],
        "execution_enabled": False,
        "authorization_required": True,
    }


def pre_dem_readiness(
    index: CapabilityIndex, events: DAREventSystem, working: dict[str, Any],
) -> dict[str, Any]:
    """Réunit DEP-01 et JNL-01. Condition nécessaire, jamais une autorisation."""
    dependencies = plan_execution_readiness(index, working)
    journal = working_journal_readiness(events, working)
    return {
        "readiness_protocol": READINESS_PROTOCOL,
        "working_id": working.get("working_id"),
        "executable": dependencies["executable"] and journal["executable"],
        "dependencies": dependencies,
        "journal": journal,
        "execution_enabled": False,
        "authorization_required": True,
    }
