# DARA · Working et AAVP · C15-C16-02

16 décembre 2026 · Correctif complémentaire local · Windows x64, CPython 3.15.2

**Les 193 tests isolés ont réussi après le complément D1.** Une demande historique invalide échoue avant la recherche de preuve. La liste isole les plans dont la structure est inutilisable. Un ancien plan sans preuve exige une recréation, même si sa dernière tâche était marquée `UNRESOLVED`.

## Références de livraison

- Branche et worktree conservés, `DARA-WORKING-AAVP-C15-C16-01` et `AutoBridge-DARA-C15-C16`.
- Parent imposé et vérifié, `8340802370a711881757e091bd63d1b2186a9456`. Arbre du parent `cd728fc0d5833fde1ed83b3ce4583adac82d52ff`, conforme à la valeur de Claude.
- Base du patch cumulatif, `6484ca5f4c0ec7cee84b2678e63690de9afbda17`.
- [Rapport indépendant de Claude](https://app.notion.com/p/43782c44f6f6814584d9f736925eb00f) et [décision finale de GPT2](https://app.notion.com/p/43782c44f6f6817c95acf5ec397d4647), consultés avant modification. Les sections 11 et 12 du rapport indépendant et le dernier arbitrage D1 ont été intégrés au même commit avant livraison. Les verdicts bruts de Claude restent inchangés.
- Le [rapport initial](WORKING-AAVP-C15-C16-01.md) décrit le parent. Pour les demandes mal formées et le motif des anciens plans, les décisions ci-dessous remplacent les attentes initiales.
- L'unique commit complémentaire contient ce rapport. Son identifiant et celui de son arbre sont consignés après création dans `dist/WORKING-AAVP-C15-C16-02.sha256`, avec les empreintes des livrables. On peut les relire par `git log -1 --format="%H %T %P" -- docs/WORKING-AAVP-C15-C16-02.md` depuis le répertoire du projet.

## Reproduction et correction

Les sondes ont utilisé des Workings temporaires sur le parent avant toute modification des sources. Les colonnes décrivent les observations effectuées via le coordinateur pour E1 et D1 et via le planning pour E2.

| Cas | Parent 8340802 | Complément |
| --- | --- | --- |
| E1 · révisions `true`, `1.0`, `"1"`, `null`, `0` | `ok=true`, INCONCLUSIVE | `ok=false`, ValueError, résultat nul |
| E1 · entier 2 inconnu | `ok=true`, INCONCLUSIVE | Identique |
| D1 · `required_activation` absent | Échec de la liste, KeyError | Plan sain visible, plan endommagé indisponible |
| D1 · activation de type liste, tâche texte ou `tasks=null` | Échec de la liste, TypeError dans chacun des trois cas | Même isolation des trois cas |
| E2 · ancienne tâche seule, sans gel, marquée UNRESOLVED | REVISION_REQUIRED, TARGET_UNPROVEN | REVISION_REQUIRED, LEGACY_UNPROVEN |

### E1 · Frontière de validation

La méthode `validate_historical_contract` contrôle les six champs avant toute consultation de Working. Elle exige les quatre identifiants textuels non blancs, `plan_revision` de type entier strictement positif et `result` objet JSON représentable pour l'empreinte canonique. Elle refuse tout champ supplémentaire. Les espaces ne sont examinés que pour détecter les identifiants vides. Les valeurs sont comparées telles quelles. Le contrat courant reste inchangé.

| Situation | Réponse de `coordinator.dispatch` |
| --- | --- |
| Appel invalide | `ok=false`, `result=null`, `error` de validation ValueError |
| Appel valide et référence inconnue, incohérente ou preuve interne invalide | `ok=true`, `error=null`, `INCONCLUSIVE`, `HISTORICAL_CONTRACT_UNPROVEN`, zéro champ vérifié |
| Preuve établie, objet conforme ou non conforme | `ok=true` avec PASSED ou FAILED selon le contrat historique |

Le test des demandes mal formées couvre 55 variantes en sous-tests, dont dix révisions invalides et les six omissions de champs. Il contrôle l'enveloppe de réponse et l'absence de recherche de preuve. Ces variantes sont distinctes de la campagne indépendante de Claude. Les entrées bien formées comprennent aussi les quatre identifiants préfixés d'un espace, un mauvais couple tâche/capacité et une révision stockée booléenne.

### D1 · Liste des Workings

Le calcul de disponibilité accédait directement aux activations et le résumé comptait les tâches sans vérifier leur structure. La liste vérifie désormais les données nécessaires avant résolution, comptage et traitement de l'outbox. Elle intercepte uniquement l'exception WorkingStructureError dédiée aux défauts structurels du JSON décodé. Les erreurs générales de lecture ou d'index restent visibles.

Une ligne invalide conserve l'identifiant issu du nom de fichier et reçoit `status=UNAVAILABLE` et `reason=INVALID_WORKING_STRUCTURE`. Les compteurs et métadonnées non fiables sont nuls, les dates sont vides pour placer ces lignes après les plans datés. Le filtre `UNAVAILABLE` permet de les retrouver même si la limite de la liste générale est atteinte. Ce statut concerne la vue de liste et ne remplace aucun état enregistré.

Le test associe un plan sain au plan abîmé. Il compare deux listes successives, les filtres READY_FOR_REVIEW, UNAVAILABLE et REVISION_REQUIRED, la limite à une ligne, le nombre de résolutions et les octets du fichier avant et après. Des cas supplémentaires couvrent l'enveloppe et le tri. Le champ `detail` précise le diagnostic. Aucun recalcul des vagues ne sert à réparer le fichier.

### D1 · Complément sur les tâches vidées et les vagues

Les observations suivantes ont été faites sur le premier état de travail du complément, avant l'ajout du contrôle commun. Elles complètent les observations du parent sans les remplacer.

| Dommage sur un plan initialement non vide | Observation avant extension | Résultat après extension |
| --- | --- | --- |
| `tasks={}` | Liste déjà isolée, lecture READY_FOR_REVIEW, calendrier KeyError | UNAVAILABLE et diagnostic contrôlé |
| `tasks=[]` | Liste et lecture READY_FOR_REVIEW, calendrier KeyError | Même rejet |
| `tasks=[]` et `dependency_waves=[]` | Liste, lecture, calendrier et reprise READY_FOR_REVIEW | Rejet grâce aux identifiants encore présents dans l'instantané |
| Vague avec omission ou doublon | Faux READY_FOR_REVIEW | Rejet avant calcul |
| Identifiant additionnel inconnu dans les vagues | Lecture READY_FOR_REVIEW et calendrier KeyError | Rejet avant calcul |

La création et la lecture partagent le contrôle des objets de tâche. Chaque identifiant doit être textuel, non blanc, unique et de longueur maximale 64. Les ensembles d'identifiants de `tasks` et de `plan_snapshot.tasks` doivent coïncider. Les vagues sont des listes non vides qui couvrent chaque tâche une fois exactement. Une dépendance doit appartenir à une vague antérieure. Les identifiants peuvent être permutés sans imposer l'ordre du tableau de tâches aux vagues.

Un plan créé vide garde trois listes vides cohérentes. Les témoins conservent READY_FOR_REVIEW ou WAITING_FOR_INPUT selon les précisions attendues, y compris après rechargement, pause et reprise. Ce contrôle compare les identifiants. Il ne garantit pas la détection d'une réécriture coordonnée des trois listes et de leurs données.

La vérification s'effectue à la lecture avant le calcul des disponibilités, la construction du calendrier ou une transition. En cas d'incohérence, `get_working`, `get_schedule` et la reprise renvoient via le coordinateur `ok=false`, `result=null` et un diagnostic `WorkingStructureError`. Aucune tâche n'est proposée. Le fichier reste inchangé pendant ces essais. Une demande historique valide visant le plan incohérent reçoit INCONCLUSIVE. La reprise DES au démarrage consulte uniquement l'enveloppe et l'outbox, sans reconstruire de calendrier ni de preuve.

### E2 · Ancien format, preuve endommagée et attente explicite

| Situation | Interprétation et comportement |
| --- | --- |
| Absence de `plan_revision` et de tous les marqueurs modernes de gel | LEGACY_UNPROVEN, REVISION_REQUIRED. Le planning demande de recréer le plan et de solliciter un nouvel accord. |
| Format moderne identifiable, preuve invalide | TARGET_UNPROVEN, REVISION_REQUIRED. Aucune réattribution quand la capacité réapparaît. |
| Nouvelle tâche explicitement PENDING avec ses marqueurs valides | Attend la première résolution complète. Une lecture simple ne fige rien. Un recalcul ou une reprise effective peut figer la cible READY, sans accord implicite. |

Le format historique pouvait revenir à UNRESOLVED après disparition d'une cible. Le seul compteur `revision=1` ne prouve donc rien sur son passé. Le témoin à une seule tâche irrésolue reste bloqué après arrivée de la capacité, rechargement, pause et reprise. Le test du N15 mixte conserve séparément une tâche de vérification déjà résolue sans preuve. Aucun des deux plans ne reçoit de migration. La suppression de tous les marqueurs modernes rendrait le format impossible à distinguer d'un ancien fichier, avec blocage dans les deux cas.

## Essais Windows

| Groupe | Exécutés | Réussis | Échecs | Erreurs | Ignorés |
| --- | ---: | ---: | ---: | ---: | ---: |
| Sélection ciblée initiale E1, D1 et E2 | 10 | 10 | 0 | 0 | 0 |
| Contrôles supplémentaires D1 des sections 11 et 12 | 8 | 8 | 0 | 0 | 0 |
| Tests de référence antérieurs à C-15/C-16 | 147 | 147 | 0 | 0 | 0 |
| Fichier Working/AAVP complet, sélection ciblée comprise | 46 | 46 | 0 | 0 | 0 |
| **Total distinct** | **193** | **193** | **0** | **0** | **0** |

Le premier passage avant extension donnait 147 + 38 = 185 réussites. Les huit contrôles supplémentaires portent le fichier dédié à 46 méthodes contre 31 sur le parent. Les attentes contraires à E1 ont été remplacées. Les 10 essais ciblés regroupent 2 tests E1, 3 tests D1 et 5 tests E2. Les huit méthodes supplémentaires testent le dictionnaire et la liste vidés, le double vidage, les instantanés incohérents, les identifiants, les vagues, la reprise, les permutations et les plans vides légitimes. Les deux sélections sont comprises dans les 46, sans recompter les sous-tests.

La sonde de redémarrage du premier rapport a été rejouée avec trois interpréteurs successifs. Après V2, les deux tâches restent bloquées, le compteur reste à 2 lors de la seconde ouverture et les deux verdicts historiques V1 sont conservés.

```text
same           1 READY_FOR_REVIEW  ['T1', 'T2'] ['PASSED', 'FAILED'] ['PASSED', 'FAILED']
updated        2 REVISION_REQUIRED []           ['FAILED', 'PASSED'] ['PASSED', 'FAILED']
updated_again  2 REVISION_REQUIRED []           ['FAILED', 'PASSED'] ['PASSED', 'FAILED']
```

Les deux dernières colonnes donnent le contrôle courant puis le contrôle historique. Les tests de gel des permissions, absence de substitution, preuve altérée ou manquante, contrat historique sans composant, retour de V1 et reprise DES restent inclus.

### Rejouer les tests

Exécuter les commandes PowerShell suivantes depuis `implementation/AutoBridge-Intelligence`. Le stockage applicatif est temporaire, Python ignore les paquets du site et n'écrit pas de bytecode. Le contrôle d'audit refuse les événements Python `socket.*` sauf la lecture locale du nom d'hôte utilisée par les essais système. Il ne constitue pas un audit réseau de Windows.

**Sélections ciblées initiale et complémentaire, exécutées séparément**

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
    from test_working_aavp_c15_c16 import WorkingContractTests
    names = unittest.defaultTestLoader.getTestCaseNames(WorkingContractTests)
    for extra in (False, True):
        suite = unittest.TestSuite(WorkingContractTests(n) for n in names
            if n.startswith(("test_e1_", "test_d1_", "test_e2_"))
            and n.startswith("test_d1_extended_") == extra)
        result = unittest.TextTestRunner(verbosity=2).run(suite)
        if not result.wasSuccessful(): sys.exit(1)
'@ | python -I -B -S -X utf8 -
if ($LASTEXITCODE) { exit $LASTEXITCODE }
```

**Suite complète en deux groupes**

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

## Diff, remise et limites

Seuls les fichiers suivants changent par rapport au parent.

- `src/ab_intelligence/agents/aavp_agent.py` pour E1.
- `src/ab_intelligence/core/working_manager.py` pour D1 et E2.
- `tests/test_working_aavp_c15_c16.py` pour les attentes et contrôles complémentaires.
- `docs/WORKING-AAVP-C15-C16-02.md` pour ce rapport.

Le nouveau patch Git local `dist/WORKING-AAVP-C15-C16-02.patch` couvre les huit fichiers modifiés depuis la base initiale, y compris les deux rapports. Le précédent patch reste distinct, avec l'empreinte SHA-256 `4244ca585b2b6961f4bf09f0b42d0585470cd17c1883b5da95a5335f82181b14`. Ne pas empiler les deux patchs.

Pour Claude, partir d'une copie isolée de `6484ca5f4c0ec7cee84b2678e63690de9afbda17`. Contrôler le nouveau fichier avec `git apply --check` puis l'appliquer à cette seule copie. Comparer les fichiers et l'arbre indiqué dans la fiche d'empreintes. Rejouer les deux groupes de tests, les 55 cas, les 6 contrôles et les 39 contrôles ciblés indépendants de Claude en conservant séparément le N15 mixte et l'ancien plan à une seule tâche. Pour E1, contrôler `ok`, `error` et `result` au lieu de vérifier uniquement l'absence de PASSED.

**F04 reste ouvert.** Une sonde séparée avec fichier vide reproduit l'échec du démarrage par WorkingError causée par JSONDecodeError. Ce constat est exclu des réussites. Les essais indépendants de Claude sous Linux n'ont pas été rejoués par Codex pour ce complément. Les écritures concurrentes entre processus restent hors essais. La validation historique porte toujours sur la structure, sans preuve de provenance du résultat ni protection contre une réécriture simultanée de la preuve et de ses empreintes.

C-08, C-10, C-11 et F04 restent hors correction. Aucun lancement du moteur AutoBridge, exécution réelle de plan, accès X09, changement d'IPOS ou de la bibliothèque de Claude, push ou fusion.
