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
    r"|empech\w*|arret\w*|cesse\w*|surtout\s+pas|hors\s+de\s+question|pas\s+question)\b"
)
_NEGATION_AFTER_RE = re.compile(r"^\s*(?:pas|jamais|plus(?!\s+\d)|rien|nothing|never|not|surtout\s+pas)\b")


# Un contre-ordre requiert une limite de proposition ou une interdiction explicite.
# Ne pas interpréter le segment « Not » dans un chemin comme un contre-ordre.
_REVERSAL_RE = re.compile(
    r"(?:[,;:!?]|\.(?=\s)|\n)\s*(?:(?:actually|finalement|en fait)\s*,?\s+)?"
    r"(?:non|no|don\W?t|do\s+not|never|surtout\s+pas|interdit\w*|forbidden|annule\w*|cancel)\b"
    r"|\b(?:is|are|est|sont)\s+(?:strictly\s+|strictement\s+)?(?:forbidden|prohibited|interdit\w*)\b"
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
    after = _NEGATION_AFTER_RE.search(suffix) or _REVERSAL_RE.search(suffix)
    return after.group(0).strip() if after else None
