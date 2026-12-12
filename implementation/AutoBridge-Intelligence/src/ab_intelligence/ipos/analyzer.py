"""Analyse déterministe de requêtes prises en charge par IPOS.

Cette première version utilise des règles explicites et des gabarits connus.
Elle n'appelle aucun modèle d'IA et ne prétend pas comprendre toute phrase libre.
"""
from __future__ import annotations

import re
import unicodedata
from typing import Any

ANALYZER_VERSION = "0.1.0"

_INSTALL_RE = re.compile(r"\b(?:install|installer|installe|installez)\b\s+(?P<tail>.+)$", re.IGNORECASE)
_FILE_SEARCH_RE = re.compile(
    r"\b(?:search|find|look\s+for|rechercher|recherche|cherche|chercher|trouve|trouver)\b\s+"
    r"(?:for\s+)?(?:(?:the|le|la|les|un|une|des)\s+)?(?:files?|fichiers?|folders?|dossiers?)\b(?P<tail>.*)$",
    re.IGNORECASE,
)
_VERSION_RE = re.compile(r"\b(?:version\s*)?(\d+(?:\.\d+){0,3})\b", re.IGNORECASE)
_DESTINATION_RE = re.compile(
    r"\b(?:in|into|to|dans|vers)\s+(?P<value>.+)$", re.IGNORECASE
)
_SOURCE_RE = re.compile(
    r"\b(?:from|depuis|via|sur\s+(?:le\s+)?site(?:\s+officiel)?(?:\s+de)?)\s+"
    r"(?P<value>.+)$",
    re.IGNORECASE,
)
_QUERY_MARKER_RE = re.compile(
    r"\b(?:named|called|containing|nomm[ée]s?|dont\s+le\s+nom\s+contient)\s+(?P<value>.+)$",
    re.IGNORECASE,
)


def _normalise(value: str) -> str:
    decomposed = unicodedata.normalize("NFKD", value.casefold())
    return "".join(char for char in decomposed if not unicodedata.combining(char))


def _clean_value(value: str) -> str:
    return value.strip().strip(" \t\r\n\"'`.,;")


def _software_key(name: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "_", _normalise(name)).strip("_")
    return f"{slug or 'software'}_version"


class RequestAnalyzer:
    """Reconnaît les premiers modèles de requêtes explicitement pris en charge."""

    def analyze(
        self,
        text: str,
        *,
        parameters: dict[str, Any] | None = None,
        request_id: str | None = None,
    ) -> dict[str, Any]:
        if not isinstance(text, str) or not text.strip():
            raise ValueError("'text' doit être une chaîne non vide.")
        if parameters is None:
            parameters = {}
        if not isinstance(parameters, dict):
            raise ValueError("'parameters' doit être un objet JSON.")

        if _INSTALL_RE.search(text):
            parsed = self._parse_install(text, parameters)
        elif _FILE_SEARCH_RE.search(text):
            parsed = self._parse_file_search(text, parameters)
        else:
            parsed = {
                "intent": None,
                "goal": None,
                "parameters": dict(parameters),
                "missing_information": [{
                    "key": "request_intent",
                    "category": "AMBIGUOUS",
                    "reason": "La formulation ne correspond à aucun modèle de requête pris en charge.",
                    "question": "Peux-tu reformuler l'objectif sous la forme d'une installation de logiciel ou d'une recherche de fichiers ?",
                }],
                "warnings": ["Aucune action n'a été planifiée : intention non reconnue."],
            }

        parsed.update({
            "analysis_protocol": "AB_IPOS_ANALYSIS_1.0",
            "analyzer_version": ANALYZER_VERSION,
            "analysis_method": "DETERMINISTIC_RULES",
            "request_id": request_id,
            "original_text": text,
        })
        return parsed

    def _parse_install(self, text: str, supplied: dict[str, Any]) -> dict[str, Any]:
        match = _INSTALL_RE.search(text)
        assert match is not None
        tail = match.group("tail").strip()

        destination = None
        destination_match = _DESTINATION_RE.search(tail)
        pre_destination = tail
        if destination_match:
            destination = _clean_value(destination_match.group("value"))
            pre_destination = tail[:destination_match.start()].strip()

        source_hint = None
        source_match = _SOURCE_RE.search(pre_destination)
        software_and_version = pre_destination
        if source_match:
            source_hint = _clean_value(source_match.group("value"))
            software_and_version = pre_destination[:source_match.start()].strip()

        # La première unité lexicale est le nom du logiciel ; la version est
        # reconnue si elle suit immédiatement ou si le mot "version" la précède.
        software_match = re.match(r"(?P<name>[A-Za-zÀ-ÿ0-9][A-Za-zÀ-ÿ0-9_.+-]*)", software_and_version)
        software = software_match.group("name") if software_match else None
        version = None
        remainder = software_and_version[software_match.end():] if software_match else ""
        version_match = _VERSION_RE.search(remainder)
        if version_match:
            version = version_match.group(1)

        aliases = {
            "software": "software_name",
            "package": "software_name",
            "version": "software_version",
            "destination_path": "destination",
            "source": "source_hint",
        }
        explicit = {aliases.get(key, key): value for key, value in supplied.items()}
        extracted = {
            "software_name": software,
            "software_version": version,
            "source_hint": source_hint,
            "destination": destination,
        }
        conflicts: list[dict[str, Any]] = []
        for key, value in explicit.items():
            if key in extracted and value is not None and extracted[key] is not None:
                if str(value).strip().casefold() != str(extracted[key]).strip().casefold():
                    conflicts.append({
                        "key": key,
                        "category": "AMBIGUOUS",
                        "reason": "La valeur fournie dans parameters contredit le texte de la requête.",
                        "question": f"Quelle valeur faut-il retenir pour {key} ?",
                        "candidates": [extracted[key], value],
                    })
            if key in extracted and value is not None:
                extracted[key] = value

        missing: list[dict[str, Any]] = list(conflicts)
        if not extracted["software_name"]:
            missing.append({
                "key": "software_name", "category": "REQUIRED",
                "reason": "Le logiciel à installer n'a pas été identifié.",
                "question": "Quel logiciel souhaites-tu installer ?",
            })
        if extracted["software_name"] and not extracted["software_version"]:
            key = _software_key(str(extracted["software_name"]))
            missing.append({
                "key": key, "category": "REQUIRED",
                "reason": "La version du logiciel n'est pas indiquée et le IPOS ne doit pas la choisir arbitrairement.",
                "question": f"Quelle version de {extracted['software_name']} souhaites-tu installer ?",
            })
        if not extracted["destination"]:
            missing.append({
                "key": "destination", "category": "REQUIRED",
                "reason": "Le dossier de destination n'est pas indiqué.",
                "question": "Dans quel dossier faut-il effectuer l'installation ?",
            })

        extracted["source_policy"] = "OFFICIAL_SOURCE_ONLY"
        return {
            "intent": "software.install",
            "goal": f"Installer {extracted['software_name']}" if extracted["software_name"] else "Installer un logiciel",
            "parameters": extracted,
            "missing_information": missing,
            "warnings": (["La source fournie est une indication à vérifier, pas une source approuvée."]
                         if extracted.get("source_hint") else []),
        }

    def _parse_file_search(self, text: str, supplied: dict[str, Any]) -> dict[str, Any]:
        match = _FILE_SEARCH_RE.search(text)
        assert match is not None
        tail = match.group("tail").strip()
        destination_match = _DESTINATION_RE.search(tail)
        root = _clean_value(destination_match.group("value")) if destination_match else None
        query_text = tail[:destination_match.start()].strip() if destination_match else tail

        marker = _QUERY_MARKER_RE.search(query_text)
        query = _clean_value(marker.group("value")) if marker else _clean_value(query_text)
        query = re.sub(r"^(?:called|named|nomme|nommee)\s+", "", query, flags=re.IGNORECASE)

        aliases = {"directory": "root", "folder": "root", "filename": "query", "name": "query"}
        explicit = {aliases.get(key, key): value for key, value in supplied.items()}
        extracted = {"query": query or None, "root": root or None}
        conflicts: list[dict[str, Any]] = []
        for key, value in explicit.items():
            if key in extracted and value is not None:
                if extracted[key] is not None and str(extracted[key]).strip().casefold() != str(value).strip().casefold():
                    conflicts.append({
                        "key": key, "category": "AMBIGUOUS",
                        "reason": "La valeur fournie dans parameters contredit le texte de la requête.",
                        "question": f"Quelle valeur faut-il retenir pour {key} ?",
                        "candidates": [extracted[key], value],
                    })
                extracted[key] = value

        missing: list[dict[str, Any]] = list(conflicts)
        if not extracted["query"]:
            missing.append({
                "key": "query", "category": "REQUIRED",
                "reason": "Le nom ou le motif recherché n'a pas été précisé.",
                "question": "Quel nom de fichier ou de dossier faut-il rechercher ?",
            })
        if not extracted["root"]:
            missing.append({
                "key": "root", "category": "REQUIRED",
                "reason": "Le répertoire de recherche n'a pas été précisé.",
                "question": "Dans quel répertoire faut-il effectuer la recherche ?",
            })
        return {
            "intent": "files.search",
            "goal": f"Rechercher {extracted['query']}" if extracted["query"] else "Rechercher des fichiers",
            "parameters": extracted,
            "missing_information": missing,
            "warnings": [],
        }
