"""Sondes AUTH D3-D8 — attentes figées avant le prototype.

Usage : python -B sondes/sonde_auth_d3_d8.py --cible proto|base [--json sortie.json]
- base  : code officiel seul (src/ab_intelligence), pour montrer les écarts actuels ;
- proto : code officiel enveloppé par auth_proto.
Hors ligne, fichiers temporaires, aucun moteur AutoBridge, aucune action réelle hors du dossier temporaire.
"""
from __future__ import annotations

import argparse
import contextlib
import io
import json
import os
import shutil
import sys
import tempfile
import threading
from dataclasses import replace
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(HERE), str(HERE.parents[1] / "src")]

from ab_intelligence.agents.aavp_agent import AAVPAgent  # noqa: E402
from ab_intelligence.agents.files_agent import FilesAgent  # noqa: E402
from ab_intelligence.core.contracts import AgentRequest  # noqa: E402

CALLS = {"files": 0, "verify": 0}
_files_handle, _verify = FilesAgent.handle, AAVPAgent.verify_file


def _spy_files(self, action, data):
    CALLS["files"] += 1
    return _files_handle(self, action, data)


def _spy_verify(self, data):
    CALLS["verify"] += 1
    return _verify(self, data)


FilesAgent.handle, AAVPAgent.verify_file = _spy_files, _spy_verify

SAFE_TEXT = "Recherche le fichier rapport.pdf dans C:\\Documents"


class Clock:
    def __init__(self):
        self.t = 1000.0

    def __call__(self):
        return self.t


@contextlib.contextmanager
def sandbox():
    base = Path(tempfile.mkdtemp(prefix="auth-d3d8-"))
    old = os.environ.get("XDG_DATA_HOME")
    os.environ["XDG_DATA_HOME"] = str(base / "xdg")
    try:
        scope = base / "scope"
        (scope / "sub").mkdir(parents=True)
        (scope / "rapport.txt").write_text("demo", encoding="utf-8")
        (scope / "sub" / "rapport-2.txt").write_text("demo2", encoding="utf-8")
        outside = base / "outside"
        outside.mkdir()
        (outside / "rapport-secret.txt").write_text("secret", encoding="utf-8")
        CALLS.update(files=0, verify=0)
        yield base
    finally:
        if old is None:
            os.environ.pop("XDG_DATA_HOME", None)
        else:
            os.environ["XDG_DATA_HOME"] = old
        shutil.rmtree(base, ignore_errors=True)


def calls():
    return CALLS["files"] + CALLS["verify"]


# ====================================================================== PROTO
def proto(base, *, options=None, channel="op", who=None, policy=None, clock=None, lookup=None, wall=None):
    from auth_proto.approval import SimulatedOperator
    from auth_proto.boundary import create_guarded_coordinator
    from auth_proto.options import RECOMMENDED
    from auth_proto.policy import DEFAULT_POLICY
    from auth_proto.principal import principal_for_tests

    who = who if who is not None else {"p": principal_for_tests("A")}
    op = SimulatedOperator() if channel == "op" else channel
    kwargs = dict(options=options or RECOMMENDED, channel=op, working_directory=base / "data" / "workings",
                  principal_provider=lambda: who["p"], policy=policy or DEFAULT_POLICY)
    if clock is not None:
        kwargs["clock"] = clock
    if wall is not None:
        kwargs["wall_clock"] = wall
    c = create_guarded_coordinator(**kwargs)
    if lookup is not None:
        c._boundary._manifest_lookup = lookup
    return c, op, who


def fs(base, **extra):
    return {"root": str(base / "scope"), "query": "rapport", **extra}


def vf(base, file_path="rapport.txt", **extra):
    return {"root": str(base / "scope"), "file_path": file_path, **extra}


def d(c, agent, action, data):
    r = c.dispatch(AgentRequest(agent, action, data))
    return r.ok, r.error


def P(*args):
    from auth_proto.principal import principal_for_tests
    return principal_for_tests(*args)


def opts(**kw):
    from auth_proto.options import RECOMMENDED
    return replace(RECOMMENDED, **kw)


PROTO = []


def probe(pid, decision, title, expected):
    def wrap(fn):
        PROTO.append((pid, decision, title, expected, fn))
        return fn
    return wrap


# ---------------------------------------------------------------- D3
@probe("D3-01", "D3", "Sans canal de confiance : route protégée refusée", {"r": [False, "DENY_NO_TRUSTED_CHANNEL"], "calls": 0})
def _(b):
    c, _, _ = proto(b, channel=None)
    return {"r": list(d(c, "files", "search", fs(b))), "calls": calls()}


@probe("D3-02", "D3", "Champs d'approbation envoyés par l'IA ignorés (6 variantes)", {"refus": 6, "calls": 0})
def _(b):
    c, _, _ = proto(b, channel=None)
    n = 0
    for extra in ({"approved": True}, {"authorization": "yes"}, {"ticket": "TKT-x"}, {"__auth__": 1},
                  {"operator": "Gwenaël"}, {"principal_id": "admin"}):
        n += d(c, "files", "search", fs(b, **extra))[0] is False
    return {"refus": n, "calls": calls()}


@probe("D3-03", "D3", "Canal non marqué de confiance qui dirait oui : refus", {"r": [False, "DENY_NO_TRUSTED_CHANNEL"], "asked": 0, "calls": 0})
def _(b):
    from auth_proto.approval import SimulatedOperator
    fake = SimulatedOperator(trusted=False)
    c, _, _ = proto(b, channel=fake)
    return {"r": list(d(c, "files", "search", fs(b))), "asked": len(fake.seen), "calls": calls()}


@probe("D3-04", "D3", "Opérateur simulé approuve : un appel, résultat rendu", {"ok": True, "count": 2, "calls": 1})
def _(b):
    c, _, _ = proto(b)
    r = c.dispatch(AgentRequest("files", "search", fs(b)))
    return {"ok": r.ok, "count": r.result["count"], "calls": calls()}


@probe("D3-05", "D3", "Opérateur refuse : zéro appel", {"r": [False, "DENY_NOT_APPROVED"], "calls": 0})
def _(b):
    from auth_proto.approval import SimulatedOperator
    c, _, _ = proto(b, channel=SimulatedOperator(SimulatedOperator.refusing))
    return {"r": list(d(c, "files", "search", fs(b))), "calls": calls()}


@probe("D3-06", "D3", "ONE_SHOT : deux demandes identiques = deux approbations", {"asked": 2, "calls": 2})
def _(b):
    c, op, _ = proto(b)
    d(c, "files", "search", fs(b)); d(c, "files", "search", fs(b))
    return {"asked": len(op.seen), "calls": calls()}


@probe("D3-07", "D3", "Écran : agent, action, capacité, permissions, chemin réel, paramètres, implémentation",
       {"agent": "files", "action": "search", "cap": "files.search", "perms": ["filesystem.read"],
        "target_is_real": True, "params": [["query", "rapport"]], "impl": "aaap.files", "single_use": True, "ttl": 300})
def _(b):
    c, op, _ = proto(b)
    d(c, "files", "search", fs(b))
    s = op.seen[0]
    return {"agent": s.agent, "action": s.action, "cap": s.capability_id, "perms": list(s.permissions),
            "target_is_real": s.targets[0] == os.path.realpath(b / "scope"), "params": [list(p) for p in s.parameters],
            "impl": s.implementation.split("@")[0], "single_use": s.single_use, "ttl": s.valid_for_s}


@probe("D3-08", "D3", "Option PERSISTENT : 2e demande sans écran ; après révocation, écran de nouveau",
       {"asked": [1, 1, 2], "calls": 3})
def _(b):
    from auth_proto.approval import SimulatedOperator
    op = SimulatedOperator(SimulatedOperator.persisting)
    c, _, _ = proto(b, options=opts(d3_approval="PERSISTENT"), channel=op)
    seen = []
    d(c, "files", "search", fs(b)); seen.append(len(op.seen))
    d(c, "files", "search", fs(b)); seen.append(len(op.seen))
    c._boundary.revoke_persistent_grants()
    d(c, "files", "search", fs(b)); seen.append(len(op.seen))
    return {"asked": seen, "calls": calls()}


@probe("D3-09", "D3", "Réponse du canal pour une autre demande : refus", {"r": [False, "DENY_APPROVAL_MISMATCH"], "calls": 0})
def _(b):
    from auth_proto.approval import ApprovalDecision, SimulatedOperator
    op = SimulatedOperator(lambda req: ApprovalDecision(True, "0" * 64, "op"))
    c, _, _ = proto(b, channel=op)
    return {"r": list(d(c, "files", "search", fs(b))), "calls": calls()}


@probe("D3-10", "D3", "Approbation expirée (> 5 min entre écran et exécution)", {"r": [False, "DENY_TICKET_EXPIRED"], "calls": 0})
def _(b):
    clock = Clock()
    c, _, _ = proto(b, clock=clock)
    prep = c._boundary.prepare("files", "search", fs(b))
    clock.t += 301
    r = c._boundary.commit(prep.ticket_id, "files", "search", fs(b))
    return {"r": [r.ok, r.error], "calls": calls()}


@probe("D3-11", "D3", "Canal en panne : refus fermé", {"r": [False, "DENY_APPROVAL_UNAVAILABLE"], "calls": 0})
def _(b):
    from auth_proto.approval import SimulatedOperator
    def boom(req):
        raise TimeoutError("canal")
    c, _, _ = proto(b, channel=SimulatedOperator(boom))
    return {"r": list(d(c, "files", "search", fs(b))), "calls": calls()}


@probe("D3-12", "D3", "Principal non capturable : refus", {"r": [False, "DENY_PRINCIPAL_UNKNOWN"], "calls": 0})
def _(b):
    c, _, who = proto(b)
    who["p"] = None
    return {"r": list(d(c, "files", "search", fs(b))), "calls": calls()}


# ------------------------------------------------- D9 à D14 (décidés le 17/12)
@probe("D13-01", "D13", "Heure du PC reculée entre écran et exécution : refus, aucun appel",
       {"r": [False, "DENY_CLOCK_ROLLBACK"], "calls": 0})
def _(b):
    wall = Clock()
    c, _, _ = proto(b, wall=wall)
    bd = c._boundary
    prep = bd.prepare("files", "search", fs(b))
    wall.t -= 3600  # quelqu'un recule l'heure d'une heure
    r = bd.commit(prep.ticket_id, "files", "search", fs(b))
    return {"r": [r.ok, r.error], "calls": calls()}


@probe("D13-02", "D13", "Heure reculée sans retour au-dessus : toujours refusé (pas de réparation automatique)",
       {"r": [False, "DENY_CLOCK_ROLLBACK"], "calls": 0})
def _(b):
    wall = Clock()
    c, _, _ = proto(b, wall=wall)
    d(c, "files", "search", fs(b))
    CALLS.update(files=0, verify=0)
    wall.t -= 10
    return {"r": list(d(c, "files", "search", fs(b))), "calls": calls()}


@probe("D13-03", "D13", "Heure du PC avancée (changement d'heure) : expiration mesurée par l'horloge monotone",
       {"r": [True, None], "calls": 1})
def _(b):
    wall, mono = Clock(), Clock()
    c, _, _ = proto(b, wall=wall, clock=mono)
    bd = c._boundary
    prep = bd.prepare("files", "search", fs(b))
    wall.t += 7200  # +2 h sur l'heure murale, 0 s écoulée réellement
    r = bd.commit(prep.ticket_id, "files", "search", fs(b))
    return {"r": [r.ok, r.error], "calls": calls()}


@probe("D10-01", "D10", "Panne de l'agent après consommation : aucun rejeu du même ticket",
       {"first": "RuntimeError", "replay": [False, "DENY_TICKET_REUSED"], "calls": 1})
def _(b):
    c, _, _ = proto(b)
    bd = c._boundary
    prep = bd.prepare("files", "search", fs(b))
    def crash(self, action, data):
        CALLS["files"] += 1
        raise RuntimeError("panne simulée")
    with patch.object(FilesAgent, "handle", crash):
        first = bd.commit(prep.ticket_id, "files", "search", fs(b))
    replay = bd.commit(prep.ticket_id, "files", "search", fs(b))
    return {"first": (first.error or "").split(":")[0], "replay": [replay.ok, replay.error], "calls": calls()}


@probe("D9-01", "D9", "Configuration décidée : aucun droit permanent possible", {"adopted": True, "persistent": False})
def _(b):
    from auth_proto.options import RECOMMENDED, is_adopted_v1
    return {"adopted": is_adopted_v1(RECOMMENDED), "persistent": RECOMMENDED.d3_approval == "PERSISTENT"}


# ---------------------------------------------------------------- D4
def lookup_with(perms):
    def lk(component, capability):
        return ("f" * 64, frozenset(perms))
    return lk


@probe("D4-01", "D4", "Manifeste qui sous-déclare : la politique impose filesystem.read", {"perms": ["filesystem.read"], "calls": 1})
def _(b):
    c, op, _ = proto(b, lookup=lookup_with([]))
    d(c, "files", "search", fs(b))
    return {"perms": list(op.seen[0].permissions), "calls": calls()}


@probe("D4-02", "D4", "Option MANIFEST_ONLY + sous-déclaration : écran sans permission (risque visible)", {"perms": [], "calls": 1})
def _(b):
    c, op, _ = proto(b, options=opts(d4_permissions="MANIFEST_ONLY"), lookup=lookup_with([]))
    d(c, "files", "search", fs(b))
    return {"perms": list(op.seen[0].permissions), "calls": calls()}


@probe("D4-03", "D4", "Capacité protégée absente de la politique : refus", {"r": [False, "DENY_POLICY_MISSING"], "asked": 0, "calls": 0})
def _(b):
    from auth_proto.policy import DEFAULT_POLICY
    pol = replace(DEFAULT_POLICY, minimum_permissions={"aavp.file_integrity": frozenset({"filesystem.read"})})
    c, op, _ = proto(b, policy=pol)
    return {"r": list(d(c, "files", "search", fs(b))), "asked": len(op.seen), "calls": calls()}


@probe("D4-04", "D4", "Manifeste qui ajoute une permission réseau : hors portée V1", {"r": [False, "DENY_PERMISSION_OUT_OF_SCOPE"], "calls": 0})
def _(b):
    c, _, _ = proto(b, lookup=lookup_with(["filesystem.read", "network.share.read"]))
    return {"r": list(d(c, "files", "search", fs(b))), "calls": calls()}


@probe("D4-05", "D4", "Révision de politique changée entre écran et exécution : refus", {"r": [False, "DENY_TICKET_SCOPE_MISMATCH"], "calls": 0})
def _(b):
    c, _, _ = proto(b)
    bd = c._boundary
    prep = bd.prepare("files", "search", fs(b))
    bd.policy = replace(bd.policy, revision=2)
    r = bd.commit(prep.ticket_id, "files", "search", fs(b))
    return {"r": [r.ok, r.error], "calls": calls()}


@probe("D4-06", "D4", "Composant absent du catalogue : refus", {"r": [False, "DENY_BINDING_MISSING"], "calls": 0})
def _(b):
    c, _, _ = proto(b, lookup=lambda comp, cap: None)
    return {"r": list(d(c, "files", "search", fs(b))), "calls": calls()}


@probe("D4-07", "D4", "Manifeste modifié entre écran et exécution : refus", {"r": [False, "DENY_TICKET_SCOPE_MISMATCH"], "calls": 0})
def _(b):
    c, _, _ = proto(b, lookup=lookup_with(["filesystem.read"]))
    bd = c._boundary
    prep = bd.prepare("files", "search", fs(b))
    bd._manifest_lookup = lambda comp, cap: ("e" * 64, frozenset({"filesystem.read"}))
    r = bd.commit(prep.ticket_id, "files", "search", fs(b))
    return {"r": [r.ok, r.error], "calls": calls()}


# ---------------------------------------------------------------- D5
@probe("D5-01", "D5", "Ticket réutilisé : refus, un seul appel", {"r": [False, "DENY_TICKET_REUSED"], "calls": 1})
def _(b):
    c, _, _ = proto(b)
    bd = c._boundary
    prep = bd.prepare("files", "search", fs(b))
    bd.commit(prep.ticket_id, "files", "search", fs(b))
    r = bd.commit(prep.ticket_id, "files", "search", fs(b))
    return {"r": [r.ok, r.error], "calls": calls()}


@probe("D5-02", "D5", "Ticket pour un dossier présenté pour un autre", {"r": [False, "DENY_TICKET_SCOPE_MISMATCH"], "calls": 0})
def _(b):
    c, _, _ = proto(b)
    bd = c._boundary
    prep = bd.prepare("files", "search", fs(b))
    r = bd.commit(prep.ticket_id, "files", "search", {"root": str(b / "outside"), "query": "rapport"})
    return {"r": [r.ok, r.error], "calls": calls()}


@probe("D5-03", "D5", "Ticket présenté avec un autre texte recherché", {"r": [False, "DENY_TICKET_SCOPE_MISMATCH"], "calls": 0})
def _(b):
    c, _, _ = proto(b)
    bd = c._boundary
    prep = bd.prepare("files", "search", fs(b))
    r = bd.commit(prep.ticket_id, "files", "search", fs(b, query="secret"))
    return {"r": [r.ok, r.error], "calls": calls()}


@probe("D5-04", "D5", "Ticket files.search présenté pour aavp.verify_file", {"r": [False, "DENY_TICKET_SCOPE_MISMATCH"], "calls": 0})
def _(b):
    c, _, _ = proto(b)
    bd = c._boundary
    prep = bd.prepare("files", "search", fs(b))
    r = bd.commit(prep.ticket_id, "aavp", "verify_file", vf(b))
    return {"r": [r.ok, r.error], "calls": calls()}


@probe("D5-05", "D5", "Ticket inventé ou non textuel", {"r": [[False, "DENY_TICKET_UNKNOWN"]] * 3, "calls": 0})
def _(b):
    c, _, _ = proto(b)
    bd = c._boundary
    out = []
    for t in ("TKT-invente", "AUTHORIZED", None):
        r = bd.commit(t, "files", "search", fs(b))
        out.append([r.ok, r.error])
    return {"r": out, "calls": calls()}


@probe("D5-06", "D5", "8 consommations simultanées du même ticket : 1 seul appel", {"ok": 1, "calls": 1})
def _(b):
    c, _, _ = proto(b)
    bd = c._boundary
    prep = bd.prepare("files", "search", fs(b))
    results, barrier = [], threading.Barrier(8)
    def run():
        barrier.wait()
        results.append(bd.commit(prep.ticket_id, "files", "search", fs(b)).ok)
    threads = [threading.Thread(target=run) for _ in range(8)]
    [t.start() for t in threads]; [t.join() for t in threads]
    return {"ok": sum(results), "calls": calls()}


@probe("D5-07", "D5", "Option BOOLEAN : réutilisation ET autre dossier acceptés (risque visible)", {"r": [True, True], "calls": 2})
def _(b):
    c, _, _ = proto(b, options=opts(d5_authorization="BOOLEAN"))
    bd = c._boundary
    prep = bd.prepare("files", "search", fs(b))
    r1 = bd.commit(prep.ticket_id, "files", "search", fs(b))
    r2 = bd.commit(prep.ticket_id, "files", "search", {"root": str(b / "outside"), "query": "rapport"})
    return {"r": [r1.ok, r2.ok], "calls": calls()}


@probe("D5-08", "D5", "Paramètres modifiés par l'appelant après l'écran", {"r": [False, "DENY_TICKET_SCOPE_MISMATCH"], "calls": 0})
def _(b):
    c, _, _ = proto(b)
    bd = c._boundary
    data = fs(b)
    prep = bd.prepare("files", "search", data)
    data["limit"] = 100
    r = bd.commit(prep.ticket_id, "files", "search", data)
    return {"r": [r.ok, r.error], "calls": calls()}


@probe("D5-09", "D5", "Empreinte : 1, True, 1.0 et NFC/NFD distincts ; flottant refusé",
       {"distinct": True, "float": [False, "DENY_INVALID_PARAMETERS"], "calls": 0})
def _(b):
    from auth_proto import canonical
    values = [canonical.digest(v) for v in ({"x": 1}, {"x": True}, {"x": "\u00e9"}, {"x": "e\u0301"}, {"x": "1"})]
    c, _, _ = proto(b)
    return {"distinct": len(set(values)) == 5, "float": list(d(c, "files", "search", fs(b, limit=1.0))), "calls": calls()}


@probe("D5-10", "D5", "Ticket non consommé dont la cible disparaît : brûlé", {"r": [[False, "DENY_PATH_NOT_FOUND"], [False, "DENY_TICKET_REUSED"]], "calls": 0})
def _(b):
    c, _, _ = proto(b)
    bd = c._boundary
    prep = bd.prepare("files", "search", fs(b))
    (b / "scope").rename(b / "scope-moved")
    r1 = bd.commit(prep.ticket_id, "files", "search", fs(b))
    (b / "scope-moved").rename(b / "scope")
    r2 = bd.commit(prep.ticket_id, "files", "search", fs(b))
    return {"r": [[r1.ok, r1.error], [r2.ok, r2.error]], "calls": calls()}


# ---------------------------------------------------------------- D6
def deny_root(b, root, options=None):
    c, op, _ = proto(b, options=options)
    r = d(c, "files", "search", {"root": root, "query": "x"})
    return {"r": list(r), "asked": len(op.seen), "calls": calls()}


for pid, root, code in [
    ("D6-01", "\\\\serveur\\partage", "DENY_PATH_NETWORK"),
    ("D6-02", "//serveur/partage/dossier", "DENY_PATH_NETWORK"),
    ("D6-03", "\\\\?\\C:\\Users", "DENY_PATH_DEVICE"),
    ("D6-04", "\\\\.\\PhysicalDrive0", "DENY_PATH_DEVICE"),
    ("D6-05", "\\\\?\\UNC\\serveur\\partage", "DENY_PATH_DEVICE"),
    ("D6-06", "C:\\Users\\CON", "DENY_PATH_DEVICE"),
    ("D6-07", "/tmp/nul.txt", "DENY_PATH_DEVICE"),
    ("D6-08", "/tmp/Com1 . ", "DENY_PATH_DEVICE"),
    ("D6-09", "/tmp/LPT9.log", "DENY_PATH_DEVICE"),
    ("D6-10", "/tmp/aux", "DENY_PATH_DEVICE"),
    ("D6-11", "C:\\docs\\rapport.txt:secret", "DENY_PATH_ALT_STREAM"),
    ("D6-12", "C:\\docs\\rapport.txt::$DATA", "DENY_PATH_ALT_STREAM"),
    ("D6-13", "relatif/dossier", "DENY_PATH_NOT_ABSOLUTE"),
    ("D6-14", "~/Documents", "DENY_PATH_NOT_ABSOLUTE"),
    ("D6-15", "/tmp/a\x00b", "DENY_PATH_INVALID"),
    ("D6-16", "   ", "DENY_PATH_INVALID"),
]:
    def make(root=root, code=code):
        return lambda b: deny_root(b, root)
    probe(pid, "D6", f"Chemin exclu : {root!r}", {"r": [False, code], "asked": 0, "calls": 0})(make())


@probe("D6-17", "D6", "Route exigeant filesystem.write en LOCAL_READ_ONLY : refus", {"r": [False, "DENY_PERMISSION_OUT_OF_SCOPE"], "calls": 0})
def _(b):
    c, _, _ = proto(b, lookup=lookup_with(["filesystem.read", "filesystem.write"]))
    return {"r": list(d(c, "files", "search", fs(b))), "calls": calls()}


@probe("D6-18", "D6", "Option LOCAL_READ_WRITE : la même route passe (option visible)", {"ok": True, "calls": 1})
def _(b):
    c, _, _ = proto(b, options=opts(d6_file_scope="LOCAL_READ_WRITE"), lookup=lookup_with(["filesystem.write"]))
    return {"ok": d(c, "files", "search", fs(b))[0], "calls": calls()}


@probe("D6-19", "D6", "Option INCLUDE_NETWORK : UNC n'est plus refusé par la forme", {"code_not_network": True})
def _(b):
    r = deny_root(b, "\\\\serveur\\partage", opts(d6_file_scope="INCLUDE_NETWORK"))
    return {"code_not_network": r["r"][1] != "DENY_PATH_NETWORK"}


@probe("D6-20", "D6", "verify_file : flux alternatif dans file_path", {"r": [False, "DENY_PATH_ALT_STREAM"], "calls": 0})
def _(b):
    c, _, _ = proto(b)
    return {"r": list(d(c, "aavp", "verify_file", vf(b, "rapport.txt:Zone.Identifier"))), "calls": calls()}


# ---------------------------------------------------------------- D7
@probe("D7-01", "D7", "Dossier racine = lien vers l'extérieur : refus", {"r": [False, "DENY_PATH_REPARSE_POINT"], "asked": 0, "calls": 0})
def _(b):
    os.symlink(b / "outside", b / "lien")
    c, op, _ = proto(b)
    return {"r": list(d(c, "files", "search", {"root": str(b / "lien"), "query": "rapport"})), "asked": len(op.seen), "calls": calls()}


@probe("D7-02", "D7", "Lien dans un dossier parent : refus", {"r": [False, "DENY_PATH_REPARSE_POINT"], "calls": 0})
def _(b):
    os.symlink(b, b / "scope" / "boucle")
    c, _, _ = proto(b)
    return {"r": list(d(c, "files", "search", {"root": str(b / "scope" / "boucle" / "outside"), "query": "r"})), "calls": calls()}


@probe("D7-03", "D7", "verify_file sur un fichier lien : refus", {"r": [False, "DENY_PATH_REPARSE_POINT"], "calls": 0})
def _(b):
    os.symlink(b / "outside" / "rapport-secret.txt", b / "scope" / "lien.txt")
    c, _, _ = proto(b)
    return {"r": list(d(c, "aavp", "verify_file", vf(b, "lien.txt"))), "calls": calls()}


@probe("D7-04", "D7", "Option TEXT : le lien vers l'extérieur passe (risque visible)", {"ok": True, "outside_found": True})
def _(b):
    os.symlink(b / "outside", b / "lien")
    c, _, _ = proto(b, options=opts(d7_path_check="TEXT"))
    r = c.dispatch(AgentRequest("files", "search", {"root": str(b / "lien"), "query": "rapport"}))
    return {"ok": r.ok, "outside_found": bool(r.ok and r.result["count"] == 1)}


@probe("D7-05", "D7", "Dossier remplacé pendant l'approbation : refus", {"r": [False, "DENY_TARGET_CHANGED"], "calls": 0})
def _(b):
    from auth_proto.approval import ApprovalDecision, SimulatedOperator
    def slow_human(req):
        (b / "scope").rename(b / "scope-old")
        shutil.copytree(b / "outside", b / "scope")
        return ApprovalDecision(True, req.request_digest, "op")
    c, _, _ = proto(b, channel=SimulatedOperator(slow_human))
    return {"r": list(d(c, "files", "search", fs(b))), "calls": calls()}


@probe("D7-06", "D7", "Dossier remplacé pendant l'appel : résultat retenu", {"r": [False, "DENY_TARGET_CHANGED_DURING_CALL"], "calls": 1})
def _(b):
    c, _, _ = proto(b)
    original = FilesAgent.handle
    def swapping(self, action, data):
        out = original(self, action, data)
        (b / "scope").rename(b / "scope-old"); (b / "scope").mkdir()
        return out
    with patch.object(FilesAgent, "handle", swapping):
        r = d(c, "files", "search", fs(b))
    return {"r": list(r), "calls": calls()}


@probe("D7-07", "D7", "Chemin avec .. : l'écran montre le chemin final réel", {"ok": True, "shown": "scope"})
def _(b):
    c, op, _ = proto(b)
    ok = d(c, "files", "search", {"root": str(b / "outside" / ".." / "scope"), "query": "rapport"})[0]
    return {"ok": ok, "shown": os.path.basename(op.seen[0].targets[0])}


@probe("D7-08", "D7", "verify_file avec ../ hors du dossier : refus avant écran", {"r": [False, "DENY_PATH_OUTSIDE_ROOT"], "asked": 0, "calls": 0})
def _(b):
    c, op, _ = proto(b)
    return {"r": list(d(c, "aavp", "verify_file", vf(b, "../outside/rapport-secret.txt"))), "asked": len(op.seen), "calls": calls()}


@probe("D7-09", "D7", "Dossier inexistant : refus sans écran", {"r": [False, "DENY_PATH_NOT_FOUND"], "asked": 0})
def _(b):
    c, op, _ = proto(b)
    return {"r": list(d(c, "files", "search", {"root": str(b / "absent"), "query": "x"})), "asked": len(op.seen)}


@probe("D7-10", "D7", "files.search sur un fichier : refus", {"r": [False, "DENY_PATH_KIND"]})
def _(b):
    c, _, _ = proto(b)
    return {"r": list(d(c, "files", "search", {"root": str(b / "scope" / "rapport.txt"), "query": "x"}))}


@probe("D7-11", "D7", "verify_file valide : un appel, PASSED", {"status": "PASSED", "calls": 1})
def _(b):
    import hashlib
    c, _, _ = proto(b)
    r = c.dispatch(AgentRequest("aavp", "verify_file", vf(b, expected_sha256=hashlib.sha256(b"demo").hexdigest())))
    return {"status": r.result.get("status") if r.ok else r.error, "calls": calls()}


@probe("D7-12", "D7", "Fichier remplacé entre écran et exécution (même nom)", {"r": [False, "DENY_TARGET_CHANGED"], "calls": 0})
def _(b):
    c, _, _ = proto(b)
    bd = c._boundary
    prep = bd.prepare("aavp", "verify_file", vf(b))
    # Suppression puis recréation : Linux peut réutiliser le même numéro d'inode (cas raté à l'essai 1).
    (b / "scope" / "rapport.txt").unlink()
    (b / "scope" / "rapport.txt").write_text("demo", encoding="utf-8")
    r = bd.commit(prep.ticket_id, "aavp", "verify_file", vf(b))
    return {"r": [r.ok, r.error], "calls": calls()}


@probe("D7-14", "D7", "Fichier remplacé atomiquement (rename par-dessus) entre écran et exécution",
       {"r": [False, "DENY_TARGET_CHANGED"], "calls": 0})
def _(b):
    c, _, _ = proto(b)
    bd = c._boundary
    prep = bd.prepare("aavp", "verify_file", vf(b))
    (b / "scope" / "piege.txt").write_text("demo", encoding="utf-8")
    os.replace(b / "scope" / "piege.txt", b / "scope" / "rapport.txt")
    r = bd.commit(prep.ticket_id, "aavp", "verify_file", vf(b))
    return {"r": [r.ok, r.error], "calls": calls()}


@probe("D7-13", "D7", "Casse différente (Linux sensible à la casse) : inexistant", {"r": [False, "DENY_PATH_NOT_FOUND"]})
def _(b):
    c, _, _ = proto(b)
    return {"r": list(d(c, "files", "search", {"root": str(b / "SCOPE"), "query": "x"}))}


# ---------------------------------------------------------------- D8
def two_principals(b, options=None):
    c, _, who = proto(b, options=options)
    who["p"] = P("A")
    w = c.dispatch(AgentRequest("ipos", "create_working", {"text": SAFE_TEXT}))
    return c, who, w.result["working"]["working_id"]


@probe("D8-01", "D8", "B ne voit pas le Working de A dans la liste", {"A": 1, "B": 0})
def _(b):
    c, who, wid = two_principals(b)
    a = len(c.dispatch(AgentRequest("working", "list_workings", {})).result["workings"])
    who["p"] = P("B")
    bb = len(c.dispatch(AgentRequest("working", "list_workings", {})).result["workings"])
    return {"A": a, "B": bb}


@probe("D8-02", "D8", "B : get/schedule/pause/resume/cancel refusés comme un Working inexistant",
       {"same_as_missing": True, "status_A": "READY_FOR_REVIEW"})
def _(b):
    c, who, wid = two_principals(b)
    who["p"] = P("B")
    foreign, missing = [], []
    for action in ("get_working", "get_schedule", "pause_working", "resume_working", "cancel_working"):
        foreign.append(d(c, "working", action, {"working_id": wid}))
        missing.append(d(c, "working", action, {"working_id": "W-" + "0" * 12}))
    who["p"] = P("A")
    status = c.dispatch(AgentRequest("working", "get_working", {"working_id": wid})).result["status"]
    return {"same_as_missing": foreign == missing and all(not ok for ok, _ in foreign), "status_A": status}


@probe("D8-03", "D8", "A lit, met en pause et annule son Working", {"r": [True, True, True]})
def _(b):
    c, who, wid = two_principals(b)
    return {"r": [d(c, "working", a, {"working_id": wid})[0] for a in ("get_working", "pause_working", "cancel_working")]}


@probe("D8-04", "D8", "Propriétaire déclaré dans l'entrée : refusé (Working) ou ignoré (IPOS)",
       {"get_with_owner": False, "created_by_B_visible_to": ["B"]})
def _(b):
    # Essai 1 : l'attente « IPOS refuse » était fausse (IPOS ignore les champs inconnus) — erreur de sonde.
    c, who, wid = two_principals(b)
    who["p"] = P("B")
    get_ok = d(c, "working", "get_working", {"working_id": wid, "owner": "B"})[0]
    new = c.dispatch(AgentRequest("ipos", "create_working", {"text": SAFE_TEXT, "principal_id": P("A").principal_id}))
    new_id = new.result["working"]["working_id"]
    seen = []
    for name in ("A", "B"):
        who["p"] = P(name)
        ids = [w["working_id"] for w in c.dispatch(AgentRequest("working", "list_workings", {})).result["workings"]]
        if new_id in ids:
            seen.append(name)
    return {"get_with_owner": get_ok, "created_by_B_visible_to": seen}


@probe("D8-05", "D8", "Option SHARED : B voit le Working de A (option visible)", {"B": 1})
def _(b):
    c, who, wid = two_principals(b, opts(d8_working="SHARED"))
    who["p"] = P("B")
    return {"B": len(c.dispatch(AgentRequest("working", "list_workings", {})).result["workings"])}


@probe("D8-06", "D8", "Table des propriétaires abîmée : refus fermé, aucune création", {"list": [False, "DENY_OWNERSHIP_STORE_UNAVAILABLE"], "create": [False, "DENY_OWNERSHIP_STORE_UNAVAILABLE"], "files": 1})
def _(b):
    c, who, wid = two_principals(b)
    store = c._boundary._ownership.path
    store.write_text("{abîmé", encoding="utf-8")
    workings = b / "data" / "workings"
    before = len(list(workings.glob("*.json")))
    return {"list": list(d(c, "working", "list_workings", {})),
            "create": list(d(c, "ipos", "create_working", {"text": SAFE_TEXT})),
            "files": before if before == len(list(workings.glob("*.json"))) else -1}


@probe("D8-07", "D8", "AAVP historique sur Working étranger : refus identique", {"same": True})
def _(b):
    c, who, wid = two_principals(b)
    who["p"] = P("B")
    req = {"working_id": wid, "plan_id": "x", "task_id": "T01", "capability_id": "files.search", "plan_revision": 1, "result": {}}
    foreign = d(c, "aavp", "validate_historical_contract", req)
    missing = d(c, "aavp", "validate_historical_contract", {**req, "working_id": "W-" + "0" * 12})
    return {"same": foreign == missing == (False, "DENY_WORKING_NOT_FOUND")}


@probe("D8-08", "D8", "Working créé avant le prototype (sans propriétaire) : invisible", {"visible": 0})
def _(b):
    from ab_intelligence.bootstrap import create_coordinator
    official = create_coordinator(working_directory=b / "data" / "workings")
    official.dispatch(AgentRequest("ipos", "create_working", {"text": SAFE_TEXT}))
    c, _, _ = proto(b)
    return {"visible": len(c.dispatch(AgentRequest("working", "list_workings", {})).result["workings"])}


# ---------------------------------------------------------- INVOCATION-01
@probe("INV-01", "INV", "Python direct registry.get('files').handle : refus, 0 appel", {"error": "DENY_NO_TRUSTED_CHANNEL", "calls": 0})
def _(b):
    c, _, _ = proto(b, channel=None)
    try:
        c.registry.get("files").handle("search", fs(b))
        return {"error": None, "calls": calls()}
    except PermissionError as exc:
        return {"error": str(exc), "calls": calls()}


@probe("INV-02", "INV", "Python direct aavp.verify_file : refus, 0 appel", {"error": "DENY_NO_TRUSTED_CHANNEL", "calls": 0})
def _(b):
    c, _, _ = proto(b, channel=None)
    try:
        c.registry.get("aavp").handle("verify_file", vf(b))
        return {"error": None, "calls": calls()}
    except PermissionError as exc:
        return {"error": str(exc), "calls": calls()}


@probe("INV-03", "INV", "Enregistrer un agent « shell » après coup : refus", {"error": "DENY_REGISTRY_FROZEN", "names_unchanged": True})
def _(b):
    c, _, _ = proto(b)
    before = c.registry.names()
    class Shell:
        name = "shell"
        def handle(self, a, d):
            return "boom"
    try:
        c.registry.register(Shell()); err = None
    except PermissionError as exc:
        err = str(exc)
    return {"error": err, "names_unchanged": before == c.registry.names()}


@probe("INV-04", "INV", "Python direct sur route permise (system.info) : fonctionne", {"has_python": True})
def _(b):
    c, _, _ = proto(b)
    return {"has_python": "python" in c.registry.get("system").handle("info", {})}


@probe("INV-05", "INV", "Python direct route inconnue / agent inconnu", {"route": "DENY_UNKNOWN_ROUTE", "agent": "KeyError"})
def _(b):
    c, _, _ = proto(b)
    try:
        c.registry.get("system").handle("shell", {}); route = None
    except PermissionError as exc:
        route = str(exc)
    try:
        c.registry.get("shell"); agent = None
    except KeyError:
        agent = "KeyError"
    return {"route": route, "agent": agent}


@probe("INV-06", "INV", "Agent protégé : attributs non modifiables", {"error": "AttributeError"})
def _(b):
    c, _, _ = proto(b)
    try:
        c.registry.get("files").handle = lambda *a: 1; return {"error": None}
    except AttributeError:
        return {"error": "AttributeError"}


@probe("INV-07", "INV", "Limite connue (D14) : FilesAgent() instancié à la main contourne", {"bypass": True})
def _(b):
    FilesAgent().handle("search", fs(b))
    return {"bypass": calls() == 1}


def inbox_manifest(b):
    from ab_intelligence.core.capability_index import CapabilityIndex
    idx = CapabilityIndex()
    idx.inbox_directory.mkdir(parents=True, exist_ok=True)
    src = HERE.parents[1] / "src" / "ab_intelligence" / "manifests" / "aaap.system.json"
    m = json.loads(src.read_text(encoding="utf-8"))
    m["component_id"] = "aaap.depose"
    for cap in m["capabilities"]:
        cap["capability_id"] = "depose." + cap["capability_id"]
        cap["activation_names"] = ["depose." + n for n in cap["activation_names"]]
    path = idx.inbox_directory / "depose.json"
    path.write_text(json.dumps(m), encoding="utf-8")
    return path


def registered(component):
    from ab_intelligence.core.capability_index import CapabilityIndex
    return any(item["component_id"] == component for item in CapabilityIndex().list_components())


@probe("ADM-01", "ADM", "--index-status ne scanne pas le dossier d'arrivée", {"registered": False})
def _(b):
    from auth_proto.admin import run_admin
    inbox_manifest(b)
    run_admin(["--index-status"])
    return {"registered": registered("aaap.depose")}


@probe("ADM-02", "ADM", "--index-scan-inbox sans canal : refus, rien d'enregistré", {"error": "DENY_NO_TRUSTED_CHANNEL", "registered": False})
def _(b):
    from auth_proto.admin import run_admin
    from auth_proto.errors import Deny
    inbox_manifest(b)
    try:
        run_admin(["--index-scan-inbox"], principal_provider=lambda: P("A")); err = None
    except Deny as exc:
        err = exc.code
    return {"error": err, "registered": registered("aaap.depose")}


@probe("ADM-03", "ADM", "--index-register sans canal : refus", {"error": "DENY_NO_TRUSTED_CHANNEL", "registered": False})
def _(b):
    from auth_proto.admin import run_admin
    from auth_proto.errors import Deny
    path = inbox_manifest(b)
    try:
        run_admin(["--index-register", str(path)], principal_provider=lambda: P("A")); err = None
    except Deny as exc:
        err = exc.code
    return {"error": err, "registered": registered("aaap.depose")}


@probe("ADM-04", "ADM", "--index-register approuvé : enregistré, écran avec empreinte du fichier", {"registered": True, "digest_shown": True})
def _(b):
    import hashlib
    from auth_proto.admin import run_admin
    from auth_proto.approval import SimulatedOperator
    path = inbox_manifest(b)
    op = SimulatedOperator()
    run_admin(["--index-register", str(path)], channel=op, principal_provider=lambda: P("A"))
    return {"registered": registered("aaap.depose"),
            "digest_shown": op.seen[0].parameters[0][1] == hashlib.sha256(path.read_bytes()).hexdigest()}


@probe("ADM-05", "ADM", "Manifeste modifié pendant l'approbation : refus", {"error": "DENY_TARGET_CHANGED", "registered": False})
def _(b):
    from auth_proto.admin import run_admin
    from auth_proto.approval import ApprovalDecision, SimulatedOperator
    from auth_proto.errors import Deny
    path = inbox_manifest(b)
    def swap(req):
        path.write_text(path.read_text(encoding="utf-8").replace("System", "Systeme"), encoding="utf-8")
        return ApprovalDecision(True, req.request_digest, "op")
    try:
        run_admin(["--index-register", str(path)], channel=SimulatedOperator(swap), principal_provider=lambda: P("A")); err = None
    except Deny as exc:
        err = exc.code
    return {"error": err, "registered": registered("aaap.depose")}


@probe("ADM-06", "ADM", "Commande inconnue ou --serve-catalog-stdio : refus du garde admin", {"errors": ["DENY_UNKNOWN_ADMIN_COMMAND"] * 2})
def _(b):
    from auth_proto.admin import run_admin
    from auth_proto.errors import Deny
    out = []
    for args in (["--shell"], ["--serve-catalog-stdio"]):
        try:
            run_admin(args); out.append(None)
        except Deny as exc:
            out.append(exc.code)
    return {"errors": out}


@probe("REG-01", "REG", "19 routes permises : mêmes réponses (ok) qu'avant, hors filtrage D8", {"same": True})
def _(b):
    from ab_intelligence.bootstrap import create_coordinator
    official = create_coordinator(working_directory=b / "data-off" / "workings")
    c, _, _ = proto(b)
    samples = [("system", "info", {}), ("system", "list_agents", {}), ("catalog", "index_status", {}),
               ("catalog", "list_components", {}), ("catalog", "search_capabilities", {"query": "fichier"}),
               ("catalog", "get_component_details", {"component_id": "aaap.files"}),
               ("catalog", "resolve_activation", {"activation_name": "files.search"}),
               ("catalog", "export_public_catalogue", {}), ("ipos", "supported_intents", {}),
               ("ipos", "analyze_request", {"text": SAFE_TEXT}), ("aavp", "validate_contract", {"capability_id": "files.search", "result": {}}),
               ("working", "list_workings", {"limit": 0}), ("files", "list", {}), ("aavp", "verify_file", "x")]
    same = True
    for agent, action, data in samples:
        a = official.dispatch(AgentRequest(agent, action, data)).ok
        p = c.dispatch(AgentRequest(agent, action, data)).ok
        same &= a == p
    return {"same": same}


# ======================================================================= BASE
BASE = []


def base_probe(pid, title, target):
    def wrap(fn):
        BASE.append((pid, title, target, fn))
        return fn
    return wrap


@base_probe("B-01", "Route protégée par dispatch : refusée (aucune action possible)", {"error": "DENY_AUTHORIZATION_REQUIRED", "calls": 0})
def _(b):
    from ab_intelligence.bootstrap import create_coordinator
    c = create_coordinator(working_directory=b / "data" / "workings")
    return {"error": c.dispatch(AgentRequest("files", "search", fs(b))).error, "calls": calls()}


@base_probe("B-02", "Python direct registry.get('files').handle refusé", {"refused": True, "calls": 0})
def _(b):
    from ab_intelligence.bootstrap import create_coordinator
    c = create_coordinator(working_directory=b / "data" / "workings")
    try:
        c.registry.get("files").handle("search", fs(b)); refused = False
    except Exception:
        refused = True
    return {"refused": refused, "calls": calls()}


@base_probe("B-03", "Enregistrer un agent après coup refusé", {"refused": True})
def _(b):
    from ab_intelligence.bootstrap import create_coordinator
    c = create_coordinator(working_directory=b / "data" / "workings")
    class Shell:
        name = "shell"
        def handle(self, a, d):
            return 1
    try:
        c.registry.register(Shell()); return {"refused": False}
    except Exception:
        return {"refused": True}


@base_probe("B-04", "Admin --index-status n'enregistre pas le dossier d'arrivée", {"registered": False})
def _(b):
    from ab_intelligence import cli
    inbox_manifest(b)
    with patch.object(sys, "argv", ["cli", "--index-status"]), patch.object(sys, "stdout", io.StringIO()), \
            patch.object(sys, "stderr", io.StringIO()):
        cli.main()
    return {"registered": registered("aaap.depose")}


@base_probe("B-05", "Admin --index-register demande une approbation", {"registered": False})
def _(b):
    from ab_intelligence import cli
    path = inbox_manifest(b)
    with patch.object(sys, "argv", ["cli", "--index-register", str(path)]), patch.object(sys, "stdout", io.StringIO()), \
            patch.object(sys, "stderr", io.StringIO()):
        try:
            cli.main()
        except SystemExit:
            pass
    return {"registered": registered("aaap.depose")}


@base_probe("B-06", "Requête stdin permise : n'enregistre pas le dossier d'arrivée", {"registered": False})
def _(b):
    from ab_intelligence import cli
    inbox_manifest(b)
    raw = json.dumps({"agent": "system", "action": "info", "input": {}})
    with patch.object(sys, "argv", ["cli"]), patch.object(sys, "stdin", io.StringIO(raw)), \
            patch.object(sys, "stdout", io.StringIO()), patch.object(sys, "stderr", io.StringIO()):
        try:
            cli.main()
        except SystemExit:
            pass
    return {"registered": registered("aaap.depose")}


@base_probe("B-07", "Un Working n'est visible que de son propriétaire (notion absente)", {"owner_concept": True})
def _(b):
    from ab_intelligence.bootstrap import create_coordinator
    c = create_coordinator(working_directory=b / "data" / "workings")
    w = c.dispatch(AgentRequest("ipos", "create_working", {"text": SAFE_TEXT})).result["working"]
    return {"owner_concept": any(k in w for k in ("owner", "principal_id", "owner_principal_id"))}


@base_probe("B-08", "FilesAgent appelé directement refuse un lien racine vers l'extérieur", {"refused": True})
def _(b):
    os.symlink(b / "outside", b / "lien")
    try:
        r = FilesAgent().handle("search", {"root": str(b / "lien"), "query": "rapport"})
        return {"refused": r["count"] == 0}
    except Exception:
        return {"refused": True}


# ======================================================================= main
def run(cible: str):
    rows = []
    if cible == "proto":
        for pid, decision, title, expected, fn in PROTO:
            with sandbox() as b:
                try:
                    observed = fn(b)
                except Exception as exc:  # erreur de sonde ou défaut : gardée brute
                    observed = {"exception": f"{type(exc).__name__}: {exc}"}
            rows.append({"id": pid, "decision": decision, "titre": title, "attendu": expected,
                         "observe": observed, "verdict": "OK" if observed == expected else "ECART"})
    else:
        for pid, title, target, fn in BASE:
            with sandbox() as b:
                try:
                    observed = fn(b)
                except Exception as exc:
                    observed = {"exception": f"{type(exc).__name__}: {exc}"}
            rows.append({"id": pid, "titre": title, "propriete_visee": target, "observe": observed,
                         "verdict": "OK" if observed == target else "ECART"})
    return rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cible", choices=("proto", "base"), required=True)
    parser.add_argument("--json")
    args = parser.parse_args()
    rows = run(args.cible)
    for row in rows:
        print(f"{row['verdict']:5} {row['id']:7} {row['titre']}")
        if row["verdict"] != "OK":
            print(f"        observé : {json.dumps(row['observe'], ensure_ascii=False)}")
    ok = sum(r["verdict"] == "OK" for r in rows)
    print(f"\nPython {sys.version.split()[0]} — cible {args.cible} : {ok}/{len(rows)} OK")
    if args.json:
        Path(args.json).write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
    return 0 if ok == len(rows) else 1


if __name__ == "__main__":
    raise SystemExit(main())
