# AutoBridge Intelligence

Infrastructure expérimentale indépendante du moteur AutoBridge. Elle accueillera le Capability Index, le IPOS, les Working, les AAAP, les PASA, les AAVP et les AI Agents.

**État : version 0.8.0 — le Capability Index, son protocole autonome, le prototype IPOS, les AAVP de vérification de fichiers et de contrats de résultats, ainsi que le Working Manager, sont disponibles.** Le IPOS reste déterministe. Les Workings persistent les plans, organisent les dépendances et signalent les tâches candidates au parallélisme, mais ne les exécutent pas. Aucun moteur AutoBridge ni modèle d'IA n'est requis.

## Principes

- AutoBridge reste inchangé : ce projet constitue une infrastructure séparée.
- `AAAP` désigne un programme automatisé sans IA intégrée.
- `PASA` désigne un programme automatisé intégrant une IA spécialisée.
- `AAVP` désigne un programme chargé de vérifier les résultats.
- `AI_AGENT` désigne un véritable agent d'intelligence artificielle.
- Chaque composant se présente avec un manifeste commun : identité, capacités, noms d'activation, entrées/sorties, permissions requises, dépendances et limitations.
- Les noms d'activation et les identifiants de capacités doivent être uniques dans tout l'index.
- Déclarer une permission ne l'accorde pas. Les permissions effectives ne sont pas gérées par cette version.
- Un manifeste décrit un composant ; il ne charge et n'exécute jamais de code.
- Les clients externes peuvent consulter le catalogue via l'agent `catalog` et le protocole local JSON Lines ; ils ne peuvent pas inscrire ou modifier des composants par cette interface.
- Un composant nouvellement découvert est `VALIDATED`, mais pas relié à un moteur d'exécution. Seules les associations d'exécution locales de confiance peuvent le rendre `READY`. `runtime_ready` indique qu'une liaison locale existe ; cela n'accorde aucune permission. L'autorisation reste obligatoire au moment de l'exécution.
- Les premiers programmes restent limités. Aucun PowerShell arbitraire, aucune suppression/déplacement de fichiers et aucune connexion à un compte ne sont activés.

## Prérequis

- Windows 10/11
- Python 3.10 ou plus récent
- Git (facultatif)

Le prototype utilise uniquement la bibliothèque standard de Python.

## Installation sur Windows

Ouvrir PowerShell dans le dossier du projet :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e .
```

Si `.venv` existe déjà, ne pas le recréer. Si PowerShell ne trouve pas `Activate.ps1`, vérifier que le dossier `.venv` existe bien dans le dossier courant. Il est également possible d'utiliser directement `.\.venv\Scripts\python.exe` sans activer l'environnement.

## Démarrage du Capability Index

À chaque démarrage, l'infrastructure :

1. synchronise les manifestes intégrés au projet ;
2. découvre les fichiers JSON déposés dans le dossier d'arrivée utilisateur ;
3. vérifie les identifiants de composants, capacités et noms d'activation ;
4. publie les fiches validées dans le catalogue local.

Le dossier d'arrivée Windows est :

```text
%LOCALAPPDATA%\AutoBridge-Intelligence\components\inbox
```

Pour installer une nouvelle fiche, déposer son manifeste `.json` dans ce dossier. Il sera découvert au prochain démarrage, ou immédiatement avec `--index-scan-inbox`. Cette opération n'installe pas son code et ne le rend pas exécutable.

## Commandes de consultation et d'administration

```powershell
# Vérifier le contrat des manifestes intégrés
python -m ab_intelligence --validate-manifests

# État général du Capability Index et chemins utilisés
python -m ab_intelligence --index-status

# Lister les composants ; filtre de catégorie facultatif
python -m ab_intelligence --index-list
python -m ab_intelligence --index-list AAAP

# Rechercher des capacités par nom, mot-clé ou description
python -m ab_intelligence --index-search "search files"

# Obtenir la fiche publique détaillée d'un composant
python -m ab_intelligence --index-show aaap.files

# Exporter le catalogue public complet en JSON
python -m ab_intelligence --index-export

# Inscrire explicitement une fiche depuis un chemin JSON
python -m ab_intelligence --index-register "C:\\chemin\\vers\\manifest.json"

# Rechercher les nouvelles fiches déposées dans le dossier d'arrivée
python -m ab_intelligence --index-scan-inbox

# Exécuter les tests
python -m unittest discover -s tests -v
```

## Interface de consultation destinée aux IA

Le catalogue est exposé comme agent en lecture seule. Le mode historique accepte une requête JSON unique sur stdin. Pour une session client persistante, utiliser le protocole JSON Lines. Exemple de requête :

```json
{
  "protocol": "AB_CATALOG_STDIO_1.0",
  "request_id": "client-0001",
  "action": "search_capabilities",
  "input": {"query": "search files"}
}
```

Lancer le service local :

```powershell
python -m ab_intelligence --serve-catalog-stdio
```

Cette commande démarre le processus serveur et attend des lignes sur stdin ; pour le test guidé, utiliser plutôt le client de démonstration ci-dessous.

Chaque ligne est une requête indépendante et produit une ligne de réponse. Le protocole est documenté dans `docs/CATALOG-STDIO-PROTOCOL.md`. Un client de démonstration est disponible avec `python examples\catalog_client_demo.py`.

Identifiant du protocole : `AB_CATALOG_STDIO_1.0`. Il accepte uniquement les six actions de consultation suivantes :

- `index_status`
- `list_components` (filtres `category`, `status`, `available_only`)
- `search_capabilities` (paramètres `query`, `category` facultatif)
- `get_component_details` (`component_id`)
- `resolve_activation` (`activation_name`)
- `export_public_catalogue`

Ce transport est indépendant d'AutoBridge : il utilise uniquement stdin/stdout d'un processus local et n'ouvre aucun port réseau. Les liaisons d'exécution internes, chemins locaux et permissions effectivement accordées ne sont pas publiés. Il prépare une future passerelle, sans lancer ni modifier le moteur AutoBridge.


## IPOS (prototype 0.5)

L'agent `ipos` est un planificateur déterministe, sans dépendance à un modèle d'IA. Il reconnaît actuellement deux modèles : `software.install` et `files.search`. Il extrait les paramètres, relève les informations manquantes (par exemple `python_version`), signale les valeurs contradictoires et construit un graphe de tâches à partir des activations exactes présentes dans le Capability Index.

Exemple :

```powershell
@'
{
  "agent": "ipos",
  "action": "analyze_request",
  "input": {
    "text": "Install Python 3.2 from python.com in C:\\Tools"
  }
}
'@ | python -m ab_intelligence
```

Pour connaître les modèles reconnus :

```powershell
@'
{
  "agent": "ipos",
  "action": "supported_intents",
  "input": {}
}
'@ | python -m ab_intelligence
```

La description détaillée du contrat est dans `docs/IPOS-REQUEST-ANALYSIS.md`.

Le plan reste en `PLAN_ONLY` : aucune tâche, aucun téléchargement et aucune installation ne sont exécutés. Les tâches dont les composants ou vérificateurs n'existent pas encore apparaissent comme non résolues. Le Working Manager conserve les plans et calcule les vagues de dépendances ; le moteur d'exécution et le gestionnaire de permissions restent à construire.

## AAVP Result Contract Verifier (0.8)

Le composant `aavp.contract` expose l'activation `aavp.contract.validate` (action locale `validate_contract`). Il reçoit un `capability_id` et un objet `result`, récupère le contrat de sortie correspondant dans le Capability Index, puis contrôle les champs obligatoires, les propriétés supplémentaires interdites, les types JSON, les éléments de tableaux lorsque le schéma les décrit et les bornes numériques déclarées. L'appelant ne peut pas fournir son propre schéma.

Résultats : `PASSED` si la structure correspond, `FAILED` si le résultat contredit le contrat, `INCONCLUSIVE` si le contrat est inconnu ou contient une règle non prise en charge. La validation porte sur la structure et les types, pas sur la véracité sémantique du résultat. Elle est bornée à 32 niveaux, 10 000 valeurs inspectées et 100 erreurs rapportées. Les mots-clés de schéma non pris en charge, comme `pattern` dans cette version, donnent `INCONCLUSIVE` au lieu d'être ignorés.

Exemple :

```powershell
@'
{
  "agent": "aavp",
  "action": "validate_contract",
  "input": {
    "capability_id": "files.search",
    "result": {
      "root": "C:\\Docs",
      "query": "rapport.pdf",
      "matches": [],
      "count": 0
    }
  }
}
'@ | python -m ab_intelligence
```

Le plan de recherche de fichiers du IPOS utilise maintenant `aavp.contract.validate` comme vérification bloquante du résultat `files.search`. Cela rend cette vérification résoluble dans le registre ; le Working ne lance toujours pas les tâches.

## États des composants

- `VALIDATED` : manifeste valide et connu du registre, mais aucune liaison d'exécution de confiance n'est disponible.
- `READY` : une liaison locale de confiance existe et les dépendances sont présentes.
- `BUSY` : composant occupé.
- `OFFLINE` : composant indisponible.
- `DISABLED` : composant désactivé.
- `BLOCKED` : composant bloqué, notamment par une dépendance absente ou un blocage explicite.

Le statut `REGISTERED` est un état transitoire pendant l'inscription ; les fiches valides sont immédiatement enregistrées comme `VALIDATED` ou `READY`.

## Structure

```text
src/ab_intelligence/
  core/          Contrats, registre d'agents, validateur et Capability Index
  agents/        AAAP historiques, AAVP, IPOS, Working et agent de consultation du catalogue
  transport/     Protocole local JSON Lines du catalogue
  manifests/     Fiches de déclaration intégrées (AAAP et AAVP)
  schemas/       Schéma JSON du contrat universel
  cli.py         Interface JSON et commandes locales du registre
tests/           Tests automatisés
docs/            Architecture, contrat et feuille de route
```

## Feuille de route

1. Fondation 0.1 : premiers programmes locaux.
2. Fondation 0.2 : contrat universel de déclaration des composants.
3. **Capability Index 0.3** : inscription, découverte, validation, unicité et états des composants.
4. **Transport catalogue 0.4 (présent)** : interface JSON Lines autonome en lecture seule, testable sans AutoBridge.
5. **IPOS prototype 0.5** : analyse déterministe de `software.install` et `files.search`, clarification et graphes de tâches non exécutables.
6. **AAVP 0.6 (présent)** : vérificateur de fichier en lecture seule, contrôles SHA-256 et résultats `PASSED`, `FAILED`, `INCONCLUSIVE`.
7. **AAVP 0.8 (présent)** : vérificateur de structure des résultats fondé sur les contrats de sortie du Capability Index.
8. Extension de l'analyseur à d'autres intentions et formats de requêtes.
9. Événements de progression fiables et moteur d'exécution séquentiel/parallèle, après définition du gestionnaire d'autorisations.
10. Gestionnaire d'exécution et permissions indépendants.
11. PASA Vision : acquisition contrôlée d'images, jeu de données et premier classificateur.
12. Adaptateur AutoBridge/MCP éventuel : seulement après stabilisation complète et avec autorisation explicite, sans modification du moteur.

Ne pas brancher cette fondation au moteur AutoBridge tant que le protocole, les permissions et les tests d'intégration n'ont pas été validés.

## AAVP File Integrity Verifier (0.6)

Le premier AAVP exécutable est `aavp.file_integrity`, accessible localement par l'agent `aavp` et l'action `verify_file`. Il travaille en lecture seule dans un `root` explicitement fourni, refuse les chemins hors de cette racine et les liens symboliques, vérifie le type, la taille et la possibilité de lire le fichier, puis calcule SHA-256.

Une empreinte de référence (`expected_sha256`) est nécessaire pour obtenir `PASSED`. Sans cette référence, le résultat est `INCONCLUSIVE` même si le fichier est lisible : calculer une empreinte ne prouve pas à lui seul l'intégrité. La comparaison SHA-256 ne prouve pas non plus que la référence provient d'une source fiable.

Les statuts possibles sont `PASSED`, `FAILED` et `INCONCLUSIVE`. La lecture est limitée à 512 Mio par défaut et 1 Gio au maximum. L'AAVP ne modifie, ne déplace et ne supprime jamais les fichiers.

Exécution locale de test :

```powershell
@'
{
  "agent": "aavp",
  "action": "verify_file",
  "input": {
    "root": "C:\\Users\\Example\\Documents\\AutoBridge-Intelligence",
    "file_path": "C:\\Users\\Example\\Documents\\AutoBridge-Intelligence\\example.zip",
    "expected_sha256": "REMPLACER_PAR_64_CARACTERES_HEXADECIMAUX"
  }
}
'@ | python -m ab_intelligence
```

Voir `docs/AAVP-FILE-INTEGRITY.md` pour le contrat et les limites.

## Working Manager (0.7)

Le Working Manager crée un espace persistant par requête à partir d'un plan généré par IPOS. Il conserve le contexte, les tâches, les dépendances et les états. Plusieurs Workings peuvent coexister.

Créer un Working directement depuis une requête :

```powershell
@'
{
  "agent": "ipos",
  "action": "create_working",
  "input": {
    "request_id": "REQ-001",
    "text": "Find files named report.pdf in C:\\Docs"
  }
}
'@ | python -m ab_intelligence
```

Lister les Workings :

```powershell
'{"agent":"working","action":"list_workings","input":{}}' | python -m ab_intelligence
```

Consulter l'ordonnancement d'un Working :

```powershell
'{"agent":"working","action":"get_schedule","input":{"working_id":"WORK-REMPLACER_ID"}}' | python -m ab_intelligence
```

Les vagues de dépendances identifient les opérations pouvant être envisagées en parallèle. `currently_available` désigne des candidates à l'examen uniquement. L'exécution reste désactivée : `execution_enabled=false` et `execution_started=false`. Le moteur d'exécution et le système d'autorisations feront l'objet d'étapes distinctes. Les limites et le contrat sont décrits dans `docs/WORKING-MANAGER.md`.


## DARA Event System (DES) — fondation en cours

Une première fondation indépendante du DES est disponible dans `src/ab_intelligence/core/event_system.py`. Elle fournit un journal JSONL persistant par Working et des notifications locales. Elle n'est pas encore raccordée aux transitions Working et n'exécute aucune tâche. Voir `docs/DES-EVENT-SYSTEM.md`.
