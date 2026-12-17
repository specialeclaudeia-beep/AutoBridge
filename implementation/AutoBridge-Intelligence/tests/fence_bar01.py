"""BAR-01 — clôture statique des chemins d'invocation avant un futur DEM.

Analyse AST seule : aucun module de src n'est importé ni exécuté. audit(src_dir) renvoie
la liste des violations (clôture, fichier, ligne). Une liste vide signifie qu'aucun chemin
connu ne contourne la barrière refusal + Coordinator.dispatch.

Clôtures :
F1  .handle d'un agent utilisé hors du coordinateur et du transport catalogue (y compris alias et getattr)
F2  registre d'agents consulté hors du coordinateur
F3  FilesAgent ou AAVPAgent référencé hors de bootstrap et de leur propre module
F4  API d'exécution, de réseau ou de chargement dynamique (subprocess, eval, socket...)
F5  une action d'un agent protégé absente de _PROTECTED
F6  route protégée aussi déclarée libre, ou route files déclarée libre
F7  CLI stdin : le coordinateur est créé avant le refus
F8  commande d'administration qui crée un coordinateur ou un agent protégé
F9  dispatchable, execution_enabled ou execution_started posé à True
F10 Coordinator.dispatch consulte le registre ou un agent avant le refus

PROPOSAL — NOT APPROVED (Claude, 17/12/2026).
"""
from __future__ import annotations

import ast
from pathlib import Path

HANDLE_ALLOWED = {"core/coordinator.py", "transport/catalog_stdio.py"}
REGISTRY_ALLOWED = {"core/coordinator.py", "core/registry.py"}
PROTECTED_AGENT_HOMES = {
    "FilesAgent": {"bootstrap.py", "agents/files_agent.py"},
    "AAVPAgent": {"bootstrap.py", "agents/aavp_agent.py"},
}
FORBIDDEN_MODULES = {
    "subprocess", "socket", "ctypes", "pickle", "marshal", "multiprocessing", "ftplib", "smtplib",
    "telnetlib", "urllib.request", "http.client", "asyncio.subprocess", "pty", "webbrowser", "code",
}
FORBIDDEN_NAMES = {"eval", "exec", "compile", "__import__"}
FORBIDDEN_ATTRS = {
    ("os", "system"), ("os", "popen"), ("os", "startfile"), ("os", "fork"), ("os", "kill"),
    ("shutil", "rmtree"), ("importlib", "import_module"),
}
EXECUTION_FLAGS = {"dispatchable", "execution_enabled", "execution_started"}
BASE_PROTECTED = {("files", "search"), ("aavp", "verify_file")}


def _name(node: ast.AST) -> str | None:
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        return node.attr
    return None


def _routes(tree: ast.Module, variable: str) -> set[tuple[str, str]] | None:
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(_name(t) == variable for t in node.targets):
            routes = set()
            for item in ast.walk(node.value):
                if isinstance(item, ast.Tuple) and len(item.elts) == 2 and all(
                    isinstance(e, ast.Constant) and isinstance(e.value, str) for e in item.elts
                ):
                    routes.add((item.elts[0].value, item.elts[1].value))
            return routes
    return None


def _function(tree: ast.Module, name: str, cls: str | None = None) -> ast.FunctionDef | None:
    scopes = [tree]
    if cls is not None:
        scopes = [n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == cls]
    for scope in scopes:
        for node in scope.body:
            if isinstance(node, ast.FunctionDef) and node.name == name:
                return node
    return None


def _first_call_line(func: ast.AST, predicate) -> int | None:
    lines = [n.lineno for n in ast.walk(func) if isinstance(n, ast.Call) and predicate(n)]
    return min(lines) if lines else None


def _action_literals(func: ast.FunctionDef) -> set[str]:
    found = set()
    for node in ast.walk(func):
        if isinstance(node, ast.Compare) and _name(node.left) == "action":
            for comp in node.comparators:
                for item in ast.walk(comp):
                    if isinstance(item, ast.Constant) and isinstance(item.value, str):
                        found.add(item.value)
    return found


def audit(src_dir: str | Path) -> list[tuple[str, str, int]]:
    src = Path(src_dir)
    trees: dict[str, ast.Module] = {}
    for path in sorted(src.rglob("*.py")):
        rel = path.relative_to(src).as_posix()
        trees[rel] = ast.parse(path.read_text(encoding="utf-8"), filename=rel)
    violations: list[tuple[str, str, int]] = []

    def add(fence: str, rel: str, node: ast.AST | int) -> None:
        violations.append((fence, rel, node if isinstance(node, int) else getattr(node, "lineno", 0)))

    for rel, tree in trees.items():
        for node in ast.walk(tree):
            # F1 : toute lecture de .handle, appel direct, alias ou getattr.
            if isinstance(node, ast.Attribute) and node.attr == "handle" and rel not in HANDLE_ALLOWED:
                add("F1", rel, node)
            if (isinstance(node, ast.Call) and _name(node.func) == "getattr" and len(node.args) >= 2
                    and isinstance(node.args[1], ast.Constant) and node.args[1].value == "handle"
                    and rel not in HANDLE_ALLOWED):
                add("F1", rel, node)
            # F2 : registre d'agents.
            if rel not in REGISTRY_ALLOWED and isinstance(node, ast.Attribute):
                if node.attr == "_agents" or (
                    node.attr == "get" and _name(node.value) in {"registry", "_registry"}
                ):
                    add("F2", rel, node)
            # F3 : agents protégés hors de leur domicile.
            ref = None
            if isinstance(node, ast.Name):
                ref = node.id
            elif isinstance(node, ast.alias):
                ref = node.name
            if ref in PROTECTED_AGENT_HOMES and rel not in PROTECTED_AGENT_HOMES[ref]:
                add("F3", rel, getattr(node, "lineno", 0))
            # F4 : exécution, réseau, chargement dynamique.
            if isinstance(node, ast.Import):
                for alias in node.names:
                    if alias.name in FORBIDDEN_MODULES or alias.name == "importlib":
                        add("F4", rel, node)
            if isinstance(node, ast.ImportFrom) and node.module:
                if node.module in FORBIDDEN_MODULES or (
                    node.module == "importlib" and any(a.name == "import_module" for a in node.names)
                ) or node.module.split(".")[0] in {"subprocess", "socket", "ctypes", "pickle", "multiprocessing"}:
                    add("F4", rel, node)
                if node.module == "os" and any(a.name in {"system", "popen", "startfile", "fork", "kill"}
                                               or a.name.startswith(("exec", "spawn")) for a in node.names):
                    add("F4", rel, node)
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in FORBIDDEN_NAMES:
                add("F4", rel, node)
            if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name):
                pair = (node.value.id, node.attr)
                if pair in FORBIDDEN_ATTRS or (node.value.id == "os" and node.attr.startswith(("exec", "spawn"))):
                    add("F4", rel, node)
            # F9 : drapeaux d'exécution posés à True.
            if isinstance(node, ast.Dict):
                for key, value in zip(node.keys, node.values):
                    if (isinstance(key, ast.Constant) and key.value in EXECUTION_FLAGS
                            and not (isinstance(value, ast.Constant) and value.value is False)):
                        add("F9", rel, key)
            if isinstance(node, ast.keyword) and node.arg in EXECUTION_FLAGS and not (
                isinstance(node.value, ast.Constant) and node.value.value is False
            ):
                add("F9", rel, node.value)
            if isinstance(node, ast.Assign):
                for target in node.targets:
                    if (isinstance(target, ast.Subscript) and isinstance(target.slice, ast.Constant)
                            and target.slice.value in EXECUTION_FLAGS
                            and not (isinstance(node.value, ast.Constant) and node.value.value is False)):
                        add("F9", rel, node)

    # F5 / F6 : politique de routes.
    policy = trees.get("core/invocation.py")
    allowed = _routes(policy, "_ALLOWED") if policy else None
    protected = _routes(policy, "_PROTECTED") if policy else None
    if allowed is None or protected is None:
        add("F5", "core/invocation.py", 0)
    else:
        required = set(BASE_PROTECTED)
        files_tree = trees.get("agents/files_agent.py")
        handle = _function(files_tree, "handle", "FilesAgent") if files_tree else None
        if handle is not None:
            required |= {("files", action) for action in _action_literals(handle)}
        for route in sorted(required - protected):
            add("F5", "core/invocation.py", 0)
        if allowed & protected or any(agent == "files" for agent, _ in allowed):
            add("F6", "core/invocation.py", 0)

    # F7 / F8 : CLI.
    cli = trees.get("cli.py")
    if cli is not None:
        main = _function(cli, "main")
        if main is not None:
            refusal_line = _first_call_line(main, lambda c: _name(c.func) == "refusal")
            build_line = _first_call_line(main, lambda c: _name(c.func) in {"create_coordinator", "Coordinator"})
            if refusal_line is None or (build_line is not None and build_line < refusal_line):
                add("F7", "cli.py", build_line or main.lineno)
        admin = _function(cli, "_admin_command")
        if admin is not None:
            for node in ast.walk(admin):
                if _name(node) in {"create_coordinator", "Coordinator", "AgentRegistry", "FilesAgent", "AAVPAgent"}:
                    add("F8", "cli.py", node)

    # F10 : ordre dans Coordinator.dispatch.
    coordinator = trees.get("core/coordinator.py")
    dispatch = _function(coordinator, "dispatch", "Coordinator") if coordinator else None
    if dispatch is None:
        add("F10", "core/coordinator.py", 0)
    else:
        refusal_line = _first_call_line(dispatch, lambda c: _name(c.func) == "refusal")
        touch_line = _first_call_line(
            dispatch, lambda c: isinstance(c.func, ast.Attribute) and c.func.attr in {"get", "handle"}
        )
        if refusal_line is None or (touch_line is not None and touch_line < refusal_line):
            add("F10", "core/coordinator.py", touch_line or dispatch.lineno)

    return sorted(set(violations))
