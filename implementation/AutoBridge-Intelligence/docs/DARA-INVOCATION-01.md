# DARA-INVOCATION-01 — Frontière commune CLI et Coordinator

[Mandat GPT2 1.1](https://app.notion.com/p/43882c44f6f681f6baf5e5fe77bc12d8) · 16 décembre 2026 · PROPOSAL — NOT APPROVED

## Base

Copie Git indépendante, propre avant intervention, branche locale DARA-INVOCATION-01. Parent exact de la [fusion O2 nº 6](https://github.com/specialeclaudeia-beep/AutoBridge/commit/c414ef945746fec730022dae35d02782c096e982) utilisé pour cette livraison, `c414ef945746fec730022dae35d02782c096e982`, arbre `cb45354b16a73baa774679d1203b87ec4113b3d3`. L'objet de fusion a été récupéré par son SHA depuis le dépôt local qui le contenait. Aucun changement de la branche IPOS, aucun prototype appliqué. Référence de 271 tests.

## Diagnostic et décision

Le Coordinator consultait le registre puis appelait le gestionnaire sans décision préalable. La CLI construisait le coordinateur avant de décoder stdin, ce qui pouvait lancer le scan du catalogue et la reprise DES. Sur la base, un registre factice acceptant tout a confirmé le passage des deux routes protégées et d'une route inventée. Ce témoin mesure l'absence de filtre avant le registre. Il ne démontre aucune exécution réelle.

`core/invocation.py` définit deux ensembles immuables de couples exacts. L'absence de correspondance entraîne un refus, y compris pour un nouvel agent enregistré. Aucun nettoyage de casse ou d'espaces, aucune recherche par activation, aucun paramètre de confiance. Les valeurs métier ne participent pas à la décision. `core/coordinator.py` contrôle les valeurs locales qu'il utilise ensuite avant `registry.get`. `cli.py` décode et contrôle avant `create_coordinator`. Toute requête permise par la CLI repasse par la politique du Coordinator.

## Matrice exhaustive des routes examinées

Chaque action séparée par une virgule constitue un couple exact avec l'agent de la ligne. Inventaire de bootstrap, des gestionnaires, des liaisons du Capability Index et des manifestes.

| Agent | Actions | Décision et justification |
|---|---|---|
| system | info, list_agents | Consultation des informations système et des actions déclarées |
| catalog | index_status, list_components, search_capabilities, get_component_details, resolve_activation, export_public_catalogue | Consultation du catalogue et de ses métadonnées |
| ipos | supported_intents, analyze_request | Consultation et proposition de plan |
| ipos | create_working | Création interne du plan et de son événement |
| working | list_workings, get_working | Consultation pouvant reprendre la livraison DES |
| working | get_schedule | Calendrier pouvant mettre à jour la résolution, la révision et DES |
| working | pause_working, resume_working, cancel_working | Mutations internes de l'état Working |
| aavp | validate_contract, validate_historical_contract | Contrôle de structure courant ou historique sans accès à une cible métier |
| files | search | DENY_AUTHORIZATION_REQUIRED, recherche dans un répertoire |
| aavp | verify_file | DENY_AUTHORIZATION_REQUIRED, lecture et contrôle d'un fichier |
| Tout autre couple | Toute action | DENY_UNKNOWN_ROUTE |

19 couples permis, deux protégés. Les activations `files.search` et `search_files` pointent vers la capacité liée à files/search. Les activations `aavp.file_integrity` et `verify_file_integrity` désignent la capacité liée à aavp/verify_file. Les agents n'exposent pas de deuxième action équivalente. Employés directement comme actions, ces noms ne figurent pas dans la liste et sont refusés comme inconnus. La résolution d'une activation par le catalogue n'appelle pas la capacité.

## Format et effets

La racine JSON accepte uniquement agent et action textuels obligatoires, et input objet facultatif, vide par défaut. Les clés supplémentaires ou dupliquées, y compris les doublons imbriqués, les constantes non JSON, les types incorrects et le JSON illisible sont refusés avant bootstrap. Une déclaration approved à la racine est une erreur de format. Dans input, elle ne change pas la décision. Les refus rendent ok=false, result=null et un code fixe, sans recopier une route inconnue ni les données. Le code CLI vaut 2 pour le format et 1 pour la route. Les erreurs des agents permis restent sous leur contrat existant.

## Mesures

Journaux 01 et 03 et assertions de tests/test_invocation_01.py. Compteurs par requête dans l'ordre création du coordinateur CLI / consultation du registre / appel du gestionnaire demandé. En direct, le coordinateur existe déjà. Le champ exit des lignes directes du script est un zéro conventionnel. Les décisions de routage utilisent des agents factices. Pour les témoins métier le coordinateur temporaire est réel, la fabrique CLI instrumentée renvoie cette instance.

| Entrée et scénario | Décision | Appels avant | Appels après | Effets observés après |
|---|---|---|---|---|
| Direct files/search | Refus protégé | 0/1/1 | 0/0/0 | Aucun accès cible |
| stdin files/search | Refus protégé | 1/1/1 | 0/0/0 | Sortie 1 |
| Direct aavp/verify_file | Refus protégé | 0/1/1 | 0/0/0 | Aucun accès cible |
| stdin aavp/verify_file | Refus protégé | 1/1/1 | 0/0/0 | Sortie 1 |
| Direct new/action | Inconnue | 0/1/1 | 0/0/0 | Aucun appel |
| stdin new/action | Inconnue | 1/1/1 | 0/0/0 | Sortie 1 |
| stdin format invalide | INVALID_REQUEST | Non mesuré | 0/0/0 | Sortie 2, aucune transmission |
| Direct ipos/supported_intents | Permise | 0/1/1 | 0/1/1 | Témoin factice |
| stdin ipos/supported_intents | Permise | 1/1/1 | 1/1/1 | Sortie 0 |
| Direct, chacun des 19 couples permis | Permise | Hors sonde initiale sauf témoin | 0/1/1 | Routage seul |
| stdin, chacun des 19 couples permis | Permise | Hors sonde initiale sauf témoin | 1/1/1 | Routage seul |

Des espions sur Path.open, resolve et rglob complètent les compteurs de routage. Sur refus de format, de route inconnue et de route protégée, le témoin CLI vérifie aussi zéro création d'index, scan inbox et récupération DES, et le dossier temporaire reste vide. Les paramètres invalides d'une route permise sont examinés par son agent, avec un appel observé pour IPOS, Working et la validation historique. Un refus de route ne prouve aucune validation métier.

## Séparation IPOS et invocation, complément 1.1

Chaque ligne est exercée une fois en direct et une fois par stdin. Chaque demande atteint le registre et IPOS une fois, avec zéro appel à FilesAgent.handle et AAVPAgent.verify_file. La CLI appelle la fabrique une fois par demande permise.

| Texte fictif | analyze_request | create_working | Appels protégés |
|---|---|---|---|
| Recherche le fichier rapport.pdf dans C:\Demo | PLAN_ONLY × 2 | 2 Working temporaires | 0 |
| Do not search for report.pdf in C:\Demo | PLAN_ONLY × 2 | 2 Working temporaires | 0 |
| N'installe pas Python 3.2 dans C:\Demo | PLAN_ONLY × 2 | 2 Working temporaires | 0 |

Les douze réponses contiennent un plan PLAN_ONLY avec execution_started=false. Six fichiers Working temporaires sont constatés. Aucun nombre de tâches n'est exigé pour les interdictions. Après chaque réponse, les deux routes protégées sont retestées par les deux entrées avec le texte, le plan, le Working éventuel et des déclarations client. Les 48 demandes ainsi construites sont refusées avant le registre. Les variantes à paramètres ordinaires, approved, trusted, autorisation, READY_FOR_REVIEW, PASSED, référence Working, variables d'environnement fictives et un véritable verdict structurel PASSED sur données fictives restent refusées. Ces tests portent sur les deux entrées contrôlées sans présumer la qualité linguistique d'IPOS.

## Tests Windows et écarts

CPython 3.15.2, dossiers temporaires, réseau interdit par audit des appels socket Python sauf lecture locale du nom d'hôte. Agents protégés factices pour les sondes d'invocation. Les tests unitaires directs existants utilisent leurs propres fichiers fictifs. Aucun lancement externe par les sondes.

- 02, base originale 271/271.
- 09, premier passage brut après introduction de la politique, cinq échecs répartis sur trois tests. Le succès AAVP par dispatch et le message Agent inconnu étaient incompatibles avec les deux refus imposés. Trois sous-cas E1 perdaient aussi les noms de route et le préfixe ValueError.
- 04, référence adaptée 271/271. Dans tests/test_aavp.py le passage via dispatch exige le refus, la vérification directe conserve PASSED et le contrôle des octets. Dans tests/test_core.py le diagnostic inconnu devient DENY_UNKNOWN_ROUTE. Le test files incomplet distingue désormais le refus et la validation directe de root. Les trois sous-cas E1 repassent sans changement de leur test grâce à la conservation du diagnostic pour une route permise connue avec input non objet en direct.
- 05, 13 nouveaux tests sur les deux entrées, les compteurs, les témoins de consultation et les effets internes. Total final de 284 tests distincts.
- 06 à 08, reconstruction et résultats séparés des deux suites sur la copie reconstruite. Le manifeste donne les identifiants Git et les empreintes après commit.

## Contre-vérification

Dans une copie propre de la fusion indiquée, extraire le ZIP hors dépôt. Vérifier SHA256SUMS et le parent. Depuis la racine, appliquer le patch puis comparer l'arbre au manifeste. Pour le témoin avant, lancer la sonde et la référence dans le répertoire projet du parent intact.

```powershell
$lot = (Resolve-Path '..\Claude-INVOCATION-01').Path
git rev-parse HEAD 'HEAD^{tree}'
git status --porcelain
git apply --check "$lot/DARA-INVOCATION-01.patch"
if ($LASTEXITCODE) { exit 1 }
git apply --index "$lot/DARA-INVOCATION-01.patch"
if ($LASTEXITCODE) { exit 1 }
git write-tree
Set-Location implementation/AutoBridge-Intelligence
python -I -S -B -X utf8 "$lot/tests_isoles.py" ref
if ($LASTEXITCODE) { exit 1 }
python -I -S -B -X utf8 "$lot/tests_isoles.py" new
if ($LASTEXITCODE) { exit 1 }
python -I -S -B -X utf8 "$lot/sonde.py"
```

## Limites et NON_EXECUTED

La barrière couvre dispatch et le mode JSON stdin de la CLI. Les appels Python directs aux agents, au registre et aux fonctions internes restent possibles. Le processus et son registre sont supposés fiables. La consultation interactive conserve l'affichage du statut via l'index. Une requête permise peut initialiser l'index, scanner l'inbox et récupérer DES avant la validation métier.

Les options --validate-manifests, --index-status/list/search/show/export, --index-register, --index-scan-inbox et --serve-catalog-stdio suivent le chemin administratif séparé, inchangé. L'administration peut lire et modifier le catalogue. Le protocole catalog_stdio filtre lui-même les six consultations et appelle directement CatalogAgent. Ces chemins ont été examinés statiquement. Aucune commande administrative réelle lancée.

Aucun changement IPOS, AUTH, DEM, catalogue ou O2-N1. Aucun mécanisme d'approbation positive. NON_EXECUTED pour ce lot par Codex — Linux, autres versions de Python, campagne indépendante de Claude, essais de bout en bout avec exécutable externe ou cible réelle, audit réseau système. Aucun lancement du moteur AutoBridge, aucune tâche réelle, aucun push et aucune fusion.
