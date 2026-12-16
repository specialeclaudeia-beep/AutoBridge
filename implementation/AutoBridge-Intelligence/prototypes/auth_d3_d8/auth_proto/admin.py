"""Commandes d'administration du catalogue (limite vue dans INVOCATION-01).

Lecture : autorisées, sans scan du dossier d'arrivée (aujourd'hui chaque démarrage
enregistre les manifestes déposés, sans approbation).
Écriture (--index-register, --index-scan-inbox) : approbation humaine ponctuelle,
écran montrant l'empreinte exacte du ou des manifestes.
"""
from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any

from ab_intelligence.core.capability_index import CapabilityIndex

from auth_proto.approval import ApprovalDecision, ApprovalRequest, NoTrustedChannel
from auth_proto.errors import Deny
from auth_proto.principal import PrincipalContext, capture_os_principal

READ_ONLY = frozenset({"--validate-manifests", "--index-status", "--index-list", "--index-search",
                       "--index-show", "--index-export"})
WRITE = frozenset({"--index-register", "--index-scan-inbox"})
OUT_OF_SCOPE = frozenset({"--serve-catalog-stdio"})  # transport en lecture seule, déjà borné par CATALOG-01


def _file_digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run_admin(args: list[str], *, channel: Any = None, index_factory=CapabilityIndex,
              principal_provider=capture_os_principal) -> dict[str, Any]:
    channel = channel if channel is not None else NoTrustedChannel()
    if not args or type(args[0]) is not str:
        raise Deny("DENY_UNKNOWN_ADMIN_COMMAND")
    command = args[0]
    if command not in READ_ONLY | WRITE:
        raise Deny("DENY_UNKNOWN_ADMIN_COMMAND")
    if command == "--validate-manifests":
        from ab_intelligence.cli import validate_manifests
        return validate_manifests()
    index = index_factory()
    index.sync_builtin_manifests()  # composants intégrés au paquet seulement ; pas de scan_inbox
    if command == "--index-status":
        return {"ok": True, **index.admin_status_summary()}
    if command == "--index-list":
        return {"ok": True, "components": index.list_components(category=args[1] if len(args) > 1 else None)}
    if command == "--index-search":
        if len(args) < 2:
            raise ValueError("Utilisation : --index-search <texte>")
        return {"ok": True, "matches": index.search_capabilities(" ".join(args[1:]))}
    if command == "--index-show":
        if len(args) != 2:
            raise ValueError("Utilisation : --index-show <component_id>")
        return {"ok": True, "component": index.get_component_details(args[1])}
    if command == "--index-export":
        return {"ok": True, **index.export_public_catalogue()}

    # Écriture du registre : décision humaine obligatoire.
    try:
        principal = principal_provider()
    except Exception:
        raise Deny("DENY_PRINCIPAL_UNKNOWN") from None
    if type(principal) is not PrincipalContext:
        raise Deny("DENY_PRINCIPAL_UNKNOWN")
    if command == "--index-register":
        if len(args) != 2:
            raise ValueError("Utilisation : --index-register <chemin_du_manifeste.json>")
        files = [Path(args[1])]
    else:
        files = sorted(index.inbox_directory.glob("*.json"), key=lambda item: item.name.casefold())
    try:
        listed = tuple((f.name, _file_digest(f)) for f in files)
    except OSError:
        raise Deny("DENY_ADMIN_TARGET_UNREADABLE") from None
    digest = hashlib.sha256(repr((principal.principal_id, command, listed)).encode()).hexdigest()
    if getattr(channel, "trusted", False) is not True:
        raise Deny("DENY_NO_TRUSTED_CHANNEL")
    request = ApprovalRequest(
        request_digest=digest, principal_id=principal.principal_id, agent="admin", action=command,
        capability_id="catalog.registry.write", permissions=("catalog.registry.write",),
        targets=tuple(name for name, _ in listed), parameters=listed, implementation="CapabilityIndex",
        policy="ADMIN", valid_for_s=300, single_use=True,
    )
    decision = channel.ask(request)
    if type(decision) is not ApprovalDecision or decision.approved is not True:
        raise Deny("DENY_NOT_APPROVED")
    if decision.request_digest != digest:
        raise Deny("DENY_APPROVAL_MISMATCH")
    # Fichier modifié entre l'écran et l'écriture : refus.
    if tuple((f.name, _file_digest(f)) for f in files) != listed:
        raise Deny("DENY_TARGET_CHANGED")
    if command == "--index-register":
        return {"ok": True, **index.register_manifest_file(files[0])}
    return {"ok": True, **index.scan_inbox()}
