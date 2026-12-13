# Architecture — AutoBridge Intelligence

## Séparation des projets

AutoBridge reste inchangé. AutoBridge Intelligence est une infrastructure indépendante qui pourra communiquer avec lui via un adaptateur ultérieur.

## Catégories de composants

- `AAAP` : programme d'assistance automatisé sans IA intégrée.
- `PASA` : programme automatisé intégrant une IA spécialisée.
- `AAVP` : programme chargé de vérifier les résultats.
- `AI_AGENT` : véritable agent d'intelligence artificielle.

Le IPOS sera un composant d'infrastructure déterministe. Il n'aura pas besoin d'une IA pour analyser les requêtes connues, sélectionner les capacités et planifier les opérations. En cas d'information réellement manquante ou ambiguë, il pourra demander une précision à l'IA externe d'origine.

## Briques présentes en 0.3 et 0.4

### Contrat de manifeste

`core/component_manifest.py` valide les déclarations communes. Le schéma JSON de référence est dans `schemas/component-manifest.schema.json`.

### Capability Index

`core/capability_index.py` fournit le registre persistant. Il synchronise les fiches intégrées et découvre les nouvelles fiches déposées dans le dossier utilisateur `components/inbox/`.

Le registre contrôle l'unicité des identifiants, des capacités et des noms d'activation. Il maintient l'état de disponibilité et sépare strictement la déclaration des permissions réellement accordées.

### Catalogue consultable et transport autonome

L'agent `catalog` expose une interface en lecture seule. Depuis la version 0.4, le protocole `AB_CATALOG_STDIO_1.0` permet à un client local de communiquer avec un processus catalogue par JSON Lines UTF-8. Il accepte plusieurs requêtes par session et n'ouvre aucun port réseau.

Le protocole n'autorise que les six actions de consultation du catalogue. Il ne peut ni inscrire ou modifier des composants, ni accorder des permissions, ni exécuter un AAAP/PASA/AI Agent. Il constitue une interface autonome qui pourra être appelée par différents adaptateurs à l'avenir.

## AAVP File Integrity Verifier (0.6)

Le premier AAVP concret est `aavp.file_integrity`, enregistré comme composant intégré et lié à l'agent local `aavp`. Il vérifie un fichier explicitement désigné dans une racine explicite, en lecture seule. Il contrôle le chemin, le type, la taille et la lisibilité, puis calcule SHA-256. Sans empreinte de référence indépendante, le résultat reste `INCONCLUSIVE` ; le calcul d'une empreinte n'est pas à lui seul une preuve d'intégrité. Voir `AAVP-FILE-INTEGRITY.md`.

## Working Manager (0.7)

`core/working_manager.py` crée un espace persistant par requête à partir d'un plan construit par IPOS. Chaque Working possède son identifiant, son contexte, une copie de l'analyse et du plan, son état et ses tâches. Chaque espace est stocké dans un fichier distinct afin d'isoler plusieurs demandes.

Le gestionnaire valide le graphe (identifiants, dépendances, références AAVP et cycles), calcule des vagues topologiques et expose les tâches candidates au parallélisme. Il réactualise leurs capacités depuis le Capability Index. `working` permet de lister, consulter, ordonnancer, mettre en pause, reprendre et annuler un espace.

Cette version est volontairement en **PLAN_ONLY** : aucune tâche n'est lancée, `execution_enabled` et `execution_started` restent faux. Les candidats disponibles ne constituent pas une autorisation d'exécution. Le moteur d'exécution et le système d'autorisations restent des briques distinctes à construire.

## DES / Working — outbox du cycle de vie

Le bootstrap relie maintenant le Working Manager au DES. Les transitions du Working et leurs événements en attente sont enregistrés ensemble dans le fichier JSON du Working. Le DES journalise ensuite ces événements avec un identifiant stable et une publication idempotente. Une outbox non acquittée est rejouée au démarrage ; l'événement déjà présent dans le journal n'est pas ajouté une deuxième fois.

Le périmètre actuel est limité à la création, la pause, la reprise, l'annulation et les actualisations de planification effectivement persistées. Le journal reste distinct du fichier Working : il s'agit d'une garantie applicative par reprise/idempotence, pas d'une transaction physique multi-fichiers. La coordination multi-processus n'est pas fournie.

Cette intégration ne modifie pas le mode **PLAN_ONLY** : aucun composant n'est dispatché, aucune tâche n'est exécutée, et `execution_enabled` / `execution_started` restent faux. Le DPG et le DEM sont toujours nécessaires avant toute exécution réelle.

## Prochaines briques

1. Étendre l'IPOS : intentions, découverte d'informations et meilleure gestion des ambiguïtés.
2. Définir les événements de progression fiables (début, résultat, échec) émis par un futur moteur d'exécution.
3. Construire le gestionnaire d'autorisations, distinct du planificateur.
4. Construire le moteur d'exécution séquentiel/parallèle avec barrières AAVP bloquantes.
5. Étendre les contrôles AAVP (notamment signatures et provenance des références fiables).
6. PASA Vision et autres capacités spécialisées.
7. Adaptateur AutoBridge éventuel, seulement après stabilisation et accord explicite.

## Pourquoi commencer sans serveur réseau ni AutoBridge ?

Le protocole utilise stdin/stdout d'un processus local. Cela suffit pour tester un client externe simulé, évite d'exposer un port réseau et ne nécessite ni démarrage ni modification du moteur AutoBridge. Une future passerelle pourra appeler le même protocole.

## Règles de sécurité

- Contrats JSON documentés et versionnés.
- Permissions explicites par capacité ; déclarer une permission ne l'accorde pas.
- Les manifestes sont des données, jamais des instructions exécutables.
- Aucune association d'exécution n'est acceptée depuis une fiche de composant.
- Pas de commande système arbitraire.
- Pas d'accès implicite à tous les fichiers.
- Toute action destructive nécessitera un contrôle distinct et une confirmation adaptée.
- Journalisation sans secrets ni mots de passe.
