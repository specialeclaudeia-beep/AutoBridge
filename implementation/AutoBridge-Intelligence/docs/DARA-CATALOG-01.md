# DARA-CATALOG-01 — Disponibilité et intégrité du catalogue

[Mandat GPT2](https://app.notion.com/p/43882c44f6f6811f9b53f65b2dde4e66) · PROPOSAL — NOT APPROVED

## Base et périmètre

Copie Git indépendante, initialement propre, branche locale DARA-CATALOG-01. Fusion O2 [c414ef945746fec730022dae35d02782c096e982](https://github.com/specialeclaudeia-beep/AutoBridge/commit/c414ef945746fec730022dae35d02782c096e982), arbre `cb45354b16a73baa774679d1203b87ec4113b3d3`. Seul l'objet de fusion et son historique ont été récupérés par SHA depuis les objets Git locaux. Aucun état de travail IPOS ou INVOCATION repris. Empreinte du prototype vérifiée, `aacb36e3963745a289030beb55b4533d1acc8e52dc6c627f9283b3e971a13c48`. Seule la partie catalogue a servi de référence. Aucun patch appliqué à la copie de développement.

Quatre fichiers sous implementation/AutoBridge-Intelligence. Le calcul et la publication sont dans `src/ab_intelligence/core/capability_index.py`, les messages opérateur dans `src/ab_intelligence/bootstrap.py`, les nouveaux tests dans `tests/test_catalog_01.py` et le rapport dans `docs/DARA-CATALOG-01.md`. Parent, commit, arbre final et empreintes sont dans le manifeste externe produit après commit.

## Reproduction et observations

Sondes indépendantes en stockage temporaire, sorties complètes dans les journaux 01 et 03 du ZIP. Les liaisons sont des métadonnées et aucune action de composant n'est déclenchée.

| Scénario | Fusion O2 | Correctif |
|---|---|---|
| C-08, dépendance READY | Dépendant READY | READY |
| C-08, dépendance DISABLED, OFFLINE ou BLOCKED | Dépendant READY dans les trois cas | BLOCKED dans les trois cas |
| C-08, dépendance BUSY puis READY | READY puis READY | READY puis READY |
| C-10, externe prenant files.search avant synchronisation | Résolution vers pasa.demo_vision, 3 intégrés enregistrés | Résolution vers aaap.files, 4 intégrés, conflit activation_name signalé |
| C-11, inventaire complet vide puis réouverture de l'index | files.search toujours READY | BLOCKED, quatre retraits signalés |

## C-08 — Calcul des dépendances

L'ancien contrôle ne cherchait que les identifiants absents. Une propagation topologique itérative part maintenant des composants admissibles sans dépendances. Chaque dépendance satisfaite décrémente le nombre restant chez ses consommateurs. Une dépendance absente, indisponible ou retirée ne libère jamais ses consommateurs. Un cycle et ses consommateurs restent bloqués. Le calcul visite chaque sommet et chaque arête au plus une fois par phase, en O(V + E) en temps et espace. Le résultat est partagé par les consultations et invalidé à la publication et à la synchronisation. Cette complexité concerne le calcul de disponibilité, pas les comparaisons de conflits à l'inscription.

L'état propre persiste séparément de l'état effectif. Un composant READY bloqué uniquement par sa chaîne retrouve sa disponibilité lorsque celle-ci est rétablie. Le statut BUSY reste temporaire et ne bloque pas à lui seul un dépendant. Une dépendance manquante derrière un composant BUSY continue à bloquer la chaîne.

Une fiche documentaire externe NOT_BOUND sans autre empêchement reste VALIDATED et peut satisfaire une dépendance documentaire. Elle ne devient pas READY. Une fiche intégrée retirée porte un marqueur persistant withdrawn et perd sa liaison. Son état propre NOT_BOUND et son état effectif BLOCKED empêchent toute confusion avec la fiche externe documentaire.

Tests de chaîne sur trois niveaux, dépendance absente, cycle réparé, consommateur du cycle, voisin sain et graphe partagé de 51 composants en 25 niveaux doubles. Vérification des vues interne et publique, du filtre des disponibles, de la recherche, de l'export, du résumé, de la résolution d'activation et des cibles Working, y compris après relecture du disque.

## C-10 — Réservation et publication

Les conflits sont comparés dans leurs espaces respectifs, component_id, capability_id et activation_name, alias compris. La réservation s'applique lors de la synchronisation et aux inscriptions suivantes. Une fiche externe antérieure conflictuelle est écartée en entier de la table active. Le fichier source reste à sa place. Une fiche intégrée est reconstruite depuis sa propre définition validée et la liaison locale, même si les empreintes des deux définitions coïncident. Une inscription externe ultérieure ne peut pas remplacer un intégré, même avec replace=True. Les externes sans conflit restent présents. Deux intégrés incompatibles font échouer la synchronisation avec BUILTIN_CONFLICT.

L'inventaire travaille sous verrou sur une copie de la table. Les fiches existantes sont remplacées sans mutation en place. Chaque manifeste et sa liaison sont validés avant retrait dans cette copie. L'ensemble des décisions précède la publication. Le fichier temporaire est écrit, vidé et synchronisé avant os.replace. L'index et sa révision en mémoire ne sont remplacés qu'après succès. Une synchronisation inchangée n'incrémente pas la révision.

Les tests couvrent les deux ordres d'arrivée, les trois catégories de collision, une empreinte identique, les scans répétés, les redémarrages et les octets du fichier externe. Un rejet de liaison précoce ou après préparation d'une autre éviction conserve la table précédente. Un échec injecté dans os.replace conserve les octets de l'index, l'externe, la révision et les vues du témoin. Une nouvelle tentative valide réussit. Un autre test contrôle l'échec d'écriture d'un état opérationnel.

## C-11 — Retrait et échec d'inventaire

Un inventaire complet peut être vide. Toute fiche intégrée absente est conservée à titre descriptif, sans liaison, avec withdrawn=true. Le retrait survit à la réouverture. Une seconde synchronisation identique ne réécrit pas le fichier. Le retour valide réinstalle la liaison et débloque la chaîne. Les métadonnées et le contrat descriptif peuvent rester consultables.

Un inventaire incomplet ou invalide interrompt le bootstrap avec une erreur explicite. Le dernier index publié est conservé sans retrait fictif. Par précaution, l'instance qui a constaté l'échec bloque provisoirement la disponibilité des intégrés et de leurs dépendants jusqu'à une synchronisation réussie. Cette réserve en mémoire est distincte de l'état propre persistant. Une lecture brute dans une nouvelle instance retrouve le dernier inventaire publié, sans connaître l'échec précédent. Le démarrage normal impose donc la synchronisation avant utilisation.

Les essais distinguent absence, JSON invalide, UTF-8 invalide, identifiant JSON dupliqué, fiche invalide, refus de lecture et itération interrompue. Le témoin opérateur capture stderr et stdout. Les conflits, retraits, rejets d'inbox et erreurs d'inventaire sont visibles sur stderr sans chemin temporaire, nom du fichier privé ni contenu de la fiche du test. Le bootstrap testé n'émet rien sur stdout.

## Campagnes et contre-vérification

Windows, CPython 3.15.2, dossiers temporaires, réseau interdit par audit des appels socket Python sauf lecture locale du nom d'hôte. Les 271 tests de référence passent avant et après sans modification. Les 22 nouveaux tests passent séparément, soit 293 réussites distinctes après correction. Les journaux 02 et 04 consignent la référence avant et après. Le journal 05 contient les 22 tests ciblés. Les journaux 06 à 08 consignent la reconstruction et les deux suites rejouées sur l'arbre reconstruit.

Extraire le ZIP hors dépôt, vérifier son empreinte et SHA256SUMS. Dans une copie propre de la fusion, contrôler HEAD et son arbre. Avant application, lancer sonde.py et tests_isoles.py ref depuis le répertoire projet pour reproduire le témoin. Depuis la racine, adapter le chemin du lot puis comparer git write-tree à l'arbre du manifeste.

```powershell
$lot = (Resolve-Path '..\Claude-CATALOG-01').Path
git rev-parse HEAD 'HEAD^{tree}'
git status --porcelain
git apply --check "$lot/DARA-CATALOG-01.patch"
if ($LASTEXITCODE) { exit 1 }
git apply --index "$lot/DARA-CATALOG-01.patch"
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

- READY décrit la disponibilité du catalogue. Il ne vaut jamais permission d'invocation. Le code Python fournissant source et runtime_binding reste supposé de confiance. Aucune signature de provenance ajoutée.
- La publication concerne un fichier et un verrou d'instance. Aucune garantie de transaction générale, de concurrence interprocessus ou de résistance à une coupure matérielle. Les fichiers d'inbox sont traités individuellement après la synchronisation.
- NON_EXECUTED par Codex pour ce lot — Linux, autres versions de Python, panne physique, écritures concurrentes, campagne indépendante de Claude, audit réseau du système. Les redémarrages des témoins rouvrent l'index dans le processus.
- Aucun changement IPOS, INVOCATION, CLI, Coordinator, Working, O2-N1, DEM ou AUTH. Aucun moteur AutoBridge lancé, aucune tâche réelle, aucune installation, aucun push et aucune fusion.
