# GAAP — Development Plan and Architecture Boundaries

Status: working design document, based on repository HEAD `3ccd9201c7ccb1006a4513ce240972616f93e69e`.
Branch: `DARA-GAAP`.
This document records the current inventory and a proposed development sequence. It does not declare future components implemented or decisions approved.

## 1. Purpose and terminology

GAAP is the family of programs that DARA may select and later execute through controlled infrastructure. The categories are distinct:

- **AAAP** — deterministic automated program; no integrated AI reasoning.
- **PASA** — a program that uses a bounded specialist AI capability as part of a defined workflow.
- **AAVP** — a verifier that evaluates a result or artifact against an explicit verification contract.
- **AI_AGENT** — a reasoning agent that receives a goal, can plan or delegate within an explicit tool and permission boundary, and returns a structured outcome.

These categories describe different responsibilities, not four execution permissions. A category label or manifest never authorizes execution.

## 2. Baseline inventory at the reference commit

| Area | Present | Verified limitation |
| --- | --- | --- |
| AAAP | `aaap.files` and `aaap.system`; Python implementations `FilesAgent` and `SystemAgent` | Small, local, read-oriented actions; not a broad program library |
| AAVP | `aavp.file_integrity` and `aavp.contract`; one `AAVPAgent` | Two specific verifiers; no general semantic verifier framework |
| PASA | Category accepted by manifest validation | No PASA manifest or implementation in the source tree |
| AI_AGENT | Category accepted by manifest validation | No AI-agent runtime or implementation in the source tree |
| Manifest contract | Manifest 1.0; component/category/capability metadata and input/output schemas | Declaration only; it is not a loader, sandbox, permission grant, or executor |
| Capability Index | Persistent index, discovery, validation, uniqueness checks and public catalogue | Resolves declared capabilities and trusted bindings; does not execute a Working DAG |
| Runtime bindings | Built-in mapping in `CapabilityIndex.sync_builtin_manifests()` | Explicit mappings for trusted built-ins only; no dynamic code loading from manifests |
| Coordinator | `AgentRegistry` and direct action dispatch | Routes to an already registered agent/action; not a general GAAP execution manager |
| Working Manager | Persistent Working records, DAG validation and scheduling views | `PLAN_ONLY`; does not launch AAAP/PASA/AAVP/AI_AGENT |

The source tree contains four built-in manifests: two AAAP and two AAVP. No built-in PASA or AI_AGENT implementation is present.

## 3. Boundary model — preserve separation of concerns

The following responsibilities must remain separate:

### 3.1 Manifest and Capability Index

Describe what a component claims to provide: stable identity, category, version, capabilities, input/output contracts, dependencies, limitations and required permissions. The index validates and exposes metadata, and may report whether a trusted local binding exists.

A manifest is untrusted data. It must not specify a module import, executable path, shell command, or arbitrary loading instruction. An external manifest may become `VALIDATED`; that does not make it executable.

### 3.2 GAAP implementation

The actual program must implement the capability contract it advertises. Its behavior, input validation, output shape, failure modes, resource limits and read/write effects must be documented and tested. A program must not grant itself permissions or widen its own scope by changing its manifest.

### 3.3 DPG — permission decision

The future DARA Permission Gate must decide whether a specific operation is permitted in a particular context. The manifest's `required_permissions` field states a requirement; it is not evidence that permission has been granted. The DPG is not implemented by this workstream.

### 3.4 DEM — execution and lifecycle

The future DARA Execution Manager should be responsible for dispatching an authorized capability to its trusted implementation and managing execution lifecycle: input binding, start, timeout, cancellation, result/error capture, retry policy and recovery. The present Coordinator is not a substitute for this future service.

### 3.5 IPOS and Working

IPOS selects capabilities and builds a proposed DAG. It must not import or call program implementations directly. Working persists and validates the plan; it remains non-executing until a separately designed and authorized DEM exists.

### 3.6 AAVP verification

AAVP checks a declared target and result. `PASSED`, `FAILED` and `INCONCLUSIVE` remain distinct. An inconclusive result must never be treated as a successful gate. Structural schema validation does not establish semantic truth.

## 4. Lifecycle to design (not implemented)

A future execution path should conceptually distinguish these stages:

1. Discover a component manifest.
2. Validate its identity and declared capability contracts.
3. Establish whether a trusted local implementation is installed and bound.
4. Ask the DPG for an operation-specific permission decision.
5. Have the DEM dispatch the request to that trusted implementation.
6. Capture a structured result or structured failure, including correlation to request, Working and task identifiers.
7. Invoke the relevant AAVP checks and apply the declared verification gate.
8. Persist the outcome and relevant events through the agreed Working/DES mechanisms.

This is a responsibility map, not an instruction to implement the DEM or DPG in this GAAP branch.

## 5. Development sequence proposed

### GAAP-0 — Baseline inventory (completed as an audit)

Record the concrete components and their real limitations. This is the current document and the corresponding Notion contribution.

### GAAP-1 — Contract conformance review (next design step)

Review the current Manifest 1.0 and capability schemas against the actual needs of AAAP and AAVP. Identify gaps using concrete examples. Do not add speculative fields. Any proposed contract change must include:
- why the existing contract is insufficient;
- exact schema and compatibility impact;
- migration behavior for existing manifests and stored index data;
- tests for valid, invalid and backward-compatible manifests;
- impact on IPOS capability resolution.

No shared contract is changed until the IPOS audit and a joint review have taken place.

### GAAP-2 — One useful AAAP vertical slice

Select the first additional AAAP only after comparing real IPOS use cases with the current capability catalogue. Prefer a deterministic, bounded, local and non-destructive capability. Deliver its manifest, implementation, trusted binding, documentation and tests as one coherent slice. Avoid implementing a second scheduler or execution engine.

### GAAP-3 — AAVP capability and result quality

Strengthen verification where a real use case requires it. Each verifier must identify its subject, evidence, reference source, checks, result code and limitations. Tests must cover all three statuses and ensure that an inconclusive result cannot pass a blocking verification gate.

### GAAP-4 — PASA foundation

Define one bounded specialist-program interface before building external AI connectivity. It must specify the AI role, input and output contracts, model/provider identity where relevant, context/data transmitted, tool restrictions, timeout, cost or resource bounds, failure behavior and required permissions. A first design/test double must not embed secrets or make external calls.

### GAAP-5 — AI_AGENT foundation

Define how a reasoning agent differs from a PASA: goal-oriented reasoning, explicit available tools, delegation boundaries, structured handoff/results, traceability and permission constraints. Do not create an unrestricted agent runtime as a shortcut.

### GAAP-6 — DEM/DPG integration preparation

Only after their own designs are accepted, adapt GAAP implementations to the stable dispatch and permission contracts. This phase is a separate integration task and is not included in GAAP-1 through GAAP-5.

## 6. Required quality checklist for every GAAP component

- Manifest category, ID, version and capability IDs are stable and globally unique.
- Every advertised capability has precise input/output schemas and required permissions.
- Implementation rejects malformed and unknown inputs rather than guessing.
- The implementation does not exceed documented file, network, process or data boundaries.
- The trusted binding is explicit and maintained outside the manifest.
- Runtime availability is distinct from permission to perform an operation.
- Result and failure shapes are documented and testable.
- AAVP outcome semantics are preserved; `INCONCLUSIVE` is never silently upgraded.
- Tests cover normal, invalid, boundary, failure and permission-sensitive behavior.
- Documentation states what is not supported as clearly as what is supported.

## 7. Files and collaboration boundaries

This workstream owns GAAP-specific implementations, manifests, tests and GAAP documentation on branch `DARA-GAAP`.

Do not independently change the shared contracts or these areas during the initial parallel phase:
- `src/ab_intelligence/ipos/**` and `tests/test_ipos.py`;
- `src/ab_intelligence/core/working_manager.py`;
- `src/ab_intelligence/core/event_system.py` and DES lifecycle integration;
- `src/ab_intelligence/bootstrap.py`, coordinator-wide dispatch semantics or Agent contracts;
- shared manifest schema, Capability Index and catalogue protocol.

If a GAAP change requires one of these interfaces, record a proposal in Notion first with a minimal diff concept, compatibility analysis and acceptance tests. Coordinate it with the IPOS owner before implementation.

No changes are permitted on the `AutoBridge` branch. No merge to `AutoBridge-DARA` is performed automatically.

## 8. Next synchronization gate

The first joint review occurs after the IPOS audit is available. Compare:
- IPOS use cases against capabilities that actually exist;
- the information IPOS expects from manifests against current Manifest 1.0;
- program outputs against AAVP verification needs;
- the minimum useful AAAP slice against the risks and dependencies it introduces.

At that point choose one implementation increment for each domain. This avoids inventing broad abstractions before there is a real use case and a stable interface.


## 9. GAAP-2A — Conformance hardening of the two existing AAAPs

**Status:** implementation committed to `DARA-GAAP`; full package and Windows validation still pending.

### Problem identified

The current manifests for `aaap.files` and `aaap.system` declare `additionalProperties: false` for their input objects. Their Python implementations previously accepted undeclared keys:
- `FilesAgent.handle()` ignored unrelated input keys;
- `SystemAgent.handle()` ignored all input keys, despite both capabilities declaring an empty input object.

This allowed a caller to send parameters that the advertised capability contract did not permit. It was a contract-conformance defect, not a request to expand either component's authority.

### Change made

- `FilesAgent` now requires an object and rejects keys other than `root`, `query` and `limit`.
- `SystemAgent` now requires an object and rejects every supplied key for both `info` and `list_agents`, matching the empty input schemas.
- Existing actions and successful output shapes are unchanged.
- No manifest, shared schema, Capability Index, IPOS, Working Manager, DES, DPG or DEM code was changed.

### Added tests

New file: `tests/test_gaap_component_conformance.py`.

It adds:
- rejection of undeclared `files.search` input keys;
- rejection of non-object input for FilesAgent and SystemAgent;
- rejection of undeclared parameters for both SystemAgent actions;
- an end-to-end contract-conformance test that obtains real outputs from all five built-in capabilities (`files.search`, `system.info`, `system.list_actions`, `aavp.file_integrity`, `aavp.contract.validate`) and validates each output against its registered manifest output schema through AAVP.

### Validation actually performed

- Python syntax compilation of the modified agent sources and test imports: passed in an isolated Python environment.
- Focused behavioral checks for the new unknown-key rejection: 3 checks passed in an isolated Python environment.
- Full `unittest` execution of the package: not yet performed.
- Windows / Python 3.15.2 execution: not yet performed. These results must not be inferred from the focused checks above.

### Git publication

- Baseline: `3ccd9201c7ccb1006a4513ce240972616f93e69e`.
- Feature commits on `DARA-GAAP`: `c50fb0a`, `5737c19`, `fdcd194` (plus the initial plan document commit `738b792`).
- The branch diff contains only the GAAP development plan, the two AAAP input-validation changes, and the new GAAP conformance test file.
- No merge, no push to `AutoBridge-DARA`, and no changes to `AutoBridge`.

### Known schema gap held for joint review

The `files.search` output manifest currently declares `matches` only as an array, without an `items` schema. The current implementation returns objects containing `name`, `path` and `type`, but the manifest does not yet guarantee that shape to IPOS or other consumers.

This is intentionally recorded as a contract-improvement proposal rather than changed unilaterally. After the IPOS audit, the two owners should decide whether to tighten the schema and how that affects consumers and stored plans.


## 10. GAAP-2B — AAVP resilience against malformed numeric constraints

**Status:** implementation and regression tests committed on `DARA-GAAP`; package test suite and Windows validation pending.

### Defect

The manifest validator checks the general shape of nested schemas but does not fully validate numeric constraint values such as `minimum` and `maximum`. The AAVP result-contract validator previously compared a result value directly with those constraints. A malformed manifest could therefore cause a Python `TypeError` instead of a structured verification result. A boolean bound could also behave like the integer 0 or 1 in Python.

### Change

The AAVP now checks numeric schema bounds before comparing values:
- bounds must be finite numbers and cannot be booleans;
- a minimum greater than the maximum is treated as an invalid/unsupported schema;
- malformed constraints set the schema to unsupported, producing `INCONCLUSIVE / SCHEMA_UNSUPPORTED` instead of raising or silently accepting the result;
- valid bounds continue to produce the existing `PASSED` or `FAILED` outcomes.

This change is contained in the AAVP implementation and does not change Manifest 1.0 or Capability Index behavior.

### Regression coverage

The GAAP conformance suite now includes three malformed schema cases: a string bound, a boolean bound and an inverted numeric range. Each must return `INCONCLUSIVE`, `SCHEMA_UNSUPPORTED` and `valid=false`.

### Validation actually performed

- The patched numeric-bound decision logic was exercised in a focused helper-level test: 6 cases passed, including malformed bounds, inverted ranges, valid bounds and below/above-bound values.
- The full package `unittest` suite has not been run in this environment.
- The new end-to-end conformance tests have been authored but remain to be executed against the complete package.
- Windows / Python 3.15.2 validation remains pending.

### Git publication

- AAVP hardening commit: `7bb8ad3758fbc6435d307f95ed53c17398273161`.
- Regression test commit: `5545321b4a7e073320f3e55632c7b5061dd1d10d`.
- No shared schema, manifest, IPOS, Working Manager, DES, DPG or DEM files were changed.


## 11. GAAP-2C — Validation récursive préalable des schémas AAVP

**Statut :** implémentation publiée sur `DARA-GAAP`; validation locale complète et validation Windows encore à effectuer.

### Défaut constaté

Le validateur AAVP parcourait les définitions de schéma au moment où il rencontrait une valeur correspondante. Cela laissait deux angles morts :
- un schéma d'élément de tableau invalide pouvait ne jamais être inspecté si le résultat contenait un tableau vide ;
- un schéma invalide placé sous une propriété facultative pouvait ne jamais être inspecté si cette propriété était absente du résultat.

Des références `required` inconnues dans un schéma imbriqué pouvaient également échapper au contrôle si aucun élément de tableau n'était présent. Le validateur pouvait donc renvoyer `PASSED` sans avoir examiné toute la définition de schéma.

### Changement réalisé

Dans `agents/aavp_agent.py` :
- ajout d'une passe préalable récursive qui contrôle l'ensemble de la définition de sortie, avant toute comparaison avec le résultat ;
- inspection de toutes les propriétés d'objet, y compris les propriétés facultatives absentes du résultat ;
- inspection du schéma `items` même lorsque le tableau correspondant est vide ;
- contrôle de la cohérence des listes `required`, des propriétés référencées et de `additionalProperties` ;
- contrôle des bornes numériques imbriquées, de leur type, de leur finitude et de leur ordre ;
- limites explicites de profondeur et de nombre de nœuds de schéma ;
- schéma invalide ou non pris en charge : résultat `INCONCLUSIVE / SCHEMA_UNSUPPORTED`, sans valider le résultat métier ;
- rejet sûr d'un champ `type` qui n'est pas une chaîne, y compris lorsqu'il est non hachable, sans exception Python.

La validation des valeurs réelles continue ensuite avec les règles précédentes. Les résultats valides restent `PASSED`, les résultats qui violent un schéma valide restent `FAILED`, et les définitions de schéma invalides restent `INCONCLUSIVE`.

### Tests ajoutés

Dans `tests/test_gaap_component_conformance.py` :
- type de schéma imbriqué non pris en charge dans `items`, même avec un tableau vide : le résultat doit être `INCONCLUSIVE` ;
- borne numérique invalide sous une propriété facultative absente : le résultat doit être `INCONCLUSIVE` ;
- référence `required` inconnue dans `items`, même avec un tableau vide : le résultat doit être `INCONCLUSIVE` ;
- schéma imbriqué valide : élément conforme `PASSED`, élément de mauvais type `FAILED`.

Les tests existants sur les bornes numériques mal formées et les cinq sorties intégrées restent présents.

### Limites explicitement conservées

- Ce changement améliore l'examen du schéma lorsqu'un schéma imbriqué est déclaré ; il ne rend pas obligatoire la déclaration de `items` pour chaque tableau.
- Le manifeste `aaap.files` déclare toujours `matches` sans schéma d'éléments. Le contrat explicite de `name`, `path` et `type` pour chaque résultat reste donc un changement de manifeste à examiner séparément.
- La validation structurelle ne prouve pas la vérité sémantique du résultat.
- Aucun changement de Manifest 1.0, du Capability Index, du catalogue, des agents IPOS, de Working ou de DES.

### Commits et validation

Commits d'implémentation (code et tests), publiés uniquement sur `DARA-GAAP` :
- `8d07077d20181dda5ee2893d2d525244580ba686` — validation récursive préalable ;
- `b7f121c5c290e20609f7dde68db737172614cc67` — tests de schémas imbriqués ;
- `8585eacd3d81c4aab0cb6aa120698fdfb1031e5c` — rejet robuste des types de schéma non textuels ;
- `6b04c9f5073b3612fed9925104854e6bc059b4f4` — cas de test de type non textuel.

Le présent compte rendu est intégré à ce plan de développement GAAP.

**Validation réellement effectuée dans cette mission :** revue statique des diff et des chemins de code. Les tests ajoutés n'ont pas encore été exécutés dans un environnement Python local ou Windows ; aucun résultat vert n'est revendiqué à ce stade. Une validation ciblée de `test_gaap_component_conformance.py`, puis la suite complète, est nécessaire sur Windows / Python 3.15.2.

**STATUT :** code et tests publiés ; en attente d'exécution locale et de revue indépendante finale. Aucun merge.


## 12. GAAP-2D — Validation explicite des entrées AAVP

**Statut :** correctif et tests publiés sur `DARA-GAAP` ; exécution locale et Windows encore requise.

### Défaut constaté

Les agents `FilesAgent` et `SystemAgent` rejettent explicitement les entrées qui ne sont pas des objets. Les deux points d'entrée AAVP (`validate_contract` et `verify_file`) ne faisaient pas encore ce contrôle avant d'utiliser `set(data)` et `data.get(...)`.

Une entrée `None` ou une liste pouvait donc provoquer une exception Python brute (`TypeError`) au lieu d'une erreur d'entrée contrôlée. Cela rendait le comportement de validation incohérent entre les agents intégrés.

### Correction

Dans `src/ab_intelligence/agents/aavp_agent.py` :
- `validate_contract()` vérifie maintenant que son argument est un dictionnaire avant d'inspecter ses clés ;
- `verify_file()` applique la même règle ;
- une entrée qui n'est pas un objet provoque un `ValueError` avec un message explicite en français ;
- aucune règle de validation de fichier, aucun schéma de sortie et aucun statut AAVP (`PASSED`, `FAILED`, `INCONCLUSIVE`) n'a été changé.

### Tests ajoutés

Dans `tests/test_gaap_component_conformance.py` :
- `validate_contract` rejette `None`, une liste et une chaîne ;
- `verify_file` rejette `None`, une liste et une chaîne ;
- les vérifications passent par les actions publiques de `AAVPAgent.handle()`.

Le nombre de méthodes de test du fichier augmente de 11 à 13.

### Commits et périmètre

- `c71b376df30f438944b5eac6ac70fa992e3305aa` — `fix(gaap): reject non-object AAVP inputs`.
- `9dbcdaf222bb7bc36f102c9551b370923623605e` — `test(gaap): cover invalid AAVP input shapes`.
- La modification fonctionnelle porte sur `aavp_agent.py` ; le second commit ajoute les tests.
- Cette section de documentation constitue un commit documentaire supplémentaire.
- Aucun changement de IPOS, des contrats communs, des manifestes, du Capability Index, de Working, du DES ou du bootstrap.

### Validation réellement effectuée et limite

- Le diff des deux commits a été produit par les fonctions GitHub et relu statiquement.
- Une tentative de récupération Git pour exécuter les tests a échoué avec `Could not resolve host: github.com`.
- Les 13 méthodes de `test_gaap_component_conformance.py` et la suite complète n'ont donc pas été exécutées dans cet environnement.
- Aucun statut CI n'est revendiqué ; la validation Windows / Python 3.15.2 reste à effectuer.

**STATUT :** correction ciblée publiée ; validation d'exécution en attente. Aucun merge ou cherry-pick.
