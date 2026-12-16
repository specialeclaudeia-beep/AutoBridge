"""Indices de négation FR/EN adaptés du prototype V2 de Claude.

Détection prudente de la négation avant toute intention d'action. Règle : si une marque de
négation, d'interdiction ou d'évitement précède le verbe d'action, ou figure dans un contre-ordre après le verbe,
IPOS ne planifie rien et demande une clarification. Un faux positif coûte une question ;
un faux négatif coûterait une action interdite.
"""
from __future__ import annotations

import re
import unicodedata

# Formules affirmatives qui contiennent une négation grammaticale.
_AFFIRMATIVE_RE = re.compile(
    r"\b(?:n\W?oublie[sz]?\s+pas|n\W?oubliez\s+pas|ne\s+manque[sz]?\s+pas|ne\s+manquez\s+pas"
    r"|n\W?hesit(?:e|es|ez)\s+pas\s+a|(?:don\W?t|do\s+not)\s+hesitate\s+to"
    r"|no\s+problem(?=\s*[,!])|plus\s+tard|without\s+delay|dont\s+j\W?ai\s+besoin"
    r"|don\W?t\s+forget|do\s+not\s+forget|never\s+forget|sans\s+faute|without\s+fail)\b"
)
_NEGATION_BEFORE_RE = re.compile(
    r"\b(?:not|no|never|don\W?t|doesn\W?t|won\W?t|shouldn\W?t|mustn\W?t|can\W?t|cannot|without|avoid\w*"
    r"|didn\W?t|wouldn\W?t|couldn\W?t|nobody|neither|nor|no\s+one"
    r"|inutile|abst(?:en|ien)\w*|oublie[sz]?\s+l\W?idee"
    r"|stop|refrain|prohibit\w*|forbid\w*|ban(?:s|ned)?|refus\w*|reject\w*"
    r"|ne|n|pas|jamais|plus|sans|aucun\w*|nul\w*|non|evit\w*|interdi\w*|defen[sd]\w*|oppos\w*"
    r"|empech\w*|arret\w*|cesse\w*|surtout\s+pas|hors\s+de\s+question|pas\s+question"
    r"|garde\W?toi|gardez\W?vous|renonc\w*)\b"
)
_NEGATION_AFTER_RE = re.compile(r"^\s*(?:pas|jamais|plus(?!\s+\d)|rien|nothing|never|not|surtout\s+pas)\b")


# Un contre-ordre requiert une limite de proposition ou une interdiction explicite.
# Ne pas interpréter le segment « Not » dans un chemin comme un contre-ordre.
_REVERSAL_RE = re.compile(
    r"(?:[,;:!?]|\.(?=\s)|\n)\s*(?:(?:actually|finalement|en fait)\s*,?\s+)?"
    r"(?:non|no|don\W?t|do\s+not|never|surtout\s+pas|interdit\w*|forbidden|annule\w*|cancel)\b"
    r"|\b(?:is|are|est|sont)\s+(?:strictly\s+|strictement\s+)?(?:forbidden|prohibited|interdit\w*)\b"
)
# NEG04 : contre-ordre tardif qui forme toute la fin du texte (« scratch that. », « je retire ma demande. »).
# Exiger la fin du texte évite de bloquer « Abort if… », « rien d'autre » ou « ne redémarre pas ».
_TERMINAL_REVERSAL_RE = re.compile(
    r"(?:[,;:!?]|\.(?=\s)|\n|\s[-\u2013\u2014]+\s)\s*"
    r"(?:(?:actually|finally|finalement|en\s+fait|wait|bon|or\s+rather|ou\s+plutot|on\s+second\s+thought)\s*,?\s+)?"
    r"(?:scratch\s+that|forget\s+(?:it|that|about\s+it)|never\s+mind|abort|stop|cancel(?:\s+(?:it|that))?"
    r"|laisse\s+tomber|oublie(?:\s+(?:ca|cela|tout))?|je\s+(?:retire|annule)\s+(?:ma\s+demande|tout|ca|cela)"
    r"|je\s+renonce|n\W?en\s+fais\s+rien|ne\s+fais\s+(?:rien|pas\s+ca)|do\s+nothing|rien|nothing|non|no"
    r"|don\W?t|(?:ne|n)\W?(?:l\W?|le\s+|la\s+|les\s+)?install\w*\s+(?:rien|pas))"
    r"\s*[.!]*\s*$"
)
# NEG04 : exclusion explicite d'une source après le verbe d'installation.
_SOURCE_EXCLUSION_RE = re.compile(
    r"\b(?:not|never|no|pas|jamais|sauf|except|excepte|hors)\s+(?:from|depuis|via|through)\s+([^,;!?]*?)\s*(?:[,;!?]|\.(?=\s|$)|$)"
)
_PATH_RE = re.compile(r"(?<!\w)[a-z]:[\\/][^\s,;!?]*")


def _norm(value: str) -> str:
    decomposed = unicodedata.normalize("NFKD", value.casefold().replace("’", "'"))
    return "".join(c for c in decomposed if not unicodedata.combining(c))


def negation_cue(masked: str, start: int, end: int) -> str | None:
    """Renvoie la marque trouvée autour du verbe (texte déjà masqué entre guillemets), sinon None."""
    before = _AFFIRMATIVE_RE.sub(" ", _PATH_RE.sub(" ", _norm(masked[:start])))
    found = _NEGATION_BEFORE_RE.search(before)
    if found:
        return found.group(0)
    suffix = _norm(masked[end:])
    after = (_NEGATION_AFTER_RE.search(suffix) or _REVERSAL_RE.search(suffix)
             or _TERMINAL_REVERSAL_RE.search(suffix))
    return after.group(0).strip() if after else None


def source_exclusion(masked: str, end: int) -> str | None:
    """Renvoie la source exclue (texte normalisé) après le verbe d'installation, sinon None."""
    found = _SOURCE_EXCLUSION_RE.search(_PATH_RE.sub(" ", _norm(masked[end:])))
    return found.group(1).strip() if found else None


def source_conflict(excluded: str, parameters: dict) -> bool:
    """Vrai si la source exclue peut être celle du plan, ou si la clause a été absorbée par un paramètre."""
    hint = parameters.get("source_hint")
    if not excluded or not isinstance(hint, str) or not hint.strip():
        return True
    norm_hint = _norm(hint)
    if excluded in norm_hint or norm_hint in excluded:
        return True
    absorbed = re.compile(r"\b(?:not|never|no|pas|jamais|sauf|except|excepte|hors)\s+(?:from|depuis|via|through)\b")
    return any(isinstance(v, str) and absorbed.search(_norm(v)) for v in parameters.values())
