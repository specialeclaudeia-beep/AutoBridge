"""Empreinte canonique non ambiguë des paramètres réellement transmis (D5)."""
from __future__ import annotations

import copy
import hashlib
from typing import Any

_MAX_DEPTH = 32


class CanonicalError(ValueError):
    pass


def _encode(value: Any, out: list[bytes], depth: int) -> None:
    if depth > _MAX_DEPTH:
        raise CanonicalError("Structure trop profonde.")
    kind = type(value)
    if value is None:
        out.append(b"N")
    elif kind is bool:
        out.append(b"T" if value else b"F")
    elif kind is int:
        text = str(value).encode("ascii")
        out.append(b"I%d:" % len(text) + text)
    elif kind is str:
        try:
            raw = value.encode("utf-8")  # pas de normalisation Unicode : NFC et NFD restent distincts
        except UnicodeEncodeError as exc:
            raise CanonicalError("Chaîne non encodable.") from exc
        out.append(b"S%d:" % len(raw) + raw)
    elif kind is list:
        out.append(b"L%d:" % len(value))
        for item in value:
            _encode(item, out, depth + 1)
    elif kind is dict:
        keys = list(value)
        if any(type(key) is not str for key in keys):
            raise CanonicalError("Clé non textuelle.")
        out.append(b"D%d:" % len(keys))
        for key in sorted(keys, key=lambda item: item.encode("utf-8", "surrogatepass")):
            _encode(key, out, depth + 1)
            _encode(value[key], out, depth + 1)
    else:
        # Les flottants (NaN, -0.0, 1.0 contre 1) et tout autre type sont refusés.
        raise CanonicalError(f"Type non accepté dans une demande protégée : {kind.__name__}.")


def canonical_bytes(value: Any) -> bytes:
    out: list[bytes] = []
    _encode(value, out, 0)
    return b"".join(out)


def digest(value: Any) -> str:
    return hashlib.sha256(canonical_bytes(value)).hexdigest()


def frozen_copy(value: Any) -> Any:
    """Copie détachée : l'appelant ne peut plus modifier ce qui sera transmis."""
    canonical_bytes(value)
    return copy.deepcopy(value)
