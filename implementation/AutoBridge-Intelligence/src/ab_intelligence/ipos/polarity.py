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
    r"|(?:n\W?)?hesit(?:e|es|ez)\s+(?:surtout\s+|jamais\s+)?pas\s+a|(?:don\W?t|do\s+not|never)\s+hesitate\s+to"
    # NEG-05 : formules affirmatives supplémentaires (l'action est souhaitée).
    r"|n\W?oublie[sz]?\s+surtout\s+pas|(?:il\s+)?ne\s+faut\s+(?:surtout\s+)?pas\s+oublier"
    r"|(?:don\W?t|do\s+not)\s+be\s+afraid\s+to|n\W?(?:aie|ayez)\s+pas\s+peur|ne\s+crain\w*\s+pas"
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
    r"|garde\W?toi|gardez\W?vous|renonc\w*"
    # NEG-05 : renoncements et déconseils.
    r"|(?:laisse[sz]?\s+tomber|abandonne[sz]?|drop|give\s+up(?:\s+on)?|forget(?:\s+about)?)\s+(?:l\W?idee|the\s+idea)"
    r"|dispense\W?toi|dispensez\W?vous|passe\W?toi|passez\W?vous|deconseill\w*)\b"
)
_NEGATION_AFTER_RE = re.compile(
    r"^\s*(?:pas|jamais|plus(?!\s+\d)|rien|nothing|never|not|surtout\s+pas"
    # NEG-05 : objet nul (« install none of… », « install no software »).
    r"|none|aucun\w*|no\s+(?:software|packages?|programs?|applications?|apps?|files?|folders?))\b"
)
# NEG-05 : verbe d'annulation qui gouverne directement le nom « install » (« skip the install of… »).
_GOVERNING_CANCEL_RE = re.compile(
    r"\b(?:skip|cancel|abort|halt|postpone|defer|delay|undo|revert|pause|stop)\s+(?:the|this|that|your|my|any|an?)\s*$"
    r"|\b(?:annul|abandonn|report|repouss|suspend|zapp|saut|stopp|arret)\w*\s+(?:l\W?|la\s+|le\s+|cette\s+|ton\s+|ta\s+|votre\s+)$"
)


# Un contre-ordre requiert une limite de proposition ou une interdiction explicite.
# Ne pas interpréter le segment « Not » dans un chemin comme un contre-ordre.
_REVERSAL_RE = re.compile(
    r"(?:[,;:!?]|\.(?=\s)|\n)\s*(?:(?:actually|finalement|en fait)\s*,?\s+)?"
    r"(?:non|no(?!\s+(?:rush|hurry|worries|problem|matter))|don\W?t|do\s+not|never|surtout\s+pas|interdit\w*|forbidden|annule\w*|cancel)\b"
    # NEG-05 : contre-ordre entre parenthèses (« (no, actually don't) »), pas « (no admin rights) ».
    r"|\(\s*(?:(?:no|non)\s*,|don\W?t\b|do\s+not\b|never\b|surtout\s+pas\b|ne\s)"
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
    r"|(?:please\s+)?(?:don\W?t|do\s+not)(?:\s+do\s+(?:it|that|this))?"
    r"|(?:ne|n)\W?(?:l\W?|le\s+|la\s+|les\s+)?install\w*\s+(?:rien|pas)"
    # NEG-05 : refus tardifs complets.
    r"|(?:absolutely|certainly|definitely|surely|of\s+course)\s+not|no\s+thanks?|non\s+merci"
    r"|(?:certainement|surement|absolument|evidemment|bien\s+sur\s+que)\s+(?:pas|non)"
    r"|ne\s+(?:le|la|les)\s+fais\s+pas"
    r"|(?:c\W?est\s+)?ce\s+qu\W?il\s+ne\s+faut\s+(?:surtout\s+)?pas\s+faire"
    r"|(?:that\s+is|that\W?s)\s+what\s+you\s+(?:must|should)\s*(?:n\W?t|\s+not)\s+do)"
    r"\s*[.!]*\s*$"
)
# NEG04 : exclusion explicite d'une source après le verbe d'installation.
_SOURCE_EXCLUSION_RE = re.compile(
    r"\b(?:not|never|no|pas|jamais|sauf|except|excepte|hors)\s+(?:from|depuis|via|through)\s+([^,;!?]*?)\s*(?:[,;!?]|\.(?=\s|$)|$)"
)
_PATH_RE = re.compile(r"(?<!\w)[a-z]:[\\/][^\s,;!?]*")

# NEG-05 : une proposition négative qui ne porte pas sur l'action, séparée du verbe.
# Liste fermée : une formule inconnue garde la négation (une question de trop plutôt qu'une action interdite).
_FILLERS = r"(?:(?:just|simply|please|then|so|alors|donc|simplement|stp|s\W?il\s+(?:te|vous)\s+plait)\s*,?\s*)*"
_DISCOURSE_RE = re.compile(
    r"(?:don\W?t|do\s+not)\s+worry(?:\s+about\s+(?:it|that|me|this))?|no\s+worries|no\s+matter\s+what|no\s+(?:rush|hurry)"
    r"|never\s+mind\s+(?:the|this|that|my|your|about)\s+[a-z][a-z\s'-]{0,40}"
    r"|no\s+need\s+to\s+(?!install)(?:ask|confirm|check|wait|reply|answer)(?:\s+(?:me|with\s+me|first|again))?"
    r"|(?:don\W?t|do\s+not)\s+(?:wait|bother\s+asking|ask\s+me)"
    r"|without\s+(?:further\s+ado|waiting|hesitation|asking(?:\s+me)?)"
    r"|ne\s+t\W?inquiete\s+pas|ne\s+vous\s+inquietez\s+pas|ne\s+t\W?en\s+fais\s+pas|ne\s+vous\s+en\s+faites\s+pas"
    r"|pas\s+de\s+(?:soucis?|probleme|panique|stress)"
    r"|sans\s+(?:attendre|plus\s+tarder|tarder|hesiter|hesitation|me\s+demander)"
    r"|ne\s+(?:perds|perdez)\s+pas\s+de\s+temps|n\W?(?:attends|attendez)\s+pas"
    r"|(?:pas\s+besoin|inutile)\s+de\s+(?:me\s+|nous\s+)?(?:demander|confirmer|verifier|attendre|repondre)"
    r"|je\s+ne\s+veux\s+pas\s+attendre"
)
_SEPARATOR_END_RE = re.compile(r"(?:[,;]|\s[-\u2013\u2014]+\s|\s(?:and|et)\s)\s*" + _FILLERS + r"$")
_CONTRAST_END_RE = re.compile(
    r"(?:[,;]\s*|\s)(?:but|mais|however|cependant|pourtant|toutefois|neanmoins)\s*,?\s*" + _FILLERS + r"$"
)
# Un report dans le temps n'est pas neutralisé (« pas maintenant, mais… » reste une question).
_DEFERRAL_RE = re.compile(
    r"\b(?:now|yet|today|tonight|later|maintenant|encore|aujourd\W?hui|ce\s+soir|tout\s+de\s+suite|plus\s+tard)\b"
)
_SENTENCE_START_RE = re.compile(r"[.!?]\s+")


def _sentence_start(text: str, end: int) -> int:
    starts = [m.end() for m in _SENTENCE_START_RE.finditer(text, 0, end)]
    return starts[-1] if starts else 0


def _neutralise(before: str) -> str:
    """Retire du texte précédant le verbe une proposition négative qui ne porte pas sur l'action."""
    contrast = _CONTRAST_END_RE.search(before)
    if contrast:
        start = _sentence_start(before, contrast.start())
        clause = before[start:contrast.start()]
        # Une négation nue (« Don't, but install… ») n'a pas d'autre objet que l'action : elle reste.
        content = re.sub(r"[^a-z\s]", " ", _NEGATION_BEFORE_RE.sub(" ", clause))
        if re.search(r"[a-z]{3,}", content) and not _DEFERRAL_RE.search(clause):
            return before[:start] + before[contrast.start():]
    separator = _SEPARATOR_END_RE.search(before)
    if separator:
        start = _sentence_start(before, separator.start())
        if _DISCOURSE_RE.fullmatch(before[start:separator.start()].strip()):
            return before[:start] + before[separator.start():]
    return before


def _norm(value: str) -> str:
    decomposed = unicodedata.normalize("NFKD", value.casefold().replace("’", "'"))
    return "".join(c for c in decomposed if not unicodedata.combining(c))


def negation_cue(masked: str, start: int, end: int) -> str | None:
    """Renvoie la marque trouvée autour du verbe (texte déjà masqué entre guillemets), sinon None."""
    raw_before = _PATH_RE.sub(" ", _norm(masked[:start]))
    governing = _GOVERNING_CANCEL_RE.search(raw_before)
    if governing:
        return governing.group(0).strip()
    before = _AFFIRMATIVE_RE.sub(" ", _neutralise(raw_before))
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
