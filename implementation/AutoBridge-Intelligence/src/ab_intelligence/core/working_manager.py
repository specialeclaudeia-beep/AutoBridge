"""Espaces Working persistants et planification des tâches sans exécution.

Un Working stocke une copie contrôlée d'un plan IPOS, valide son graphe de
 dépendances et calcule les opérations qui pourraient être proposées ensuite.
Cette version ne lance aucun AAAP, PASA, AAVP ni AI Agent.
"""
from __future__ import annotations

import json
import os
import re
import tempfile
import threading
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from ab_intelligence.core.capability_index import CapabilityIndex, CapabilityIndexError, default_data_directory
from ab_intelligence.core.event_system import DAREventSystem

WORKING_PROTOCOL = "AB_WORKING_1.0"
PLAN_PROTOCOL = "AB_IPOS_PLAN_1.0"
MAX_TASKS = 500
_WORKING_ID_RE = re.compile(r"^WORK-[A-F0-9]{12}$")


class WorkingError(ValueError):
    """Erreur de validation ou de gestion d'un espace Working."""


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _json_copy(value: Any) -> Any:
    try:
        return json.loads(json.dumps(value, ensure_ascii=False))
    except (TypeError, ValueError) as exc:
        raise WorkingError("Les données du Working doivent être sérialisables en JSON.") from exc


class WorkingManager:
    """Gère plusieurs espaces de travail isolés, enregistrés séparément sur disque."""

    def __init__(
        self,
        index: CapabilityIndex,
        storage_directory: str | Path | None = None,
        *,
        event_system: DAREventSystem | None = None,
    ) -> None:
        self.index = index
        self.storage_directory = (
            Path(storage_directory) if storage_directory is not None
            else default_data_directory() / "workings"
        )
        self.event_system = event_system
        self._lock = threading.RLock()

    def _path_for(self, working_id: str) -> Path:
        if not isinstance(working_id, str) or not _WORKING_ID_RE.fullmatch(working_id):
            raise WorkingError("Identifiant Working invalide.")
        return self.storage_directory / f"{working_id}.json"

    def _save(self, record: dict[str, Any]) -> None:
        self.storage_directory.mkdir(parents=True, exist_ok=True)
        path = self._path_for(record["working_id"])
        fd, temporary_name = tempfile.mkstemp(
            prefix=f"{record['working_id']}-", suffix=".tmp", dir=str(self.storage_directory)
        )
        try:
            with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
                json.dump(record, handle, ensure_ascii=False, indent=2)
                handle.write("\n")
                handle.flush()
                os.fsync(handle.fileno())
            os.replace(temporary_name, path)
        except Exception:
            try:
                os.unlink(temporary_name)
            except OSError:
                pass
            raise

    def _queue_event(
        self,
        record: dict[str, Any],
        event_type: str,
        *,
        previous_status: str | None,
        changed_task_ids: list[str] | None = None,
    ) -> None:
        """Ajoute l'événement à la même sauvegarde atomique que l'état du Working."""
        if self.event_system is None:
            return
        payload: dict[str, Any] = {
            "request_id": record["request_id"],
            "revision": record["revision"],
            "previous_status": previous_status,
            "status": record["status"],
            "task_count": len(record["tasks"]),
            "transitioned_at": record["updated_at"],
        }
        if changed_task_ids is not None:
            payload["changed_task_ids"] = sorted(set(changed_task_ids))
        outbox = record.setdefault("event_outbox", [])
        if not isinstance(outbox, list):
            raise WorkingError("Outbox Working invalide.")
        outbox.append({
            "event_id": uuid.uuid4().hex,
            "event_type": event_type,
            "source": "working.manager",
            "payload": payload,
        })
        record["event_delivery_status"] = "PENDING"

    def _flush_outbox(self, record: dict[str, Any]) -> None:
        """Publie les événements en attente sans jamais perdre l'outbox.

        Le fichier Working constitue l'outbox durable. Si le DES échoue, l'entrée
        reste en place pour une reprise ultérieure. Si le DES a écrit l'événement
        mais que l'acquittement Working échoue, publish_idempotent évite le doublon
        lors de la prochaine tentative.
        """
        if self.event_system is None:
            return
        pending = record.get("event_outbox", [])
        if not isinstance(pending, list):
            raise WorkingError("Outbox Working invalide.")
        while pending:
            item = pending[0]
            if not isinstance(item, dict):
                raise WorkingError("Entrée Outbox Working invalide.")
            try:
                self.event_system.publish_idempotent(
                    record["working_id"],
                    item["event_type"],
                    item["payload"],
                    source=item["source"],
                    event_id=item["event_id"],
                )
            except Exception:
                # L'état métier et l'outbox sont déjà durables. La reprise
                # réessaiera cette même entrée, avec le même event_id.
                record["event_delivery_status"] = "PENDING"
                return

            record["event_outbox"] = pending[1:]
            pending = record["event_outbox"]
            record["event_delivery_status"] = "PENDING" if pending else "DELIVERED"
            record.pop("event_delivery_error", None)
            # Si cet acquittement échoue, le fichier sur disque conserve l'entrée.
            # Une reprise la republiera de façon idempotente.
            self._save(record)

    def recover_pending_events(self) -> dict[str, int]:
        """Rejoue les outboxes persistées ; à appeler au démarrage du processus."""
        if self.event_system is None or not self.storage_directory.exists():
            return {
                "workings_scanned": 0,
                "events_recovered": 0,
                "events_pending": 0,
                "workings_with_pending_events": 0,
            }
        scanned = recovered = pending_count = pending_workings = 0
        with self._lock:
            for path in sorted(self.storage_directory.glob("WORK-*.json")):
                working_id = path.stem
                if not _WORKING_ID_RE.fullmatch(working_id):
                    continue
                record = self._read(working_id)
                scanned += 1
                before = record.get("event_outbox", [])
                if not isinstance(before, list):
                    raise WorkingError(f"Outbox Working invalide : {working_id}.")
                before_count = len(before)
                if before_count:
                    self._flush_outbox(record)
                    after = record.get("event_outbox", [])
                    remaining = len(after) if isinstance(after, list) else before_count
                    recovered += before_count - remaining
                    if remaining:
                        pending_count += remaining
                        pending_workings += 1
        return {
            "workings_scanned": scanned,
            "events_recovered": recovered,
            "events_pending": pending_count,
            "workings_with_pending_events": pending_workings,
        }

    def _read(self, working_id: str) -> dict[str, Any]:
        path = self._path_for(working_id)
        try:
            with path.open("r", encoding="utf-8") as handle:
                record = json.load(handle)
        except FileNotFoundError as exc:
            raise WorkingError(f"Working inconnu : {working_id}.") from exc
        except (OSError, json.JSONDecodeError) as exc:
            raise WorkingError(f"Impossible de lire le Working {working_id}: {exc}") from exc
        if not isinstance(record, dict) or record.get("working_id") != working_id:
            raise WorkingError(f"Enregistrement Working invalide : {working_id}.")
        if record.get("working_protocol") != WORKING_PROTOCOL:
            raise WorkingError(f"Protocole Working incompatible : {working_id}.")
        return record

    @staticmethod
    def _validate_plan(plan: dict[str, Any]) -> tuple[list[dict[str, Any]], list[list[str]]]:
        if not isinstance(plan, dict) or plan.get("plan_protocol") != PLAN_PROTOCOL:
            raise WorkingError(f"Le plan doit utiliser le protocole {PLAN_PROTOCOL}.")
        if plan.get("execution_started") is not False:
            raise WorkingError("Le Working n'accepte que des plans non exécutés.")
        tasks = plan.get("tasks")
        if not isinstance(tasks, list) or len(tasks) > MAX_TASKS:
            raise WorkingError(f"'tasks' doit être une liste de 0 à {MAX_TASKS} tâches.")

        copied_tasks: list[dict[str, Any]] = []
        by_id: dict[str, dict[str, Any]] = {}
        for raw in tasks:
            if not isinstance(raw, dict):
                raise WorkingError("Chaque tâche doit être un objet.")
            task = _json_copy(raw)
            task_id = task.get("task_id")
            if not isinstance(task_id, str) or not task_id or len(task_id) > 64:
                raise WorkingError("Chaque tâche doit avoir un 'task_id' non vide de 64 caractères maximum.")
            if task_id in by_id:
                raise WorkingError(f"Identifiant de tâche dupliqué : {task_id}.")
            if task.get("type") not in {"EXECUTION", "VERIFICATION"}:
                raise WorkingError(f"Type de tâche invalide pour {task_id}.")
            activation = task.get("required_activation")
            if not isinstance(activation, str) or not activation.strip():
                raise WorkingError(f"La tâche {task_id} doit déclarer 'required_activation'.")
            dependencies = task.get("depends_on", [])
            if not isinstance(dependencies, list) or any(not isinstance(item, str) for item in dependencies):
                raise WorkingError(f"Dépendances invalides pour {task_id}.")
            if len(set(dependencies)) != len(dependencies) or task_id in dependencies:
                raise WorkingError(f"Dépendances dupliquées ou auto-référentes pour {task_id}.")
            priority = task.get("priority")
            if isinstance(priority, bool) or not isinstance(priority, int) or priority < 1:
                raise WorkingError(f"Priorité invalide pour {task_id}.")
            if not isinstance(task.get("inputs", {}), dict):
                raise WorkingError(f"Les entrées de {task_id} doivent être un objet.")
            gate = task.get("gate")
            if gate is not None and gate not in {"BLOCKING", "NON_BLOCKING"}:
                raise WorkingError(f"Type de barrière AAVP invalide pour {task_id}.")
            if task.get("type") == "VERIFICATION":
                target = task.get("target_task")
                if not isinstance(target, str) or not target:
                    raise WorkingError(f"La vérification {task_id} doit indiquer 'target_task'.")
            by_id[task_id] = task
            copied_tasks.append(task)

        for task in copied_tasks:
            task_id = task["task_id"]
            missing = sorted(set(task.get("depends_on", [])) - set(by_id))
            if missing:
                raise WorkingError(f"La tâche {task_id} dépend de tâches inconnues : {missing}.")
            if task.get("target_task") and task["target_task"] not in by_id:
                raise WorkingError(f"La vérification {task_id} cible une tâche inconnue.")
            if task.get("type") == "VERIFICATION" and task.get("target_task") not in task.get("depends_on", []):
                raise WorkingError(f"La vérification {task_id} doit dépendre de sa tâche cible.")

        # Tri topologique par vagues : tous les éléments d'une vague sont
        # indépendants entre eux et peuvent être envisagés en parallèle.
        remaining = {task["task_id"]: set(task.get("depends_on", [])) for task in copied_tasks}
        priorities = {task["task_id"]: task["priority"] for task in copied_tasks}
        waves: list[list[str]] = []
        completed: set[str] = set()
        while remaining:
            wave = [task_id for task_id, deps in remaining.items() if deps.issubset(completed)]
            if not wave:
                raise WorkingError("Le graphe de tâches contient une dépendance circulaire.")
            wave.sort(key=lambda task_id: (priorities[task_id], task_id))
            waves.append(wave)
            completed.update(wave)
            for task_id in wave:
                remaining.pop(task_id)
        return copied_tasks, waves

    def _refresh_task_resolution(self, task: dict[str, Any]) -> bool:
        """Actualise uniquement les métadonnées via le Capability Index ; n'exécute rien."""
        activation = task["required_activation"]
        before = (task.get("component"), task.get("resolution_status"))
        try:
            resolved = self.index.resolve_activation(activation)
            matched = resolved.get("matched_capability", {})
            if resolved.get("runtime_ready") and resolved.get("status") == "READY":
                task["component"] = {
                    "component_id": resolved["component_id"],
                    "category": resolved["category"],
                    "capability_id": matched.get("capability_id"),
                    "activation_name": activation,
                    "required_permissions": matched.get("required_permissions", []),
                    "authorization_required": resolved.get("authorization_required", True),
                }
                task["resolution_status"] = "RESOLVED"
            else:
                task["component"] = {
                    "component_id": resolved["component_id"],
                    "category": resolved["category"],
                    "capability_id": matched.get("capability_id"),
                    "activation_name": activation,
                    "status": resolved.get("status"),
                }
                task["resolution_status"] = "NOT_READY"
        except CapabilityIndexError:
            task["component"] = None
            task["resolution_status"] = "UNRESOLVED"
        after = (task.get("component"), task.get("resolution_status"))
        return before != after

    @staticmethod
    def _refresh_task_states(record: dict[str, Any]) -> bool:
        """Recalcule l'état de revue de chaque tâche depuis les dépendances connues."""
        changed = False
        completed = set(record.get("completed_task_ids", []))
        missing_information = bool(record.get("missing_information"))
        for task in record["tasks"]:
            if missing_information:
                state = "WAITING_FOR_INPUT"
            elif task.get("resolution_status") == "UNRESOLVED":
                state = "WAITING_FOR_CAPABILITY"
            elif task.get("resolution_status") != "RESOLVED":
                state = "WAITING_FOR_COMPONENT"
            elif any(dep not in completed for dep in task.get("depends_on", [])):
                state = "WAITING_FOR_DEPENDENCIES"
            else:
                state = "READY_FOR_REVIEW"
            if task.get("working_task_status") != state:
                task["working_task_status"] = state
                changed = True
        return changed

    @staticmethod
    def _derive_status(record: dict[str, Any]) -> str:
        if record.get("status") in {"PAUSED", "CANCELLED"}:
            return record["status"]
        if record.get("missing_information"):
            return "WAITING_FOR_INPUT"
        if any(task.get("resolution_status") != "RESOLVED" for task in record["tasks"]):
            return "WAITING_FOR_CAPABILITIES"
        if not record["tasks"]:
            return "READY_FOR_REVIEW"
        return "READY_FOR_REVIEW"

    def create_from_plan(
        self,
        *,
        request_id: str,
        goal: str,
        original_request: str,
        analysis: dict[str, Any],
        plan: dict[str, Any],
    ) -> dict[str, Any]:
        if not isinstance(request_id, str) or not request_id.strip():
            raise WorkingError("'request_id' doit être une chaîne non vide.")
        if not isinstance(goal, str) or not goal.strip():
            goal = "Objectif non spécifié"
        if not isinstance(original_request, str):
            raise WorkingError("'original_request' doit être une chaîne.")
        if not isinstance(analysis, dict):
            raise WorkingError("'analysis' doit être un objet.")
        tasks, waves = self._validate_plan(plan)
        missing_information = _json_copy(plan.get("missing_information", []))
        if not isinstance(missing_information, list):
            raise WorkingError("'missing_information' doit être une liste.")

        for task in tasks:
            self._refresh_task_resolution(task)
            if missing_information:
                task["working_task_status"] = "WAITING_FOR_INPUT"
            elif task.get("resolution_status") != "RESOLVED":
                task["working_task_status"] = "WAITING_FOR_CAPABILITY"
            elif task.get("depends_on"):
                task["working_task_status"] = "WAITING_FOR_DEPENDENCIES"
            else:
                task["working_task_status"] = "READY_FOR_REVIEW"

        working_id = f"WORK-{uuid.uuid4().hex[:12].upper()}"
        now = _utc_now()
        record = {
            "working_protocol": WORKING_PROTOCOL,
            "working_id": working_id,
            "request_id": request_id,
            "plan_id": str(plan.get("plan_id") or f"PLAN-{uuid.uuid4().hex[:12].upper()}"),
            "revision": 1,
            "goal": goal,
            "original_request": original_request,
            "analysis": _json_copy(analysis),
            "plan_snapshot": _json_copy(plan),
            "plan_protocol": plan["plan_protocol"],
            "plan_status": plan.get("status"),
            "status": "PLANNING",
            "created_at": now,
            "updated_at": now,
            "paused_from_status": None,
            "missing_information": missing_information,
            "tasks": tasks,
            "dependency_waves": waves,
            "completed_task_ids": [],
            "execution_started": False,
            "execution_enabled": False,
            "capability_index_revision": self.index.status_summary()["revision"],
            "notes": [
                "Le Working organise et suit un plan ; il n'exécute aucun composant dans cette version.",
                "Les tâches prêtes sont des candidates à l'examen, pas des ordres d'exécution.",
            ],
        }
        record["status"] = self._derive_status(record)
        if self.event_system is not None:
            record["event_outbox"] = []
            record["event_delivery_status"] = "DELIVERED"
            self._queue_event(record, "working.created", previous_status=None)
        with self._lock:
            path = self._path_for(working_id)
            if path.exists():
                raise WorkingError("Collision d'identifiant Working ; réessayer la création.")
            self._save(record)
            self._flush_outbox(record)
        return _json_copy(record)

    def get_working(self, working_id: str) -> dict[str, Any]:
        with self._lock:
            record = self._read(working_id)
            self._flush_outbox(record)
            return _json_copy(record)

    def list_workings(self, *, status: str | None = None, limit: int = 50) -> list[dict[str, Any]]:
        if isinstance(limit, bool) or not isinstance(limit, int) or not 1 <= limit <= 200:
            raise WorkingError("'limit' doit être compris entre 1 et 200.")
        if status is not None and status not in {
            "PLANNING", "WAITING_FOR_INPUT", "WAITING_FOR_CAPABILITIES",
            "READY_FOR_REVIEW", "RUNNING", "PAUSED", "COMPLETED", "FAILED", "CANCELLED",
        }:
            raise WorkingError("Statut Working inconnu.")
        if not self.storage_directory.exists():
            return []
        with self._lock:
            records = []
            for path in self.storage_directory.glob("WORK-*.json"):
                working_id = path.stem
                if not _WORKING_ID_RE.fullmatch(working_id):
                    continue
                record = self._read(working_id)
                self._flush_outbox(record)
                if status is not None and record.get("status") != status:
                    continue
                records.append({
                    "working_id": record["working_id"],
                    "request_id": record["request_id"],
                    "plan_id": record["plan_id"],
                    "goal": record["goal"],
                    "status": record["status"],
                    "task_count": len(record["tasks"]),
                    "created_at": record["created_at"],
                    "updated_at": record["updated_at"],
                    "pending_event_count": len(record.get("event_outbox", [])),
                })
            records.sort(key=lambda item: (item["created_at"], item["working_id"]), reverse=True)
            return records[:limit]

    def get_schedule(self, working_id: str) -> dict[str, Any]:
        with self._lock:
            record = self._read(working_id)
            self._flush_outbox(record)
            if record["status"] not in {"PAUSED", "CANCELLED"}:
                previous_status = record["status"]
                before_tasks = {
                    task["task_id"]: (
                        task.get("component"),
                        task.get("resolution_status"),
                        task.get("working_task_status"),
                    )
                    for task in record["tasks"]
                }
                changed = False
                for task in record["tasks"]:
                    changed = self._refresh_task_resolution(task) or changed
                changed = self._refresh_task_states(record) or changed
                changed_task_ids = [
                    task["task_id"] for task in record["tasks"]
                    if before_tasks.get(task["task_id"]) != (
                        task.get("component"),
                        task.get("resolution_status"),
                        task.get("working_task_status"),
                    )
                ]
                new_status = self._derive_status(record)
                if new_status != record["status"]:
                    record["status"] = new_status
                    changed = True
                current_revision = self.index.status_summary()["revision"]
                if current_revision != record.get("capability_index_revision"):
                    record["capability_index_revision"] = current_revision
                    changed = True
                if changed:
                    record["revision"] += 1
                    record["updated_at"] = _utc_now()
                    self._queue_event(
                        record,
                        "working.schedule.updated",
                        previous_status=previous_status,
                        changed_task_ids=changed_task_ids,
                    )
                    self._save(record)
                    self._flush_outbox(record)

            completed = set(record.get("completed_task_ids", []))
            by_id = {task["task_id"]: task for task in record["tasks"]}
            currently_available: list[dict[str, Any]] = []
            blocked: list[dict[str, Any]] = []
            for task in record["tasks"]:
                task_id = task["task_id"]
                if task.get("working_task_status") == "SUCCEEDED":
                    continue
                deps = task.get("depends_on", [])
                pending_deps = [dep for dep in deps if dep not in completed]
                if record["status"] in {"PAUSED", "CANCELLED"}:
                    reason = record["status"]
                elif record.get("missing_information"):
                    reason = "WAITING_FOR_INPUT"
                elif task.get("resolution_status") == "UNRESOLVED":
                    reason = "CAPABILITY_NOT_REGISTERED"
                elif task.get("resolution_status") != "RESOLVED":
                    reason = "COMPONENT_NOT_READY"
                elif pending_deps:
                    reason = "WAITING_FOR_DEPENDENCIES"
                else:
                    reason = None
                if reason is None:
                    currently_available.append({
                        "task_id": task_id,
                        "type": task["type"],
                        "priority": task["priority"],
                        "required_activation": task["required_activation"],
                        "component": task.get("component"),
                        "authorization_required": bool(
                            (task.get("component") or {}).get("authorization_required", True)
                        ),
                        "dispatchable": False,
                    })
                else:
                    blocked.append({"task_id": task_id, "reason": reason, "waiting_for": pending_deps})

            sorted_available = sorted(currently_available, key=lambda item: (item["priority"], item["task_id"]))
            return {
                "working_id": working_id,
                "status": record["status"],
                "revision": record["revision"],
                "dependency_waves": [
                    {
                        "wave": index + 1,
                        "task_ids": wave,
                        "can_run_in_parallel": len(wave) > 1,
                        "capability_states": {
                            task_id: by_id[task_id].get("resolution_status") for task_id in wave
                        },
                    }
                    for index, wave in enumerate(record["dependency_waves"])
                ],
                "currently_available": sorted_available,
                "blocked_tasks": blocked,
                "parallel_candidates": [item["task_id"] for item in sorted_available],
                "execution_enabled": False,
                "execution_started": False,
                "execution_reason": "Le moteur d'exécution et le système d'autorisations ne sont pas encore implémentés.",
                "event_delivery_status": record.get("event_delivery_status", "DISABLED"),
                "pending_event_count": len(record.get("event_outbox", [])),
            }

    def pause(self, working_id: str) -> dict[str, Any]:
        with self._lock:
            record = self._read(working_id)
            if record["status"] == "CANCELLED":
                raise WorkingError("Un Working annulé ne peut pas être mis en pause.")
            if record["status"] != "PAUSED":
                previous_status = record["status"]
                record["paused_from_status"] = previous_status
                record["status"] = "PAUSED"
                record["revision"] += 1
                record["updated_at"] = _utc_now()
                self._queue_event(record, "working.paused", previous_status=previous_status)
                self._save(record)
            self._flush_outbox(record)
            return _json_copy(record)

    def resume(self, working_id: str) -> dict[str, Any]:
        with self._lock:
            record = self._read(working_id)
            if record["status"] == "CANCELLED":
                raise WorkingError("Un Working annulé ne peut pas être repris.")
            if record["status"] == "PAUSED":
                previous_status = record["status"]
                for task in record["tasks"]:
                    self._refresh_task_resolution(task)
                self._refresh_task_states(record)
                record["status"] = "PLANNING"
                record["status"] = self._derive_status(record)
                record["paused_from_status"] = None
                record["revision"] += 1
                record["updated_at"] = _utc_now()
                self._queue_event(record, "working.resumed", previous_status=previous_status)
                self._save(record)
            self._flush_outbox(record)
            return _json_copy(record)

    def cancel(self, working_id: str) -> dict[str, Any]:
        with self._lock:
            record = self._read(working_id)
            if record["status"] != "CANCELLED":
                previous_status = record["status"]
                record["status"] = "CANCELLED"
                record["revision"] += 1
                record["updated_at"] = _utc_now()
                self._queue_event(record, "working.cancelled", previous_status=previous_status)
                self._save(record)
            self._flush_outbox(record)
            return _json_copy(record)
