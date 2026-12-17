"""D4 : politique minimale de confiance, versionnée, que le manifeste ne peut qu'alourdir."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Mapping

from auth_proto.errors import Deny


@dataclass(frozen=True)
class ProtectedRoute:
    capability_id: str
    component_id: str
    # Paramètres qui désignent une cible fichier : (nom, "dir" | "file", parent éventuel).
    path_params: tuple[tuple[str, str, str | None], ...]


@dataclass(frozen=True)
class TrustedPolicy:
    policy_id: str
    revision: int
    minimum_permissions: Mapping[str, frozenset[str]]
    protected_routes: Mapping[tuple[str, str], ProtectedRoute] = field(default_factory=dict)


DEFAULT_POLICY = TrustedPolicy(
    policy_id="DARA-AUTH-POLICY-PROPOSAL",
    revision=1,
    minimum_permissions={
        "files.search": frozenset({"filesystem.read"}),
        "aavp.file_integrity": frozenset({"filesystem.read"}),
    },
    protected_routes={
        ("files", "search"): ProtectedRoute(
            "files.search", "aaap.files", (("root", "dir", None),)),
        ("aavp", "verify_file"): ProtectedRoute(
            "aavp.file_integrity", "aavp.file_integrity",
            (("root", "dir", None), ("file_path", "file", "root"))),
    },
)


def required_permissions(mode: str, policy: TrustedPolicy, capability_id: str,
                         manifest_permissions: frozenset[str]) -> frozenset[str]:
    if mode == "MANIFEST_ONLY":
        return frozenset(manifest_permissions)
    minimum = policy.minimum_permissions.get(capability_id)
    if minimum is None:
        raise Deny("DENY_POLICY_MISSING")
    return frozenset(minimum) | frozenset(manifest_permissions)
