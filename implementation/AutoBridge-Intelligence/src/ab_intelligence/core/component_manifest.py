"""Validation du format universel de déclaration des composants AutoBridge.

Cette première version ne charge ni n'exécute de code déclaré dans un manifeste.
Elle valide uniquement les métadonnées et les contrats de capacités.
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

MANIFEST_VERSION = "1.0"
COMPONENT_CATEGORIES = {"AAAP", "PASA", "AAVP", "AI_AGENT"}
_CATEGORY_PREFIX = {
    "AAAP": "aaap.",
    "PASA": "pasa.",
    "AAVP": "aavp.",
    "AI_AGENT": "ai_agent.",
}
_ID_PATTERN = re.compile(r"^[a-z][a-z0-9]*(?:[._-][a-z0-9]+)*$")
_VERSION_PATTERN = re.compile(
    r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)(?:-[0-9A-Za-z.-]+)?$"
)


class ManifestValidationError(ValueError):
    """Un manifeste de composant ne respecte pas le contrat attendu."""


def _require_non_empty_string(value: Any, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ManifestValidationError(f"'{field}' doit être une chaîne non vide.")
    return value


def _validate_string_list(value: Any, field: str, *, allow_empty: bool = True) -> list[str]:
    if not isinstance(value, list):
        raise ManifestValidationError(f"'{field}' doit être une liste.")
    if not allow_empty and not value:
        raise ManifestValidationError(f"'{field}' ne peut pas être vide.")
    result: list[str] = []
    for index, item in enumerate(value):
        result.append(_require_non_empty_string(item, f"{field}[{index}]"))
    if len(set(result)) != len(result):
        raise ManifestValidationError(f"'{field}' contient des doublons.")
    return result


def _validate_object_schema(value: Any, field: str) -> dict[str, Any]:
    """Valide le sous-ensemble JSON Schema utilisé pour les entrées/sorties.

    Le schéma complet peut évoluer ; ce contrôle initial vérifie sa forme
    générale et les propriétés nécessaires au catalogue.
    """
    if not isinstance(value, dict):
        raise ManifestValidationError(f"'{field}' doit être un objet JSON Schema.")
    if value.get("type") != "object":
        raise ManifestValidationError(f"'{field}.type' doit valoir 'object'.")

    properties = value.get("properties", {})
    if not isinstance(properties, dict):
        raise ManifestValidationError(f"'{field}.properties' doit être un objet.")
    for property_name, property_schema in properties.items():
        _require_non_empty_string(property_name, f"{field}.properties key")
        if not isinstance(property_schema, dict):
            raise ManifestValidationError(
                f"'{field}.properties.{property_name}' doit être un objet."
            )
        if "type" in property_schema and not isinstance(property_schema["type"], str):
            raise ManifestValidationError(
                f"'{field}.properties.{property_name}.type' doit être une chaîne."
            )

    required = value.get("required", [])
    if not isinstance(required, list) or any(not isinstance(x, str) for x in required):
        raise ManifestValidationError(f"'{field}.required' doit être une liste de chaînes.")
    unknown_required = sorted(set(required) - set(properties))
    if unknown_required:
        raise ManifestValidationError(
            f"'{field}.required' référence des propriétés inconnues : {unknown_required}."
        )
    if "additionalProperties" in value and not isinstance(value["additionalProperties"], bool):
        raise ManifestValidationError(f"'{field}.additionalProperties' doit être booléen.")
    return value


def validate_component_manifest(manifest: Any) -> dict[str, Any]:
    """Valide un manifeste et retourne le dictionnaire d'origine.

    Les clés inconnues sont refusées pour éviter les fautes de frappe silencieuses
    et garder un contrat prévisible entre les composants et le futur IPOS.
    """
    if not isinstance(manifest, dict):
        raise ManifestValidationError("Le manifeste doit être un objet JSON.")

    allowed_fields = {
        "manifest_version", "component_id", "name", "category", "version",
        "description", "capabilities", "dependencies", "limitations", "tags",
    }
    unknown_fields = sorted(set(manifest) - allowed_fields)
    if unknown_fields:
        raise ManifestValidationError(f"Champs inconnus dans le manifeste : {unknown_fields}.")

    required_fields = {
        "manifest_version", "component_id", "name", "category", "version",
        "description", "capabilities", "dependencies", "limitations", "tags",
    }
    missing_fields = sorted(required_fields - set(manifest))
    if missing_fields:
        raise ManifestValidationError(f"Champs obligatoires manquants : {missing_fields}.")

    if manifest["manifest_version"] != MANIFEST_VERSION:
        raise ManifestValidationError(
            f"Version de manifeste non prise en charge : {manifest['manifest_version']!r}. "
            f"Version attendue : {MANIFEST_VERSION}."
        )

    component_id = _require_non_empty_string(manifest["component_id"], "component_id")
    if not _ID_PATTERN.fullmatch(component_id):
        raise ManifestValidationError("'component_id' a un format invalide.")

    category = manifest["category"]
    if not isinstance(category, str) or category not in COMPONENT_CATEGORIES:
        raise ManifestValidationError(
            f"'category' doit être l'une de ces valeurs : {sorted(COMPONENT_CATEGORIES)}."
        )
    if not component_id.startswith(_CATEGORY_PREFIX[category]):
        raise ManifestValidationError(
            f"'component_id' doit commencer par '{_CATEGORY_PREFIX[category]}' "
            f"pour la catégorie {category}."
        )

    _require_non_empty_string(manifest["name"], "name")
    _require_non_empty_string(manifest["description"], "description")
    version = _require_non_empty_string(manifest["version"], "version")
    if not _VERSION_PATTERN.fullmatch(version):
        raise ManifestValidationError("'version' doit respecter le format X.Y.Z.")

    capabilities = manifest["capabilities"]
    if not isinstance(capabilities, list) or not capabilities:
        raise ManifestValidationError("'capabilities' doit être une liste non vide.")

    allowed_capability_fields = {
        "capability_id", "activation_names", "description", "inputs", "outputs",
        "required_permissions",
    }
    seen_capability_ids: set[str] = set()
    seen_activation_names: set[str] = set()
    for index, capability in enumerate(capabilities):
        prefix = f"capabilities[{index}]"
        if not isinstance(capability, dict):
            raise ManifestValidationError(f"'{prefix}' doit être un objet.")
        unknown = sorted(set(capability) - allowed_capability_fields)
        missing = sorted(allowed_capability_fields - set(capability))
        if unknown:
            raise ManifestValidationError(f"Champs inconnus dans '{prefix}' : {unknown}.")
        if missing:
            raise ManifestValidationError(f"Champs manquants dans '{prefix}' : {missing}.")

        capability_id = _require_non_empty_string(
            capability["capability_id"], f"{prefix}.capability_id"
        )
        if not _ID_PATTERN.fullmatch(capability_id):
            raise ManifestValidationError(f"'{prefix}.capability_id' a un format invalide.")
        if capability_id in seen_capability_ids:
            raise ManifestValidationError(f"Identifiant de capacité dupliqué : {capability_id}.")
        seen_capability_ids.add(capability_id)

        names = _validate_string_list(
            capability["activation_names"], f"{prefix}.activation_names", allow_empty=False
        )
        for activation_name in names:
            if not _ID_PATTERN.fullmatch(activation_name):
                raise ManifestValidationError(
                    f"Nom d'activation invalide : {activation_name!r}."
                )
            if activation_name in seen_activation_names:
                raise ManifestValidationError(
                    f"Nom d'activation dupliqué dans le composant : {activation_name}."
                )
            seen_activation_names.add(activation_name)

        _require_non_empty_string(capability["description"], f"{prefix}.description")
        _validate_object_schema(capability["inputs"], f"{prefix}.inputs")
        _validate_object_schema(capability["outputs"], f"{prefix}.outputs")
        _validate_string_list(
            capability["required_permissions"], f"{prefix}.required_permissions"
        )

    dependencies = _validate_string_list(manifest["dependencies"], "dependencies")
    if component_id in dependencies:
        raise ManifestValidationError("Un composant ne peut pas dépendre de lui-même.")
    for dependency in dependencies:
        if not _ID_PATTERN.fullmatch(dependency):
            raise ManifestValidationError(f"Identifiant de dépendance invalide : {dependency!r}.")

    _validate_string_list(manifest["limitations"], "limitations")
    _validate_string_list(manifest["tags"], "tags")
    return manifest


def load_component_manifest(path: str | Path) -> dict[str, Any]:
    """Charge un fichier JSON de manifeste et valide son contenu."""
    manifest_path = Path(path)
    try:
        with manifest_path.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except json.JSONDecodeError as exc:
        raise ManifestValidationError(
            f"JSON invalide dans {manifest_path}: ligne {exc.lineno}, colonne {exc.colno}."
        ) from exc
    return validate_component_manifest(data)
