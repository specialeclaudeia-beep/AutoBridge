"""Deterministic analysis of the request forms explicitly supported by IPOS."""
from __future__ import annotations

import re
import unicodedata
from typing import Any

ANALYZER_VERSION = "0.2.0"

_INSTALL_RE = re.compile(r"\b(?:install|installer|installe|installez)\b\s+?", re.IGNORECASE)
_FILE_SEARCH_RE = re.compile(
    r"\b(?:search|find|look\s+for|rechercher|recherche|cherche|chercher|trouve|trouver)\b\s+"
    r"(?:for\s+)?(?:(?:the|le|la|les|un|une|des)\s+)?(?:files?|fichiers?|folders?|dossiers?)\b",
    re.IGNORECASE,
)
_VERSION_SUFFIX_RE = re.compile(
    r"(?:\bversion\s*)?(?P<value>\d+(?:\.\d+){0,3})\s*$", re.IGNORECASE
)
_DESTINATION_RE = re.compile(r"\b(?:in|into|to|dans|vers)\b\s+?", re.IGNORECASE)
_SOURCE_RE = re.compile(
    r"\b(?:from|depuis|via|sur\s+(?:le\s+)?site(?:\s+officiel)?(?:\s+de)?)\b\s+?",
    re.IGNORECASE,
)
_QUERY_MARKER_RE = re.compile(
    r"\b(?:named|called|containing|nomm[ée]s?|dont\s+le\s+nom\s+contient)\b\s+?",
    re.IGNORECASE,
)

_INSTALL_ALIASES = {
    "software": "software_name",
    "package": "software_name",
    "version": "software_version",
    "destination_path": "destination",
    "source": "source_hint",
}
_FILE_ALIASES = {
    "directory": "root",
    "folder": "root",
    "filename": "query",
    "name": "query",
}
_INSTALL_KEYS = {"software_name", "software_version", "source_hint", "destination"}
_FILE_KEYS = {"query", "root"}
# For multi-objective requests, validate against both supported slot namespaces.
# Values remain unbound because assigning them to one objective would be guesswork.
_MULTI_ALIASES = {**_INSTALL_ALIASES, **_FILE_ALIASES}
_MULTI_KEYS = _INSTALL_KEYS | _FILE_KEYS


def _normalise(value: str) -> str:
    decomposed = unicodedata.normalize("NFKD", value.casefold())
    return "".join(char for char in decomposed if not unicodedata.combining(char))


def _clean_value(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"', chr(96)}:
        value = value[1:-1].strip()
    return value.strip(" \t\r\n\"'.,;").strip(chr(96))


def _software_key(name: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "_", _normalise(name)).strip("_")
    return f"{slug or 'software'}_version"


def _mask_quoted_segments(text: str) -> tuple[str, bool]:
    """Mask quoted text while preserving offsets.

    Backslashes are literal data inside quoted values (including Windows paths).
    The next matching quote closes the segment; escaped quote characters are
    not part of this grammar.
    """
    chars = list(text)
    quote: str | None = None
    for index, char in enumerate(chars):
        if quote is not None:
            chars[index] = " "
            if char == quote:
                quote = None
        elif char == '"' or char == chr(96) or (
            char == "'" and (index == 0 or text[index - 1].isspace() or text[index - 1] in "([={:")
        ):
            quote = char
            chars[index] = " "
    return "".join(chars), quote is not None

def _validate_parameters(
    supplied: dict[str, Any], aliases: dict[str, str], allowed: set[str]
) -> dict[str, list[str]]:
    grouped: dict[str, list[str]] = {}
    for key in sorted(supplied, key=lambda item: str(item)):
        value = supplied[key]
        canonical = aliases.get(key, key)
        if canonical not in allowed:
            raise ValueError(f"Paramètre IPOS inconnu : {key!r}.")
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"Le paramètre {key!r} doit être une chaîne non vide.")
        grouped.setdefault(canonical, []).append(value.strip())
    return grouped


def _parameter_conflicts(
    extracted: dict[str, Any], grouped: dict[str, list[str]], conflicts: list[dict[str, Any]]
) -> None:
    for key in sorted(grouped):
        values_by_normalized: dict[str, set[str]] = {}
        for value in grouped[key]:
            cleaned = value.strip()
            values_by_normalized.setdefault(cleaned.casefold(), set()).add(cleaned)
        if len(values_by_normalized) > 1:
            candidates = [
                sorted(values, key=lambda item: (item.casefold(), item))[0]
                for values in values_by_normalized.values()
            ]
            conflicts.append({
                "key": key,
                "category": "AMBIGUOUS",
                "reason": "Plusieurs alias fournissent des valeurs contradictoires pour le même paramètre.",
                "question": f"Quelle valeur faut-il retenir pour {key} ?",
                "candidates": sorted(candidates, key=lambda item: (item.casefold(), item)),
            })
            continue
        only_values = next(iter(values_by_normalized.values()))
        value = sorted(only_values, key=lambda item: (item.casefold(), item))[0]
        current = extracted.get(key)
        if current is not None and current.strip().casefold() != value.strip().casefold():
            conflicts.append({
                "key": key,
                "category": "AMBIGUOUS",
                "reason": "La valeur fournie dans parameters contredit le texte de la requête.",
                "question": f"Quelle valeur faut-il retenir pour {key} ?",
                "candidates": [current, value],
            })
        elif current is None:
            extracted[key] = value


def _source_value_may_continue_windows_path(value: str) -> bool:
    """Check for a path-like continuation only in an absolute-Windows-path context."""
    value = value.strip()
    # Keep explicit URLs (scheme://...) as source hints, not path continuations.
    if re.match(r"^[A-Za-z][A-Za-z0-9+.-]*://", value):
        return False
    return "\\" in value or any(
        char == "/" and index > 0 and index + 1 < len(value)
        and not value[index - 1].isspace() and not value[index + 1].isspace()
        for index, char in enumerate(value)
    )


# DEST-01 — trailing clauses after an unquoted path or source value.
# Only the last segment (after the last "\" or "/") of the masked value is
# inspected, so earlier segments such as "\Program Files\" or "\in progress\"
# and quoted values are never cut.  Politeness and final punctuation are
# dropped; any other trailing text is reported as a clause IPOS cannot
# represent yet, so the caller can ask for clarification instead of planning
# with a swallowed constraint.
_TRAILING_NOISE = (
    r"please|pls|thanks|thank\s+you|thanks\s+in\s+advance|now|right\s+now|asap|no\s+rush"
    r"|nothing\s+else|that'?s\s+all|good\s+luck"
    r"|s'il\s+(?:te|vous)\s+pla[iî]t|stp|svp|merci(?:\s+beaucoup|\s+d'avance)?|maintenant"
    r"|tout\s+de\s+suite|rien\s+d'autre|c'est\s+tout|bon\s+courage"
)
_TRAILING_NOISE_RE = re.compile(
    rf"^(?:{_TRAILING_NOISE})(?:[\s,.;!?]+(?:{_TRAILING_NOISE}))*$", re.IGNORECASE
)
_CLAUSE_WORDS = (
    # English
    r"if|unless|without|except|but|then|and|or|before|after|once|when|whenever|while|until"
    r"|only|so|because|since|provided|instead|also|plus|not|never|don't|do|with|using|for"
    r"|as|keeping|keep|skip|avoid|rather|in|into|to|at|on"
    # French
    r"|si|s'il|s'ils|sauf|sans|mais|puis|ensuite|et|ou|avant|apr[eè]s|une\s+fois|quand|lorsque|lorsqu'"
    r"|d[eè]s|pendant|jusqu'|seulement|uniquement|car|parce|pour|afin|au\s+cas|[aà]\s+condition"
    r"|au\s+lieu|aussi|ne|n'|pas|jamais|ni|avec|en|sur|[aà]|au|aux|plut[oô]t|sinon"
)
_CLAUSE_BREAK_RE = re.compile(
    rf"[,;:!?]|\.(?=\s)|\s[-–—](?=\s)"
    rf"|(?<=\s)(?:{_CLAUSE_WORDS})(?![\w'])"
    rf"|(?<=\s)(?:{_TRAILING_NOISE})(?![\w'])",
    re.IGNORECASE,
)
_CLAUSE_EDGE = " \t\r\n,;:.!?-–—"


def _split_trailing_clause(raw: str, masked: str) -> tuple[str, str | None]:
    """Return ``(value_text, clause)`` for a raw marker value.

    ``raw`` and ``masked`` must be aligned (same offsets).  ``clause`` is None
    when nothing meaningful follows the value (only politeness/punctuation).
    """
    separators = [masked.rfind("\\"), masked.rfind("/")]
    segment_start = max(separators) + 1
    match = _CLAUSE_BREAK_RE.search(masked, segment_start)
    if match is None:
        return raw, None
    value_text = raw[:match.start()]
    remainder = raw[match.start():].strip(_CLAUSE_EDGE)
    if not remainder or _TRAILING_NOISE_RE.match(remainder):
        return value_text, None
    return value_text, remainder


def _clause_clarification(key: str, value: str, full: str, clause: str) -> dict[str, Any]:
    return {
        "key": "request_constraint",
        "category": "AMBIGUOUS",
        "reason": (
            f"La fin de la demande après {key} ressemble à une condition ou une consigne "
            "qu'IPOS ne sait pas encore représenter ; elle n'a été ni appliquée ni intégrée à la valeur."
        ),
        "question": (
            f"« {clause} » fait-il partie de {key}, ou est-ce une consigne à préciser autrement ? "
            "Si c'est un nom de dossier, mets la valeur entre guillemets."
        ),
        "parameter": key,
        "candidates": [value, full],
    }



def _clause_analysis(
    text: str, supplied: dict[str, Any], items: list[dict[str, Any]]
) -> dict[str, Any]:
    """Zero-task clarification: a trailing clause must not be planned or swallowed."""
    analysis = _ambiguous_analysis(
        text, None, supplied, items[0]["key"], items[0]["reason"], items[0]["question"]
    )
    analysis["missing_information"] = items
    return analysis


def _find_action_matches(masked: str) -> list[tuple[str, re.Match[str]]]:
    matches: list[tuple[str, re.Match[str]]] = []
    for intent, pattern in (("software.install", _INSTALL_RE), ("files.search", _FILE_SEARCH_RE)):
        matches.extend((intent, match) for match in pattern.finditer(masked))
    return sorted(matches, key=lambda item: (item[1].start(), item[1].end(), item[0]))


def _ambiguous_analysis(
    text: str, request_id: str | None, parameters: dict[str, Any], key: str, reason: str, question: str,
    candidates: list[str] | None = None,
) -> dict[str, Any]:
    item: dict[str, Any] = {
        "key": key,
        "category": "AMBIGUOUS",
        "reason": reason,
        "question": question,
    }
    if candidates:
        item["candidates"] = candidates
    return {
        "intent": None,
        "goal": None,
        "parameters": dict(parameters),
        "missing_information": [item],
        "warnings": ["Aucune tâche n'a été planifiée : la demande nécessite une clarification."],
        "analysis_protocol": "AB_IPOS_ANALYSIS_1.0",
        "analyzer_version": ANALYZER_VERSION,
        "analysis_method": "DETERMINISTIC_RULES",
        "request_id": request_id,
        "original_text": text,
    }


class RequestAnalyzer:
    """Recognise the explicitly supported request forms using deterministic rules."""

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

        masked, unmatched_quote = _mask_quoted_segments(text)
        if unmatched_quote:
            return _ambiguous_analysis(
                text, request_id, parameters, "request_text",
                "Une chaîne entre guillemets n'est pas terminée.",
                "Peux-tu fermer les guillemets ou reformuler la valeur ?",
            )

        matches = _find_action_matches(masked)
        if len(matches) > 1:
            _validate_parameters(parameters, _MULTI_ALIASES, _MULTI_KEYS)
            return _ambiguous_analysis(
                text, request_id, parameters, "request_intent",
                "Plusieurs actions prises en charge ont été détectées dans la même demande ; la décomposition multi-objectif n'est pas encore implémentée.",
                "Souhaites-tu traiter ces actions séparément ?",
                [intent for intent, _ in matches],
            )

        if len(matches) == 1:
            intent, match = matches[0]
            parsed = (
                self._parse_install(text, masked, match.end(), parameters)
                if intent == "software.install"
                else self._parse_file_search(text, masked, match.end(), parameters)
            )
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

    def _parse_install(
        self, text: str, masked: str, tail_start: int, supplied: dict[str, Any]
    ) -> dict[str, Any]:
        tail = text[tail_start:]
        masked_tail = masked[tail_start:]
        source_matches = list(_SOURCE_RE.finditer(masked_tail))
        destination_matches = list(_DESTINATION_RE.finditer(masked_tail))

        # The first destination marker opens the path. Later words such as
        # "\\in progress" and "\\to archive" belong to that path.
        destination_match = destination_matches[0] if destination_matches else None
        source_before_destination = [
            match for match in source_matches
            if destination_match is None or match.start() < destination_match.start()
        ]
        source_after_destination = [
            match for match in source_matches
            if destination_match is not None
            and match.start() > destination_match.end()
            and match.start() > 0
            and masked_tail[match.start() - 1].isspace()
        ]
        # A source marker inside an unquoted absolute Windows destination can
        # also be a path segment (e.g. "C:\Folder from archive\release" or
        # "C:/Folder from archive/release"). Ask when the non-URL source value
        # continues as another path segment; an explicit URI such as
        # "https://python.org/downloads" remains a valid source hint.
        if destination_match is not None and source_after_destination:
            destination_prefix = _clean_value(tail[destination_match.end():])
            is_windows_absolute_path = re.match(
                r"^(?:[A-Za-z]:[\\/]|\\\\)", destination_prefix
            ) is not None
            if is_windows_absolute_path and any(
                _source_value_may_continue_windows_path(tail[candidate.end():])
                for candidate in source_after_destination
            ):
                return _ambiguous_analysis(
                    text, None, supplied, "destination",
                    "Le marqueur de source peut appartenir à un segment du chemin Windows ou introduire une source.",
                    "Le texte après « from » fait-il partie du chemin de destination ou indique-t-il une source ?",
                )

        source_match = (
            source_before_destination[0] if source_before_destination
            else source_after_destination[0] if source_after_destination
            else source_matches[0] if destination_match is None and source_matches
            else None
        )

        markers = []
        if source_match is not None:
            markers.append((source_match.start(), source_match.end(), "source"))
        if destination_match is not None:
            markers.append((destination_match.start(), destination_match.end(), "destination"))
        markers.sort(key=lambda item: (item[0], item[1], item[2]))
        first_clause = markers[0][0] if markers else len(tail)
        software_slice = tail[:first_clause]
        masked_software_slice = masked_tail[:first_clause]
        leading = len(software_slice) - len(software_slice.lstrip())
        software_segment = software_slice[leading:]
        masked_software = masked_software_slice[leading:]

        version_match = _VERSION_SUFFIX_RE.search(masked_software)
        if version_match:
            version_value = version_match.group("value")
            product_prefix = _clean_value(software_segment[:version_match.start()])
            explicit_version_marker = re.match(r"\bversion\s+", version_match.group(0), re.IGNORECASE)
            # A bare integer after a multi-word product name is ambiguous (e.g. Visual Studio 2022).
            # Keep it in the product name unless the request explicitly labels it as a version.
            if (
                version_value is not None
                and "." not in version_value
                and not explicit_version_marker
                and len(product_prefix.split()) > 1
            ):
                version_match = None
        version = version_match.group("value") if version_match else None
        software_end = version_match.start() if version_match else len(software_segment)
        software = _clean_value(software_segment[:software_end]) or None

        source_hint = None
        destination = None
        clause_items: list[dict[str, Any]] = []
        for index, (start, end, kind) in enumerate(markers):
            boundary = markers[index + 1][0] if index + 1 < len(markers) else len(tail)
            value_text, clause = _split_trailing_clause(tail[end:boundary], masked_tail[end:boundary])
            value = _clean_value(value_text) or None
            key = "source_hint" if kind == "source" else "destination"
            if clause is not None and value is not None:
                clause_items.append(_clause_clarification(
                    key, value, _clean_value(tail[end:boundary]), clause
                ))
            if kind == "source" and source_hint is None:
                source_hint = value
            elif kind == "destination" and destination is None:
                destination = value

        grouped = _validate_parameters(supplied, _INSTALL_ALIASES, _INSTALL_KEYS)
        if clause_items:
            return _clause_analysis(text, supplied, clause_items)
        extracted: dict[str, Any] = {
            "software_name": software,
            "software_version": version,
            "source_hint": source_hint,
            "destination": destination,
        }
        conflicts: list[dict[str, Any]] = []
        _parameter_conflicts(extracted, grouped, conflicts)

        relevant_source_matches = (
            source_before_destination if source_before_destination
            else source_after_destination
        )
        if len(relevant_source_matches) > 1:
            conflicts.append({
                "key": "source_hint", "category": "AMBIGUOUS",
                "reason": "Plusieurs clauses de source ont été détectées hors de la valeur du chemin.",
                "question": "Quelle source faut-il utiliser comme simple indication à vérifier ?",
            })

        missing: list[dict[str, Any]] = list(conflicts)
        if not extracted["software_name"]:
            missing.append({
                "key": "software_name", "category": "REQUIRED",
                "reason": "Le logiciel à installer n'a pas été identifié.",
                "question": "Quel logiciel souhaites-tu installer ?",
            })
        if extracted["software_name"] and not extracted["software_version"]:
            missing.append({
                "key": _software_key(str(extracted["software_name"])), "category": "REQUIRED",
                "reason": "La version du logiciel n'est pas indiquée et IPOS ne doit pas la choisir arbitrairement.",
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

    def _parse_file_search(
        self, text: str, masked: str, tail_start: int, supplied: dict[str, Any]
    ) -> dict[str, Any]:
        tail = text[tail_start:]
        masked_tail = masked[tail_start:]
        destination_match = _DESTINATION_RE.search(masked_tail)
        clause_items: list[dict[str, Any]] = []
        root = None
        if destination_match:
            root_text, clause = _split_trailing_clause(
                tail[destination_match.end():], masked_tail[destination_match.end():]
            )
            root = _clean_value(root_text) or None
            if clause is not None and root is not None:
                clause_items.append(_clause_clarification(
                    "root", root, _clean_value(tail[destination_match.end():]), clause
                ))
        query_slice = tail[:destination_match.start()] if destination_match else tail
        masked_query_slice = masked_tail[:destination_match.start()] if destination_match else masked_tail
        leading = len(masked_query_slice) - len(masked_query_slice.lstrip())
        query_text = query_slice[leading:]
        masked_query = masked_query_slice[leading:]

        marker = _QUERY_MARKER_RE.search(masked_query)
        query = _clean_value(query_text[marker.end():]) if marker else _clean_value(query_text)
        query = re.sub(r"^(?:called|named|nomme|nommee)\s+", "", query, flags=re.IGNORECASE)
        query = query or None

        grouped = _validate_parameters(supplied, _FILE_ALIASES, _FILE_KEYS)
        if clause_items:
            return _clause_analysis(text, supplied, clause_items)
        extracted: dict[str, Any] = {"query": query, "root": root}
        conflicts: list[dict[str, Any]] = []
        _parameter_conflicts(extracted, grouped, conflicts)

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
