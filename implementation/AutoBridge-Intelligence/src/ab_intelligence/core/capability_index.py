"""Capability Index local d'AutoBridge Intelligence.

Le registre stocke des manifestes validés et des métadonnées de disponibilité.
Il ne charge et n'exécute jamais de code à partir d'un manifeste.
"""
from __future__ import annotations

import hashlib
import json
import os
import tempfile
import threading
from collections import defaultdict, deque
from copy import deepcopy
from datetime import datetime, timezone
from importlib.resources import files as package_files
from pathlib import Path
from typing import Any, Iterable

from ab_intelligence.core.component_manifest import validate_component_manifest

INDEX_VERSION = 1
MAX_MANIFEST_BYTES = 1_000_000
RUNTIME_STATES = {"READY", "BUSY", "OFFLINE", "DISABLED", "BLOCKED"}
TARGET_FORMAT = "AB_WORKING_TARGET_1.1"
FINGERPRINT_METHOD = "SHA-256/JSON-UTF8-SORTED-COMPACT-1"
_AUTHORIZATION_REQUIRED = True


class CapabilityIndexError(ValueError):
    """Erreur de cohérence ou d'utilisation du Capability Index."""


class _ManifestConflict(CapabilityIndexError):
    """Diagnostic borné aux catégories de collision, sans valeur du manifeste."""


def _unique_fields(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    value = dict(pairs)
    if len(value) != len(pairs):
        raise CapabilityIndexError("INVALID_BUILTIN_MANIFEST: duplicate_key")
    return value


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def default_data_directory() -> Path:
    """Retourne un emplacement utilisateur, séparé du dossier du projet."""
    if os.name == "nt":
        base = os.environ.get("LOCALAPPDATA")
        if base:
            return Path(base) / "AutoBridge-Intelligence"
        return Path.home() / "AppData" / "Local" / "AutoBridge-Intelligence"
    base = os.environ.get("XDG_DATA_HOME")
    if base:
        return Path(base) / "autobridge-intelligence"
    return Path.home() / ".local" / "share" / "autobridge-intelligence"


def canonical_sha256(value: Any) -> str:
    """Encodage de TARGET_FORMAT et des manifestes JSON de l'index."""
    encoded = json.dumps(
        value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False,
    )
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def _comparison_fingerprint(manifest: dict[str, Any]) -> str:
    """Neutralise uniquement l'ordre des permissions, sans modifier la fiche."""
    capabilities = [
        {**cap, "required_permissions": sorted(cap["required_permissions"])}
        for cap in manifest["capabilities"]
    ]
    return canonical_sha256({**manifest, "capabilities": capabilities})


def _validate_runtime_binding(
    manifest: dict[str, Any], binding: dict[str, Any] | None
) -> dict[str, Any] | None:
    """Valide une association locale de confiance, absente des manifestes."""
    if binding is None:
        return None
    if not isinstance(binding, dict) or set(binding) != {"adapter", "agent", "actions"}:
        raise CapabilityIndexError("Une association d'exécution doit contenir adapter, agent et actions.")
    if binding["adapter"] != "coordinator":
        raise CapabilityIndexError("Seul l'adaptateur local 'coordinator' est pris en charge pour le moment.")
    if not isinstance(binding["agent"], str) or not binding["agent"].strip():
        raise CapabilityIndexError("Le nom de l'agent lié doit être une chaîne non vide.")
    actions = binding["actions"]
    if not isinstance(actions, dict):
        raise CapabilityIndexError("Les actions liées doivent être un objet.")
    expected = {item["capability_id"] for item in manifest["capabilities"]}
    if set(actions) != expected:
        missing = sorted(expected - set(actions))
        extra = sorted(set(actions) - expected)
        raise CapabilityIndexError(
            f"Association incomplète : capacités manquantes={missing}, inconnues={extra}."
        )
    for capability_id, action in actions.items():
        if not isinstance(action, str) or not action.strip():
            raise CapabilityIndexError(f"Action liée invalide pour {capability_id}.")
    # Copie contrôlée : aucun champ supplémentaire ne traverse la frontière.
    return {
        "adapter": "coordinator",
        "agent": binding["agent"],
        "actions": dict(actions),
    }


class CapabilityIndex:
    """Registre persistant des fiches de composants et de leurs états.

    Les manifestes externes passent à VALIDATED, mais restent non exécutables tant
    qu'une association d'exécution locale de confiance n'a pas été fournie.
    """

    def __init__(
        self,
        storage_path: str | Path | None = None,
        inbox_directory: str | Path | None = None,
    ) -> None:
        data_dir = default_data_directory()
        self.storage_path = Path(storage_path) if storage_path else data_dir / "index" / "capability-index.json"
        self.inbox_directory = Path(inbox_directory) if inbox_directory else data_dir / "components" / "inbox"
        self._lock = threading.RLock()
        self._data = self._load_or_create()
        self._inventory_failed = False
        self._usable: set[str] | None = None

    def _empty_index(self) -> dict[str, Any]:
        return {
            "index_version": INDEX_VERSION,
            "revision": 0,
            "created_at": _utc_now(),
            "updated_at": _utc_now(),
            "components": {},
        }

    def _load_or_create(self) -> dict[str, Any]:
        if not self.storage_path.exists():
            return self._empty_index()
        try:
            with self.storage_path.open("r", encoding="utf-8") as handle:
                data = json.load(handle)
        except (OSError, json.JSONDecodeError) as exc:
            raise CapabilityIndexError(f"Impossible de lire l'index {self.storage_path}: {exc}") from exc
        if not isinstance(data, dict) or data.get("index_version") != INDEX_VERSION:
            raise CapabilityIndexError("Format de Capability Index inconnu ou incompatible.")
        components = data.get("components")
        if not isinstance(components, dict):
            raise CapabilityIndexError("L'index est invalide : 'components' doit être un objet.")
        # Vérifie aussi que le fichier persistant n'a pas été altéré en dehors du registre.
        seen_activations: dict[str, str] = {}
        seen_capabilities: dict[str, str] = {}
        for component_id, record in components.items():
            if not isinstance(record, dict) or not isinstance(record.get("manifest"), dict):
                raise CapabilityIndexError(f"Enregistrement corrompu : {component_id!r}.")
            manifest = validate_component_manifest(record["manifest"])
            if manifest["component_id"] != component_id:
                raise CapabilityIndexError(f"Identifiant incohérent dans l'enregistrement {component_id!r}.")
            if record.get("fingerprint") != canonical_sha256(manifest):
                raise CapabilityIndexError(f"Empreinte invalide dans l'enregistrement {component_id!r}.")
            if record.get("source") not in {"builtin", "inbox", "external"}:
                raise CapabilityIndexError(f"Source invalide dans l'enregistrement {component_id!r}.")
            runtime_state = record.get("runtime_state")
            if runtime_state not in RUNTIME_STATES | {"NOT_BOUND"}:
                raise CapabilityIndexError(f"État opérationnel invalide dans l'enregistrement {component_id!r}.")
            binding = record.get("runtime_binding")
            checked_binding = _validate_runtime_binding(manifest, binding)
            if runtime_state != "NOT_BOUND" and checked_binding is None:
                raise CapabilityIndexError(f"Liaison d'exécution absente dans l'enregistrement {component_id!r}.")
            for capability in manifest["capabilities"]:
                cap_id = capability["capability_id"]
                if cap_id in seen_capabilities:
                    raise CapabilityIndexError(f"Capacité dupliquée dans l'index : {cap_id}.")
                seen_capabilities[cap_id] = component_id
                for name in capability["activation_names"]:
                    if name in seen_activations:
                        raise CapabilityIndexError(f"Nom d'activation dupliqué dans l'index : {name}.")
                    seen_activations[name] = component_id
        return data

    def _save(self, components: dict[str, Any]) -> None:
        """Publie le candidat en mémoire seulement après remplacement du fichier."""
        candidate = {**self._data, "components": components,
                     "revision": self._data["revision"] + 1, "updated_at": _utc_now()}
        self.storage_path.parent.mkdir(parents=True, exist_ok=True)
        fd, temporary_name = tempfile.mkstemp(
            prefix="capability-index-", suffix=".tmp", dir=str(self.storage_path.parent)
        )
        try:
            with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
                json.dump(candidate, handle, ensure_ascii=False, indent=2)
                handle.write("\n")
                handle.flush()
                os.fsync(handle.fileno())
            os.replace(temporary_name, self.storage_path)
            self._data = candidate
            self._usable = None
        except Exception:
            try:
                os.unlink(temporary_name)
            except OSError:
                pass
            raise

    @staticmethod
    def _stage_manifest(
        components: dict[str, Any], manifest: dict[str, Any], source: str,
        runtime_binding: dict[str, Any] | None, replace: bool,
    ) -> dict[str, Any]:
        """Travaille sur une table privée. Les fiches existantes restent immuables."""
        if source not in {"builtin", "inbox", "external"}:
            raise CapabilityIndexError("Source d'inscription inconnue.")
        try:
            validated = validate_component_manifest(deepcopy(manifest))
            fingerprint = canonical_sha256(validated)
            binding = _validate_runtime_binding(validated, runtime_binding)
        except (ValueError, TypeError, RecursionError) as exc:
            raise CapabilityIndexError("INVALID_MANIFEST_OR_BINDING") from exc

        cid = validated["component_id"]
        caps = {cap["capability_id"] for cap in validated["capabilities"]}
        names = {name for cap in validated["capabilities"] for name in cap["activation_names"]}
        displaced = []
        for other_id, other in components.items():
            same_id = other_id == cid
            if same_id and (source == "builtin") == (other["source"] == "builtin"):
                continue
            conflicts = ["component_id"] if same_id else []
            for cap in other["manifest"]["capabilities"]:
                if cap["capability_id"] in caps:
                    conflicts.append("capability_id")
                if names.intersection(cap["activation_names"]):
                    conflicts.append("activation_name")
            if not conflicts:
                continue
            if source != "builtin" or other["source"] == "builtin":
                code = "BUILTIN_CONFLICT" if other["source"] == "builtin" else "EXTERNAL_CONFLICT"
                raise _ManifestConflict(f"{code}: {', '.join(sorted(set(conflicts)))}")
            displaced.append({"component_id": other_id, "by": cid, "conflicts": sorted(set(conflicts))})

        for item in displaced:
            del components[item["component_id"]]
        existing = components.get(cid)
        same = existing is not None and existing["fingerprint"] == fingerprint
        if same and not existing.get("withdrawn") and (
            existing["runtime_binding"] == binding or (source != "builtin" and binding is None)
        ):
            return {"result": "unchanged", "component_id": cid}
        if existing and not same and not replace:
            raise CapabilityIndexError("COMPONENT_ID_CONFLICT: mise à jour explicite requise.")

        now = _utc_now()
        components[cid] = {
            "manifest": validated, "fingerprint": fingerprint, "source": source,
            "registered_at": existing["registered_at"] if existing else now,
            "updated_at": now, "runtime_state": "READY" if binding else "NOT_BOUND",
            "runtime_binding": binding,
        }
        result = "updated_binding" if same else "updated" if existing else "registered"
        return {"result": result, "component_id": cid, "displaced": displaced}

    def register_manifest(
        self,
        manifest: dict[str, Any],
        *,
        source: str = "external",
        runtime_binding: dict[str, Any] | None = None,
        replace: bool = False,
    ) -> dict[str, Any]:
        """Les arguments source et runtime_binding sont réservés au code local de confiance."""
        with self._lock:
            components = self._data["components"].copy()
            result = self._stage_manifest(components, manifest, source, runtime_binding, replace)
            if result["result"] != "unchanged":
                self._save(components)
            return result

    def register_manifest_file(
        self, path: str | Path, *, replace: bool = False
    ) -> dict[str, Any]:
        manifest_path = Path(path)
        try:
            if not manifest_path.is_file():
                raise CapabilityIndexError(f"Fichier de manifeste introuvable : {manifest_path}")
            size = manifest_path.stat().st_size
            if size > MAX_MANIFEST_BYTES:
                raise CapabilityIndexError(f"Manifeste trop volumineux (maximum {MAX_MANIFEST_BYTES} octets).")
            with manifest_path.open("r", encoding="utf-8") as handle:
                manifest = json.load(handle)
        except json.JSONDecodeError as exc:
            raise CapabilityIndexError(
                f"JSON invalide dans {manifest_path.name}, ligne {exc.lineno}, colonne {exc.colno}."
            ) from exc
        except OSError as exc:
            raise CapabilityIndexError(f"Impossible de lire {manifest_path}: {exc}") from exc
        return self.register_manifest(manifest, source="external", replace=replace)

    def sync_builtin_manifests(self) -> dict[str, Any]:
        """Valide l'inventaire intégré complet avant publication."""
        bindings = {
            "aaap.files": {
                "adapter": "coordinator", "agent": "files",
                "actions": {"files.search": "search"},
            },
            "aaap.system": {
                "adapter": "coordinator", "agent": "system",
                "actions": {"system.info": "info", "system.list_actions": "list_agents"},
            },
            "aavp.file_integrity": {
                "adapter": "coordinator", "agent": "aavp",
                "actions": {"aavp.file_integrity": "verify_file"},
            },
            "aavp.contract": {
                "adapter": "coordinator", "agent": "aavp",
                "actions": {
                    "aavp.contract.validate": "validate_contract",
                    "aavp.contract.validate_plan_result": "validate_historical_contract",
                },
            },
        }
        with self._lock:
            components = self._data["components"].copy()
            shipped: set[str] = set()
            results = []
            displaced = []
            withdrawn = []
            # Seul un parcours complet et publié lève le doute sur les intégrés.
            self._inventory_failed = True
            self._usable = None
            try:
                directory = package_files("ab_intelligence").joinpath("manifests")
                for resource in sorted(directory.iterdir(), key=lambda item: item.name):
                    if not resource.name.endswith(".json"):
                        continue
                    manifest = json.loads(resource.read_text(encoding="utf-8"), object_pairs_hook=_unique_fields)
                    cid = manifest.get("component_id") if isinstance(manifest, dict) else None
                    if not isinstance(cid, str):
                        raise CapabilityIndexError("INVALID_BUILTIN_MANIFEST")
                    if cid in shipped:
                        raise _ManifestConflict("BUILTIN_CONFLICT: component_id")
                    result = self._stage_manifest(components, manifest, "builtin", bindings.get(cid), True)
                    shipped.add(cid)
                    displaced.extend(result.get("displaced", []))
                    results.append(result)

                for cid, record in components.items():
                    if record["source"] == "builtin" and cid not in shipped and not record.get("withdrawn"):
                        components[cid] = dict(record, runtime_binding=None, runtime_state="NOT_BOUND",
                                               withdrawn=True, updated_at=_utc_now())
                        withdrawn.append(cid)
                if withdrawn or any(item["result"] != "unchanged" for item in results):
                    self._save(components)
            except (OSError, ValueError, RecursionError) as exc:
                # Ne jamais déduire une absence d'un inventaire incomplet.
                if isinstance(exc, CapabilityIndexError):
                    raise
                code = "INVENTORY_IO_ERROR" if isinstance(exc, OSError) else "INVALID_BUILTIN_MANIFEST"
                raise CapabilityIndexError(code) from exc
            self._inventory_failed = False
            self._usable = None
            return {"results": results, "count": len(results), "withdrawn": withdrawn, "displaced": displaced}

    def scan_inbox(self) -> dict[str, Any]:
        """Découvre les manifestes déposés dans le dossier d'arrivée utilisateur."""
        self.inbox_directory.mkdir(parents=True, exist_ok=True)
        results = []
        for path in sorted(self.inbox_directory.glob("*.json"), key=lambda item: item.name.casefold()):
            try:
                result = self.register_manifest_file(path)
                results.append({"file": path.name, **result})
            except (ValueError, RecursionError, OSError) as exc:
                reason = str(exc) if isinstance(exc, _ManifestConflict) else "INVALID_INBOX_ENTRY"
                results.append({"file": path.name, "result": "error", "reason": reason, "error": reason})
        return {
            "inbox_directory": str(self.inbox_directory),
            "scanned": len(results),
            "results": results,
        }

    def _missing_dependencies(self, record: dict[str, Any]) -> list[str]:
        components = self._data["components"]
        return [dep for dep in record["manifest"]["dependencies"] if dep not in components]

    def _usable_components(self) -> set[str]:
        """Propagation topologique linéaire. Les cycles et leurs dépendants restent exclus."""
        if self._usable is not None:
            return self._usable
        waiting = {}
        dependents: dict[str, list[str]] = defaultdict(list)
        ready: deque[str] = deque()
        for cid, record in self._data["components"].items():
            if record["runtime_state"] in {"DISABLED", "OFFLINE", "BLOCKED"} or record.get("withdrawn"):
                continue
            if self._inventory_failed and record["source"] == "builtin":
                continue
            # BUSY et une fiche descriptive NOT_BOUND peuvent satisfaire une dépendance.
            deps = record["manifest"]["dependencies"]
            waiting[cid] = len(deps)
            if not deps:
                ready.append(cid)
            for dep in deps:
                dependents[dep].append(cid)
        usable = set()
        while ready:
            cid = ready.popleft()
            usable.add(cid)
            for child in dependents[cid]:
                waiting[child] -= 1
                if waiting[child] == 0:
                    ready.append(child)
        self._usable = usable
        return usable

    def _effective_status(self, record: dict[str, Any]) -> str:
        own = record["runtime_state"]
        if own in {"DISABLED", "OFFLINE", "BLOCKED"}:
            return own
        if record["manifest"]["component_id"] not in self._usable_components():
            return "BLOCKED"
        if own == "BUSY":
            return own
        return "READY" if own == "READY" and record["runtime_binding"] else "VALIDATED"

    def set_runtime_state(self, component_id: str, state: str) -> None:
        """Actualise l'état d'un composant déjà lié à une implémentation de confiance."""
        if state not in RUNTIME_STATES:
            raise CapabilityIndexError(f"État opérationnel invalide : {state!r}.")
        with self._lock:
            record = self._data["components"].get(component_id)
            if record is None:
                raise CapabilityIndexError(f"Composant inconnu : {component_id}.")
            if not record.get("runtime_binding"):
                raise CapabilityIndexError("Impossible de changer l'état opérationnel sans liaison d'exécution validée.")
            components = self._data["components"].copy()
            components[component_id] = dict(record, runtime_state=state, updated_at=_utc_now())
            self._save(components)

    def _node_blocker(self, component_id: str) -> str | None:
        """Raison stricte pour laquelle un composant seul ne pourrait pas être exécuté."""
        record = self._data["components"].get(component_id)
        if record is None:
            return "MISSING"
        if record.get("withdrawn"):
            return "WITHDRAWN"
        if self._inventory_failed and record["source"] == "builtin":
            return "INVENTORY_FAILED"
        state = record["runtime_state"]
        if state != "READY":
            return state if state in RUNTIME_STATES | {"NOT_BOUND"} else "UNKNOWN_STATE"
        if not record.get("runtime_binding"):
            return "NOT_BOUND"
        return None

    def execution_readiness(self, component_id: str) -> dict[str, Any]:
        """Vérification stricte, en lecture seule, avant un futur DEM (DEP-01).

        La planification laisse une fiche BUSY ou NOT_BOUND satisfaire une dépendance
        (CAT-O4). Pour exécuter, au contraire, le composant et toute sa fermeture de
        dépendances doivent être liés et READY. Le résultat est une condition
        nécessaire, jamais une autorisation : aucune liaison interne n'est exposée.
        """
        if not isinstance(component_id, str) or not component_id.strip():
            raise CapabilityIndexError("L'identifiant de composant doit être une chaîne non vide.")
        with self._lock:
            components = self._data["components"]
            blockers: dict[tuple[str, str], list[str]] = {}
            checked: set[str] = set()
            done: set[str] = set()

            def note(cid: str, reason: str, path: list[str]) -> None:
                blockers.setdefault((cid, reason), list(path))

            # Parcours en profondeur itératif : aucune récursion Python sur un graphe externe.
            stack: list[tuple[str, list[str], bool]] = [(component_id, [component_id], False)]
            on_path: set[str] = set()
            while stack:
                cid, path, leaving = stack.pop()
                if leaving:
                    on_path.discard(cid)
                    done.add(cid)
                    continue
                if cid in done or cid in on_path:
                    continue
                checked.add(cid)
                reason = self._node_blocker(cid)
                if reason is not None:
                    note(cid, reason, path)
                record = components.get(cid)
                if record is None:
                    done.add(cid)
                    continue
                on_path.add(cid)
                stack.append((cid, path, True))
                for dep in sorted(set(record["manifest"]["dependencies"]), reverse=True):
                    if dep in on_path:
                        note(dep, "CYCLE", path + [dep])
                    elif dep not in done:
                        stack.append((dep, path + [dep], False))
            ordered = sorted(blockers.items(), key=lambda item: (item[0][0], item[0][1]))
            return {
                "component_id": component_id,
                "executable": not ordered,
                "blockers": [
                    {"component_id": cid, "reason": reason, "path": path}
                    for (cid, reason), path in ordered
                ],
                "checked_components": sorted(checked),
                "execution_enabled": False,
                "authorization_required": _AUTHORIZATION_REQUIRED,
            }

    def get_internal_component(self, component_id: str) -> dict[str, Any]:
        """Vue interne réservée à l'infrastructure ; contient la liaison locale."""
        with self._lock:
            record = self._data["components"].get(component_id)
            if record is None:
                raise CapabilityIndexError(f"Composant inconnu : {component_id}.")
            copied = json.loads(json.dumps(record))
            copied["status"] = self._effective_status(record)
            copied["missing_dependencies"] = self._missing_dependencies(record)
            return copied

    def _public_component(self, component_id: str, record: dict[str, Any]) -> dict[str, Any]:
        manifest = record["manifest"]
        status = self._effective_status(record)
        return {
            "component_id": component_id,
            "name": manifest["name"],
            "category": manifest["category"],
            "version": manifest["version"],
            "description": manifest["description"],
            "status": status,
            "runtime_ready": status == "READY",
            "authorization_required": _AUTHORIZATION_REQUIRED,
            "capabilities": [
                {
                    "capability_id": cap["capability_id"],
                    "activation_names": list(cap["activation_names"]),
                    "description": cap["description"],
                    "inputs": deepcopy(cap["inputs"]),
                    "outputs": deepcopy(cap["outputs"]),
                    "required_permissions": list(cap["required_permissions"]),
                }
                for cap in manifest["capabilities"]
            ],
            "dependencies": list(manifest["dependencies"]),
            "limitations": list(manifest["limitations"]),
            "tags": list(manifest["tags"]),
        }

    def list_components(
        self, *, category: str | None = None, status: str | None = None,
        available_only: bool = False,
    ) -> list[dict[str, Any]]:
        if category is not None and category not in {"AAAP", "PASA", "AAVP", "AI_AGENT"}:
            raise CapabilityIndexError("Catégorie de composant inconnue.")
        if status is not None and status not in RUNTIME_STATES | {"VALIDATED", "REGISTERED"}:
            raise CapabilityIndexError("État demandé inconnu.")
        with self._lock:
            result = []
            for component_id, record in sorted(self._data["components"].items()):
                public = self._public_component(component_id, record)
                if category and public["category"] != category:
                    continue
                if status and public["status"] != status:
                    continue
                if available_only and not public["runtime_ready"]:
                    continue
                result.append(public)
            return result

    def get_component_details(self, component_id: str) -> dict[str, Any]:
        with self._lock:
            record = self._data["components"].get(component_id)
            if record is None:
                raise CapabilityIndexError(f"Composant inconnu : {component_id}.")
            return self._public_component(component_id, record)

    def get_capability_contract(self, capability_id: str) -> dict[str, Any]:
        """Retourne le contrat de sortie validé d'une capacité connue."""
        if not isinstance(capability_id, str) or not capability_id.strip():
            raise CapabilityIndexError("Identifiant de capacité invalide.")
        with self._lock:
            for component_id, record in self._data["components"].items():
                manifest = record["manifest"]
                for capability in manifest["capabilities"]:
                    if capability["capability_id"] == capability_id:
                        return {
                            "component_id": component_id,
                            "component_name": manifest["name"],
                            "category": manifest["category"],
                            "capability_id": capability_id,
                            "outputs": json.loads(json.dumps(capability["outputs"])),
                        }
        raise CapabilityIndexError(f"Contrat de sortie inconnu pour la capacité : {capability_id}.")

    def resolve_working_targets(
        self, activations: Iterable[str],
    ) -> tuple[int, dict[str, tuple[str, dict[str, Any]]]]:
        """Lit sous un seul verrou la révision, les états et les cibles du plan."""
        requested = set(activations)
        targets = {}
        with self._lock:
            for component_id, record in self._data["components"].items():
                manifest = record["manifest"]
                comparison = None
                for capability in manifest["capabilities"]:
                    for name in requested.intersection(capability["activation_names"]):
                        if comparison is None:
                            comparison = _comparison_fingerprint(manifest)
                        outputs = deepcopy(capability["outputs"])
                        targets[name] = (self._effective_status(record), {
                            "format_version": TARGET_FORMAT,
                            "fingerprint_method": FINGERPRINT_METHOD,
                            "source": record["source"],
                            "component_id": component_id,
                            "category": manifest["category"],
                            "version": manifest["version"],
                            "capability_id": capability["capability_id"],
                            "activation_name": name,
                            "manifest_fingerprint": record["fingerprint"],
                            "comparison_fingerprint": comparison,
                            # Association locale uniquement, aucune empreinte de code.
                            "binding_sha256": canonical_sha256(record["runtime_binding"]),
                            "required_permissions": list(capability["required_permissions"]),
                            "authorization_required": _AUTHORIZATION_REQUIRED,
                            "inputs_sha256": canonical_sha256(capability["inputs"]),
                            "outputs": outputs,
                            "outputs_sha256": canonical_sha256(outputs),
                        })
            return self._data["revision"], targets

    def resolve_activation(self, activation_name: str) -> dict[str, Any]:
        if not isinstance(activation_name, str) or not activation_name.strip():
            raise CapabilityIndexError("Le nom d'activation doit être renseigné.")
        with self._lock:
            for component_id, record in self._data["components"].items():
                for capability in record["manifest"]["capabilities"]:
                    if activation_name in capability["activation_names"]:
                        public = self._public_component(component_id, record)
                        public["matched_capability"] = next(
                            item for item in public["capabilities"]
                            if item["capability_id"] == capability["capability_id"]
                        )
                        return public
        raise CapabilityIndexError(f"Nom d'activation inconnu : {activation_name}.")

    def search_capabilities(self, query: str, *, category: str | None = None) -> list[dict[str, Any]]:
        if not isinstance(query, str) or not query.strip():
            raise CapabilityIndexError("La recherche doit contenir un texte.")
        if category is not None and category not in {"AAAP", "PASA", "AAVP", "AI_AGENT"}:
            raise CapabilityIndexError("Catégorie de composant inconnue.")
        terms = [term for term in query.casefold().split() if term]
        results = []
        with self._lock:
            for component_id, record in sorted(self._data["components"].items()):
                public = self._public_component(component_id, record)
                if category and public["category"] != category:
                    continue
                for capability in public["capabilities"]:
                    searchable = " ".join([
                        public["name"], public["description"], public["component_id"],
                        public["category"], *public["tags"], capability["capability_id"],
                        capability["description"], *capability["activation_names"],
                    ]).casefold()
                    if all(term in searchable for term in terms):
                        results.append({
                            "component_id": component_id,
                            "component_name": public["name"],
                            "category": public["category"],
                            "status": public["status"],
                            "runtime_ready": public["runtime_ready"],
                            "capability": capability,
                        })
        return results

    def export_public_catalogue(self) -> dict[str, Any]:
        with self._lock:
            return {
                "catalogue_protocol": "AB_CAPABILITY_CATALOGUE_1.0",
                "index_version": INDEX_VERSION,
                "revision": self._data["revision"],
                "updated_at": self._data["updated_at"],
                "components": self.list_components(),
            }

    def status_summary(self) -> dict[str, Any]:
        """Résumé public : aucune information de chemin ou liaison interne."""
        with self._lock:
            components = self.list_components()
            counts: dict[str, int] = {}
            for component in components:
                counts[component["status"]] = counts.get(component["status"], 0) + 1
            return {
                "index_version": INDEX_VERSION,
                "revision": self._data["revision"],
                "component_count": len(components),
                "status_counts": counts,
            }

    def admin_status_summary(self) -> dict[str, Any]:
        """Résumé local d'administration, comprenant les chemins locaux."""
        return {
            **self.status_summary(),
            "storage_path": str(self.storage_path),
            "inbox_directory": str(self.inbox_directory),
        }
