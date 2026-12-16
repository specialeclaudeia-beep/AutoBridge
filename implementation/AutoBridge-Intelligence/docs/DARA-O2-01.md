# DARA-O2-01 — Cohérence du contenu des tâches avant DEM

16 décembre 2026 · Branche locale `DARA-O2-01` · PROPOSAL — NOT APPROVED

## Résultat

Les divergences reproduites sur le commit de fusion sont isolées à la lecture. Une tâche de vérification convertie en exécution ne rejoint plus les candidates du calendrier dans la sonde. Les événements du plan divergent restent en attente et AAVP répond `INCONCLUSIVE`. Les 243 tests de référence inchangés et les 28 nouveaux tests passent sous Windows.

Le [mandat GPT2](https://app.notion.com/p/43882c44f6f6814eb253d78204767dfc), les [cinq groupes O2](https://app.notion.com/p/43882c44f6f681169122d9b4bbac70e9) et le [rapport de Claude, section 6](https://app.notion.com/p/43882c44f6f6813ead16c425e3754c31) ont guidé les essais.

## Base contrôlée

- [Fusion GitHub nº 5](https://github.com/specialeclaudeia-beep/AutoBridge/commit/5b9302b284409eedbef9ea4a55abbf0924c95768) sur `DARA-INTEGRATION-TEST-2026-12`, parent imposé `5b9302b284409eedbef9ea4a55abbf0924c95768`.
- Arbre de départ `9f89716a6008c5bfcd8895737653eed0b066f201`.
- Parents de la fusion `6484ca5f4c0ec7cee84b2678e63690de9afbda17` et `3130664f85fb0fca8ea59d6e974153ff83c5e394`.
- Commit confirmé sur GitHub puis récupéré par son SHA depuis les objets Git déjà disponibles localement. Copie indépendante et propre au départ. Le commit local F04-02 ne figure pas comme parent du correctif.
- Le manifeste externe identifie le commit livré, son arbre, le parent et les empreintes après création du commit.

## Reproduction avant et après

La sonde utilise le constructeur IPOS de recherche sur des paramètres fictifs. L'événement de création reste initialement en attente grâce à un transport simulé. Chaque cas est relu par deux coordinateurs successifs. Le résultat historique fictif porte sur T01, y compris lorsque V01 seule est altérée. Les valeurs sont identiques aux deux démarrages de chaque cas. Le nombre d'événements est le total du journal après consultation du calendrier.

| Cas | Fusion avant correction | Correctif O2 |
|---|---|---|
| Témoin sain | Prêt, T01 seule, PASSED, 1 événement | Identique |
| Dossier de T01 modifié | Prêt, T01, PASSED, 1 événement | UNAVAILABLE, champ inputs, INCONCLUSIVE, 0 événement |
| Priorité de T01 modifiée | Prêt, T01, PASSED, 1 événement | UNAVAILABLE, champ priority, INCONCLUSIVE, 0 événement |
| V01 transformée en EXECUTION sans dépendance, cible ni barrière | Prêt, T01 et V01 en parallèle, PASSED, 2 événements | UNAVAILABLE, champ type, INCONCLUSIVE, 0 événement |
| Activation de T01 remplacée | REVISION_REQUIRED, aucune candidate, INCONCLUSIVE, 2 événements | UNAVAILABLE, champ required_activation, TARGET_UNPROVEN dans le détail, INCONCLUSIVE, 0 événement |

Les quatre fichiers divergents étaient réécrits avant correction. Après correction, les lectures et redémarrages les laissent identiques octet pour octet et le calendrier est refusé. Voir les journaux 01 et 03 du ZIP. Le témoin sain est normalement réécrit lors de l'acquittement de sa file.

## Analyse des formats et décisions

`PlanBuilder._task` fournit les entrées, la liste des dépendances, la priorité et l'activation. IPOS omet les champs optionnels sans cible ou barrière. `WorkingManager._validate_plan` vérifie la structure et copie les tâches. `create_from_plan` conserve le plan dans `plan_snapshot` et enrichit séparément `tasks`. La comparaison antérieure vérifiait les identifiants et les vagues. Elle acceptait donc deux tâches différentes qui restaient chacune structurellement valides.

La lecture de l'ancien Working de `6484ca5` et du code de fusion confirme les valeurs vides utilisées à la validation et au calcul des vagues. La copie persistée peut omettre des champs. Aucune migration n'a été ajoutée.

| Groupe | Contrôle retenu |
|---|---|
| O2-01 | Comparaison des entrées à toute profondeur par parcours itératif. Types JSON stricts, y compris booléen, entier et flottant. Clés des objets dans un ordre quelconque. Ordre et longueur des listes conservés. Une clé présente avec null diffère d'une clé absente. |
| O2-02 | Comparaison de `depends_on` comme ensemble une fois les doublons, auto-références et dépendances inconnues rejetés dans chaque représentation. Les vagues restent contrôlées par D1. |
| O2-03 | Égalité de `type`, `target_task` et `gate`. Une autre cible pourtant présente parmi les dépendances, une barrière affaiblie ou une conversion de V01 provoquent l'isolement. |
| O2-04 | Égalité de `priority` et `required_activation`. Un changement d'activation dans le fichier diffère d'une évolution du catalogue à activation constante. |
| O2-05 | Rapprochement par `task_id`, sans imposer l'ordre des tâches. Pas de comparaison globale des objets enrichis. Les états, la résolution, les composants et les métadonnées de gel continuent de relever des contrôles existants. |

Pour `inputs` et `depends_on`, l'absence correspond respectivement aux valeurs par défaut `{}` et `[]`. Le null explicite est rejeté par D1. Pour `gate` et `target_task`, la comparaison exige la même présence. Un null accepté des deux côtés par la structure reste admis, mais l'ajouter d'un seul côté est une divergence. Une vérification exige toujours une cible valide. Les champs obligatoires restent obligatoires.

## Isolement et diagnostics

Le nouveau contrôle se trouve dans `_validate_working_structure`, après la validation individuelle et la correspondance des identifiants. Il précède toute résolution lors des accès Working, la récupération DES et les transitions. Les divergences entre tâches valides utilisent `WorkingStructureError` avec le motif `TASK_CONTENT_MISMATCH`. Le premier champ divergent et l'identifiant de tâche sont indiqués avec le Working. Le détail n'inclut ni les valeurs comparées ni les clés internes des entrées. Les erreurs structurelles conservent leur classement D1. Les dépendances inconnues ne sont plus énumérées dans le message.

La liste complète et le filtre `UNAVAILABLE` exposent le diagnostic. Les filtres des plans prêts et en révision excluent le plan divergent. Les demandes directes de lecture, calendrier, pause, reprise et annulation échouent sans résultat. La vérification historique du plan passe par la même lecture. Une demande bien formée reste `ok=true` avec `INCONCLUSIVE` si la preuve du plan est inaccessible.

Les tests d'isolement placent le plan divergent entre deux voisins sains ayant chacun trois événements en attente. Le premier démarrage récupère six événements, le second zéro. Les tests comparent séquences, identifiants et contenus des événements, vérifient l'absence du journal central, les octets et l'horodatage du fichier central. Après restauration contrôlée par le test, trois événements du plan central sont récupérés puis zéro. Les historiques sains et restaurés restent PASSED. Aucun code de réparation automatique.

Un journal seul contenant une ligne invalide produit `INVALID_JOURNAL_LINE` et la preuve historique intacte reste exploitable. Dans le même essai, la divergence d'une tâche fait prévaloir O2 et rend le verdict INCONCLUSIVE. Restaurer uniquement le fichier Working rétablit le diagnostic du journal et le verdict PASSED. Les deux fichiers sont conservés.

Le gel tardif d'une tâche en attente reste possible. Une évolution de version du catalogue garde `REVISION_REQUIRED` avec `VERSION_CHANGED`. Les témoins de preuve ancienne et moderne conservent respectivement `LEGACY_UNPROVEN` et `TARGET_UNPROVEN`.

## Essais et traces

Windows, CPython 3.15.2, répertoires temporaires, données fictives. Les deux suites sont lancées séparément.

| Campagne | Résultat | Journal |
|---|---|---|
| Référence sur la fusion | 243/243 | 02 |
| Référence après correction, mêmes attentes | 243/243 | 04 |
| Nouveaux tests O2 finaux | 28/28 | 05 |
| Reconstruction depuis la fusion et réexécution des deux suites | Contrôles consignés séparément dans le ZIP | 06, 07 et 08 |

Le journal 09 conserve le premier passage des nouveaux essais, avec 25 réussites sur 26. Mon nouveau témoin attendait le motif générique TARGET_CHANGED pour un changement de version. La table `_TARGET_FIELDS` et le test C-15 existant confirment VERSION_CHANGED. J'ai corrigé cette seule attente nouvelle puis ajouté les cas de substitution avant résolution et de longueurs et types imbriqués. Aucun test de référence modifié ou retiré.

## Contre-vérification proposée à Claude

Extraire le ZIP hors dépôt. Vérifier son empreinte externe et les entrées de `SHA256SUMS`. Depuis une copie isolée propre du commit de fusion, adapter le chemin du dossier extrait. Pour les preuves avant correction, exécuter `tests_isoles.py ref` et `sonde.py` dans le répertoire projet avant application du patch.

```powershell
$lot = (Resolve-Path '..\Claude-O2-01').Path
git rev-parse HEAD 'HEAD^{tree}'
git status --porcelain
git apply --check "$lot/DARA-O2-01.patch"
if ($LASTEXITCODE) { exit 1 }
git apply --index "$lot/DARA-O2-01.patch"
if ($LASTEXITCODE) { exit 1 }
git write-tree
Set-Location implementation/AutoBridge-Intelligence
python -I -S -B -X utf8 "$lot/tests_isoles.py" ref
if ($LASTEXITCODE) { exit 1 }
python -I -S -B -X utf8 "$lot/tests_isoles.py" new
if ($LASTEXITCODE) { exit 1 }
python -I -S -B -X utf8 "$lot/sonde.py"
```

Comparer l'arbre reconstruit au manifeste. Le patch reproduit l'arbre sans créer le commit. Les identifiants et horodatages des essais varient.

## Diff et limites

Seuls `src/ab_intelligence/core/working_manager.py`, `tests/test_o2_01.py` et `docs/DARA-O2-01.md` sont concernés dans `implementation/AutoBridge-Intelligence`. Le ZIP contient le diff complet depuis la fusion.

- Le contrôle établit la cohérence de deux copies. Une modification identique des deux reste indétectable par ce contrôle, comme le démontre un témoin. Il ne certifie ni l'origine, ni l'avancement, ni les permissions ou autorisations. Il ne valide pas la signification métier des entrées.
- Les redémarrages recréent le coordinateur dans le même processus avec relecture du disque. L'audit Python refuse les opérations socket sauf consultation locale du nom d'hôte. Il ne constitue pas un audit réseau de Windows.
- NON_EXECUTED par Codex pour ce lot — Linux, autres versions de Python, essais multiprocessus concurrents, panne physique et campagne indépendante de Claude.
- DEM, AUTH, O3, C-11, N-a à N-c et S11/S12 exclus. Aucun moteur AutoBridge lancé, aucune tâche réelle, aucune installation, aucun push et aucune fusion.
