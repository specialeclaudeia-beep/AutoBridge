"""Interface locale JSON sur stdin/stdout et commandes d'administration du catalogue."""
from __future__ import annotations

import json
import sys
from importlib.resources import files
from pathlib import Path
from typing import Any

from ab_intelligence import __version__
from ab_intelligence.core.component_manifest import validate_component_manifest
from ab_intelligence.core.capability_index import CapabilityIndex, CapabilityIndexError
from ab_intelligence.core.contracts import AgentRequest
from ab_intelligence.bootstrap import create_coordinator, create_capability_index
from ab_intelligence.agents.catalog_agent import CatalogAgent
from ab_intelligence.transport.catalog_stdio import serve_catalog_stdio


def _manifest_directory():
    return files("ab_intelligence").joinpath("manifests")


def validate_manifests() -> dict[str, Any]:
    directory = _manifest_directory()
    manifests = []
    for resource in sorted(directory.iterdir(), key=lambda item: item.name):
        if resource.name.endswith(".json"):
            data = json.loads(resource.read_text(encoding="utf-8"))
            validate_component_manifest(data)
            manifests.append({
                "file": resource.name,
                "component_id": data["component_id"],
                "category": data["category"],
                "capabilities": len(data["capabilities"]),
            })
    return {
        "ok": True,
        "manifest_version": "1.0",
        "validated_components": manifests,
        "count": len(manifests),
    }


def _json_print(value: Any) -> None:
    print(json.dumps(value, ensure_ascii=False, indent=2))


def _admin_command(args: list[str]) -> bool:
    """Exécute une commande locale d'administration du registre."""
    if not args:
        return False
    command = args[0]
    if command == "--validate-manifests":
        _json_print(validate_manifests())
        return True

    if command == "--serve-catalog-stdio":
        # Transport local en lecture seule : aucun port réseau ni accès aux AAAP.
        index = create_capability_index()
        serve_catalog_stdio(CatalogAgent(index), sys.stdin.buffer, sys.stdout.buffer)
        return True

    index = create_capability_index()
    if command == "--index-status":
        _json_print({"ok": True, **index.admin_status_summary()})
    elif command == "--index-list":
        category = args[1] if len(args) > 1 else None
        _json_print({"ok": True, "components": index.list_components(category=category)})
    elif command == "--index-search":
        if len(args) < 2:
            raise ValueError("Utilisation : --index-search <texte>")
        _json_print({"ok": True, "matches": index.search_capabilities(" ".join(args[1:]))})
    elif command == "--index-show":
        if len(args) != 2:
            raise ValueError("Utilisation : --index-show <component_id>")
        _json_print({"ok": True, "component": index.get_component_details(args[1])})
    elif command == "--index-export":
        _json_print({"ok": True, **index.export_public_catalogue()})
    elif command == "--index-register":
        if len(args) != 2:
            raise ValueError("Utilisation : --index-register <chemin_du_manifeste.json>")
        _json_print({"ok": True, **index.register_manifest_file(Path(args[1]))})
    elif command == "--index-scan-inbox":
        _json_print({"ok": True, **index.scan_inbox()})
    else:
        return False
    return True


def main() -> None:
    if len(sys.argv) > 1:
        try:
            handled = _admin_command(sys.argv[1:])
        except Exception as exc:
            _json_print({"ok": False, "error": f"{type(exc).__name__}: {exc}"})
            raise SystemExit(1)
        if handled:
            return
        _json_print({"ok": False, "error": f"Option inconnue : {sys.argv[1]}"})
        raise SystemExit(2)

    coordinator = create_coordinator()
    if sys.stdin.isatty():
        index = create_capability_index()
        _json_print({
            "ok": True,
            "name": "AutoBridge Intelligence",
            "version": __version__,
            "legacy_components": ["files", "system"],
            "catalogue_agent": "catalog",
            "planning_agent": "ipos",
            "index": index.status_summary(),
            "usage": "Envoyer une requête JSON sur stdin ; agents disponibles : catalog, ipos, working et aavp.",
        })
        return

    try:
        raw = sys.stdin.read()
        payload = json.loads(raw)
        if not isinstance(payload, dict):
            raise ValueError("La requête doit être un objet JSON.")
        agent = payload.get("agent")
        action = payload.get("action")
        data = payload.get("input", {})
        if not isinstance(agent, str) or not isinstance(action, str):
            raise ValueError("'agent' et 'action' doivent être des chaînes.")
        if not isinstance(data, dict):
            raise ValueError("'input' doit être un objet JSON.")
        response = coordinator.dispatch(AgentRequest(agent, action, data))
        _json_print(response.to_dict())
        if not response.ok:
            raise SystemExit(1)
    except SystemExit:
        raise
    except Exception as exc:
        _json_print({
            "ok": False, "agent": None, "action": None,
            "result": None, "error": f"{type(exc).__name__}: {exc}"
        })
        raise SystemExit(2)


if __name__ == "__main__":
    main()
