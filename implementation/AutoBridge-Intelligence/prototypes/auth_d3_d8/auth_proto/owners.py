"""D8 : un Working n'appartient qu'au compte qui l'a créé."""
from __future__ import annotations

import json
import os
import tempfile
import threading
from pathlib import Path

from auth_proto.errors import Deny


class OwnershipStore:
    """Table working_id -> principal_id, hors du payload de l'IA.

    Limite : sous Windows, les droits NTFS limités au compte ne sont pas posés par ce prototype.
    """

    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)
        self._lock = threading.Lock()

    def _load(self) -> dict[str, str]:
        try:
            raw = self.path.read_text(encoding="utf-8")
        except FileNotFoundError:
            return {}
        except OSError:
            raise Deny("DENY_OWNERSHIP_STORE_UNAVAILABLE") from None
        try:
            data = json.loads(raw)
        except ValueError:
            raise Deny("DENY_OWNERSHIP_STORE_UNAVAILABLE") from None
        if (type(data) is not dict or data.get("schema_version") != 1 or type(data.get("owners")) is not dict
                or any(type(k) is not str or type(v) is not str for k, v in data["owners"].items())):
            raise Deny("DENY_OWNERSHIP_STORE_UNAVAILABLE")
        return dict(data["owners"])

    def check_writable(self) -> None:
        with self._lock:
            self._load()

    def owner_of(self, working_id: str) -> str | None:
        with self._lock:
            return self._load().get(working_id)

    def owned_by(self, principal_id: str) -> set[str]:
        with self._lock:
            return {wid for wid, owner in self._load().items() if owner == principal_id}

    def record(self, working_id: str, principal_id: str) -> None:
        with self._lock:
            owners = self._load()
            if working_id in owners and owners[working_id] != principal_id:
                raise Deny("DENY_OWNERSHIP_CONFLICT")
            owners[working_id] = principal_id
            self.path.parent.mkdir(parents=True, exist_ok=True)
            if os.name != "nt":
                os.chmod(self.path.parent, 0o700)
            fd, tmp = tempfile.mkstemp(dir=self.path.parent, prefix=".owners-", suffix=".tmp")
            try:
                with os.fdopen(fd, "w", encoding="utf-8") as handle:
                    json.dump({"schema_version": 1, "owners": owners}, handle, sort_keys=True)
                    handle.flush()
                    os.fsync(handle.fileno())
                if os.name != "nt":
                    os.chmod(tmp, 0o600)
                os.replace(tmp, self.path)
            except BaseException:
                try:
                    os.unlink(tmp)
                except OSError:
                    pass
                raise
