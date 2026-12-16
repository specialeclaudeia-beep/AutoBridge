"""AAVP de vérification d'intégrité de fichiers, en lecture seule."""
from __future__ import annotations

import hashlib
import math
import os
import re
import stat
from pathlib import Path
from typing import Any

from ab_intelligence.core.capability_index import CapabilityIndex, CapabilityIndexError, canonical_sha256
from ab_intelligence.core.working_manager import WorkingError, WorkingManager


DEFAULT_MAX_FILE_SIZE = 512 * 1024 * 1024  # 512 Mio
ABSOLUTE_MAX_FILE_SIZE = 1024 * 1024 * 1024  # 1 Gio
_SHA256_RE = re.compile(r"^[0-9a-fA-F]{64}$")

_MAX_SCHEMA_DEPTH = 32
_MAX_VALIDATION_ERRORS = 100
_MAX_VALIDATION_NODES = 10000
_SUPPORTED_SCHEMA_TYPES = {"object", "array", "string", "integer", "number", "boolean", "null"}


def _add_contract_error(state: dict[str, Any], path: str, code: str, message: str) -> None:
    if len(state["errors"]) < _MAX_VALIDATION_ERRORS:
        state["errors"].append({"path": path, "code": code, "message": message})


def _mark_schema_unsupported(
    state: dict[str, Any], path: str, code: str, message: str
) -> None:
    state["schema_unsupported"] = True
    _add_contract_error(state, path, code, message)


def _validate_schema_definition(
    schema: Any, path: str, state: dict[str, Any], *, depth: int
) -> None:
    """Vérifie tout le schéma, y compris les branches optionnelles et les tableaux vides."""
    if depth > _MAX_SCHEMA_DEPTH:
        _mark_schema_unsupported(
            state, path, "MAX_SCHEMA_DEPTH", "Profondeur maximale du schéma dépassée."
        )
        return
    state["schema_nodes_checked"] += 1
    if state["schema_nodes_checked"] > _MAX_VALIDATION_NODES:
        _mark_schema_unsupported(
            state, path, "MAX_SCHEMA_NODES", "Nombre maximal de nœuds de schéma dépassé."
        )
        return
    if len(state["errors"]) >= _MAX_VALIDATION_ERRORS:
        state["schema_unsupported"] = True
        return
    if not isinstance(schema, dict):
        _mark_schema_unsupported(
            state, path, "INVALID_SCHEMA_NODE", "Un nœud du schéma doit être un objet."
        )
        return

    expected_type = schema.get("type")
    if not isinstance(expected_type, str) or expected_type not in _SUPPORTED_SCHEMA_TYPES:
        _mark_schema_unsupported(
            state, path, "UNSUPPORTED_SCHEMA_TYPE",
            f"Type de schéma non pris en charge : {expected_type!r}.",
        )
        return

    annotation_keys = {"description", "title", "default"}
    allowed_schema_keys = {
        "object": {"type", "properties", "required", "additionalProperties"},
        "array": {"type", "items"},
        "string": {"type"},
        "integer": {"type", "minimum", "maximum"},
        "number": {"type", "minimum", "maximum"},
        "boolean": {"type"},
        "null": {"type"},
    }[expected_type] | annotation_keys
    unsupported_keys = sorted(set(schema) - allowed_schema_keys)
    if unsupported_keys:
        _mark_schema_unsupported(
            state, path, "UNSUPPORTED_SCHEMA_KEYWORD",
            f"Règles de schéma non prises en charge : {unsupported_keys}.",
        )
        return

    if expected_type == "object":
        properties = schema.get("properties", {})
        if not isinstance(properties, dict):
            _mark_schema_unsupported(
                state, path, "INVALID_SCHEMA_PROPERTIES",
                "La propriété 'properties' doit être un objet.",
            )
            return
        invalid_names = [
            name for name in properties
            if not isinstance(name, str) or not name.strip()
        ]
        if invalid_names:
            _mark_schema_unsupported(
                state, path, "INVALID_SCHEMA_PROPERTY_NAME",
                "Les noms des propriétés du schéma doivent être des chaînes non vides.",
            )
            return

        required = schema.get("required", [])
        if (
            not isinstance(required, list)
            or any(not isinstance(name, str) or not name.strip() for name in required)
        ):
            _mark_schema_unsupported(
                state, path, "INVALID_SCHEMA_REQUIRED",
                "La liste 'required' doit contenir des chaînes non vides.",
            )
            return
        if len(set(required)) != len(required):
            _mark_schema_unsupported(
                state, path, "DUPLICATE_SCHEMA_REQUIRED",
                "La liste 'required' contient des doublons.",
            )
            return
        unknown_required = sorted(set(required) - set(properties))
        if unknown_required:
            _mark_schema_unsupported(
                state, path, "UNKNOWN_SCHEMA_REQUIRED",
                f"La liste 'required' référence des propriétés inconnues : {unknown_required}.",
            )
            return

        if (
            "additionalProperties" in schema
            and not isinstance(schema["additionalProperties"], bool)
        ):
            _mark_schema_unsupported(
                state, path, "UNSUPPORTED_ADDITIONAL_PROPERTIES",
                "Seule une valeur booléenne est prise en charge pour 'additionalProperties'.",
            )
            return

        for name, child_schema in properties.items():
            _validate_schema_definition(
                child_schema, f"{path}.properties.{name}", state, depth=depth + 1
            )
            if state["schema_unsupported"] and len(state["errors"]) >= _MAX_VALIDATION_ERRORS:
                return
        return

    if expected_type == "array":
        if "items" in schema:
            _validate_schema_definition(
                schema["items"], f"{path}.items", state, depth=depth + 1
            )
        return

    if expected_type in {"integer", "number"}:
        bounds: dict[str, int | float] = {}
        for bound_name in ("minimum", "maximum"):
            if bound_name not in schema:
                continue
            bound = schema[bound_name]
            if (
                isinstance(bound, bool)
                or not isinstance(bound, (int, float))
                or (isinstance(bound, float) and not math.isfinite(bound))
            ):
                _mark_schema_unsupported(
                    state, path, "INVALID_SCHEMA_BOUND",
                    f"La contrainte '{bound_name}' du schéma n'est pas un nombre fini valide.",
                )
                return
            bounds[bound_name] = bound
        if (
            "minimum" in bounds and "maximum" in bounds
            and bounds["minimum"] > bounds["maximum"]
        ):
            _mark_schema_unsupported(
                state, path, "INVALID_SCHEMA_RANGE",
                "La borne minimum du schéma dépasse sa borne maximum.",
            )


def _validate_value_against_schema(
    value: Any, schema: dict[str, Any], path: str, state: dict[str, Any], *, depth: int
) -> None:
    """Valide un sous-ensemble déterministe de JSON Schema sans dépendance externe."""
    if len(state["errors"]) >= _MAX_VALIDATION_ERRORS:
        return
    if depth > _MAX_SCHEMA_DEPTH:
        state["schema_unsupported"] = True
        _add_contract_error(state, path, "MAX_SCHEMA_DEPTH", "Profondeur maximale de validation dépassée.")
        return
    if state["checked_fields"] >= _MAX_VALIDATION_NODES:
        state["schema_unsupported"] = True
        _add_contract_error(state, path, "MAX_VALIDATION_NODES", "Nombre maximal de valeurs à vérifier dépassé.")
        return

    expected_type = schema.get("type")
    if expected_type not in _SUPPORTED_SCHEMA_TYPES:
        state["schema_unsupported"] = True
        _add_contract_error(state, path, "UNSUPPORTED_SCHEMA_TYPE", f"Type de schéma non pris en charge : {expected_type!r}.")
        return

    state["checked_fields"] += 1
    annotation_keys = {"description", "title", "default"}
    allowed_schema_keys = {
        "object": {"type", "properties", "required", "additionalProperties"},
        "array": {"type", "items"},
        "string": {"type"},
        "integer": {"type", "minimum", "maximum"},
        "number": {"type", "minimum", "maximum"},
        "boolean": {"type"},
        "null": {"type"},
    }[expected_type] | annotation_keys
    unsupported_keys = sorted(set(schema) - allowed_schema_keys)
    if unsupported_keys:
        state["schema_unsupported"] = True
        _add_contract_error(state, path, "UNSUPPORTED_SCHEMA_KEYWORD", f"Règles de schéma non prises en charge : {unsupported_keys}.")
        return

    if expected_type == "object":
        if not isinstance(value, dict):
            _add_contract_error(state, path, "TYPE_MISMATCH", "Un objet était attendu.")
            return
        properties = schema.get("properties", {})
        required = schema.get("required", [])
        for name in required:
            if name not in value:
                _add_contract_error(state, f"{path}.{name}", "REQUIRED_FIELD_MISSING", "Champ obligatoire absent.")
        if schema.get("additionalProperties", True) is False:
            for name in value:
                if name not in properties:
                    _add_contract_error(state, f"{path}.{name}", "ADDITIONAL_PROPERTY", "Champ non autorisé par le contrat.")
        for name, child_schema in properties.items():
            if name in value and isinstance(child_schema, dict):
                _validate_value_against_schema(value[name], child_schema, f"{path}.{name}", state, depth=depth + 1)
        return

    if expected_type == "array":
        if not isinstance(value, list):
            _add_contract_error(state, path, "TYPE_MISMATCH", "Un tableau était attendu.")
            return
        item_schema = schema.get("items")
        if item_schema is not None:
            if not isinstance(item_schema, dict):
                state["schema_unsupported"] = True
                _add_contract_error(state, path, "INVALID_ITEMS_SCHEMA", "Le schéma 'items' n'est pas valide.")
                return
            for index, item in enumerate(value):
                _validate_value_against_schema(item, item_schema, f"{path}[{index}]", state, depth=depth + 1)
        return

    validators = {
        "string": lambda item: isinstance(item, str),
        "integer": lambda item: isinstance(item, int) and not isinstance(item, bool),
        "number": lambda item: isinstance(item, (int, float)) and not isinstance(item, bool),
        "boolean": lambda item: isinstance(item, bool),
        "null": lambda item: item is None,
    }
    if not validators[expected_type](value):
        _add_contract_error(state, path, "TYPE_MISMATCH", f"Une valeur de type {expected_type} était attendue.")
        return
    if expected_type == "number" and isinstance(value, float) and not math.isfinite(value):
        _add_contract_error(state, path, "NON_FINITE_NUMBER", "Les nombres non finis ne sont pas acceptés.")
        return

    if expected_type in {"integer", "number"}:
        # A manifest is metadata, not trusted code. Malformed bounds must make
        # verification inconclusive rather than raising or silently passing.
        bounds: dict[str, int | float] = {}
        for bound_name in ("minimum", "maximum"):
            if bound_name not in schema:
                continue
            bound = schema[bound_name]
            if (
                isinstance(bound, bool)
                or not isinstance(bound, (int, float))
                or (isinstance(bound, float) and not math.isfinite(bound))
            ):
                state["schema_unsupported"] = True
                _add_contract_error(
                    state, path, "INVALID_SCHEMA_BOUND",
                    f"La contrainte '{bound_name}' du schéma n'est pas un nombre fini valide.",
                )
                return
            bounds[bound_name] = bound

        if (
            "minimum" in bounds and "maximum" in bounds
            and bounds["minimum"] > bounds["maximum"]
        ):
            state["schema_unsupported"] = True
            _add_contract_error(
                state, path, "INVALID_SCHEMA_RANGE",
                "La borne minimum du schéma dépasse sa borne maximum.",
            )
            return

        if "minimum" in bounds and value < bounds["minimum"]:
            _add_contract_error(state, path, "BELOW_MINIMUM", "La valeur est inférieure au minimum autorisé.")
        if "maximum" in bounds and value > bounds["maximum"]:
            _add_contract_error(state, path, "ABOVE_MAXIMUM", "La valeur dépasse le maximum autorisé.")


class AAVPAgent:
    """Vérifie un fichier dans un répertoire explicitement autorisé.

    L'agent ne modifie jamais le fichier. Sans empreinte SHA-256 de référence,
    il peut calculer une empreinte et vérifier l'accès, mais ne prétend pas
    prouver l'intégrité : le statut reste INCONCLUSIVE.
    """

    name = "aavp"

    def __init__(
        self, index: CapabilityIndex | None = None, *, working_manager: WorkingManager | None = None,
    ) -> None:
        self.index = index
        self.working_manager = working_manager

    def handle(self, action: str, data: dict[str, Any]) -> dict[str, Any]:
        if action == "verify_file":
            return self.verify_file(data)
        if action == "validate_contract":
            return self.validate_contract(data)
        if action == "validate_historical_contract":
            return self.validate_historical_contract(data)
        raise ValueError("Actions disponibles : verify_file, validate_contract, validate_historical_contract.")

    def validate_historical_contract(self, data: dict[str, Any]) -> dict[str, Any]:
        """Vérifie une structure pour une référence Working, sans attester sa provenance."""
        if not isinstance(data, dict):
            raise ValueError("La demande de vérification historique doit être un objet.")
        identifiers = ("working_id", "plan_id", "task_id", "capability_id")
        required = {*identifiers, "plan_revision", "result"}
        missing = required - data.keys()
        if missing:
            raise ValueError(f"Paramètres obligatoires absents : {sorted(missing)}.")
        if data.keys() - required:
            raise ValueError("Paramètre inattendu dans la demande de vérification historique.")
        for key in identifiers:
            if not isinstance(data[key], str) or not data[key].strip():
                raise ValueError(f"'{key}' doit être une chaîne non vide.")
        if type(data["plan_revision"]) is not int or data["plan_revision"] < 1:
            raise ValueError("'plan_revision' doit être un entier strictement positif.")
        if not isinstance(data["result"], dict):
            raise ValueError("'result' doit être un objet JSON.")

        reference = {key: data[key] for key in (*identifiers, "plan_revision")}
        report = {"scope": "STRUCTURE_ONLY", "provenance_verified": False, **reference}
        try:
            report["result_sha256"] = canonical_sha256(data["result"])
        except (TypeError, ValueError, RecursionError) as exc:
            raise ValueError("'result' doit être représentable en JSON canonique.") from exc

        if self.working_manager is not None:
            try:
                contract = self.working_manager.get_historical_contract(**reference)
            except WorkingError:
                pass
            else:
                return {
                    **report, "outputs_sha256": contract["outputs_sha256"],
                    **self._check_contract(data["result"], contract),
                }

        code = "HISTORICAL_CONTRACT_UNPROVEN"
        message = "Référence ou preuve historique absente, illisible ou incohérente."
        return {
            **report,
            "status": "INCONCLUSIVE",
            "result_code": code,
            "component_id": "",
            "contract_found": False,
            "valid": False,
            "checked_fields": 0,
            "errors": [{"path": "$", "code": code, "message": message}],
            "message": message,
        }

    def validate_contract(self, data: dict[str, Any]) -> dict[str, Any]:
        """Valide explicitement la forme d'un résultat contre le contrat courant du registre.

        Le demandeur ne fournit jamais le schéma : il est récupéré depuis le
        Capability Index déjà validé. Cette vérification porte sur la structure
        et les types, pas sur la vérité sémantique du résultat.
        """
        if not isinstance(data, dict):
            raise ValueError("Les paramètres de validation de contrat doivent être un objet.")

        allowed_fields = {"capability_id", "result"}
        unknown = sorted(set(data) - allowed_fields)
        if unknown:
            raise ValueError(f"Paramètres inconnus : {unknown}.")
        capability_id = data.get("capability_id")
        result = data.get("result")
        if not isinstance(capability_id, str) or not capability_id.strip():
            raise ValueError("'capability_id' doit être une chaîne non vide.")
        if not isinstance(result, dict):
            raise ValueError("'result' doit être un objet JSON.")
        if self.index is None:
            raise RuntimeError("Le Capability Index est requis pour valider un contrat.")

        try:
            contract = self.index.get_capability_contract(capability_id)
        except CapabilityIndexError:
            return {
                "status": "INCONCLUSIVE",
                "result_code": "CONTRACT_NOT_FOUND",
                "capability_id": capability_id,
                "component_id": "",
                "contract_found": False,
                "valid": False,
                "checked_fields": 0,
                "errors": [{
                    "path": "$",
                    "code": "CONTRACT_NOT_FOUND",
                    "message": "Aucun contrat de sortie enregistré pour cette capacité.",
                }],
                "message": "Impossible de valider le résultat sans contrat de sortie connu.",
            }

        return self._check_contract(result, contract)

    @staticmethod
    def _check_contract(result: dict[str, Any], contract: dict[str, Any]) -> dict[str, Any]:
        capability_id = contract["capability_id"]
        output_schema = contract["outputs"]
        state = {
            "checked_fields": 0,
            "errors": [],
            "schema_unsupported": False,
            "schema_nodes_checked": 0,
        }
        _validate_schema_definition(output_schema, "$schema", state, depth=0)
        if state["schema_unsupported"]:
            return {
                "status": "INCONCLUSIVE",
                "result_code": "SCHEMA_UNSUPPORTED",
                "capability_id": capability_id,
                "component_id": contract["component_id"],
                "contract_found": True,
                "valid": False,
                "checked_fields": 0,
                "errors": state["errors"],
                "message": "Le contrat contient une définition de schéma invalide ou non prise en charge.",
            }

        _validate_value_against_schema(result, output_schema, "$", state, depth=0)
        errors = state["errors"]
        if state["schema_unsupported"]:
            status = "INCONCLUSIVE"
            result_code = "SCHEMA_UNSUPPORTED"
            message = "Le contrat contient une règle que ce validateur ne prend pas en charge."
        elif errors:
            status = "FAILED"
            result_code = "CONTRACT_INVALID"
            message = "Le résultat ne respecte pas le contrat de sortie enregistré."
        else:
            status = "PASSED"
            result_code = "CONTRACT_VALID"
            message = "Le résultat respecte la structure et les types du contrat de sortie."

        return {
            "status": status,
            "result_code": result_code,
            "capability_id": capability_id,
            "component_id": contract["component_id"],
            "contract_found": True,
            "valid": status == "PASSED",
            "checked_fields": state["checked_fields"],
            "errors": errors,
            "message": message,
        }

    def verify_file(self, data: dict[str, Any]) -> dict[str, Any]:
        if not isinstance(data, dict):
            raise ValueError("Les paramètres de vérification de fichier doivent être un objet.")

        allowed_fields = {
            "root", "file_path", "expected_sha256", "expected_size_bytes",
            "max_file_size_bytes",
        }
        unknown = sorted(set(data) - allowed_fields)
        if unknown:
            raise ValueError(f"Paramètres inconnus : {unknown}.")

        root_value = data.get("root")
        file_value = data.get("file_path")
        if not isinstance(root_value, str) or not root_value.strip():
            raise ValueError("'root' doit désigner un répertoire autorisé explicite.")
        if not isinstance(file_value, str) or not file_value.strip():
            raise ValueError("'file_path' doit désigner un fichier explicite.")

        expected_sha = data.get("expected_sha256")
        if expected_sha is not None:
            if not isinstance(expected_sha, str) or not _SHA256_RE.fullmatch(expected_sha):
                raise ValueError("'expected_sha256' doit contenir exactement 64 caractères hexadécimaux.")
            expected_sha = expected_sha.lower()

        expected_size = data.get("expected_size_bytes")
        if expected_size is not None and (
            not isinstance(expected_size, int) or isinstance(expected_size, bool) or expected_size < 0
        ):
            raise ValueError("'expected_size_bytes' doit être un entier positif ou nul.")

        max_size = data.get("max_file_size_bytes", DEFAULT_MAX_FILE_SIZE)
        if (
            not isinstance(max_size, int) or isinstance(max_size, bool)
            or not 1 <= max_size <= ABSOLUTE_MAX_FILE_SIZE
        ):
            raise ValueError(
                f"'max_file_size_bytes' doit être compris entre 1 et {ABSOLUTE_MAX_FILE_SIZE}."
            )

        root = Path(root_value).expanduser()
        try:
            root_resolved = root.resolve(strict=True)
            root_stat = root_resolved.stat()
        except FileNotFoundError:
            return self._result(
                status="FAILED", code="ROOT_NOT_FOUND", root=str(root), file_path=file_value,
                message="Le répertoire autorisé n'existe pas.",
            )
        except OSError as exc:
            return self._result(
                status="INCONCLUSIVE", code="ROOT_UNREADABLE", root=str(root), file_path=file_value,
                message=f"Le répertoire autorisé ne peut pas être contrôlé ({type(exc).__name__}).",
            )
        if not stat.S_ISDIR(root_stat.st_mode):
            return self._result(
                status="FAILED", code="ROOT_NOT_DIRECTORY", root=str(root_resolved), file_path=file_value,
                message="Le chemin root ne désigne pas un répertoire.",
            )

        candidate = Path(file_value).expanduser()
        if not candidate.is_absolute():
            candidate = root_resolved / candidate
        candidate = Path(os.path.abspath(candidate))
        try:
            candidate.relative_to(root_resolved)
        except ValueError:
            return self._result(
                status="FAILED", code="PATH_OUTSIDE_ROOT", root=str(root_resolved),
                file_path=str(candidate), message="Le fichier demandé se trouve hors du répertoire autorisé.",
            )

        # Refuse les liens symboliques sur le chemin ciblé et ses parents sous root.
        cursor = candidate
        while True:
            try:
                if cursor.is_symlink():
                    return self._result(
                        status="FAILED", code="SYMLINK_NOT_ALLOWED", root=str(root_resolved),
                        file_path=str(candidate), file_exists=True,
                        message="Les liens symboliques ne sont pas acceptés.",
                    )
            except OSError:
                pass
            if cursor == root_resolved or cursor.parent == cursor:
                break
            cursor = cursor.parent

        try:
            resolved_file = candidate.resolve(strict=True)
            resolved_file.relative_to(root_resolved)
            before = resolved_file.stat()
        except FileNotFoundError:
            return self._result(
                status="FAILED", code="FILE_NOT_FOUND", root=str(root_resolved),
                file_path=str(candidate), message="Le fichier demandé n'existe pas.",
            )
        except ValueError:
            return self._result(
                status="FAILED", code="PATH_OUTSIDE_ROOT", root=str(root_resolved),
                file_path=str(candidate), message="La résolution du chemin sort du répertoire autorisé.",
            )
        except PermissionError:
            return self._result(
                status="INCONCLUSIVE", code="FILE_UNREADABLE", root=str(root_resolved),
                file_path=str(candidate), message="Le fichier n'est pas accessible en lecture.",
            )
        except OSError as exc:
            return self._result(
                status="INCONCLUSIVE", code="FILE_STAT_FAILED", root=str(root_resolved),
                file_path=str(candidate), message=f"Impossible d'inspecter le fichier ({type(exc).__name__}).",
            )

        if not stat.S_ISREG(before.st_mode):
            return self._result(
                status="FAILED", code="NOT_REGULAR_FILE", root=str(root_resolved),
                file_path=str(resolved_file), file_exists=True,
                message="Le chemin ne désigne pas un fichier ordinaire.",
            )

        size = int(before.st_size)
        if size > max_size:
            return self._result(
                status="INCONCLUSIVE", code="FILE_TOO_LARGE", root=str(root_resolved),
                file_path=str(resolved_file), file_size=size,
                message="Le fichier dépasse la limite de lecture configurée ; son empreinte n'a pas été calculée.",
                file_exists=True, is_regular_file=True,
                warnings=[f"Limite appliquée : {max_size} octets."],
            )

        digest = hashlib.sha256()
        bytes_read = 0
        try:
            with resolved_file.open("rb") as handle:
                while True:
                    chunk = handle.read(1024 * 1024)
                    if not chunk:
                        break
                    bytes_read += len(chunk)
                    if bytes_read > max_size:
                        return self._result(
                            status="INCONCLUSIVE", code="FILE_GREW_BEYOND_LIMIT",
                            root=str(root_resolved), file_path=str(resolved_file), file_size=size,
                            message="Le fichier a grandi au-delà de la limite pendant la lecture.",
                            file_exists=True, is_regular_file=True,
                        )
                    digest.update(chunk)
            after = resolved_file.stat()
        except PermissionError:
            return self._result(
                status="INCONCLUSIVE", code="FILE_UNREADABLE", root=str(root_resolved),
                file_path=str(resolved_file), file_size=size,
                file_exists=True, is_regular_file=True,
                message="Le fichier n'a pas pu être lu intégralement.",
            )
        except OSError as exc:
            return self._result(
                status="INCONCLUSIVE", code="FILE_READ_FAILED", root=str(root_resolved),
                file_path=str(resolved_file), file_size=size,
                file_exists=True, is_regular_file=True,
                message=f"La lecture du fichier a échoué ({type(exc).__name__}).",
            )

        computed_sha = digest.hexdigest()
        unchanged = (
            before.st_size == after.st_size
            and before.st_mtime_ns == after.st_mtime_ns
            and bytes_read == after.st_size
        )
        if not unchanged:
            return self._result(
                status="INCONCLUSIVE", code="FILE_CHANGED_DURING_READ", root=str(root_resolved),
                file_path=str(resolved_file), file_size=int(after.st_size), sha256=computed_sha,
                file_exists=True, is_regular_file=True, readable=True,
                message="Le fichier a changé pendant sa lecture ; le résultat n'est pas concluant.",
            )

        size_match = expected_size is None or size == expected_size
        sha_match = expected_sha is not None and computed_sha == expected_sha
        if not size_match:
            status, code = "FAILED", "SIZE_MISMATCH"
            message = "La taille du fichier ne correspond pas à la taille de référence."
        elif expected_sha is not None and not sha_match:
            status, code = "FAILED", "SHA256_MISMATCH"
            message = "L'empreinte SHA-256 ne correspond pas à l'empreinte de référence."
        elif expected_sha is not None and sha_match:
            status, code = "PASSED", "SHA256_MATCH"
            message = "Le fichier correspond à l'empreinte SHA-256 fournie."
        else:
            status, code = "INCONCLUSIVE", "REFERENCE_HASH_MISSING"
            message = (
                "Le fichier est lisible et son empreinte a été calculée, mais aucune empreinte "
                "de référence n'a été fournie : son intégrité ne peut pas être confirmée."
            )

        warnings = []
        if expected_sha is not None:
            warnings.append(
                "La comparaison confirme uniquement l'égalité avec l'empreinte fournie ; "
                "elle ne prouve pas que cette empreinte provient d'une source fiable."
            )
        else:
            warnings.append("L'empreinte calculée est une information, pas une preuve d'intégrité sans référence fiable.")

        checks = [
            {"name": "file_exists", "status": "PASSED"},
            {"name": "regular_file", "status": "PASSED"},
            {"name": "readable", "status": "PASSED"},
            {"name": "unchanged_during_read", "status": "PASSED"},
            {"name": "expected_size", "status": "NOT_PROVIDED" if expected_size is None else ("PASSED" if size_match else "FAILED")},
            {"name": "expected_sha256", "status": "NOT_PROVIDED" if expected_sha is None else ("PASSED" if sha_match else "FAILED")},
        ]
        return {
            "status": status,
            "result_code": code,
            "verification_level": "SHA256_MATCH" if expected_sha is not None and sha_match else "BASIC_ONLY",
            "root": str(root_resolved),
            "file_path": str(resolved_file),
            "file_exists": True,
            "is_regular_file": True,
            "readable": True,
            "file_size_bytes": size,
            "bytes_read": bytes_read,
            "computed_sha256": computed_sha,
            "expected_sha256_provided": expected_sha is not None,
            "expected_sha256_match": bool(sha_match),
            "expected_size_provided": expected_size is not None,
            "expected_size_match": bool(size_match) if expected_size is not None else False,
            "checks": checks,
            "warnings": warnings,
            "message": message,
        }

    @staticmethod
    def _result(
        *, status: str, code: str, root: str, file_path: str, message: str,
        file_size: int = 0, sha256: str = "", warnings: list[str] | None = None,
        file_exists: bool = False, is_regular_file: bool = False, readable: bool = False,
    ) -> dict[str, Any]:
        return {
            "status": status,
            "result_code": code,
            "verification_level": "NOT_VERIFIED",
            "root": root,
            "file_path": file_path,
            "file_exists": file_exists,
            "is_regular_file": is_regular_file,
            "readable": readable,
            "file_size_bytes": file_size,
            "bytes_read": 0,
            "computed_sha256": sha256,
            "expected_sha256_provided": False,
            "expected_sha256_match": False,
            "expected_size_provided": False,
            "expected_size_match": False,
            "checks": [{"name": "file_verification", "status": status}],
            "warnings": warnings or [],
            "message": message,
        }
