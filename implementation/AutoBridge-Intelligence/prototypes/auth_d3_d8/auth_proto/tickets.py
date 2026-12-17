"""D5 : ticket opaque à usage unique, ou booléen réutilisable (option B, pour comparaison).

D3 option B (droits persistants) : magasin de droits avec révocation. Anti-retour,
reprise et horloge (D9/D13) ne sont PAS conçus : cette option reste démonstrative.
"""
from __future__ import annotations

import hashlib
import secrets
import threading
import time
from dataclasses import dataclass
from typing import Optional
from typing import Callable

from auth_proto.errors import Deny


def _key(ticket_id: str) -> str:
    # Le secret de présentation n'est pas stocké en clair.
    return hashlib.sha256(ticket_id.encode("utf-8")).hexdigest()


@dataclass
class _Record:
    binding_digest: str
    expires_at: float
    state: str = "ISSUED"


class ClockGuard:
    """D13 (décidé) : DARA garde l'heure la plus récente observée ; si l'heure du PC
    recule en dessous, toute décision datée est refusée, sans réparation automatique.

    Les durées (expiration, minuteurs, délais) se mesurent avec l'horloge monotone,
    qui ne recule jamais ; l'heure murale ne sert qu'à détecter un recul.
    """

    def __init__(self, wall: Callable[[], float] = time.time) -> None:
        self._wall = wall
        self._latest: Optional[float] = None
        self._lock = threading.Lock()

    def check(self) -> None:
        now = self._wall()
        with self._lock:
            if self._latest is not None and now < self._latest:
                raise Deny("DENY_CLOCK_ROLLBACK")
            self._latest = now


class SingleUseTicketStore:
    form = "SINGLE_USE_TICKET"

    def __init__(self, clock: Callable[[], float] = time.monotonic,
                 clock_guard: Optional[ClockGuard] = None) -> None:
        self._clock = clock
        self._guard = clock_guard or ClockGuard()
        self._lock = threading.Lock()
        self._records: dict[str, _Record] = {}

    def issue(self, binding_digest: str, ttl_s: int) -> str:
        self._guard.check()
        ticket_id = "TKT-" + secrets.token_urlsafe(32)
        with self._lock:
            self._records[_key(ticket_id)] = _Record(binding_digest, self._clock() + ttl_s)
        return ticket_id

    def consume(self, ticket_id: object, binding_digest: str) -> None:
        if type(ticket_id) is not str:
            raise Deny("DENY_TICKET_UNKNOWN")
        with self._lock:  # vérification et consommation atomiques
            record = self._records.get(_key(ticket_id))
            if record is None:
                raise Deny("DENY_TICKET_UNKNOWN")
            if record.state != "ISSUED":
                raise Deny("DENY_TICKET_REUSED")
            record.state = "BURNED"  # brûlé dans tous les cas, même en cas de refus
            self._guard.check()
            if self._clock() > record.expires_at:
                raise Deny("DENY_TICKET_EXPIRED")
            if not secrets.compare_digest(record.binding_digest, binding_digest):
                raise Deny("DENY_TICKET_SCOPE_MISMATCH")
            record.state = "CONSUMED"

    def burn(self, ticket_id: str) -> None:
        with self._lock:
            record = self._records.get(_key(ticket_id))
            if record is not None and record.state == "ISSUED":
                record.state = "BURNED"


class BooleanAuthorizationStore:
    """Option B de D5, REJETÉE le 17/12 : un simple « autorisé ». Rejouable — gardé pour la comparaison."""
    form = "BOOLEAN"

    def __init__(self, clock: Callable[[], float] = time.monotonic, clock_guard=None) -> None:
        self._granted: set[str] = set()

    def issue(self, binding_digest: str, ttl_s: int) -> str:
        self._granted.add("AUTHORIZED")
        return "AUTHORIZED"

    def consume(self, ticket_id: object, binding_digest: str) -> None:
        if ticket_id not in self._granted:
            raise Deny("DENY_TICKET_UNKNOWN")

    def burn(self, ticket_id: str) -> None:
        return None


class PersistentGrantStore:
    """Option B de D3, REJETÉE le 17/12 (D9 reporté car aucun droit permanent) : « toujours autoriser » par principal, capacité et cible exacte."""

    def __init__(self, clock: Callable[[], float] = time.monotonic) -> None:
        self._clock = clock
        self._lock = threading.Lock()
        self._grants: dict[str, float] = {}

    def add(self, grant_key: str, ttl_s: int) -> None:
        with self._lock:
            self._grants[grant_key] = self._clock() + ttl_s

    def match(self, grant_key: str) -> bool:
        with self._lock:
            expires = self._grants.get(grant_key)
            return expires is not None and self._clock() <= expires

    def revoke_all(self) -> None:
        with self._lock:
            self._grants.clear()
