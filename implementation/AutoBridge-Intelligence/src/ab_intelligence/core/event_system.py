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


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds")


def _json_copy(value: Any) -> Any:
    try:
        return json.loads(json.dumps(value, ensure_ascii=False, allow_nan=False))
    except (TypeError, ValueError) as exc:
        raise EventSystemError("La charge utile doit être sérialisable en JSON standard.") from exc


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
                if handle.read(1) == b"\\n":
                    return
                handle.seek(0)
                data = handle.read()
                last_complete = data.rfind(b"\\n")
                handle.truncate(last_complete + 1)
                handle.flush()
                os.fsync(handle.fileno())
        except OSError as exc:
            raise EventSystemError(
                f"Impossible de réparer la dernière ligne incomplète du journal : {exc}"
            ) from exc

    def _load_locked(self, working_id: str) -> list[dict[str, Any]]:
        path = self._path_for(working_id)
        if not path.exists():
            return []
        events: list[dict[str, Any]] = []
        seen_ids: set[str] = set()
        try:
            with path.open("r", encoding="utf-8") as handle:
                for line_number, line in enumerate(handle, 1):
                    if not line.endswith("\n"):
                        raise EventSystemError(
                            f"Événement incomplet à la ligne {line_number} du journal."
                        )
                    try:
                        event = json.loads(line)
                    except json.JSONDecodeError as exc:
                        raise EventSystemError(
                            f"JSON invalide à la ligne {line_number} du journal."
                        ) from exc
                    if not isinstance(event, dict) or event.get("event_protocol") != EVENT_PROTOCOL:
                        raise EventSystemError(f"Enveloppe d'événement invalide ligne {line_number}.")
                    if event.get("working_id") != working_id:
                        raise EventSystemError(f"Working incohérent ligne {line_number}.")
                    if event.get("sequence") != len(events) + 1:
                        raise EventSystemError(f"Séquence d'événements incohérente ligne {line_number}.")
                    event_id = event.get("event_id")
                    if not isinstance(event_id, str) or event_id in seen_ids:
                        raise EventSystemError(f"Identifiant d'événement invalide ou dupliqué ligne {line_number}.")
                    if not isinstance(event.get("payload"), dict):
                        raise EventSystemError(f"Charge utile invalide ligne {line_number}.")
                    seen_ids.add(event_id)
                    events.append(event)
        except OSError as exc:
            raise EventSystemError(f"Impossible de lire le journal : {exc}") from exc
        return events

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
        if not isinstance(event_type, str) or not _EVENT_TYPE_RE.fullmatch(event_type):
            raise EventSystemError("Type d'événement invalide.")
        if not isinstance(source, str) or not _SOURCE_RE.fullmatch(source):
            raise EventSystemError("Source d'événement invalide.")
        if not isinstance(payload, dict):
            raise EventSystemError("La charge utile doit être un objet JSON.")
        safe_payload = _json_copy(payload)
        if len(json.dumps(safe_payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")) > MAX_PAYLOAD_BYTES:
            raise EventSystemError("Charge utile trop volumineuse (limite : 64 Kio).")
        if event_id is None:
            event_id = uuid.uuid4().hex
        if not isinstance(event_id, str) or not re.fullmatch(r"[A-Za-z0-9_-]{8,64}", event_id):
            raise EventSystemError("Identifiant d'événement invalide.")

        with self._lock:
            if idempotent:
                self._discard_incomplete_tail_locked(working_id)
            events = self._load_locked(working_id)
            existing = next((item for item in events if item["event_id"] == event_id), None)
            if existing is not None:
                if not idempotent:
                    raise EventSystemError("Identifiant d'événement déjà utilisé pour ce Working.")
                same_content = (
                    existing.get("working_id") == working_id
                    and existing.get("event_type") == event_type
                    and existing.get("source") == source
                    and existing.get("payload") == safe_payload
                )
                if not same_content:
                    raise EventSystemError(
                        "Identifiant d'événement réutilisé avec un contenu différent."
                    )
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
            self.storage_directory.mkdir(parents=True, exist_ok=True)
            path = self._path_for(working_id)
            try:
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
                raise EventSystemError(f"Impossible de persister l'événement : {exc}") from exc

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
