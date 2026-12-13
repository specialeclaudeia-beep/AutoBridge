# Feuille de route AutoBridge Intelligence

## Fondations

- **0.1** : premiers AAAP locaux en lecture seule et coordinateur simple.
- **0.2** : contrat de déclaration universel pour AAAP, PASA, AAVP et AI Agents.
- **0.3** : Capability Index persistant, inscription des composants, contrôle global des doublons, états, découverte automatique des manifestes et catalogue JSON en lecture seule.
- **0.4** : protocole catalogue autonome `AB_CATALOG_STDIO_1.0`, en JSON Lines UTF-8, pour des clients locaux indépendants d'AutoBridge.

## Versions livrées et étapes suivantes

- **0.5 — IPOS (prototype livré)** : deux intentions déterministes (`software.install`, `files.search`), extraction de paramètres, clarification, sélection par activation exacte et planification en graphe non exécutable.
- **0.6 — Premier AAVP (livré)** : `aavp.file_integrity`, contrôle d'un fichier en lecture seule dans une racine explicite, calcul SHA-256, comparaison à une empreinte de référence et statuts `PASSED`, `FAILED`, `INCONCLUSIVE`.
- **0.7 — Working Manager (livré)** : espaces persistants isolés par requête, validation de graphes, dépendances, vagues parallèles, états de gestion et consultation des candidats disponibles. Aucun code de composant n'est exécuté.
- **0.8 — Intégration DES / Working (premier incrément intégré sur la branche de test)** : outbox persistante dans l'enregistrement Working, publication idempotente, événements du cycle de vie, actualisation du planning et récupération au démarrage. Les événements d'exécution, résultats de tâches, reprise d'exécution et barrières AAVP actives restent à développer ; aucune tâche n'est encore exécutée.
- **0.9 — Gestionnaire d'autorisations et exécution encadrée (chantier suspendu avant implémentation)** :
  - **0.9A — Conception** : modèle de menace, identités, grants, scopes, décisions, consentement humain, audit, enforcement et tests. Deux revues statiques indépendantes ont confirmé les fondations. Les décisions D1 (principal par compte OS) et D2 (clients du même compte partageant principal et grants) sont acceptées pour la V1 ; D3–D14 restent à arbitrer. Les contrats PrincipalContext, InvocationTicket, BindingSnapshot, DelegationContext et AuditReceipt restent documentaires. Le protocole transactionnel détaillé est décrit dans [AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md](AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md) ; il reste une proposition non implémentée à faire arbitrer et vérifier sur Windows/Linux.
  - **Contrats détaillés 0.9A** : [AUTHORIZATION-CONTRACTS-0.9A.md](AUTHORIZATION-CONTRACTS-0.9A.md) décrit les objets de sécurité et leur provenance, le décodage JSON strict, la séparation ingestion/lecture et les tests AUTH-55 à AUTH-57 ; proposition en revue, sans implémentation.
  - **Stockage et protocole transactionnel 0.9A** : [AUTHORIZATION-STORAGE-OPTIONS-0.9A.md](AUTHORIZATION-STORAGE-OPTIONS-0.9A.md) compare JSON/verrou OS, SQLite WAL et broker local ; [AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md](AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md) précise les transactions, le dispatch et les crashs. SQLite reste une piste d'étude, D9–D12 sont ouverts et AUTH-61 à AUTH-111 restent des tests à réaliser. L'audit G1 a aussi identifié les effets persistants des routes de lecture Working, l'absence de point d'application concret pour DelegationContext, le TOCTOU AAVP/manifeste et la concurrence des stockages JSON/JSONL auxiliaires.
  - **0.9B — Implémentation de l'Authorization Manager** : **bloquée** jusqu'à validation explicite des décisions et des contrats de sécurité. Aucun prototype de grants utilisables ni runtime ne doit être présenté comme sécurisé avant cela.
  - **0.9C — Enforcement centralisé** : fermeture de tous les chemins d'invocation qui contournent le contrôle, tests négatifs obligatoires.
  - **0.9D — Exécution contrôlée** : conception puis implémentation du moteur d'exécution et intégration des barrières AAVP, uniquement après preuve de l'enforcement.
- **0.10 — Premier PASA Vision** : acquisition contrôlée d’images, jeu de données et classificateur de champs de saisie.

- **1.0 — Adaptateur de communication facultatif** : après stabilisation du protocole et uniquement avec accord explicite ; aucun changement du moteur AutoBridge ne fait partie de cette feuille de route.

## Agent Vision — plan de recherche

### Étape V0 : données contrôlées
Créer un petit jeu d'images d'éléments d'interface (champs de saisie, boutons, textes), avec étiquettes et séparation entraînement/validation/test.

### Étape V1 : classificateur de petites zones
Prendre une image déjà recadrée et prédire une classe. Commencer par un modèle simple pour comprendre les entrées, poids, biais, fonction de perte et descente de gradient.

### Étape V2 : propositions de zones
Repérer des rectangles candidats avec des méthodes classiques (contraste, contours, UI Automation), puis classer chaque zone avec le modèle.

### Étape V3 : écran complet
Combiner les candidats, l'OCR et les métadonnées Windows. Mesurer précision, rappel et faux positifs.

### Étape V4 : interaction
L'agent Vision renvoie des candidats, coordonnées, classe et score. Il ne clique ni ne saisit lui-même. Un autre composant applique les permissions et les confirmations nécessaires.
