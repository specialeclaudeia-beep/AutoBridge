"""DARA Event System (DES): journal d'événements et notifications locales.

Cette première fondation persiste les événements par Working et permet aux
consommateurs locaux de s'abonner aux événements publiés. Elle ne déclenche
aucune exécution de tâche et ne remplace pas encore un outbox transactionnel.
"""
from __future__ import annotations

import json
import os
import re
import threading
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

EVENT_PROTOCOL = "DARA_EVENT_1.0"
_WORKING_ID_RE = re.compile(r"^WORK-[A-F0-9]{12}$")
_EVENT_TYPE_RE = re.compile(r"^[a-z][a-z0-9]*(?:[._][a-z0-9]+)*$")
_SOURCE_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$")
MAX_PAYLOAD_BYTES = 64 * 1024
MAX_READ_LIMIT = 1000

EventHandler = Callable[[dict[str, Any]], None]


class EventSystemError(ValueError):
    """Erreur de validation, de lecture ou d'écriture du journal DES."""


class JournalStorageError(EventSystemError):
    """Accès au stockage DES impossible, sans présumer un défaut local."""


class JournalDataError(EventSystemError):
    """Anomalie de données limitée au journal d'un Working."""

    reason = "INVALID_JOURNAL_LINE"


class EventIdConflict(JournalDataError):
    reason = "EVENT_ID_CONFLICT"


def _unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    value = dict(pairs)
    if len(value) != len(pairs):
        raise ValueError("Clé JSON dupliquée.")
    return value


def _check_replay(existing: dict[str, Any], event_type: str, source: str, payload: dict[str, Any]) -> None:
    # L'égalité Python confond notamment True et 1. Comparer les types JSON aussi.
    if (existing["event_type"] != event_type or existing["source"] != source
            or json.dumps(existing["payload"], sort_keys=True) != json.dumps(payload, sort_keys=True)):
        raise EventIdConflict(
            f"Identifiant d'événement {existing['event_id']} réutilisé avec un contenu différent."
        )


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds")


def _json_copy(value: Any) -> Any:
    try:
        return json.loads(json.dumps(value, ensure_ascii=False, allow_nan=False))
    except (TypeError, ValueError) as exc:
        raise EventSystemError("La charge utile doit être sérialisable en JSON standard.") from exc


def validate_event_data(
    event_id: str, event_type: str, source: str, payload: dict[str, Any],
) -> dict[str, Any]:
    """Contrôle DES pur, utilisable sur une outbox entière avant tout accès au journal."""
    if not isinstance(event_id, str) or not re.fullmatch(r"[A-Za-z0-9_-]{8,64}", event_id):
        raise EventSystemError("Identifiant d'événement invalide.")
    if not isinstance(event_type, str) or not _EVENT_TYPE_RE.fullmatch(event_type):
        raise EventSystemError("Type d'événement invalide.")
    if not isinstance(source, str) or not _SOURCE_RE.fullmatch(source):
        raise EventSystemError("Source d'événement invalide.")
    if not isinstance(payload, dict):
        raise EventSystemError("La charge utile doit être un objet JSON.")
    try:
        safe_payload = _json_copy(payload)
        encoded = json.dumps(safe_payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    except (UnicodeError, RecursionError) as exc:
        raise EventSystemError("Charge utile non représentable en JSON UTF-8.") from exc
    if len(encoded) > MAX_PAYLOAD_BYTES:
        raise EventSystemError("Charge utile trop volumineuse (limite : 64 Kio).")
    return safe_payload


class DAREventSystem:
    """Journal JSONL append-only et bus local de notifications."""

    def __init__(self, storage_directory: str | Path) -> None:
        self.storage_directory = Path(storage_directory)
        self._lock = threading.RLock()
        self._handlers: dict[str, tuple[str | None, EventHandler]] = {}

    def _path_for(self, working_id: str) -> Path:
        if not isinstance(working_id, str) or not _WORKING_ID_RE.fullmatch(working_id):
            raise EventSystemError("Identifiant Working invalide.")
        return self.storage_directory / f"{working_id}.jsonl"

    def _discard_incomplete_tail_locked(self, working_id: str) -> None:
        """Retire une dernière ligne non terminée avant une reprise idempotente.

        Une ligne JSONL n'est engagée qu'une fois son séparateur de fin présent.
        Seul le suffixe après le dernier '\\n' est retiré ; toute ligne terminée
        mais invalide reste une corruption qui doit être signalée.
        """
        path = self._path_for(working_id)
        if not path.exists():
            return
        try:
            with path.open("r+b") as handle:
                handle.seek(0, os.SEEK_END)
                size = handle.tell()
                if size == 0:
                    return
                handle.seek(-1, os.SEEK_END)
                if handle.read(1) == b"\n":
                    return
                handle.seek(0)
                data = handle.read()
                last_complete = data.rfind(b"\n")
                handle.truncate(last_complete + 1)
                handle.flush()
                os.fsync(handle.fileno())
        except OSError as exc:
            raise JournalStorageError(
                f"Impossible de réparer la dernière ligne incomplète du journal : {exc}"
            ) from exc

    def _load_locked(
        self, working_id: str, *, allow_incomplete_tail: bool = False,
    ) -> list[dict[str, Any]]:
        path = self._path_for(working_id)
        events: list[dict[str, Any]] = []
        seen_ids: set[str] = set()
        try:
            try:
                stream = path.open("rb")
            except FileNotFoundError:
                return []
            with stream as handle:
                for number, line in enumerate(handle, 1):
                    if not line.endswith(b"\n"):
                        if allow_incomplete_tail:
                            break
                        raise EventSystemError(f"Événement incomplet à la ligne {number} du journal.")
                    try:
                        event = json.loads(line.decode("utf-8"), object_pairs_hook=_unique_object)
                        if not isinstance(event, dict) or event.get("event_protocol") != EVENT_PROTOCOL:
                            raise ValueError("Enveloppe d'événement invalide.")
                        if event.get("working_id") != working_id:
                            raise ValueError("Working incohérent.")
                        if type(event.get("sequence")) is not int or event["sequence"] != number:
                            raise ValueError("Séquence incohérente.")
                        if not isinstance(event.get("occurred_at"), str) or not event["occurred_at"]:
                            raise ValueError("Horodatage absent.")
                        event_id = event.get("event_id")
                        validate_event_data(
                            event_id, event.get("event_type"), event.get("source"), event.get("payload"),
                        )
                        if event_id in seen_ids:
                            raise ValueError("Identifiant dupliqué.")
                    except (ValueError, RecursionError) as exc:
                        raise JournalDataError(f"Ligne {number} du journal invalide : {exc}") from exc
                    seen_ids.add(event_id)
                    events.append(event)
        except OSError as exc:
            raise JournalStorageError(f"Impossible de lire le journal : {exc}") from exc
        return events

    def journal_health(self, working_id: str) -> dict[str, Any]:
        """Relit tout le journal d'un Working, sans rien réparer ni publier (JNL-01).

        La livraison n'isole un journal abîmé qu'au moment où elle publie (F04 N-a).
        Ce contrôle répond avant un futur DEM : healthy n'est vrai que si chaque ligne
        est terminée et valide. Aucun chemin local n'apparaît dans le résultat.
        """
        path = self._path_for(working_id)
        result: dict[str, Any] = {"working_id": working_id, "healthy": False, "reason": None, "event_count": 0}
        with self._lock:
            try:
                if not path.exists():
                    result["reason"] = "NO_JOURNAL"
                    return result
                events = self._load_locked(working_id)
            except JournalStorageError:
                result["reason"] = "STORAGE_ERROR"
                return result
            except JournalDataError as exc:
                result["reason"] = exc.reason
                return result
            except EventSystemError:
                # Seule une ligne finale sans séparateur lève l'erreur de base ici.
                result["reason"] = "INCOMPLETE_TAIL"
                return result
            except OSError:
                result["reason"] = "STORAGE_ERROR"
                return result
        result.update(healthy=True, event_count=len(events))
        return result

    def check_pending(self, working_id: str, pending: list[dict[str, Any]]) -> None:
        """Vérifie tout le lot sans publier ni acquitter son préfixe."""
        with self._lock:
            # Aucun conflit à chercher sans journal existant. L'ouverture effective
            # lors de la publication reste responsable des erreurs de stockage.
            if not self._path_for(working_id).exists():
                return
            events = self._load_locked(working_id, allow_incomplete_tail=True)
            by_id = {event["event_id"]: event for event in events}
            for item in pending:
                existing = by_id.get(item["event_id"])
                if existing is not None:
                    _check_replay(existing, item["event_type"], item["source"], item["payload"])

    def publish(
        self,
        working_id: str,
        event_type: str,
        payload: dict[str, Any],
        *,
        source: str,
        event_id: str | None = None,
    ) -> dict[str, Any]:
        """Persiste un nouvel événement ; un identifiant déjà utilisé est refusé."""
        return self._publish(
            working_id, event_type, payload, source=source,
            event_id=event_id, idempotent=False,
        )

    def publish_idempotent(
        self,
        working_id: str,
        event_type: str,
        payload: dict[str, Any],
        *,
        source: str,
        event_id: str,
    ) -> dict[str, Any]:
        """Persiste une seule fois un événement identifié de manière stable.

        Une répétition avec le même identifiant et le même contenu retourne
        l'événement déjà journalisé, sans réécriture ni seconde notification.
        Le même identifiant associé à un contenu différent est une erreur.
        """
        if not isinstance(event_id, str):
            raise EventSystemError("L'identifiant d'un événement idempotent est requis.")
        return self._publish(
            working_id, event_type, payload, source=source,
            event_id=event_id, idempotent=True,
        )

    def _publish(
        self,
        working_id: str,
        event_type: str,
        payload: dict[str, Any],
        *,
        source: str,
        event_id: str | None,
        idempotent: bool,
    ) -> dict[str, Any]:
        """Implémentation commune de publication sous verrou de journal."""
        self._path_for(working_id)
        if event_id is None:
            event_id = uuid.uuid4().hex
        safe_payload = validate_event_data(event_id, event_type, source, payload)

        with self._lock:
            events = self._load_locked(working_id, allow_incomplete_tail=idempotent)
            existing = next((item for item in events if item["event_id"] == event_id), None)
            if existing is not None:
                if not idempotent:
                    raise EventSystemError("Identifiant d'événement déjà utilisé pour ce Working.")
                _check_replay(existing, event_type, source, safe_payload)
            if idempotent:
                self._discard_incomplete_tail_locked(working_id)
            if existing is not None:
                return {
                    "event": _json_copy(existing),
                    "delivery_errors": [],
                    "duplicate": True,
                }

            event = {
                "event_protocol": EVENT_PROTOCOL,
                "event_id": event_id,
                "sequence": len(events) + 1,
                "occurred_at": _utc_now(),
                "working_id": working_id,
                "event_type": event_type,
                "source": source,
                "payload": safe_payload,
            }
            path = self._path_for(working_id)
            try:
                self.storage_directory.mkdir(parents=True, exist_ok=True)
                with path.open("a", encoding="utf-8", newline="\n") as handle:
                    handle.write(json.dumps(event, ensure_ascii=False, separators=(",", ":"), allow_nan=False))
                    handle.write("\n")
                    handle.flush()
                    import os
                    os.fsync(handle.fileno())
                handlers = [
                    callback for subscribed_type, callback in self._handlers.values()
                    if subscribed_type is None or subscribed_type == event_type
                ]
            except OSError as exc:
                raise JournalStorageError(f"Impossible de persister l'événement : {exc}") from exc

        delivery_errors: list[str] = []
        for callback in handlers:
            try:
                callback(_json_copy(event))
            except Exception as exc:  # L'événement persisté reste lisible même si un abonné échoue.
                delivery_errors.append(type(exc).__name__)
        result = {"event": event, "delivery_errors": delivery_errors}
        if idempotent:
            result["duplicate"] = False
        return result

    def read_events(
        self,
        working_id: str,
        *,
        after_sequence: int = 0,
        limit: int = 500,
    ) -> list[dict[str, Any]]:
        if isinstance(after_sequence, bool) or not isinstance(after_sequence, int) or after_sequence < 0:
            raise EventSystemError("'after_sequence' doit être un entier positif ou nul.")
        if isinstance(limit, bool) or not isinstance(limit, int) or not 1 <= limit <= MAX_READ_LIMIT:
            raise EventSystemError(f"'limit' doit être compris entre 1 et {MAX_READ_LIMIT}.")
        with self._lock:
            events = self._load_locked(working_id)
            selected = [event for event in events if event["sequence"] > after_sequence][:limit]
            return _json_copy(selected)

    def subscribe(self, handler: EventHandler, *, event_type: str | None = None) -> str:
        if not callable(handler):
            raise EventSystemError("Le gestionnaire d'événement doit être appelable.")
        if event_type is not None and (
            not isinstance(event_type, str) or not _EVENT_TYPE_RE.fullmatch(event_type)
        ):
            raise EventSystemError("Type d'événement invalide.")
        token = uuid.uuid4().hex
        with self._lock:
            self._handlers[token] = (event_type, handler)
        return token

    def unsubscribe(self, token: str) -> bool:
        with self._lock:
            return self._handlers.pop(token, None) is not None
