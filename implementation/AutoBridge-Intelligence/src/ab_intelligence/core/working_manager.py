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

from ab_intelligence.core.capability_index import (
    FINGERPRINT_METHOD, TARGET_FORMAT, CapabilityIndex, canonical_sha256, default_data_directory,
)
from ab_intelligence.core.event_system import (
    DAREventSystem, EventSystemError, JournalDataError, JournalStorageError, validate_event_data,
)

WORKING_PROTOCOL = "AB_WORKING_1.0"
PLAN_PROTOCOL = "AB_IPOS_PLAN_1.0"
MAX_TASKS = 500
_TARGET_FIELDS = {
    "component_id": "TARGET_CHANGED", "category": "TARGET_CHANGED",
    "capability_id": "TARGET_CHANGED", "activation_name": "TARGET_CHANGED",
    "source": "SOURCE_CHANGED", "binding_sha256": "BINDING_CHANGED",
    "authorization_required": "AUTHORIZATION_CHANGED",
    "outputs_sha256": "OUTPUT_CONTRACT_CHANGED", "inputs_sha256": "INPUT_CONTRACT_CHANGED",
    "version": "VERSION_CHANGED", "comparison_fingerprint": "MANIFEST_CHANGED",
}
_TARGET_ERRORS = {
    "LEGACY_UNPROVEN", "TARGET_MISSING", "TARGET_UNPROVEN", "PERMISSIONS_CHANGED", *_TARGET_FIELDS.values(),
}
_WORKING_ID_RE = re.compile(r"^WORK-[A-F0-9]{12}$")


class WorkingError(ValueError):
    """Erreur de validation ou de gestion d'un espace Working."""


class WorkingUnavailableError(WorkingError):
    """Diagnostic local à un seul Working."""

    def __init__(self, message: str, *, reason: str = "INVALID_WORKING_STRUCTURE") -> None:
        super().__init__(message)
        self.reason = reason

    def diagnostic(self, working_id: str) -> dict[str, str]:
        return {
            "working_id": working_id, "status": "UNAVAILABLE",
            "reason": self.reason, "detail": str(self),
        }


class WorkingStructureError(WorkingUnavailableError):
    """Défaut du fichier Working."""


class WorkingJournalError(WorkingUnavailableError):
    """Le journal du Working empêche la livraison de son outbox."""

    def __init__(self, working_id: str, cause: JournalDataError) -> None:
        super().__init__(f"{working_id} [{cause.reason}] {cause}", reason=cause.reason)


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _is_finite(number: float) -> bool:
    return number == number and number not in (float("inf"), float("-inf"))


def _json_copy(value: Any) -> Any:
    try:
        encoded = json.dumps(value, ensure_ascii=False, allow_nan=False)
    except ValueError as exc:
        # O2-N1 : refuser avant toute écriture ou publication DES.
        raise WorkingError("NON_FINITE_NUMBER: les données du Working doivent contenir des nombres finis.") from exc
    except TypeError as exc:
        raise WorkingError("Les données du Working doivent être sérialisables en JSON.") from exc
    return json.loads(encoded)


def _target_difference(pinned: dict[str, Any], candidate: dict[str, Any]) -> str | None:
    # L'empreinte brute reste celle du gel. Ne comparer ni l'horodatage ni
    # l'ordre des permissions, y compris dans l'empreinte de comparaison.
    if set(pinned["required_permissions"]) != set(candidate["required_permissions"]):
        return "PERMISSIONS_CHANGED"
    for field, reason in _TARGET_FIELDS.items():
        if pinned[field] != candidate[field]:
            return reason
    return None


def _target_digest(record: dict[str, Any], task: dict[str, Any]) -> str:
    """Contrôle de cohérence local, sans authentification du fichier Working."""
    return canonical_sha256({
        "working_id": record["working_id"],
        "plan_id": record["plan_id"],
        "plan_revision": record["plan_revision"],
        "task_id": task["task_id"],
        "activation": task["required_activation"],
        "pinned_at": task["pinned_at"],
        "pin_status": task["pin_status"],
        "target": task["component"],
    })


def _has_proof(record: dict[str, Any], task: dict[str, Any]) -> bool:
    target = task.get("component")
    try:
        return (
            isinstance(target, dict)
            and not record.get("ambiguous_json")
            and type(record.get("plan_revision")) is int and record["plan_revision"] > 0
            and task.get("pin_status") == "PINNED_NOT_APPROVED"
            and isinstance(task.get("pinned_at"), str) and bool(task["pinned_at"])
            and target.get("format_version") == TARGET_FORMAT
            and target.get("fingerprint_method") == FINGERPRINT_METHOD
            and all(isinstance(target[key], str) and target[key] for key in (
                "component_id", "version", "category", "capability_id", "manifest_fingerprint",
                "binding_sha256", "activation_name", "source", "comparison_fingerprint", "inputs_sha256",
            ))
            and isinstance(target["required_permissions"], list)
            and all(isinstance(p, str) for p in target["required_permissions"])
            and isinstance(target["authorization_required"], bool)
            and target["activation_name"] == task["required_activation"]
            and isinstance(target["outputs"], dict)
            and target["outputs_sha256"] == canonical_sha256(target["outputs"])
            and task.get("target_sha256") == _target_digest(record, task)
        )
    except (KeyError, TypeError, ValueError, RecursionError):
        return False


def _same_inputs(left: dict[str, Any], right: dict[str, Any]) -> bool:
    """Compare les valeurs JSON sans confondre booléens, entiers et flottants."""
    # Parcours itératif pour ne pas ajouter de limite de récursion à la lecture JSON.
    pending: list[tuple[Any, Any]] = [(left, right)]
    while pending:
        a, b = pending.pop()
        if type(a) is not type(b):
            return False
        if isinstance(a, dict):
            if a.keys() != b.keys():
                return False
            pending.extend((a[key], b[key]) for key in a)
        elif isinstance(a, list):
            if len(a) != len(b):
                return False
            pending.extend(zip(a, b))
        elif a != b:
            return False
    return True


def _changed_task_field(task: dict[str, Any], original: dict[str, Any]) -> str | None:
    """Les deux tâches sont déjà validées. Ignorer les enrichissements Working."""
    absent = object()
    for field in ("type", "target_task", "gate", "priority", "required_activation"):
        if task.get(field, absent) != original.get(field, absent):
            return field
    # Seuls ces deux champs ont un défaut vide. Les doublons sont déjà refusés.
    if set(task.get("depends_on", [])) != set(original.get("depends_on", [])):
        return "depends_on"
    if not _same_inputs(task.get("inputs", {}), original.get("inputs", {})):
        return "inputs"
    return None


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
        self.last_recovery: dict[str, Any] | None = None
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
                json.dump(record, handle, ensure_ascii=False, indent=2, allow_nan=False)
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
        # Valider aussi la nouvelle entrée avant la sauvegarde de la transition.
        self._validate_outbox(record)
        record.pop("event_delivery_error", None)
        record["event_delivery_status"] = "PENDING"

    @staticmethod
    def _validate_outbox(record: dict[str, Any]) -> None:
        """Aucun préfixe publiable tant que la dernière entrée n'est pas validée."""
        pending = record.get("event_outbox", [])
        if not isinstance(pending, list):
            raise WorkingStructureError("event_outbox doit être une liste.", reason="INVALID_EVENT_OUTBOX")
        seen: set[str] = set()
        for position, item in enumerate(pending):
            try:
                if not isinstance(item, dict) or not {"event_id", "event_type", "source", "payload"} <= item.keys():
                    raise EventSystemError("Entrée absente ou incomplète.")
                validate_event_data(item["event_id"], item["event_type"], item["source"], item["payload"])
                if item["event_id"] in seen:
                    raise EventSystemError("Identifiant en double dans l'outbox.")
                seen.add(item["event_id"])
            except EventSystemError as exc:
                raise WorkingStructureError(
                    f"event_outbox[{position}] : {exc}", reason="INVALID_EVENT_OUTBOX",
                ) from exc

    def _check_journal(self, record: dict[str, Any]) -> None:
        # Les adaptateurs de transport sans journal ne proposent que publish_idempotent.
        if isinstance(self.event_system, DAREventSystem):
            try:
                self.event_system.check_pending(record["working_id"], record["event_outbox"])
            except JournalDataError as exc:
                raise WorkingJournalError(record["working_id"], exc) from exc

    @staticmethod
    def _pending(record: dict[str, Any], code: str, scope: str, exc: Exception) -> None:
        # Diagnostic de réponse uniquement. Le fichier contient déjà l'outbox durable.
        record["event_delivery_status"] = "PENDING"
        record["event_delivery_error"] = {
            "code": code, "scope": scope, "detail": f"{type(exc).__name__}: {exc}",
        }

    def _commit_transition(self, record: dict[str, Any]) -> None:
        """Sépare l'écriture de la transition de la livraison puis de l'acquittement."""
        self._check_journal(record)
        self._save(record)
        self._deliver_transition(record, just_saved=True)

    def _deliver_transition(self, record: dict[str, Any], *, just_saved: bool = False) -> None:
        # Une demande répétée sans changement ne doit pas créer une nouvelle révision.
        try:
            self._flush_outbox(record)
        except JournalStorageError as exc:
            self._pending(record, "DES_STORAGE_ERROR", "GLOBAL", exc)
        except WorkingJournalError as exc:
            if not just_saved:
                raise
            # Conflit apparu entre le contrôle et la publication. La transition
            # reste durable mais ne peut pas rendre le plan disponible.
            self._pending(record, exc.reason, "WORKING", exc)
            if record["status"] not in {"PAUSED", "CANCELLED"}:
                record["persisted_status"] = record["status"]
                record["status"] = "UNAVAILABLE"
        except OSError as exc:
            self._pending(record, "WORKING_ACK_ERROR", "GLOBAL", exc)

    def _flush_outbox(self, record: dict[str, Any]) -> None:
        """Préserve toute entrée jusqu'à la sauvegarde effective de son acquittement."""
        if self.event_system is None:
            return
        pending = record.get("event_outbox", [])
        if len(pending) > 1:
            self._check_journal(record)
        while pending:
            item = pending[0]
            try:
                self.event_system.publish_idempotent(
                    record["working_id"], item["event_type"], item["payload"],
                    source=item["source"], event_id=item["event_id"],
                )
            except JournalDataError as exc:
                raise WorkingJournalError(record["working_id"], exc) from exc
            except OSError as exc:
                self._pending(record, "TRANSPORT_ERROR", "TRANSPORT", exc)
                return

            acknowledged = dict(record, event_outbox=pending[1:])
            acknowledged["event_delivery_status"] = "PENDING" if acknowledged["event_outbox"] else "DELIVERED"
            acknowledged.pop("event_delivery_error", None)
            self._save(acknowledged)
            record.pop("event_delivery_error", None)
            record.update(acknowledged)
            pending = record["event_outbox"]

    def _working_ids(self) -> list[str]:
        # glob() et exists() peuvent ignorer des erreurs d'accès au répertoire.
        try:
            paths = list(self.storage_directory.iterdir())
        except FileNotFoundError:
            return []
        return sorted(
            path.stem for path in paths
            if path.suffix == ".json" and _WORKING_ID_RE.fullmatch(path.stem)
        )

    def recover_pending_events(self) -> dict[str, Any]:
        """Isole les anomalies locales de plan ou de journal. Les pannes de stockage remontent."""
        with self._lock:
            self.last_recovery = None
            ids = self._working_ids() if self.event_system is not None else []
            recovered = pending_count = 0
            unavailable = []
            delivery_pending = []
            for working_id in ids:
                try:
                    record = self._read(working_id)
                except WorkingStructureError as exc:
                    unavailable.append(exc.diagnostic(working_id))
                    continue
                before_count = len(record.get("event_outbox", []))
                if before_count:
                    try:
                        self._flush_outbox(record)
                    except WorkingJournalError as exc:
                        unavailable.append(exc.diagnostic(working_id))
                    remaining = len(record["event_outbox"])
                    recovered += before_count - remaining
                    if remaining:
                        pending_count += remaining
                        delivery_pending.append(working_id)
            summary = {
                "workings_scanned": len(ids),
                "events_recovered": recovered,
                "events_pending": pending_count,
                "workings_with_pending_events": len(delivery_pending),
                "unavailable_workings": unavailable,
                "delivery_pending": delivery_pending,
            }
            self.last_recovery = _json_copy(summary)
            return summary

    def _read(self, working_id: str) -> dict[str, Any]:
        path = self._path_for(working_id)
        ambiguous = False
        duplicate_outbox = False
        non_finite = False

        def note_constant(value: str) -> float:
            nonlocal non_finite
            non_finite = True
            return float(value)

        def note_float(text: str) -> float:
            # 1e999 est lu comme un infini par json : le signaler comme NaN et Infinity.
            nonlocal non_finite
            number = float(text)
            if not _is_finite(number):
                non_finite = True
            return number

        def check_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
            nonlocal ambiguous, duplicate_outbox
            result = dict(pairs)
            if len(result) != len(pairs):
                ambiguous = True
                if sum(key == "event_outbox" for key, _ in pairs) > 1:
                    duplicate_outbox = True
            return result

        try:
            with path.open("r", encoding="utf-8") as handle:
                record = json.load(
                    handle, object_pairs_hook=check_keys,
                    parse_constant=note_constant, parse_float=note_float,
                )
        except FileNotFoundError as exc:
            raise WorkingError(f"Working inconnu : {working_id}.") from exc
        except OSError as exc:
            raise WorkingError(f"Impossible de lire le Working {working_id}: {exc}") from exc
        except UnicodeDecodeError as exc:
            raise WorkingStructureError(
                f"{working_id} : encodage UTF-8 invalide.", reason="INVALID_WORKING_UTF8",
            ) from exc
        except (ValueError, RecursionError) as exc:
            raise WorkingStructureError(
                f"{working_id} : JSON illisible ({exc}).", reason="INVALID_WORKING_JSON",
            ) from exc
        try:
            if not isinstance(record, dict):
                raise WorkingStructureError("La racine JSON doit être un objet.")
            if record.get("working_id") != working_id:
                raise WorkingStructureError("Identifiant interne différent du nom du fichier.")
            if record.get("working_protocol") != WORKING_PROTOCOL:
                raise WorkingStructureError("Protocole Working incompatible.", reason="INCOMPATIBLE_PROTOCOL")
            snapshot = record.get("plan_snapshot")
            if record.get("plan_protocol", PLAN_PROTOCOL) != PLAN_PROTOCOL or (
                isinstance(snapshot, dict) and snapshot.get("plan_protocol", PLAN_PROTOCOL) != PLAN_PROTOCOL
            ):
                raise WorkingStructureError("Protocole de plan incompatible.", reason="INCOMPATIBLE_PROTOCOL")
            if duplicate_outbox:
                raise WorkingStructureError("Clé event_outbox dupliquée.", reason="INVALID_EVENT_OUTBOX")
            if ambiguous:
                record["ambiguous_json"] = True
                if record.get("event_outbox"):
                    raise WorkingStructureError("Clé JSON dupliquée, reprise de l'outbox ambiguë.")
            self._validate_outbox(record)
            if non_finite:
                # O2-N1 : ancien fichier écrit avant le refus à la création. Isoler sans réécrire.
                raise WorkingStructureError("Nombre non fini dans le fichier.", reason="NON_FINITE_NUMBER")
            self._validate_working_structure(record)
        except WorkingStructureError as exc:
            raise WorkingStructureError(f"{working_id} : {exc}", reason=exc.reason) from exc
        return record

    @staticmethod
    def _tasks_by_id(tasks: Any) -> dict[str, dict[str, Any]]:
        """Contrôle les tâches sans les modifier ni recalculer les vagues persistées."""
        if not isinstance(tasks, list) or len(tasks) > MAX_TASKS:
            raise WorkingStructureError(f"'tasks' doit être une liste de 0 à {MAX_TASKS} tâches.")

        by_id: dict[str, dict[str, Any]] = {}
        for task in tasks:
            if not isinstance(task, dict):
                raise WorkingStructureError("Chaque tâche doit être un objet.")
            task_id = task.get("task_id")
            if not isinstance(task_id, str) or not task_id.strip() or len(task_id) > 64:
                raise WorkingStructureError("Chaque tâche doit avoir un 'task_id' non vide de 64 caractères maximum.")
            if task_id in by_id:
                raise WorkingStructureError(f"Identifiant de tâche dupliqué : {task_id}.")
            if task.get("type") not in ("EXECUTION", "VERIFICATION"):
                raise WorkingStructureError(f"Champ 'type' invalide pour {task_id}.")
            activation = task.get("required_activation")
            if not isinstance(activation, str) or not activation.strip():
                raise WorkingStructureError(f"La tâche {task_id} doit déclarer 'required_activation'.")
            dependencies = task.get("depends_on", [])
            if not isinstance(dependencies, list) or any(not isinstance(item, str) for item in dependencies):
                raise WorkingStructureError(f"Dépendances 'depends_on' invalides pour {task_id}.")
            if len(set(dependencies)) != len(dependencies) or task_id in dependencies:
                raise WorkingStructureError(f"Dépendances 'depends_on' dupliquées ou auto-référentes pour {task_id}.")
            priority = task.get("priority")
            if isinstance(priority, bool) or not isinstance(priority, int) or priority < 1:
                raise WorkingStructureError(f"Priorité 'priority' invalide pour {task_id}.")
            if not isinstance(task.get("inputs", {}), dict):
                raise WorkingStructureError(f"Les entrées 'inputs' de {task_id} doivent être un objet.")
            gate = task.get("gate")
            if gate is not None and gate not in ("BLOCKING", "NON_BLOCKING"):
                raise WorkingStructureError(f"Barrière AAVP 'gate' invalide pour {task_id}.")
            if task.get("type") == "VERIFICATION":
                target = task.get("target_task")
                if not isinstance(target, str) or not target:
                    raise WorkingStructureError(f"La vérification {task_id} doit indiquer 'target_task'.")
            by_id[task_id] = task

        for task in by_id.values():
            task_id = task["task_id"]
            if set(task.get("depends_on", [])) - by_id.keys():
                raise WorkingStructureError(f"La tâche {task_id} a des dépendances 'depends_on' inconnues.")
            target = task.get("target_task")
            if target is not None and (not isinstance(target, str) or target not in by_id):
                raise WorkingStructureError(f"La vérification {task_id} a une cible 'target_task' inconnue.")
            if task.get("type") == "VERIFICATION" and task.get("target_task") not in task.get("depends_on", []):
                raise WorkingStructureError(f"La vérification {task_id} doit inclure 'target_task' dans 'depends_on'.")

        return by_id

    @staticmethod
    def _validate_plan(plan: dict[str, Any]) -> tuple[list[dict[str, Any]], list[list[str]]]:
        if not isinstance(plan, dict) or plan.get("plan_protocol") != PLAN_PROTOCOL:
            raise WorkingError(f"Le plan doit utiliser le protocole {PLAN_PROTOCOL}.")
        if plan.get("execution_started") is not False:
            raise WorkingError("Le Working n'accepte que des plans non exécutés.")
        by_id = WorkingManager._tasks_by_id(plan.get("tasks"))
        copied_tasks = _json_copy(list(by_id.values()))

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

    def get_historical_contract(
        self, *, working_id: str, plan_id: str, plan_revision: int, task_id: str, capability_id: str,
    ) -> dict[str, Any]:
        """Lit la preuve persistée sans consulter le catalogue ni vider l'outbox."""
        with self._lock:
            record = self._read(working_id)
        if (
            not isinstance(plan_id, str) or not plan_id or record.get("plan_id") != plan_id
            or type(plan_revision) is not int or plan_revision < 1
            or type(record.get("plan_revision")) is not int
            or record["plan_revision"] != plan_revision
            or not isinstance(task_id, str) or not task_id
            or not isinstance(capability_id, str) or not capability_id
            or not isinstance(record.get("tasks"), list)
        ):
            raise WorkingError("Référence de plan ou de tâche invalide.")
        matches = [t for t in record["tasks"] if isinstance(t, dict) and t.get("task_id") == task_id]
        if len(matches) != 1 or not _has_proof(record, matches[0]):
            raise WorkingError("Preuve historique absente ou incohérente.")
        target = matches[0]["component"]
        if target.get("capability_id") != capability_id:
            raise WorkingError("Capacité différente de celle de la tâche.")
        return target

    def _refresh_targets(self, record: dict[str, Any], *, preview: bool = False) -> None:
        """Une lecture seule peut invalider une cible, jamais en créer une."""
        # L'ancien format pouvait revenir à UNRESOLVED après disparition d'une cible.
        # Un marqueur moderne même incomplet exclut ce diagnostic de format ancien.
        legacy = "plan_revision" not in record and not any(
            {"pin_status", "pinned_at", "target_sha256"} & task.keys()
            or isinstance(task.get("component"), dict) and "format_version" in task["component"]
            for task in record["tasks"]
        )
        if legacy:
            for task in record["tasks"]:
                task["resolution_status"] = "LEGACY_UNPROVEN"
            return
        revision, targets = self.index.resolve_working_targets(
            task["required_activation"] for task in record["tasks"]
        )
        if not preview:
            record["capability_index_revision"] = revision
        for task in record["tasks"]:
            status, candidate = targets.get(task["required_activation"], (None, None))
            # Seule une nouvelle tâche jamais résolue possède ce marqueur explicite.
            previous = task.get("component")
            pending = (
                task.get("pin_status") == "PENDING" and "pinned_at" not in task
                and not record.get("ambiguous_json")
                and "target_sha256" in task and task["target_sha256"] is None
                and task.get("resolution_status") in ("UNRESOLVED", "NOT_READY")
                and type(record.get("plan_revision")) is int and record["plan_revision"] == 1
                and (previous is None or isinstance(previous, dict) and "status" in previous)
            )
            if pending:
                if preview:
                    continue
                if candidate is None:
                    task["component"] = None
                    task["resolution_status"] = "UNRESOLVED"
                elif status != "READY":
                    task["component"] = {
                        key: candidate[key] for key in
                        ("component_id", "category", "capability_id", "activation_name")
                    }
                    task["component"]["status"] = status
                    task["resolution_status"] = "NOT_READY"
                else:
                    task["component"] = candidate
                    task["pin_status"] = "PINNED_NOT_APPROVED"
                    task["pinned_at"] = _utc_now()
                    task["target_sha256"] = _target_digest(record, task)
                    task["resolution_status"] = "RESOLVED"
            elif not _has_proof(record, task):
                task["resolution_status"] = "TARGET_UNPROVEN"
            elif candidate is None:
                task["resolution_status"] = "TARGET_MISSING"
            elif difference := _target_difference(task["component"], candidate):
                task["resolution_status"] = difference
            else:
                task["resolution_status"] = "RESOLVED" if status == "READY" else "NOT_READY"

    def _review_availability(self, record: dict[str, Any]) -> None:
        if record["status"] not in {"PAUSED", "CANCELLED"}:
            self._refresh_targets(record, preview=True)
            self._refresh_task_states(record)
            record["status"] = self._derive_status(record)

    @staticmethod
    def _refresh_task_states(record: dict[str, Any]) -> None:
        """Recalcule l'état de revue de chaque tâche depuis les dépendances connues."""
        completed = set(record.get("completed_task_ids", []))
        missing_information = bool(record.get("missing_information"))
        blocked = any(t.get("resolution_status") in _TARGET_ERRORS for t in record["tasks"])
        for task in record["tasks"]:
            if blocked:
                state = "REVISION_REQUIRED"
            elif missing_information:
                state = "WAITING_FOR_INPUT"
            elif task.get("resolution_status") == "UNRESOLVED":
                state = "WAITING_FOR_CAPABILITY"
            elif task.get("resolution_status") != "RESOLVED":
                state = "WAITING_FOR_COMPONENT"
            elif any(dep not in completed for dep in task.get("depends_on", [])):
                state = "WAITING_FOR_DEPENDENCIES"
            else:
                state = "READY_FOR_REVIEW"
            task["working_task_status"] = state

    @staticmethod
    def _derive_status(record: dict[str, Any]) -> str:
        if record.get("status") in {"PAUSED", "CANCELLED"}:
            return record["status"]
        if any(t.get("resolution_status") in _TARGET_ERRORS for t in record["tasks"]):
            return "REVISION_REQUIRED"
        if record.get("missing_information"):
            return "WAITING_FOR_INPUT"
        if any(task.get("resolution_status") != "RESOLVED" for task in record["tasks"]):
            return "WAITING_FOR_CAPABILITIES"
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
            # La preuve relève du Working et ne peut pas être importée du plan.
            if {"target_sha256", "pin_status", "pinned_at"} & task.keys():
                raise WorkingError("Une tâche Working ne peut pas être réimportée comme tâche IPOS.")
            task["pin_status"] = "PENDING"
            task["target_sha256"] = None
            task["resolution_status"] = "UNRESOLVED"
            task["component"] = None

        working_id = f"WORK-{uuid.uuid4().hex[:12].upper()}"
        now = _utc_now()
        record = {
            "working_protocol": WORKING_PROTOCOL,
            "working_id": working_id,
            "request_id": request_id,
            "plan_id": str(plan.get("plan_id") or f"PLAN-{uuid.uuid4().hex[:12].upper()}"),
            # Un seul plan par Working. Les transitions DES incrémentent revision.
            "plan_revision": 1,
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
            "notes": [
                "Le Working organise et suit un plan ; il n'exécute aucun composant dans cette version.",
                "Les tâches prêtes sont des candidates à l'examen, pas des ordres d'exécution.",
            ],
        }
        self._refresh_targets(record)
        for original, task in zip(record["plan_snapshot"]["tasks"], tasks):
            if original.get("resolution_status") == "RESOLVED":
                previous = original.get("component")
                if (
                    task["resolution_status"] != "RESOLVED" or not isinstance(previous, dict)
                    or not {"component_id", "capability_id", "activation_name"} <= previous.keys()
                    or any(task["component"].get(k) != v for k, v in previous.items()
                           if k != "required_permissions")
                    or not isinstance(previous.get("required_permissions"), list)
                    or not all(isinstance(p, str) for p in previous["required_permissions"])
                    or set(task["component"]["required_permissions"]) != set(previous["required_permissions"])
                ):
                    raise WorkingError("La cible IPOS a changé avant la création du Working.")
        self._refresh_task_states(record)
        record["status"] = self._derive_status(record)
        if self.event_system is not None:
            record["event_outbox"] = []
            record["event_delivery_status"] = "DELIVERED"
            self._queue_event(record, "working.created", previous_status=None)
        with self._lock:
            path = self._path_for(working_id)
            if path.exists():
                raise WorkingError("Collision d'identifiant Working ; réessayer la création.")
            self._commit_transition(record)
        return _json_copy(record)

    def get_working(self, working_id: str) -> dict[str, Any]:
        with self._lock:
            record = self._read(working_id)
            self._flush_outbox(record)
            self._review_availability(record)
            return _json_copy(record)

    @staticmethod
    def _validate_working_structure(record: dict[str, Any]) -> None:
        """Contrôle la structure avant toute résolution, restitution ou transition."""
        for key in ("request_id", "plan_id", "goal", "status", "created_at", "updated_at"):
            if not isinstance(record.get(key), str):
                raise WorkingStructureError(f"Champ Working invalide : {key}.")
        if type(record.get("revision")) is not int or record["revision"] < 1:
            raise WorkingStructureError("Compteur Working invalide.")
        completed = record.get("completed_task_ids", [])
        if not isinstance(completed, list) or not all(isinstance(item, str) for item in completed):
            raise WorkingStructureError("Identifiants de tâches terminées invalides.")

        tasks = WorkingManager._tasks_by_id(record.get("tasks"))
        snapshot = record.get("plan_snapshot")
        if not isinstance(snapshot, dict):
            raise WorkingStructureError("Instantané de plan absent ou invalide.")
        original = WorkingManager._tasks_by_id(snapshot.get("tasks"))
        if tasks.keys() != original.keys():
            raise WorkingStructureError("Les tâches diffèrent de celles de l'instantané du plan.")

        for task_id, task in tasks.items():
            field = _changed_task_field(task, original[task_id])
            if field is not None:
                detail = f"Tâche {task_id}, champ {field} différent de l'instantané du plan."
                if (field == "required_activation" and task.get("pin_status") == "PINNED_NOT_APPROVED"
                        and not _has_proof(record, task)):
                    detail += " TARGET_UNPROVEN."
                raise WorkingStructureError(detail, reason="TASK_CONTENT_MISMATCH")

        waves = record.get("dependency_waves")
        if not isinstance(waves, list):
            raise WorkingStructureError("Liste de vagues invalide.")
        seen: set[str] = set()
        for wave in waves:
            if not isinstance(wave, list) or not wave:
                raise WorkingStructureError("Vague vide ou invalide.")
            current: set[str] = set()
            for task_id in wave:
                if not isinstance(task_id, str) or task_id not in tasks:
                    raise WorkingStructureError("Tâche inconnue dans une vague.")
                if task_id in current or task_id in seen:
                    raise WorkingStructureError("Tâche dupliquée dans les vagues.")
                if not seen.issuperset(tasks[task_id].get("depends_on", [])):
                    raise WorkingStructureError("Dépendance absente des vagues antérieures.")
                current.add(task_id)
            seen.update(current)
        if seen != tasks.keys():
            raise WorkingStructureError("Tâche absente des vagues.")

    def list_workings(self, *, status: str | None = None, limit: int = 50) -> list[dict[str, Any]]:
        if isinstance(limit, bool) or not isinstance(limit, int) or not 1 <= limit <= 200:
            raise WorkingError("'limit' doit être compris entre 1 et 200.")
        if status is not None and status not in {
            "PLANNING", "WAITING_FOR_INPUT", "WAITING_FOR_CAPABILITIES", "REVISION_REQUIRED", "UNAVAILABLE",
            "READY_FOR_REVIEW", "RUNNING", "PAUSED", "COMPLETED", "FAILED", "CANCELLED",
        }:
            raise WorkingError("Statut Working inconnu.")
        with self._lock:
            records = []
            for working_id in self._working_ids():
                try:
                    record = self._read(working_id)
                    self._flush_outbox(record)
                except WorkingUnavailableError as exc:
                    if status in {None, "UNAVAILABLE"}:
                        records.append({
                            **exc.diagnostic(working_id),
                            "request_id": None, "plan_id": None, "goal": None,
                            "task_count": None,
                            "pending_event_count": (
                                len(record["event_outbox"]) if isinstance(exc, WorkingJournalError) else None
                            ),
                            "created_at": "", "updated_at": "",
                        })
                    continue
                self._review_availability(record)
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

                def state(task: dict[str, Any]) -> tuple[Any, ...]:
                    return (
                        task.get("component"), task.get("resolution_status"),
                        task.get("working_task_status"), task.get("target_sha256"),
                    )

                before_tasks = {task["task_id"]: state(task) for task in record["tasks"]}
                previous_revision = record.get("capability_index_revision")
                self._refresh_targets(record)
                self._refresh_task_states(record)
                changed_task_ids = [
                    task["task_id"] for task in record["tasks"]
                    if before_tasks[task["task_id"]] != state(task)
                ]
                record["status"] = self._derive_status(record)
                changed = (
                    bool(changed_task_ids) or previous_status != record["status"]
                    or previous_revision != record["capability_index_revision"]
                )
                if changed:
                    record["revision"] += 1
                    record["updated_at"] = _utc_now()
                    self._queue_event(
                        record,
                        "working.schedule.updated",
                        previous_status=previous_status,
                        changed_task_ids=changed_task_ids,
                    )
                    self._commit_transition(record)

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
                if record["status"] in {"PAUSED", "CANCELLED", "UNAVAILABLE"}:
                    reason = record["status"]
                elif record["status"] == "REVISION_REQUIRED":
                    resolution = task.get("resolution_status")
                    reason = resolution if resolution in _TARGET_ERRORS else "REVISION_REQUIRED"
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
                        "pin_status": task["pin_status"],
                        "pinned_at": task["pinned_at"],
                        "authorization_required": bool(
                            (task.get("component") or {}).get("authorization_required", True)
                        ),
                        "dispatchable": False,
                    })
                else:
                    blocked.append({"task_id": task_id, "reason": reason, "waiting_for": pending_deps})

            sorted_available = sorted(currently_available, key=lambda item: (item["priority"], item["task_id"]))
            execution_reason = "Le moteur d'exécution et le système d'autorisations ne sont pas encore implémentés."
            if record["status"] == "REVISION_REQUIRED":
                if any(task["resolution_status"] == "LEGACY_UNPROVEN" for task in record["tasks"]):
                    execution_reason = "Ancien plan sans preuve fiable. Recréez le plan et demandez un nouvel accord."
                else:
                    execution_reason = "Cible absente, différente ou non prouvée. Nouvelle révision et nouvel accord requis."
            return {
                "working_id": working_id,
                "status": record["status"],
                "plan_id": record["plan_id"],
                "plan_revision": record.get("plan_revision"),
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
                "execution_reason": execution_reason,
                "event_delivery_status": record.get("event_delivery_status", "DISABLED"),
                **{key: record[key] for key in ("event_delivery_error", "persisted_status") if key in record},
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
                self._commit_transition(record)
            else:
                self._deliver_transition(record)
            return _json_copy(record)

    def resume(self, working_id: str) -> dict[str, Any]:
        with self._lock:
            record = self._read(working_id)
            if record["status"] == "CANCELLED":
                raise WorkingError("Un Working annulé ne peut pas être repris.")
            if record["status"] == "PAUSED":
                previous_status = record["status"]
                self._refresh_targets(record)
                self._refresh_task_states(record)
                record["status"] = "PLANNING"
                record["status"] = self._derive_status(record)
                record["paused_from_status"] = None
                record["revision"] += 1
                record["updated_at"] = _utc_now()
                self._queue_event(record, "working.resumed", previous_status=previous_status)
                self._commit_transition(record)
            else:
                self._deliver_transition(record)
            if record["status"] != "UNAVAILABLE":
                self._review_availability(record)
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
                self._commit_transition(record)
            else:
                self._deliver_transition(record)
            return _json_copy(record)
