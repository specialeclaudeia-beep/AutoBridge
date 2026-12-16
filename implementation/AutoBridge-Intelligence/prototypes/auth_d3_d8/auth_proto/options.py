"""Un réglage par décision. Les valeurs par défaut sont les recommandations V1.

Toutes ces décisions appartiennent à Gwenaël : changer une valeur ici suffit à
tester l'autre option sans toucher au reste du prototype.
"""
from __future__ import annotations

from dataclasses import dataclass

_CHOICES = {
    # D3 : qui approuve et pour combien de temps.
    "d3_approval": ("ONE_SHOT", "PERSISTENT"),
    # D4 : d'où viennent les permissions exigées.
    "d4_permissions": ("POLICY_PLUS_MANIFEST", "MANIFEST_ONLY"),
    # D5 : forme de l'autorisation transmise à l'exécution.
    "d5_authorization": ("SINGLE_USE_TICKET", "BOOLEAN"),
    # D6 : portée des accès fichiers.
    "d6_file_scope": ("LOCAL_READ_ONLY", "LOCAL_READ_WRITE", "INCLUDE_NETWORK"),
    # D7 : contrôle du chemin.
    "d7_path_check": ("OPENED_HANDLE", "TEXT"),
    # D8 : à qui appartient un Working.
    "d8_working": ("OWNER_PRIVATE", "SHARED"),
}


@dataclass(frozen=True)
class AuthOptions:
    d3_approval: str = "ONE_SHOT"
    d3_approval_ttl_s: int = 300
    d3_persistent_grant_ttl_s: int = 86400
    d4_permissions: str = "POLICY_PLUS_MANIFEST"
    d5_authorization: str = "SINGLE_USE_TICKET"
    d6_file_scope: str = "LOCAL_READ_ONLY"
    d7_path_check: str = "OPENED_HANDLE"
    d7_allow_reparse_points: bool = False
    d8_working: str = "OWNER_PRIVATE"

    def __post_init__(self) -> None:
        for name, allowed in _CHOICES.items():
            if getattr(self, name) not in allowed:
                raise ValueError(f"{name} doit valoir l'une de {allowed}.")
        ttl = self.d3_approval_ttl_s
        if type(ttl) is not int or not 1 <= ttl <= 3600:
            raise ValueError("d3_approval_ttl_s doit être un entier entre 1 et 3600.")
        if type(self.d7_allow_reparse_points) is not bool:
            raise ValueError("d7_allow_reparse_points doit être un booléen.")

    def granted_permission_universe(self) -> frozenset[str]:
        """Permissions qu'une approbation peut couvrir selon D6."""
        universe = {"filesystem.read"}
        if self.d6_file_scope in {"LOCAL_READ_WRITE", "INCLUDE_NETWORK"}:
            universe.add("filesystem.write")
        if self.d6_file_scope == "INCLUDE_NETWORK":
            universe.add("network.share.read")
        return frozenset(universe)


RECOMMENDED = AuthOptions()
