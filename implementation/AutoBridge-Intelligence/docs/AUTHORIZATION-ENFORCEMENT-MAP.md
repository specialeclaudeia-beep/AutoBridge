# Authorization Enforcement Map — DARA 0.9A

**Statut :** analyse de conception basée sur le code intégré ; à confronter à l'audit indépendant.  
**Base examinée :** DARA-INTEGRATION-TEST-2026-12, commit 6484ca5f4c0ec7cee84b2678e63690de9afbda17.  
**Document associé :** AUTHORIZATION-MANAGER-DESIGN.md.  
**Aucun contrôle runtime n'est implémenté dans cette note.**

## 1. Résumé du constat

La base dispose de déclarations de permissions dans les manifestes et de l'information authorization_required dans le Capability Index. Elle ne dispose pas encore d'une identité de principal transportée par la requête ni d'un point d'application des permissions.

Le chemin principal actuel est :

stdin JSON → cli.main() → AgentRequest(agent, action, input) → Coordinator.dispatch() → AgentRegistry.get() → agent.handle(action, input)

Le Coordinateur ne consulte actuellement ni un principal authentifié, ni un moteur de politique, ni un registre de grants avant l'appel à l'agent.

Il existe également deux surfaces distinctes qui doivent être traitées explicitement :
- catalog-stdio : transport local autonome et explicitement en lecture seule, sans accès aux actions d'exécution ;
- les commandes d'administration CLI du Capability Index : elles permettent notamment l'inscription de manifestes et le scan de l'inbox, mais ne créent pas de runtime binding ni de permission.

Un futur DPG ne doit pas être ajouté seulement au chemin CLI principal puis présenté comme une barrière universelle. Il faut définir pour chaque surface si elle est protégée, volontairement publique en lecture seule, ou réservée à l'administration de confiance.

## 2. Inventaire des surfaces

### 2.1 Requête JSON du CLI

**Fichiers :** src/ab_intelligence/cli.py, src/ab_intelligence/core/contracts.py, src/ab_intelligence/core/coordinator.py.

- cli.main() lit une requête JSON sur stdin.
- Les clés de la requête sont actuellement agent, action et input.
- AgentRequest transporte exactement ces trois valeurs.
- Aucun champ principal_id, identité de session, client authentifié ou preuve d'approbation n'est transporté.
- Coordinator.dispatch() recherche l'agent dans le registre puis appelle directement agent.handle().

**Conséquence de conception :** le principal ne peut pas être accepté comme une chaîne fournie dans le JSON d'une IA. Il doit être créé par une frontière de confiance avant l'appel à dispatch, puis injecté dans un contexte non contrôlé par le payload.

Le schéma de requête utilisateur et le contexte d'identité doivent être séparés. Ajouter principal_id à input ne résout pas l'authentification.

### 2.2 Coordinateur et registre d'agents

**Fichiers :** src/ab_intelligence/bootstrap.py, src/ab_intelligence/core/coordinator.py, src/ab_intelligence/core/registry.py.

Le bootstrap enregistre actuellement les agents suivants :
- system ;
- files ;
- aavp ;
- catalog ;
- ipos ;
- working.

Le Coordinateur fait un dispatch générique sur agent et action. Il ne résout pas lui-même le contrat d'une capacité du Capability Index et ne compare pas ses required_permissions à une autorisation.

**Conséquence de conception :** le routage actuel mélange des capacités GAAP déclarées dans les manifestes et des services de plateforme qui ne sont pas déclarés comme composants Capability Index. Une politique future doit connaître les deux catégories, sans accepter une politique fournie par le manifeste externe.

Deux types d'invocation sont à distinguer :

1. **Invocation de capacité GAAP** : résolution exacte du capability_id et de la liaison locale de confiance ; exigences de permission obtenues depuis le manifeste validé du Capability Index, jamais depuis le payload.
2. **Opération de plateforme** : agent.action protégé par une table de politiques intégrée et contrôlée par le code de DARA, indépendante des manifestes déposés dans l'inbox.

Une route sans règle de politique explicite ne doit pas être considérée implicitement publique. Toute exception publique doit être déclarée et limitée à une action effectivement en lecture seule.

### 2.3 Transport catalogue JSON Lines

**Fichiers :** src/ab_intelligence/transport/catalog_stdio.py, src/ab_intelligence/agents/catalog_agent.py, src/ab_intelligence/cli.py.

Le transport AB_CATALOG_STDIO_1.0 :
- communique par stdin/stdout d'un processus local ;
- expose un ensemble fixe de six actions de consultation ;
- refuse les actions inconnues et les paramètres supplémentaires ;
- ne propose aucune action d'inscription, de grant, de permission ou d'exécution.

**Conséquence de conception :** il peut rester une surface de consultation volontairement publique à l'intérieur du périmètre de confiance local, à condition que l'information exposée reste non sensible. Il faut le documenter comme exception explicite et conserver les tests garantissant l'absence de mutation du Capability Index. Si le catalogue doit devenir privé par utilisateur, le transport devra recevoir un contexte authentifié via son hôte ; il ne peut pas inventer ce contexte depuis le JSON de catalogue.

Le catalogue public ne doit jamais exposer runtime_binding, chemins de stockage, secrets, grants ou identités privées.

### 2.4 Commandes d'administration du CLI

**Fichier :** src/ab_intelligence/cli.py.

Les commandes comprennent notamment :
- --index-register <manifest.json> ;
- --index-scan-inbox ;
- --index-status, --index-list, --index-search, --index-show, --index-export.

Les commandes d'inscription et de scan modifient l'état du registre. Toutefois, register_manifest_file() inscrit les manifestes externes sans runtime binding : ils passent à NOT_BOUND et ne deviennent pas disponibles à l'exécution par la seule inscription.

**Conséquence de conception :** ces commandes appartiennent au plan de contrôle administratif, pas au plan d'appel normal des composants. Elles nécessitent une politique d'administration et une frontière opérateur explicites. Leur séparation dans la CLI ne constitue pas, à elle seule, une authentification. Le système d'autorisations des appels GAAP ne doit pas être confondu avec la protection des commandes de maintenance du registre.

### 2.5 Agents et services de plateforme

| Route | Type | Effet observé | Protection à spécifier |
| --- | --- | --- | --- |
| files.search | Capacité GAAP | Parcourt les noms dans un dossier explicite, sans lire les contenus | Permission filesystem.read et scope de dossier |
| system.info | Capacité GAAP | Lit des métadonnées système de base | Permission system.read, scope d'action |
| system.list_actions | Capacité GAAP | Liste les actions System exposées | Permission system.read, scope d'action |
| aavp.file_integrity | Capacité AAVP | Lit un fichier explicite et calcule une empreinte | Permission filesystem.read et scope fichier/racine |
| aavp.contract.validate | Capacité AAVP | Lit un contrat depuis le Capability Index et valide un résultat fourni | Permission capability.read |
| catalog.* | Service plateforme | Consultation du catalogue et des métadonnées | Politique plateforme explicite ; lecture publique locale éventuelle |
| ipos.supported_intents | Service plateforme | Expose les intentions supportées | Politique plateforme explicite ; lecture publique locale éventuelle |
| ipos.analyze_request | Service plateforme | Analyse déterministe et produit un plan, sans exécution | Politique de requête/planification |
| ipos.create_working | Service plateforme | Crée et persiste un Working | Politique de création de Working |
| working.list_workings, get_working, get_schedule | Service plateforme | Lit les Workings et leur planification | Politique de lecture du Working |
| working.pause_working, resume_working, cancel_working | Service plateforme | Modifie l'état de gestion d'un Working | Politique de gestion du Working |

La table ci-dessus est un inventaire d'effets et une proposition de couverture, pas une liste de permissions déjà implémentées. Les identifiants de permission de plateforme restent à valider.

### 2.6 Services internes et appels directs

- IPOSAgent.create_working() appelle directement WorkingManager.create_from_plan().
- WorkingAgent appelle directement les méthodes du Working Manager.
- AAVPAgent lit le contrat de sortie dans le Capability Index.
- WorkingManager publie des événements via DES.

Ces appels internes ne doivent pas déclencher des demandes d'autorisation artificielles à chaque appel de méthode si une seule opération de haut niveau est déjà autorisée. En revanche, aucun chemin qui réalise un effet externe ou une mutation protégée ne doit pouvoir atteindre l'implémentation sans passer par le point d'application défini.

Une décision prise par le Coordinateur ne doit pas être réutilisée pour une opération différente, une nouvelle ressource ou des paramètres modifiés.

## 3. Limite de sécurité du processus Python

Un contrôle placé dans Coordinator.dispatch() peut protéger les requêtes qui passent par le protocole CLI actuel. Il ne constitue pas une sandbox contre du code Python arbitraire exécuté dans le même processus.

Si un composant non fiable est chargé comme du code Python dans le processus privilégié, il peut potentiellement appeler des objets internes, ouvrir ses propres fichiers ou contourner une classe de contrôle. Une vérification au niveau des méthodes Python n'est pas une frontière de sécurité contre du code arbitraire qui partage les mêmes privilèges OS.

**Principe proposé :**
- les composants intégrés et explicitement approuvés peuvent rester dans le domaine de confiance du processus principal, sous réserve d'un point d'invocation central ;
- les composants tiers ou non fiables ne doivent pas être considérés sûrs parce qu'ils possèdent un manifeste valide ou une runtime binding ;
- avant de permettre l'exécution de code tiers, il faut un domaine d'exécution isolé et des restrictions OS effectives (identité de processus dédiée, ACL, limites de ressources et IPC authentifié). Le DPG applicatif seul ne suffit pas contre un code malveillant qui partage le même compte et le même processus.

La portée exacte de l'isolation (processus distinct, compte distinct, service Windows, conteneur ou autre) est une décision ultérieure ; aucune technologie n'est imposée par cette carte.

## 4. Architecture cible candidate

### 4.1 Contexte principal

Créer un objet immuable PrincipalContext à la frontière de confiance. Champs conceptuels :

- principal_id ;
- principal_type (par exemple operator, local_client, service) ;
- authn_method ;
- session_id ;
- issued_at ;
- authenticated ;
- issuer_id.

Il est interdit de construire cet objet à partir d'une simple clé JSON envoyée par l'agent. Si l'hôte ne peut pas authentifier le client, le principal est UNKNOWN et les routes protégées sont refusées.

### 4.2 Contexte d'invocation

Séparer la requête fonctionnelle des métadonnées d'identité :

- AgentRequest : agent, action, input (contrat fonctionnel actuel) ;
- InvocationContext : PrincipalContext, request_id, working_id facultatif, source transport, corrélation et informations de politique.

L'hôte de transport construit InvocationContext. Un agent ne peut pas modifier le principal pendant l'exécution.

### 4.3 Résolution des exigences

La politique doit déterminer les exigences depuis une source de confiance :

- capacité manifestée : capability_id résolu dans le Capability Index ; required_permissions lues depuis le manifeste validé et conservé dans l'index ;
- opération de plateforme : règle intégrée, versionnée et testée, indexée par route exacte agent.action ;
- champ de permission absent, vide alors qu'une permission est requise, inconnu ou non pris en charge : refus ou statut non pris en charge explicite, jamais autorisation implicite.

Un manifeste externe n'a pas le droit de créer une nouvelle catégorie d'autorité, d'enregistrer un rôle opérateur ou de déclarer qu'une route est publique. Le manifeste décrit les besoins de la capacité ; seule la politique de plateforme décide comment ces besoins sont mappés aux grants.

### 4.4 Résolution du scope

Le scope doit être produit par un résolveur de ressources typé et approuvé pour chaque capability/permission. Ne pas faire confiance à une chaîne libre envoyée par l'appelant comme preuve de scope.

Pour filesystem.read, la décision doit lier au minimum :
- le dossier racine autorisé par le grant ;
- le dossier effectif demandé par files.search, ou le fichier effectif demandé par aavp.file_integrity ;
- la méthode de normalisation et les règles de traversée ;
- l'identité de la ressource évaluée.

Les comparaisons de chemin par préfixe de chaîne sont interdites. La canonicalisation doit tenir compte des séparateurs et casses Windows, chemins UNC, liens symboliques, jonctions et reparse points. Une solution qui valide le chemin puis ouvre plus tard un objet différent doit traiter le risque TOCTOU. Des tests Windows spécifiques sont requis avant d'autoriser une lecture par scope de dossier.

Pour system.read, un scope par action explicite peut suffire. Pour capability.read, un scope limité aux métadonnées publiques de capacité est envisageable ; il ne doit jamais donner accès aux runtime bindings internes.

### 4.5 Décision et invocation

Séquence proposée pour une future invocation protégée :

1. recevoir l'appel depuis un transport identifié ;
2. obtenir un InvocationContext dont le principal est authentifié par l'hôte ;
3. résoudre l'action exacte et le composant lié de confiance ;
4. obtenir les permissions requises depuis le manifeste validé ou la politique de plateforme ;
5. valider les entrées, puis calculer les scopes effectifs avec un résolveur dédié ;
6. demander une décision au DPG/Authorization Manager ;
7. si la décision est DENY, retourner un refus sans appeler l'agent ;
8. si la décision est ALLOW, persister l'événement d'audit requis avant l'appel ; si cette persistance échoue, refuser ;
9. appeler le composant via un invoker contrôlé ;
10. enregistrer séparément le résultat/échec de l'opération et conserver la corrélation avec la décision.

Une décision ALLOW n'est pas un ordre d'exécuter, ne contourne pas l'état READY du composant et ne remplace pas les vérifications AAVP. L'ordonnanceur, l'autorisation et le moteur d'exécution restent des responsabilités séparées.

### 4.6 Invocation de plateforme

Le premier incrément doit définir une table explicite et fermée des opérations plateforme :

- chaque entrée nomme une route agent/action exacte ;
- chaque entrée indique si elle est publique, protégée ou réservée au contrôle d'administration ;
- les exigences et le type de scope sont définis dans le code de DARA, pas fournis dans le payload ;
- une route inconnue ou absente de la table est refusée par défaut.

Les permissions possibles dara.request.analyze, dara.working.create, dara.working.read, dara.working.manage, dara.catalog.read sont des identifiants candidats à discuter, non des permissions déjà adoptées.

## 5. Contrats Python conceptuels

Ces formes illustrent les frontières de données, sans figer les noms définitifs :

~~~python
@dataclass(frozen=True)
class PrincipalContext:
    principal_id: str
    principal_type: str
    authn_method: str
    session_id: str
    authenticated: bool
    issuer_id: str

@dataclass(frozen=True)
class InvocationContext:
    principal: PrincipalContext
    request_id: str
    transport_id: str
    working_id: str | None = None

@dataclass(frozen=True)
class AuthorizationRequest:
    principal: PrincipalContext
    capability_id: str
    required_permissions: tuple[str, ...]
    resource_scope: dict[str, object]
    request_fingerprint: str
    policy_revision: int

@dataclass(frozen=True)
class AuthorizationDecision:
    decision_id: str
    allowed: bool
    code: str
    evaluated_grant_ids: tuple[str, ...]
    policy_revision: int
    decided_at: str
~~~

Règles :
- les types immuables réduisent les mutations accidentelles, mais ne remplacent pas une frontière de confiance OS ;
- le code d'appel ne peut pas choisir arbitrairement required_permissions ou policy_revision ;
- un fingerprint doit être calculé depuis une représentation canonique des paramètres pertinents et du scope, pas reçu de l'IA ;
- les secrets et jetons d'approbation ne doivent jamais être inclus dans le DES ;
- les types et noms définitifs doivent être décidés avec l'audit indépendant avant implémentation.

## 6. Répartition des opérations protégées

| Domaine | Autorité de politique | Exemple de route |
| --- | --- | --- |
| Capacité GAAP/AAVP | Manifeste validé + règles DPG | files.search |
| Services IPOS | Politique plateforme intégrée | ipos.create_working |
| Services Working | Politique plateforme intégrée + scope par Working | working.cancel_working |
| Catalogue public | Exception lecture seule explicite | catalog.list_components |
| Catalogue administration | Canal opérateur distinct | --index-register |
| Gestion des grants | Canal opérateur distinct et authentifié | grant / revoke |
| Journal DES | Service interne, non source d'autorisation | authorization.allowed |

Le nom d'une route, un event_id ou un request_id ne constitue pas une identité ou une preuve d'autorisation.

## 7. Tests d'acceptation spécifiques à la carte d'invocation

1. Requête CLI avec principal_id injecté dans input : la valeur est ignorée comme identité et la vraie identité vient uniquement du contexte hôte.
2. Requête via CLI protégée sans principal authentifié : refus avant tout appel à Agent.handle.
3. Route agent/action inconnue de la table de politique : refus par défaut.
4. Appel à files.search avec grant pour system.info : refus.
5. Capacité READY et runtime binding valide mais aucun grant : refus.
6. Manifeste externe valide mais NOT_BOUND : aucune invocation, même avec grant.
7. Appel à un agent via un chemin externe ne passant pas par l'invoker : inaccessible depuis les surfaces client prises en charge ou bloqué par l'isolation.
8. Transport catalogue : reste limité aux six actions de lecture, refuse l'inscription et ne modifie pas la révision du Capability Index.
9. Commande d'administration du registre : n'est accessible qu'à une frontière opérateur explicitement désignée ; elle ne crée pas de grant.
10. files.search et aavp.file_integrity : chemins Windows hors scope, UNC, traversée, junction/reparse et changements de cible ne doivent pas permettre de lire une ressource hors scope.
11. Échec de persistance de l'événement ALLOW : aucun appel d'agent.
12. Grant révoqué ou périmé : refus même après redémarrage ou après une décision précédente.
13. Mutation des paramètres après approbation : nouvelle décision exigée.
14. Échec AAVP FAILED ou INCONCLUSIVE : ne doit jamais être interprété comme une autorisation.

## 8. Questions à confronter à l'audit indépendant

- Le Coordinateur doit-il devenir l'unique point d'invocation pour les routes de service, ou faut-il un Execution Broker séparé qui possède les runtime bindings ?
- Les opérations Working doivent-elles exiger des permissions distinctes dans le premier incrément, ou relèvent-elles d'un contrôle de session opérateur ?
- Le transport catalogue doit-il rester volontairement public en lecture seule ?
- Les commandes de modification du Capability Index doivent-elles être séparées du CLI normal et protégées par une frontière opérateur locale ?
- Quel mécanisme d'identité authentifiée existe réellement pour les clients locaux ? Le contrat actuel ne permet pas de le déduire.
- Quel niveau d'isolation est nécessaire avant de charger un composant externe comme du code exécutable ?

## 9. Conclusion provisoire

Le premier obstacle n'est pas la structure d'un fichier de grants : c'est l'absence d'une identité de principal et d'un point d'application couvrant les différentes surfaces.

Le travail 0.9A doit donc décider en priorité :
1. de la frontière d'authentification ;
2. de la classification des routes (GAAP/AAVP, plateforme, catalogue public, administration) ;
3. du point central d'invocation ;
4. de la stratégie d'isolation des composants non fiables.

Un registre de grants ou une API authorize() ajoutée sans ces quatre décisions créerait une impression de sécurité sans garantie suffisante.


## 10. Compléments issus de la revue indépendante

La revue indépendante au commit intégré 6484ca5f4c0ec7cee84b2678e63690de9afbda17 confirme les constats essentiels de cette carte. Elle précise notamment que l'isolement des Workings, l'intégrité des runtime bindings, la preuve d'audit et la concurrence doivent être cartographiés comme des frontières de sécurité distinctes.

### 10.1 Routes Working et propriété

WorkingAgent ne doit pas être traité comme une API de gestion publique commune à tous les clients. Les routes candidates à classifier sont :

| Route | Permission candidate | Vérification supplémentaire |
| --- | --- | --- |
| working.create | dara.working.create | owner_principal_id injecté depuis le contexte authentifié |
| working.list | dara.working.list | résultats filtrés selon la visibilité du principal |
| working.get | dara.working.read | propriétaire ou partage explicite |
| working.get_schedule | dara.working.read | même contrôle de propriété ; tenir compte des éventuels effets de bord de réconciliation |
| working.pause | dara.working.pause | propriétaire + droit de mutation |
| working.resume | dara.working.resume | propriétaire + droit de mutation |
| working.cancel | dara.working.cancel | propriétaire + droit de mutation |

Les noms restent candidats jusqu'à validation du catalogue de permissions. Le working_id ne constitue pas un secret ni une preuve de droit. Le propriétaire est assigné à la création depuis le PrincipalContext et ne peut pas être choisi par l'IA. Aucun accès inter-principaux n'est implicite.

Les appels IPOS vers WorkingManager doivent transporter un contexte de délégation authentifié et limité à l'opération demandée. Le fait qu'un appel soit interne au processus n'est pas, à lui seul, une autorisation.

### 10.2 Intégrité du Capability Index

Les données qui influencent la résolution d'une capacité doivent être traitées comme une configuration de sécurité : runtime_binding, runtime_state, source, version et toute association agent/action. Le fingerprint du manifeste ne couvre pas automatiquement ces champs.

Le résolveur doit comparer les bindings à un registre d'implémentations explicitement approuvé, vérifier l'existence de la route réelle et rejeter tout état persistant dont l'intégrité ou l'origine n'est pas établie. READY est une information de disponibilité, pas une preuve d'intégrité ni une permission.

Un manifeste externe NOT_BOUND doit rester non invocable même si un grant existe. Inversement, un binding valide n'accorde aucun droit à un principal.

### 10.3 Audit d'autorisation séparé du DES de Working

Ne pas faire dépendre la preuve d'une décision ALLOW d'un journal qui exige un working_id. Une décision peut précéder un Working ou être sans lien avec lui.

Le futur point d'application doit obtenir un reçu durable d'un Authorization Audit Store indépendant avant invocation. Un échec de persistance entraîne un refus sans appel d'agent. Le producteur du journal est authentifié par le service, et non par le champ source reçu d'un appelant.

Les événements de décision (requested/allowed/denied), de gestion des grants (granted/revoked/expired) et d'invocation (started/completed/failed) restent distincts. Le DES existant peut éventuellement référencer decision_id pour corrélation, mais sa publication idempotente et son outbox de Working ne prouvent pas à elles seules l'authenticité d'une autorisation.

### 10.4 Concurrence et approbations ponctuelles

Les RLock existants protègent une instance Python ; ils n'imposent pas un seul écrivain entre plusieurs processus. os.replace() protège contre un fichier partiellement écrit, mais ne suffit pas à empêcher les mises à jour perdues entre processus.

Le premier incrément doit soit imposer réellement un processus écrivain par répertoire au moyen d'un verrou OS inter-processus, soit implémenter des transactions conditionnelles multi-processus. La consommation d'un ticket ponctuel doit être atomique. L'ordre entre révocation et invocation doit être linéarisable : révocation validée en premier = refus ; décision ALLOW et consommation durable validées en premier = invocation déjà autorisée, la révocation bloquant les suivantes.

### 10.5 Chemins fichiers et identité de l'objet

Pour FilesAgent et AAVPAgent, le root de la requête n'est pas un scope autorisé. Le scope doit provenir du grant et la vérification doit couvrir l'objet réellement ouvert.

Une simple séquence de résolution du chemin, contrôle de lien puis ouverture par nom laisse une fenêtre TOCTOU. La future implémentation doit définir des primitives par plateforme pour empêcher le suivi de liens non autorisés et vérifier l'identité de l'objet via le handle ouvert. Les tests doivent couvrir notamment junctions, reparse points, UNC, chemins Windows étendus, hardlinks/alias selon le modèle de menace et remplacement concurrent.

## 11. Conséquence pour le choix du point d'application

La revue confirme qu'il faut un seul point d'application logique, pas plusieurs protections indépendantes dans IPOS, Working, le CLI ou le futur DEM.

Proposition révisée :

- une frontière d'entrée authentifie le principal ;
- un Invocation Boundary unique résout routes et bindings de confiance ;
- le DPG prend la décision et impose le refus ;
- le service d'audit persiste la décision ALLOW avant appel ;
- un adaptateur de confiance invoque l'agent ;
- le futur DEM reste derrière ce même point et ne crée aucun chemin parallèle.

Le Coordinator actuel peut être conservé comme façade, mais son dispatch direct devra être remplacé ou délégué à cet Invocation Boundary. Le choix de la classe/module physique reste à valider. Les méthodes d'agent ne sont pas des interfaces client ; cette mesure ne remplace pas l'isolation OS/processus nécessaire pour du code tiers.

## 12. Tests complémentaires de la carte d'invocation

Ajouter aux tests de la section 7 :

1. Créer un Working sous principal A ; vérifier que B ne peut ni le lister, ni le lire, ni consulter son planning, ni le mettre en pause, le reprendre ou l'annuler.
2. Modifier runtime_binding/runtime_state/source dans une copie du Capability Index sans modifier le manifeste ; le chargement doit refuser la résolution.
3. Associer un binding à un agent/action inexistant ; aucune invocation ne doit se produire.
4. Rendre indisponible le stockage d'audit avant un ALLOW ; un agent espion doit compter zéro appel.
5. Tenter de publier une preuve authorization.allowed avec une source contrôlée par le client ; le service doit la rejeter.
6. Lancer deux processus contre le même répertoire ; le second doit être refusé si le contrat mono-processus est adopté, ou les mises à jour doivent être correctement sérialisées si le multi-processus est adopté.
7. Consommer le même ticket ponctuel depuis deux demandes concurrentes ; une seule demande peut passer.
8. Révoquer un grant en concurrence avec une tentative d'invocation ; le résultat doit respecter l'ordre de validation transactionnelle défini.
9. Substituer une jonction ou une entrée de répertoire entre la vérification et l'ouverture ; aucun objet hors scope ne doit être lu.
10. Vérifier qu'un grant valide ne rend pas READY un binding modifié, absent ou non fiable.

## 13. Compléments de la seconde revue indépendante — contrats d'invocation

La seconde revue confirme que la carte des chemins d'entrée est utile, mais que plusieurs liaisons doivent être rendues vérifiables de bout en bout. Les points ci-dessous complètent les sections 4–12 ; ils ne décrivent pas des mécanismes déjà implémentés.

### 13.1 Identité du transport

- Le principal vient exclusivement d'une frontière d'authentification du transport, jamais de `AgentRequest.input`, d'un PID fourni par l'appelant, d'un nom de processus ou d'un champ DES.
- Un SID/UID authentifie un compte, pas une application distincte exécutée sous ce compte.
- Si DARA choisit un principal par compte OS, tous les clients de ce compte partagent volontairement les mêmes grants. Cette limite doit être visible dans l'interface et la documentation.
- Si DARA exige un principal par application, il faut un broker d'enrôlement et des credentials distincts protégés ou une isolation OS réelle. PID/nom d'exécutable seuls ne suffisent pas.
- Toute erreur d'impersonation, de récupération des credentials ou de validation de session entraîne un refus ; aucun fallback sur le compte du service.

### 13.2 InvocationTicket et paramètres immuables

Un booléen `allowed` ne doit jamais être transmis comme une autorisation réutilisable. Le futur point d'application consomme un ticket opaque à usage unique, lié au minimum à :

- principal authentifié et session ;
- route exacte agent/action et capability_id ;
- permissions minimales issues de la politique de confiance ;
- scope canonique ;
- fingerprint calculé par le service depuis les paramètres réellement transmis ;
- policy_revision, grant_revision ;
- binding_revision et implementation_digest ;
- expiration courte ;
- audit_receipt_id et one_time_invocation_id.

Le ticket doit être vérifié et consommé au même point d'invocation. Toute mutation des paramètres, du scope, du binding ou de la route invalide le ticket. Les objets imbriqués ne doivent pas être supposés immuables au seul motif qu'un dataclass est frozen.

### 13.3 Politique minimale et snapshot du binding

Le manifeste validé ne peut pas réduire les permissions minimales imposées par une politique de sécurité de confiance. Cette politique associe au minimum composant, capacité, digest d'implémentation et permissions minimales. Un composant sans entrée approuvée ne peut pas être activé pour une invocation protégée.

La résolution du binding produit une BindingSnapshot immuable : route, capability, binding revision, état, version et digest de l'implémentation approuvée. La même snapshot est vérifiée par le ticket puis utilisée par l'invoker. Si elle change avant l'invocation, la tentative est annulée et doit être réautorisée.

### 13.4 Handles de fichiers et scopes natifs

Le contrôle doit porter sur l'objet effectivement consommé par l'agent. Le futur contrat doit transmettre le handle validé ou une référence opaque équivalente ; l'agent ne doit pas rouvrir le chemin par nom après validation.

Pour la première version, recommandation de refus explicite :
- Windows : namespaces device (`\\.\`, `GLOBALROOT`), Alternate Data Streams et UNC, sauf politique dédiée ;
- Linux : magic links, montages/bind mounts non autorisés et tout chemin dont la résolution sûre n'est pas démontrée.

Les versions Windows, noyaux Linux et systèmes de fichiers supportés doivent être nommés. `openat2()` n'est pas universel ; absence de la primitive retenue signifie refus, pas fallback permissif. La sémantique des hardlinks doit être choisie : scope par entrée de chemin ou par objet. Le test doit remplacer la cible entre autorisation et invocation et vérifier que le même handle initial est utilisé.

### 13.5 Working, délégation et intégrité des données

Le propriétaire du Working est injecté depuis le principal authentifié. Comme le JSON peut être modifié, son champ propriétaire ne constitue pas seul une preuve. Il faut stockage privé réellement isolé ou intégrité authentifiée avec clé protégée hors du fichier. Le modèle par compte OS ne sépare pas les processus du même compte.

IPOS → WorkingManager exige un DelegationContext non forgeable et à usage unique, limité à une opération exacte, un Working/requête, un scope, un principal d'origine, un délégataire, une décision parent et une échéance. Une délégation create ne donne aucun droit de pause, reprise, lecture ou annulation.

### 13.6 Transactions, révocation, anti-rollback et récupération

Définir explicitement les états PENDING, AUTHORIZED_AND_RESERVED, INVOCATION_COMMITTED, STARTED, COMPLETED et FAILED. La transition qui linéarise révocation et invocation doit être atomique et durable. Une révocation validée avant INVOCATION_COMMITTED entraîne un refus ; après commit, elle bloque les tentatives suivantes mais ne révoque pas rétroactivement l'invocation déjà engagée selon la politique v1 retenue.

Après crash, une réservation consommée ne doit jamais être rejouée automatiquement si l'état du lancement est ambigu. Les tests doivent injecter un crash entre chaque transition.

Une signature/MAC ne protège pas contre la restauration d'une ancienne copie authentique. Un checkpoint monotone indépendant du registre est requis si le système promet qu'une révocation ne peut pas être annulée par rollback.

### 13.7 Audit, verrouillage et temps

- Le reçu d'audit ALLOW doit être émis uniquement après la garantie de durabilité définie pour le système de fichiers et l'OS. Création, flush, remplacement, entrée du répertoire, rotation et récupération doivent être couverts.
- Un seul processus écrivain par répertoire est recommandé en v1, avec un verrou OS acquis par le moteur, bootstrap, CLI admin, scan, transport de consultation, maintenance et récupération.
- Les répertoires réseau ou synchronisés sont refusés tant que leur cohérence et leur verrouillage ne sont pas conçus.
- L'expiration exige une politique UTC, durée maximale, high-water mark temporel et détection de recul après redémarrage. Horloge incohérente = refus.
- Les empreintes de ressources dans l'audit doivent être des HMAC avec clé protégée si la corrélation stable est nécessaire ; un hash public facilite les attaques par dictionnaire.

### 13.8 Matrice complémentaire

Les cas AUTH-33 à AUTH-54 décrits dans le document principal doivent être ajoutés à la matrice de tests de cette carte. En particulier : échec d'impersonation, mutation de paramètres, rejeu d'ALLOW, manifeste sous-déclarant, substitution de binding, falsification du propriétaire Working, délégation rejouée, remplacement de cible fichier, namespaces device/ADS/magic links/montages, rollback de registre, crashs, révocation concurrente, durabilité du journal, concurrence CLI administrative et rollback d'horloge.

**Aucun de ces tests n'est déclaré exécuté.** La présente section est un contrat de conception à valider avant toute implémentation.

## 14. Identité effectivement retenue pour la V1

L'arbitrage utilisateur pour la V1 est un principal au niveau du compte système authentifié par le transport local (SID Windows ou identité utilisateur équivalente sur les plateformes prises en charge).

Conséquences pour cette carte :
- tous les clients IA exécutés sous le même compte système partagent le même principal et les mêmes grants ;
- aucun nom de client fourni dans le payload, PID seul ou nom de processus ne crée une identité distincte ;
- l'identité est injectée par la frontière de transport authentifiée ; si l'authentification du pair échoue, le principal est UNKNOWN et la requête est refusée ;
- cette frontière ne protège pas contre un processus hostile déjà lancé sous le même compte ;
- l'isolation par application est reportée et exigera un enrôlement/credential inter-processus résistant à l'usurpation et une séparation effective des privilèges ou processus.

Cet arbitrage de portée V1 ne diminue aucune autre exigence : invocation boundary central, DENY BY DEFAULT, audit préalable, binding et paramètres immuables, contrôle du scope sur le handle réellement utilisé, révocation/consommation transactionnelles et absence de rejeu après crash restent requis.

## 15. Vérification du chemin CLI au regard de D1/D2

**Base vérifiée :** `DARA-INTEGRATION-TEST-2026-12`, commit `6484ca5f4c0ec7cee84b2678e63690de9afbda17`.

### Faits confirmés

- `cli.main()` lit le JSON stdin et ne construit `AgentRequest` qu'avec `agent`, `action` et `input`.
- `AgentRequest` ne comporte aucun principal authentifié.
- `Coordinator.dispatch()` appelle directement `agent.handle()` après résolution du registre.
- Les commandes admin sont examinées avant le chemin JSON normal. Les fonctions de registre telles que `--index-register` et `--index-scan-inbox` ne passent pas par le Coordinator.
- Le serveur catalogue stdio est un point d'entrée distinct, limité aux actions de consultation allowlistées.

### Conséquence de conception

D1/D2 sont une décision de modèle d'identité, pas une fonctionnalité déjà présente. Dans le modèle CLI lancé sous le compte de l'utilisateur, le futur hôte doit capturer le contexte OS du processus et le transmettre séparément de la requête IA au point d'invocation. Si le binaire est exécuté comme service partagé, l'identité du compte service ne suffit pas à identifier le demandeur : authentification du pair par connexion obligatoire, sinon refus et topologie non supportée.

Les actions d'administration doivent avoir une politique opérateur distincte. La consultation publique du catalogue peut rester une exception explicitement limitée en lecture seule ; elle ne prouve aucun droit sur les autres routes.

## 16. Contrat de données commun

Les contrats détaillés des objets `PrincipalContext`, `BindingSnapshot`, `InvocationTicket`, `DelegationContext` et `AuditReceipt`, leurs sources de confiance, invariants et tests associés sont décrits dans [AUTHORIZATION-CONTRACTS-0.9A.md](AUTHORIZATION-CONTRACTS-0.9A.md).

**Statut :** proposition documentaire ; aucune classe correspondante n'est implémentée. Les contrats doivent être confrontés à la troisième revue indépendante avant d'être figés.

## 17. Décodage JSON et import implicite à l'initialisation

**Base examinée :** `DARA-INTEGRATION-TEST-2026-12`, commit `6484ca5f4c0ec7cee84b2678e63690de9afbda17`.

### 17.1 Clés JSON dupliquées

- `cli.main()` utilise `json.loads(raw)` sans hook de détection des clés dupliquées.
- `transport/catalog_stdio.py` utilise `object_pairs_hook=_reject_duplicate_keys` et renvoie `INVALID_JSON` lorsqu'une clé est répétée.
- Le futur point d'entrée de sécurité doit imposer le rejet récursif des clés dupliquées avant validation, canonicalisation, calcul d'empreinte et dispatch. Sinon, deux parseurs peuvent ne pas être d'accord sur la valeur effective d'un champ lié à l'invocation.
- Le payload principal doit aussi avoir un schéma racine fermé : `agent`, `action`, `input` et les seuls champs optionnels explicitement versionnés. Un champ `principal_id`, `operator_id`, `role` ou `approved` envoyé par l'IA ne devient jamais une preuve d'identité ou d'approbation.

### 17.2 Effets de bord avant lecture/traitement de la requête

Le chemin actuel présente cet ordre :

`cli.main() → create_coordinator() → create_capability_index() → sync_builtin_manifests() + scan_inbox() → lecture JSON stdin → Coordinator.dispatch()`

Le lancement `--serve-catalog-stdio` appelle également `create_capability_index()` avant de traiter les messages. `scan_inbox()` parcourt les manifestes JSON déposés par l'utilisateur et les enregistre dans le Capability Index.

Limites confirmées : `register_manifest()` valide les données ; un manifeste externe sans binding est enregistré en `NOT_BOUND`. Le code du manifeste n'est pas chargé ni exécuté par cette opération. L'effet observé est une mutation du registre et une possible modification des résultats catalogue/IPOS, pas une exécution de composant.

### 17.3 Classification à retenir

- Les six actions du protocole catalogue restent des opérations RPC de consultation.
- Le processus qui les sert peut néanmoins effectuer une synchronisation et une ingestion au démarrage ; il n'est donc pas entièrement sans effet de bord.
- Le lancement CLI JSON ordinaire peut aussi déclencher le scan avant même d'avoir lu ou authentifié la requête.
- Cette ingestion doit être séparée du chemin de lecture ou documentée comme une opération autonome, avec origine, validation, audit et limites explicites. Elle ne peut pas attribuer de binding, de permission ni de grant.
- Les commandes d'administration du Capability Index doivent rester distinctes de la route agent et disposer d'une frontière opérateur explicite avant qu'un contrôle d'accès soit revendiqué.

### 17.4 Tests complémentaires proposés

- **AUTH-55 :** clés JSON dupliquées à la racine et dans `input` ; rejet avant dispatch ; compteur agent = 0.
- **AUTH-56 :** champs racine inconnus/réservés ; aucun ne peut modifier PrincipalContext/OperatorContext ni créer un grant.
- **AUTH-57 :** démarrage du CLI et du catalogue avec manifeste dans inbox ; aucun import silencieux non attribué à une opération explicite ; l'élément externe reste NOT_BOUND et ne peut pas être invoqué.

Aucun de ces tests n'est déclaré exécuté. Les constats ci-dessus sont des faits statiques sur la base de référence ; la séparation d'ingestion est une exigence de conception à arbitrer.

## 18. Frontière opérateur et authentification d'une approbation

La frontière D1/D2 par compte OS authentifie le demandeur local mais ne prouve pas la présence humaine. Un processus IA exécuté sous le même SID/UID partage ce principal. Il ne peut donc pas s'accorder le rôle opérateur par un champ `operator_id`, `role` ou `approved=true`.

La future gestion des grants doit exiger un `OperatorContext` issu d'un canal de contrôle distinct et authentifié, ainsi qu'une `ApprovalRecord` à usage unique liée au digest exact de la demande. Le mécanisme concret reste D3 (ouvert) ; voir [AUTHORIZATION-CONTRACTS-0.9A.md](AUTHORIZATION-CONTRACTS-0.9A.md), section 12.

Les commandes locales de gestion du Capability Index (`--index-register`, `--index-scan-inbox`) ne sont pas des grants. Elles constituent néanmoins une surface de mutation distincte du dispatch agent et doivent avoir une politique administrative explicite. Ne pas les présenter comme protégées par le futur DPG tant qu'elles n'ont pas réellement traversé cette frontière.

**Tests proposés :** AUTH-58 à AUTH-60. Aucun test runtime n'a été exécuté.

## 19. Stockage et sérialisation des accès concurrents

La base de référence utilise des processus CLI courts ; il faut donc éviter de confondre « un seul écrivain à la fois » et « un seul processus DARA vivant ».

L'étude [AUTHORIZATION-STORAGE-OPTIONS-0.9A.md](AUTHORIZATION-STORAGE-OPTIONS-0.9A.md) compare JSON + verrou, SQLite local/WAL et broker résident. SQLite local/WAL est recommandé pour une étude prioritaire, pas choisi : ses transactions peuvent sérialiser les écritures de plusieurs processus sur le même hôte, mais WAL interdit le stockage réseau et ne protège pas contre le rollback d'une ancienne sauvegarde.

Si cette piste est retenue, grants, révocations, ticket consommé, invocation engagée et AuditReceipt doivent être dans la même transaction de la même base. Les erreurs de verrouillage/IO/disque plein entraînent un refus fermé. Les bindings du Capability Index ne sont pas automatiquement couverts par cette transaction ; il faut une preuve de révision cohérente au point de commit.

Tests proposés AUTH-61 à AUTH-67 : processus concurrents, course révocation/commit, SQLITE_BUSY, crashs autour du commit, restauration d'ancienne base, état WAL/SHM et essais natifs Windows/Linux. Aucun n'est exécuté.


## 20. Effets de bord de récupération Working au démarrage

La vérification du chemin réel de bootstrap révèle un second effet de bord de démarrage, distinct de l'import du Capability Index déjà décrit en section 17.

Dans `bootstrap.create_coordinator()`, après la création du `WorkingManager`, l'appel `recover_pending_events()` est exécuté avant que `cli.main()` lise la requête JSON sur stdin. Cette récupération parcourt les fichiers Working, republie les événements encore présents dans leurs outboxes vers DES, puis sauvegarde les acquittements dans les fichiers Working. Elle peut donc écrire dans le journal DES et modifier l'état de livraison des Workings avant même que la requête courante soit lue, validée ou authentifiée.

Ce comportement est une récupération de livraison d'événements, pas une exécution de tâche ni une décision d'autorisation. Le DES ne devient pas pour autant une autorité de sécurité. Il s'agit néanmoins d'un effet de bord persistant déclenché par le simple démarrage du chemin CLI normal.

**Exigences de conception à arbitrer :**
- classifier explicitement la récupération comme opération de maintenance interne au démarrage ;
- définir si elle peut s'exécuter avant l'authentification de la requête et quelle identité/contexte de processus l'autorise ;
- garantir que les erreurs ou corruptions de l'outbox ne provoquent ni perte silencieuse ni ouverture d'une route protégée ;
- distinguer la reprise de livraison DES de toute future reprise d'invocation : un événement en attente ne doit jamais être interprété comme un ordre de relancer une tâche ;
- décider si la récupération doit être déplacée dans une commande/service de maintenance explicite ou rester automatique avec une politique documentée.

**AUTH-68 (proposé, non exécuté) :** créer un Working avec un événement en attente, puis lancer le CLI normal avec une requête invalide ou non authentifiée. Observer les écritures DES et l'acquittement Working. Le résultat attendu doit correspondre à la politique explicitement retenue ; aucune tâche ni aucun adaptateur d'exécution ne doit être lancé. Répéter avec outbox corrompue et erreur de publication DES.

Le constat est statique sur la base `6484ca5f4c0ec7cee84b2678e63690de9afbda17`. Il ne prouve pas une exploitation ni une exécution de tâche.

## 21. Réconciliation de la troisième revue indépendante

Cette section complète les sections 11, 13 et 19–20 à la suite de la troisième revue statique. Elle ne modifie pas le code de base et ne transforme aucune proposition D3–D14 en décision acceptée.

### 21.1 D11 — sérialisation des transactions, pas verrou singleton implicite

Le CLI normal est lancé par processus et traite une requête avant de terminer. Plusieurs processus peuvent donc exister simultanément. Un verrou conservé pendant toute la durée de vie du CLI n'est pas équivalent à un verrou d'écriture pris par transaction : il bloquerait les autres lancements, sauf si un broker résident est introduit.

Deux topologies restent ouvertes :
- CLI multi-processus coopératifs utilisant une autorité transactionnelle locale commune ; les opérations sensibles relisent l'état courant après acquisition du writer lock et committent dans une transaction unique ;
- broker résident unique, avec IPC authentifiée par connexion et stockage possédé par le broker.

Un RLock Python ne coordonne pas des processus indépendants. Les commandes admin, bootstrap, maintenance, récupération, index, Working, DES et DPG ne doivent pas contourner l'autorité commune. D11 reste à arbitrer ; l'étude SQLite n'est qu'une recommandation provisoire.

### 21.2 Audit d'autorisation : séparation logique et transaction physique

L'Authorization Audit Store est distinct du DES par sa finalité, son schéma, son accès et son autorité logique. Pour un ALLOW, le reçu faisant autorité doit toutefois être écrit dans la même transaction physique que la consommation du ticket et l'état INVOCATION_COMMITTED. Un fichier ou une base séparée écrite après coup n'est qu'une projection, sauf protocole distribué explicitement conçu et démontré.

Le DES peut recevoir ensuite une projection/outbox. Il ne prouve pas à lui seul que l'autorisation a été correctement engagée. En cas d'échec de l'autorité transactionnelle, zéro appel adaptateur.

### 21.3 BindingSnapshot réellement consommée

Le flux actuel résout une route agent/action depuis AgentRegistry et ne consomme pas le runtime_binding du Capability Index. Le futur Invocation Boundary doit donc résoudre une fois, depuis une source de confiance, la capacité et sa cible effective. La même BindingSnapshot doit lier capability_id, agent/action exacts, révision/état du binding, digest de l'implémentation approuvée et référence de l'adaptateur résolu.

Le ticket doit référencer cette snapshot. Le commit revalide sa révision et son digest. L'invoker appelle la référence d'adaptateur issue de cette résolution ; il ne refait pas une sélection AgentRegistry ou Capability Index à partir des chaînes du payload après le commit. Si l'implémentation ne peut pas conserver la référence exacte, elle doit démontrer une revalidation atomique qui garantit le même mapping. Toute différence entraîne zéro appel.

### 21.4 Claim du dispatch et paramètres immuables

La transition INVOCATION_COMMITTED vers DISPATCH_CLAIMED doit être un changement d'état conditionnel atomique dans l'autorité transactionnelle. Un seul processus gagne le claim et peut tenter une seule remise. Après claim, crash ou réponse ambiguë signifie OUTCOME_UNKNOWN et aucun redispatch automatique.

Les paramètres doivent être canonisés en une représentation déterministe et immuable en profondeur. Une dataclass gelée contenant des dictionnaires ou listes mutables ne suffit pas. Le fingerprint, le ticket et l'adaptateur doivent consommer le même snapshot de paramètres ; aucune mutation après autorisation ne doit changer les données remises.

Pour les fichiers, identité du handle et stabilité du contenu sont deux garanties différentes. Le handle vérifié doit être celui consommé, mais si un autre processus peut modifier le même objet pendant la lecture, la conception ne doit pas revendiquer une photographie immuable du contenu. D6/D7 restent désactivées tant que les primitives et la sémantique ne sont pas définies.

### 21.5 Tests complémentaires

Les identifiants AUTH-55 à AUTH-68 sont déjà attribués dans les contrats existants. Les nouveaux cas utilisent AUTH-69 à AUTH-74 :

| ID | Scénario | Résultat requis |
| --- | --- | --- |
| AUTH-69 | Deux processus CLI concurrents écrivent l'état de sécurité | Sérialisation transactionnelle, aucune mise à jour perdue |
| AUTH-70 | Crash entre ticket, reçu ALLOW et état d'invocation | Atomicité physique ; aucun état partiellement autorisé |
| AUTH-71 | Binding remplacé après autorisation | Zéro appel à une cible différente de la BindingSnapshot engagée |
| AUTH-72 | Deux processus réclament le même dispatch | Un seul claim et une seule tentative de remise |
| AUTH-73 | Mutation d'un objet imbriqué après fingerprint | Paramètres consommés identiques au snapshot autorisé |
| AUTH-74 | Modification concurrente du contenu d'un fichier lu | Résultat conforme à la sémantique de stabilité ; sinon refus du scope |

Tous ces tests sont proposés, non exécutés. Ils doivent utiliser de vrais processus distincts lorsque la concurrence est en jeu, un adaptateur espion pour compter les remises et des tests natifs sur les plateformes prises en charge.

## 22. Protocole transactionnel et Invocation Boundary

Le contrat approfondi est décrit dans [AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md](AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md). La carte d'enforcement doit être lue avec ce protocole pour les décisions suivantes :

- la résolution de capacité, route et BindingSnapshot doit produire une seule cible de confiance ;
- le reçu ALLOW, la consommation du ticket et INVOCATION_COMMITTED sont atomiques dans une même autorité physique ;
- DISPATCH_CLAIMED est une transition conditionnelle distincte, gagnée par un seul processus ;
- l'adaptateur consomme les paramètres canoniques immuables et la référence exacte issue de la snapshot ;
- une invocation engagée ou réclamée n'est jamais redispatchée automatiquement après redémarrage ;
- les données Working et les effets externes non présents dans la base transactionnelle restent hors de l'atomicité SQL et doivent conserver un résultat ambigu lorsqu'il est impossible de le prouver.

AUTH-75 à AUTH-100 décrivent les tests transactionnels complémentaires. Ils sont proposés et non exécutés. Ce renvoi ne signifie pas que le DPG ou l'Invocation Boundary sont implémentés.

 
## 23. Constats G1 — raccordement aux chemins réels

L'audit adversarial G1 a confirmé que les contrats proposés ne sont pas encore appliqués par les chemins actuels. Le détail et les tests canoniques AUTH-101 à AUTH-111 sont enregistrés dans la section 24 de [AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md](AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md).

Points à ne pas perdre lors du futur découpage d'implémentation :
- Le `runtime_binding` du Capability Index n'est pas consommé par `Coordinator.dispatch()`, qui sélectionne aujourd'hui l'agent et l'action depuis `AgentRequest`. L'Invocation Boundary doit fournir une cible déjà résolue et interdire une seconde sélection libre.
- Les opérations `working.get_working`, `working.list_workings` et `working.get_schedule` ne sont pas toutes pures : elles peuvent vider l'outbox, écrire les fichiers Working et publier DES. Une permission `working.read` ne peut pas autoriser ces effets non déclarés.
- IPOS reçoit aujourd'hui un WorkingManager complet ; la future délégation doit avoir un point d'application concret et un accès limité à la création.
- AAVP contrôle un chemin puis l'ouvre ultérieurement par nom ; son indicateur `unchanged_during_read` repose sur des statistiques de chemin et ne prouve pas l'identité du handle ni une photographie immuable du contenu.
- Les manifestes externes sont parsés sans rejet des clés dupliquées et la taille est vérifiée par un accès chemin distinct de l'ouverture.
- Capability Index, Working et DES restent des stockages persistants séparés avec des verrous `RLock` locaux ; ils ne sont pas coordonnés par une future transaction DPG tant qu'un protocole explicite n'est pas conçu.

Le bootstrap effectue aussi des mutations de maintenance avant la lecture de la requête. Les routes admin et la récupération DES doivent rester des surfaces classifiées, sans les confondre avec l'invocation.

Ces constats statiques ne démontrent pas un contournement d'un DPG existant : aucun DPG d'exécution n'est présent à la base auditée. Ils empêchent cependant de considérer les contrats comme intégrés au runtime.
