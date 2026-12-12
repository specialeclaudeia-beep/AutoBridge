"""Protocole JSON Lines en lecture seule pour les clients du Capability Index.

Ce transport utilise stdin/stdout d'un processus local. Il n'ouvre aucun port
réseau et n'expose aucune action d'inscription ou d'exécution de composants.
"""
from __future__ import annotations

import json
from typing import Any, BinaryIO

from ab_intelligence.agents.catalog_agent import CatalogAgent

PROTOCOL_ID = "AB_CATALOG_STDIO_1.0"
MAX_REQUEST_BYTES = 1_000_000
SUPPORTED_ACTIONS = {
    "index_status": set(),
    "list_components": {"category", "status", "available_only"},
    "search_capabilities": {"query", "category"},
    "get_component_details": {"component_id"},
    "resolve_activation": {"activation_name"},
    "export_public_catalogue": set(),
}


class CatalogProtocolError(ValueError):
    def __init__(self, code: str, message: str) -> None:
        super().__init__(message)
        self.code = code


def _reject_duplicate_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise CatalogProtocolError("INVALID_JSON", f"Clé JSON dupliquée : {key!r}.")
        result[key] = value
    return result


def _response(request_id: str | None, *, result: Any = None,
              error: dict[str, str] | None = None) -> dict[str, Any]:
    return {
        "protocol": PROTOCOL_ID,
        "request_id": request_id,
        "ok": error is None,
        "result": result,
        "error": error,
    }


def handle_catalog_message(agent: CatalogAgent, raw_message: str) -> dict[str, Any]:
    """Valide puis traite une seule requête du protocole catalogue."""
    request_id: str | None = None
    try:
        try:
            payload = json.loads(raw_message, object_pairs_hook=_reject_duplicate_keys)
        except json.JSONDecodeError as exc:
            raise CatalogProtocolError("MALFORMED_JSON", f"JSON invalide : {exc.msg}.") from exc

        if not isinstance(payload, dict):
            raise CatalogProtocolError("INVALID_REQUEST", "La requête doit être un objet JSON.")

        candidate_id = payload.get("request_id")
        if isinstance(candidate_id, str) and candidate_id.strip() and len(candidate_id) <= 128:
            request_id = candidate_id

        required_keys = {"protocol", "request_id", "action", "input"}
        if set(payload) != required_keys:
            missing = sorted(required_keys - set(payload))
            extra = sorted(set(payload) - required_keys)
            raise CatalogProtocolError(
                "INVALID_REQUEST",
                f"Champs de requête incorrects (manquants={missing}, inconnus={extra}).",
            )
        if payload["protocol"] != PROTOCOL_ID:
            raise CatalogProtocolError("UNSUPPORTED_PROTOCOL", "Version de protocole non prise en charge.")
        if not isinstance(payload["request_id"], str) or not payload["request_id"].strip() or len(payload["request_id"]) > 128:
            raise CatalogProtocolError("INVALID_REQUEST", "request_id doit être une chaîne non vide de 128 caractères maximum.")
        request_id = payload["request_id"]

        action = payload["action"]
        if not isinstance(action, str) or action not in SUPPORTED_ACTIONS:
            raise CatalogProtocolError("UNSUPPORTED_ACTION", "Action de consultation inconnue ou non autorisée.")
        data = payload["input"]
        if not isinstance(data, dict):
            raise CatalogProtocolError("INVALID_REQUEST", "input doit être un objet JSON.")
        unknown_input = sorted(set(data) - SUPPORTED_ACTIONS[action])
        if unknown_input:
            raise CatalogProtocolError(
                "INVALID_INPUT",
                f"Paramètres non reconnus pour {action} : {unknown_input}.",
            )

        result = agent.handle(action, data)
        return _response(request_id, result=result)
    except CatalogProtocolError as exc:
        return _response(request_id, error={"code": exc.code, "message": str(exc)})
    except (ValueError, TypeError) as exc:
        return _response(request_id, error={"code": "INVALID_INPUT", "message": str(exc)})
    except Exception:
        # Ne pas divulguer les chemins locaux ou les détails internes au client.
        return _response(
            request_id,
            error={"code": "INTERNAL_ERROR", "message": "Erreur interne pendant la consultation du catalogue."},
        )


def serve_catalog_stdio(agent: CatalogAgent, input_stream: BinaryIO, output_stream: BinaryIO) -> None:
    """Traite plusieurs requêtes JSON Lines jusqu'à EOF.

    Une ligne entrante produit exactement une ligne JSON sortante. Le flux est
    UTF-8, les diagnostics ne sont jamais écrits sur stdout et chaque réponse
    est vidée immédiatement pour permettre une communication interactive.
    """
    while True:
        raw_line = input_stream.readline(MAX_REQUEST_BYTES + 1)
        if not raw_line:
            break
        if len(raw_line) > MAX_REQUEST_BYTES:
            # Consommer le reste de la ligne trop longue avant de reprendre.
            while raw_line and not raw_line.endswith(b"\n"):
                raw_line = input_stream.readline(MAX_REQUEST_BYTES + 1)
            response = _response(
                None,
                error={"code": "REQUEST_TOO_LARGE", "message": "La requête dépasse la taille maximale autorisée."},
            )
        else:
            try:
                decoded = raw_line.decode("utf-8").strip()
                if not decoded:
                    response = _response(
                        None,
                        error={"code": "EMPTY_REQUEST", "message": "La ligne de requête est vide."},
                    )
                else:
                    response = handle_catalog_message(agent, decoded)
            except UnicodeDecodeError:
                response = _response(
                    None,
                    error={"code": "INVALID_ENCODING", "message": "Les requêtes doivent être encodées en UTF-8."},
                )
        encoded = (json.dumps(response, ensure_ascii=False, separators=(",", ":")) + "\n").encode("utf-8")
        output_stream.write(encoded)
        output_stream.flush()
