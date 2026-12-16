# DARA · Working et AAVP · C-15/C-16-01

16 décembre 2026 · Branche locale `DARA-WORKING-AAVP-C15-C16-01` · Windows x64, CPython 3.15.2 (MSC v.1951, AMD64)

**Résultat.** Sur les données fictives décrites ici, la substitution de V2 bloque le plan complet. Les deux verdicts historiques V1 restent respectivement `PASSED` et `FAILED`. Le contrôle explicite du catalogue courant continue de donner les verdicts de V2. La vérification porte sur la structure. Elle ne prouve ni l'origine du résultat ni une approbation.

## Périmètre et références

| Objet | Référence Git complète |
| --- | --- |
| Base imposée, vérifiée avant modification | `6484ca5f4c0ec7cee84b2678e63690de9afbda17` |
| Premier correctif local et tests, enfant direct de la base | `af9678c75ca44e5fda456e2159eed64f8416b0e2` |
| Code et tests livrés | `d6b00c4c0c0781e55aab1615b6f88153e0c32554` |
| Parent du commit de code livré | `af9678c75ca44e5fda456e2159eed64f8416b0e2` |

Le commit documentaire suivant contient ce rapport. Son parent est le commit de code livré. Depuis la racine, `git log -1 --format="%H %P" -- implementation/AutoBridge-Intelligence/docs/WORKING-AAVP-C15-C16-01.md` donne le SHA documentaire et son parent. Le patch de livraison couvre la base jusqu'à ce commit documentaire inclus. Le premier commit seul ne contient pas le raccordement final.

Documents consultés en lecture seule avant les essais et le complément de mandat — [reproduction de Claude](https://app.notion.com/p/43782c44f6f681439938fc83e0d82d3d), [recommandations GPT2](https://app.notion.com/p/43782c44f6f6811b8336f12e43f26ed2), [revue de Claude et campagne v1.1](https://app.notion.com/p/43782c44f6f6812d8d3dde5dccd80389) et [arbitrages GPT2](https://app.notion.com/p/43782c44f6f6817c95acf5ec397d4647). Les essais ci-dessous sont indépendants des scripts de Claude.

## Diagnostic et preuves comparatives

Au départ, `_refresh_task_resolution` reconstruisait `component` à partir de l'alias courant, notamment au recalcul du planning et à la reprise. Une mise à jour pouvait soit rester invisible, soit modifier les permissions demandées. Les consultations simples restituaient l'état stocké. AAVP recevait seulement `capability_id` et `result`. Il ne pouvait pas choisir un contrat historique.

Le témoin crée deux tâches indépendantes, T1 pour `files.search` et T2 pour `system.info`. Aucune tâche n'est lancée. Le registre temporaire contient la fiche intégrée `aaap.files` 1.0.1. La V2 fictive 2.0.0 exige uniquement `total` entier et interdit tout autre champ. Les deux objets restent identiques pendant la comparaison.

```json
[
  {"root":"demo","query":"abc","matches":[],"count":0},
  {"total":0}
]
```

| Essai | Base avant correction | Livraison |
| --- | --- | --- |
| Redémarrage inchangé | `READY_FOR_REVIEW`, T1 et T2, pas de version dans la cible | Même disponibilité, version 1.0.1 et preuve identique, compteur 1 |
| V2 incompatible | Toujours T1 et T2 disponibles | `REVISION_REQUIRED`, `OUTPUT_CONTRACT_CHANGED`, aucune candidate, V1 conservée |
| Ajout isolé de `filesystem.write` | `read` et `write` dans le plan, toujours prêt | `PERMISSIONS_CHANGED`, seul `filesystem.read` reste figé |
| Contrat courant, objets 1 et 2 | V1 donne PASSED / FAILED, V2 donne FAILED / PASSED | Même témoin volontairement conservé |
| Contrat historique après V2 | Aucun appel historique disponible | PASSED / FAILED, même lorsque la cible est bloquée ou absente de l'index |
| Contrat absent, altéré, déplacé ou référence invalide | Aucune preuve historique | INCONCLUSIVE, sans recours au catalogue courant |

Les trois tests compatibles avec la base ont été exécutés avant correction puis rejoués avec les sources archivées de la base et les tests livrés. Le témoin courant passe. Les deux assertions de protection échouent sur la base, avec deux tâches encore disponibles et l'apparition de `filesystem.write`. Les trois passent sur les sources livrées.

Un essai supplémentaire ouvre les mêmes données temporaires dans trois nouveaux interpréteurs Python successifs. Les colonnes donnent la révision opérationnelle, l'état, les candidates, le contrôle courant et le contrôle historique. La seconde ouverture sous V2 ne crée aucune nouvelle révision.

```text
same           1 READY_FOR_REVIEW  ['T1', 'T2'] ['PASSED', 'FAILED'] ['PASSED', 'FAILED']
updated        2 REVISION_REQUIRED []           ['FAILED', 'PASSED'] ['PASSED', 'FAILED']
updated_again  2 REVISION_REQUIRED []           ['FAILED', 'PASSED'] ['PASSED', 'FAILED']
```

| SHA-256 canonique | Manifeste du témoin | Sorties |
| --- | --- | --- |
| V1 | `223c861b86825f8aee7a91157b1d2cb239d96b987435008bb183b7d2b1ac4ffc` | `f56e47e74b8a6690491d9390970e7d1c70e58cdd0efe592dac2436e276ba05c9` |
| V2 | `48427c74ebcbf89ad9e7a772aa4dbd055833c68f3b992f35c7ab7d522a64a5e6` | `69cdabe0785de3a503c509b1b9aa2b1629d9749d28ce42c8bd61a192b8a0858b` |

## Décisions et états

- Un Working contient un plan. `plan_revision` vaut 1 à sa création. Elle reste stable en cas de résolution tardive, pause, reprise, annulation et actualisation. `revision` compte ces transitions opérationnelles. L'appel historique exige un entier Python strictement positif correspondant au fichier. Les booléens, flottants, chaînes et valeurs inconnues échouent.
- La première résolution complète `READY` se fait à la création, au recalcul explicite `get_schedule` ou à la reprise. L'index fournit sous son verrou une image cohérente des cibles et de sa révision. Les copies des schémas et des manifestes isolent les données du registre des mutations externes.
- `get_working` et `list_workings` recalculent la disponibilité avant restitution et filtrage sans figer une tâche en attente. Leurs vues ne journalisent pas chaque consultation. Le recalcul persistant utilise la sauvegarde atomique et l'outbox DES existantes. La reprise de l'outbox au démarrage ne migre aucun plan. Le retour exact et disponible de V1 après un blocage enregistré produit une transition `working.schedule.updated` lors du recalcul. Une reprise produit `working.resumed`.
- `tasks[].component` conserve le format `AB_WORKING_TARGET_1.1`, la méthode, les identifiants de composant, catégorie, version, capacité et activation, la source, l'empreinte de liaison, les permissions demandées, `authorization_required`, l'empreinte des entrées, la copie complète de `outputs` et son SHA-256. La tâche porte aussi `pinned_at`, `pin_status` et `target_sha256`. Ce dernier lie le Working, le plan, sa révision, la tâche, l'activation, le gel horodaté et la cible complète.
- `SHA-256/JSON-UTF8-SORTED-COMPACT-1` utilise le JSON Python trié par clés, séparateurs compacts, UTF-8 sans échappement ASCII forcé et refus des nombres non finis. L'empreinte brute du manifeste reste celle de la fiche au gel. La comparaison utilise aussi une empreinte où seules les listes de permissions sont triées. La date de gel participe au contrôle d'intégrité local et reste hors comparaison fonctionnelle. Une modification du texte seul bloque.
- Le protocole `AB_WORKING_1.0` reste lisible. Seules les tâches marquées explicitement en attente par le nouveau format peuvent recevoir une première cible. Un ancien fichier sans historique probant ne permet pas de déduire qu'une tâche n'a jamais été résolue, même si son dernier libellé est `UNRESOLVED`. Aucune migration automatique.
- La validation historique relit le Working local avec le même gestionnaire que le coordinateur. Elle ne recalcule aucune cible, ne vide pas l'outbox et ne cherche pas le contrat courant. Le schéma et les empreintes fournis par un appelant sont refusés. Les deux voies réutilisent le validateur de structure existant.

| État ou motif | Condition |
| --- | --- |
| `PENDING` sur `pin_status` | Tâche créée sans première résolution complète |
| `PINNED_NOT_APPROVED` | Cible figée, sans approbation ni permission accordée |
| `REVISION_REQUIRED` | Plan et tâches bloqués. Motif générique des autres tâches, même indépendantes |
| `TARGET_UNPROVEN` | Preuve manquante, incomplète, illisible dans une tâche lisible, format inconnu ou incohérence |
| `TARGET_MISSING` | Activation figée introuvable dans l'index |
| `PERMISSIONS_CHANGED` | Ajout, retrait ou remplacement d'une permission |
| `TARGET_CHANGED` | Identité, catégorie, capacité ou activation différentes |
| `SOURCE_CHANGED`, `BINDING_CHANGED`, `AUTHORIZATION_CHANGED` | Source, liaison locale ou exigence d'autorisation différentes |
| `OUTPUT_CONTRACT_CHANGED`, `INPUT_CONTRACT_CHANGED` | Empreinte de sortie ou d'entrée différente |
| `VERSION_CHANGED`, `MANIFEST_CHANGED` | Version différente ou autre changement de la fiche |
| `HISTORICAL_CONTRACT_UNPROVEN` | Code AAVP associé à INCONCLUSIVE en l'absence de référence, résultat ou preuve exploitable |

Le premier écart détecté fournit le motif. Une indisponibilité temporaire à cible identique conserve le motif existant `COMPONENT_NOT_READY`. Les états `PAUSED` et `CANCELLED` gardent priorité. Une cible différente exige une nouvelle révision explicite et un nouvel accord. Ce lot n'ajoute aucune action d'approbation ou d'exécution.

## Appel historique réel

Le manifeste `aavp.contract` 1.1.0 déclare la capacité `aavp.contract.validate_plan_result` liée à l'action `validate_historical_contract`. Sa permission demandée est `working.read`. L'autre capacité `aavp.contract.validate` reste liée à `validate_contract` avec les deux champs historiques de son interface courante, `capability_id` et `result`.

Voici le contenu de `appel-exemple.json` au format `AgentRequest` puis la réponse réelle `AgentResponse.to_dict()`. Pour un appel direct à l'agent, seul l'objet `input` constitue la donnée d'entrée. Les identifiants de cet essai désignent un dossier temporaire détruit à la fin de l'essai. Il faut reprendre ceux du Working de test en cours.

```json
{
  "agent": "aavp",
  "action": "validate_historical_contract",
  "input": {
    "working_id": "WORK-CDD3F7710A92",
    "plan_id": "PLAN-516B3E47716F",
    "plan_revision": 1,
    "task_id": "T01",
    "capability_id": "files.search",
    "result": {
      "root": "C:\\Docs",
      "query": "report.pdf",
      "matches": [],
      "count": 0
    }
  }
}
```

```json
{
  "ok": true,
  "agent": "aavp",
  "action": "validate_historical_contract",
  "result": {
    "scope": "STRUCTURE_ONLY",
    "provenance_verified": false,
    "working_id": "WORK-CDD3F7710A92",
    "plan_id": "PLAN-516B3E47716F",
    "task_id": "T01",
    "capability_id": "files.search",
    "plan_revision": 1,
    "result_sha256": "60d44e896a4f505cc346be8236d307243f459f4ccf675dfd6721e6df115cbe56",
    "outputs_sha256": "f56e47e74b8a6690491d9390970e7d1c70e58cdd0efe592dac2436e276ba05c9",
    "status": "PASSED",
    "result_code": "CONTRACT_VALID",
    "component_id": "aaap.files",
    "contract_found": true,
    "valid": true,
    "checked_fields": 5,
    "errors": [],
    "message": "Le résultat respecte la structure et les types du contrat de sortie."
  },
  "error": null
}
```

La commande suivante crée les prérequis, génère les identifiants et vérifie l'appel. Le texte de recherche sert uniquement à créer un plan. Le résultat est fictif. La commande ne demande aucune recherche de fichiers. Toutes les commandes PowerShell Python ci-dessous partent de `implementation/AutoBridge-Intelligence`.

```powershell
@'
import os, sys, tempfile, unittest
def offline(event, args):
    if event.startswith("socket.") and event != "socket.gethostname":
        raise AssertionError(event)
sys.addaudithook(offline)
sys.path[:0] = ["src", "tests"]
with tempfile.TemporaryDirectory() as root:
    os.environ.update(LOCALAPPDATA=root, XDG_DATA_HOME=root)
    import json
    from ab_intelligence.bootstrap import create_coordinator
    from ab_intelligence.core.contracts import AgentRequest
    c = create_coordinator(working_directory=os.path.join(root, "workings"))
    created = c.dispatch(AgentRequest("ipos", "create_working", {
        "text": r"Find files named report.pdf in C:\Docs", "request_id": "REQ-C15-C16",
    }))
    assert created.ok, created.error
    w = created.result["working"]
    req = {"agent": "aavp", "action": "validate_historical_contract", "input": {
        "working_id": w["working_id"], "plan_id": w["plan_id"], "plan_revision": w["plan_revision"],
        "task_id": "T01", "capability_id": "files.search",
        "result": {"root": r"C:\Docs", "query": "report.pdf", "matches": [], "count": 0},
    }}
    response = c.dispatch(AgentRequest(**req)).to_dict()
    assert response["ok"] and response["result"]["status"] == "PASSED"
    print(json.dumps([req, response], ensure_ascii=True))
'@ | python -I -B -S -X utf8 -
if ($LASTEXITCODE) { exit $LASTEXITCODE }
```

## Résultats Windows et contre-vérification pour Claude

| Campagne | Collectés | Réussis | Échecs | Erreurs | Exclus ou ignorés |
| --- | ---: | ---: | ---: | ---: | ---: |
| Référence sur la base | 147 | 147 | 0 | 0 | 0 |
| Trois témoins sur la base | 3 | 1 | 2 attendus | 0 | 0 |
| Référence sur le code livré | 147 | 147 | 0 | 0 | 0 |
| Fichier C-15/C-16 livré, témoins compris | 31 | 31 | 0 | 0 | 0 |

Les compteurs de la livraison donnent **178 réussites**. Un premier essai du garde réseau sur la base avait aussi interdit la lecture locale du nom d'hôte et provoqué deux échecs dans les tests de `system.info`. Après autorisation du seul événement local `socket.gethostname`, les 147 tests ont réussi. L'audit Python refuse les autres événements `socket.*`. Les répertoires applicatifs sont temporaires. Cette instrumentation ne constitue pas un audit réseau du système d'exploitation.

1. Garder les scripts de Claude et leurs témoins intacts. Comparer les sources de la base et la livraison sur copies isolées. À la racine d'une copie de la base, contrôler le patch par `git apply --check WORKING-AAVP-C15-C16-01.patch` puis l'appliquer à cette copie par `git apply WORKING-AAVP-C15-C16-01.patch`. Utiliser le chemin réel du patch. Aucune fusion requise.
2. Sur la livraison, relancer les deux groupes de tests sans installation, sans moteur et sans connexion.

```powershell
@'
import os, sys, tempfile, unittest
def offline(event, args):
    if event.startswith("socket.") and event != "socket.gethostname":
        raise AssertionError(event)
sys.addaudithook(offline)
sys.path[:0] = ["src", "tests"]
with tempfile.TemporaryDirectory() as root:
    os.environ.update(LOCALAPPDATA=root, XDG_DATA_HOME=root)
    import pathlib
    loader = unittest.defaultTestLoader
    old = unittest.TestSuite(loader.discover("tests", pattern=p.name) for p in sorted(pathlib.Path("tests").glob("test_*.py")) if p.name != "test_working_aavp_c15_c16.py")
    new = loader.discover("tests", pattern="test_working_aavp_c15_c16.py")
    for suite in (old, new):
        result = unittest.TextTestRunner().run(suite)
        print("collected/run", result.testsRun, "failures", len(result.failures), "errors", len(result.errors), "skipped", len(result.skipped))
        if not result.wasSuccessful(): sys.exit(1)
'@ | python -I -B -S -X utf8 -
if ($LASTEXITCODE) { exit $LASTEXITCODE }
```

3. Pour rejouer la reproduction sans changer de branche, utiliser ce contrôle sur une copie Git disposant de la base locale et du fichier de tests livré. Les deux lignes FAIL attendues sont vérifiées explicitement par la dernière assertion.

```powershell
@'
import os, sys, tempfile, unittest
def offline(event, args):
    if event.startswith("socket.") and event != "socket.gethostname":
        raise AssertionError(event)
sys.addaudithook(offline)
sys.path[:0] = ["src", "tests"]
with tempfile.TemporaryDirectory() as root:
    os.environ.update(LOCALAPPDATA=root, XDG_DATA_HOME=root)
    import io, subprocess, zipfile
    base = "6484ca5f4c0ec7cee84b2678e63690de9afbda17"
    archive = subprocess.check_output(["git", "archive", "--format=zip", base, "src"])
    with zipfile.ZipFile(io.BytesIO(archive)) as files:
        files.extractall(root)
    sys.path[0] = os.path.join(root, "src")
    from test_working_aavp_c15_c16 import WorkingContractTests
    names = ["test_control_restart_and_current_contract", "test_incompatible_upgrade_blocks_whole_plan",
             "test_permissions_only_cannot_rewrite_target"]
    suite = unittest.TestSuite(WorkingContractTests(name) for name in names)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    assert not result.errors and [test._testMethodName for test, _ in result.failures] == names[1:]
'@ | python -I -B -S -X utf8 -
if ($LASTEXITCODE) { exit $LASTEXITCODE }
```

4. Pour comparer à processus distincts la réouverture inchangée et les deux lectures de V2, utiliser les mêmes classes de test. L'index est rouvert sans resynchronisation des intégrés pour conserver la mise à jour fictive.

```powershell
@'
import os, sys, tempfile, unittest
def offline(event, args):
    if event.startswith("socket.") and event != "socket.gethostname":
        raise AssertionError(event)
sys.addaudithook(offline)
sys.path[:0] = ["src", "tests"]
with tempfile.TemporaryDirectory() as root:
    os.environ.update(LOCALAPPDATA=root, XDG_DATA_HOME=root)
    import subprocess
    from test_working_aavp_c15_c16 import WorkingContractTests, digest, V2_OUTPUTS
    t = WorkingContractTests()
    t.setUp()
    print("V1", digest(t.manifest), digest(t.cap["outputs"]), flush=True)
    child = r"""
import sys, os
def offline(event, args):
    if event.startswith("socket.") and event != "socket.gethostname":
        raise AssertionError(event)
sys.addaudithook(offline)
sys.path[:0] = ["src", "tests"]
from test_working_aavp_c15_c16 import WorkingContractTests, Path, INVALID_V1
t = WorkingContractTests()
t.root = Path(sys.argv[1])
t.wid = sys.argv[2]
t.created = {"plan_id": sys.argv[3]}
t.restart()
s = t.manager.get_schedule(t.wid)
h = [t.historical()["status"], t.historical(result=INVALID_V1)["status"]]
print(sys.argv[4], s["revision"], s["status"], s["parallel_candidates"], t.current(), h)
assert h == ["PASSED", "FAILED"]
if sys.argv[4] == "same":
    assert (s["revision"], s["status"], t.current()) == (1, "READY_FOR_REVIEW", h)
else:
    assert (s["revision"], s["status"], s["currently_available"], t.current()) == (2, "REVISION_REQUIRED", [], ["FAILED","PASSED"])
"""
    try:
        for mode in ("same", "updated", "updated_again"):
            if mode == "updated":
                t.upgrade()
                print("V2", digest(t.manifest), digest(V2_OUTPUTS), flush=True)
            subprocess.run([sys.executable, "-I", "-B", "-S", "-X", "utf8", "-c", child,
                            str(t.root), t.wid, t.created["plan_id"], mode], check=True)
    finally:
        t.doCleanups()
'@ | python -I -B -S -X utf8 -
if ($LASTEXITCODE) { exit $LASTEXITCODE }
```

5. Adapter uniquement l'appel des cas historiques à l'exemple ci-dessus. Comparer R02 et R03 sur les mêmes objets V1. Garder le contrôle courant séparé. Pour le retour exact, contrôler l'identité de la preuve et l'événement DES. Pour une preuve abîmée, conserver un JSON lisible, vérifier deux consultations, la reprise et le refus de validation historique. Comparer la liste des permissions avant et après, y compris le simple changement d'ordre.
6. Relever les SHA des sources, l'environnement et les écarts. Les 33 cas et les 22 compléments de Claude sont **NON_EXECUTED par Codex**. Ils restent une campagne indépendante, distincte des 31 tests locaux.

### Limites et observation distincte F04

- **F04 reproduit, non corrigé, hors décompte.** Sur un Working temporaire ramené à zéro octet, `create_coordinator` échoue avec `WorkingError` causée par `JSONDecodeError` pendant la reprise. Un fichier JSON lisible avec une cible absente ou malformée a permis le démarrage et donné `TARGET_UNPROVEN` puis `INCONCLUSIVE`.
- Les empreintes détectent des incohérences locales. Une personne capable de réécrire la preuve et toutes ses empreintes peut les recalculer. Il n'y a ni signature, ni empreinte du code ou du paquet. Le stockage Working et son gestionnaire constituent la frontière de confiance de cet essai.
- Working ne conserve aucun résultat d'exécution. La référence du résultat est déclarée par l'appelant. `STRUCTURE_ONLY` et `provenance_verified: false` limitent la portée du verdict. Un résultat sémantiquement faux peut respecter le schéma.
- La première preuve couvre ce que Working peut observer. Une ancienne fiche IPOS ne contient pas la version ni l'empreinte complète. Une modification antérieure au premier gel qui conserve tous les champs IPOS visibles ne peut pas être datée rétrospectivement.
- La disparition testée est celle observée par l'index. C-11 peut masquer un retrait réel si une fiche obsolète reste présente. C-08, C-10 et C-11 sont hors lot. La cohérence du verrou concerne une instance d'index, sans garantie transactionnelle entre écrivains de processus différents.
- Aucun test Linux ni autre version de Python par Codex. Aucun lancement du moteur AutoBridge, exécution de plan, accès X09, modification IPOS ou de la bibliothèque de Claude, installation, push ou fusion.

## Diff livré

Le fichier local `dist/WORKING-AAVP-C15-C16-01.patch` contient le diff Git complet, rapport inclus. Le répertoire `dist` est ignoré par le dépôt. Il contient également les deux JSON reproduits plus haut. La commande de régénération, depuis la racine du dépôt à la révision documentaire, est la suivante.

```powershell
git diff --binary --full-index --no-ext-diff --no-color --output=implementation/AutoBridge-Intelligence/dist/WORKING-AAVP-C15-C16-01.patch 6484ca5f4c0ec7cee84b2678e63690de9afbda17 HEAD -- implementation/AutoBridge-Intelligence
```

| Fichier sous `implementation/AutoBridge-Intelligence` | Ajouts | Retraits | Rôle |
| --- | ---: | ---: | --- |
| `src/ab_intelligence/core/working_manager.py` | 218 | 80 | Gel, recontrôle, blocage et lecture historique |
| `src/ab_intelligence/core/capability_index.py` | 65 | 16 | Copies, empreintes, états cohérents et liaison |
| `src/ab_intelligence/agents/aavp_agent.py` | 59 | 4 | Deux voies distinctes et validateur commun |
| `src/ab_intelligence/bootstrap.py` | 1 | 1 | Instance Working partagée |
| `src/ab_intelligence/manifests/aavp.contract.json` | 55 | 3 | Capacité et rapport historiques |
| `tests/test_working_aavp_c15_c16.py` | 544 | 0 | 31 essais isolés |
| `docs/WORKING-AAVP-C15-C16-01.md` | Nouveau | 0 | Présent rapport |
