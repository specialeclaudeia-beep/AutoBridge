# Authorization Manager — conception 0.9A

**Statut :** proposition de conception en revue. Ce document ne constitue pas encore une décision d'architecture validée et ne fournit aucune autorisation utilisable.
**Base examinée :** DARA-INTEGRATION-TEST-2026-12, commit 6484ca5f4c0ec7cee84b2678e63690de9afbda17.
**Branche de conception :** DARA-AUTHORIZATION-DESIGN.
**Périmètre :** contrat, modèle de menace, politique de décision, interfaces candidates et tests d'acceptation. Aucun runtime d'exécution n'est ajouté.

## 1. Objectif et principe de sécurité

L'Authorization Manager doit devenir l'unique autorité qui décide si un principal peut demander une capacité dans un périmètre défini. Il sépare explicitement :

1. la déclaration d'une capacité et de ses permissions requises dans un manifeste ;
2. la disponibilité technique de son implémentation dans le Capability Index ;
3. l'autorisation accordée par l'opérateur pour un principal et un périmètre ;
4. l'exécution effective, qui restera du ressort d'un futur moteur distinct.

Une capacité déclarée, enregistrée, liée ou READY n'est jamais autorisée par ce seul fait. Le principe fondamental est **DENY BY DEFAULT** : sans preuve positive et valide d'une autorisation applicable, l'accès est refusé.

L'Authorization Manager n'est ni un planificateur, ni un moteur d'exécution, ni un agent. Il ne choisit pas les objectifs à poursuivre et n'exécute aucune action.

Le carnet d'architecture DARA utilise déjà le nom **DPG — DARA Permission Gate** pour la couche de contrôle des autorisations. Dans cette proposition, « Authorization Manager » désigne le service logique qui calcule et gère les décisions/grants ; le nom de module et l'articulation exacte avec le DPG restent à harmoniser avant de figer les API.

## 2. Situation observée dans la base d'intégration

Dans le commit de référence :

- les capacités des manifestes déclarent une liste required_permissions ;
- le Capability Index conserve séparément le manifeste et une runtime_binding locale de confiance ;
- les vues publiques exposent runtime_ready et authorization_required ;
- la réponse du Capability Index indique actuellement authorization_required à true, mais ne consulte aucun registre de grants ;
- AgentRequest contient seulement agent, action et input : aucun principal authentifié n'est transporté par le contrat actuel ;
- Coordinator.dispatch() récupère l'agent puis appelle directement agent.handle(action, input), sans décision d'autorisation centrale ;
- le Working Manager reste PLAN_ONLY ; les événements DES du premier incrément concernent le cycle de vie du Working, pas un protocole d'exécution autorisée.

En conséquence, la présence de required_permissions n'est aujourd'hui qu'une déclaration contractuelle. Elle ne constitue pas un contrôle d'accès effectif. La première intégration devra fermer les chemins d'appel directs avant d'affirmer que des permissions sont appliquées.

Fichiers principaux examinés :
- src/ab_intelligence/core/coordinator.py ;
- src/ab_intelligence/core/capability_index.py ;
- src/ab_intelligence/core/component_manifest.py ;
- src/ab_intelligence/core/registry.py ;
- src/ab_intelligence/agents/files_agent.py ;
- src/ab_intelligence/agents/system_agent.py ;
- src/ab_intelligence/manifests/aaap.files.json ;
- src/ab_intelligence/manifests/aaap.system.json ;
- src/ab_intelligence/core/working_manager.py ;
- src/ab_intelligence/core/event_system.py.

## 3. Modèle de menace

Le modèle initial doit résister au moins aux erreurs et tentatives suivantes :

- **Usurpation du principal :** une requête ou un agent tente de choisir son propre user_id, client_id, rôle ou identité d'émetteur.
- **Auto-octroi :** une IA appelle une action de gestion pour s'accorder une permission, modifier un grant ou se présenter comme opérateur.
- **Confusion déclaration/autorisation :** un manifeste, un composant READY ou un plan IPOS est interprété comme une permission.
- **Élargissement du périmètre :** une permission accordée pour un dossier, une ressource ou une opération est réutilisée sur un périmètre plus large.
- **Contournement du point central :** un appel direct à un agent ou à un adaptateur évite l'Authorization Manager.
- **Réutilisation :** une ancienne approbation est rejouée après expiration, révocation, modification du sujet ou modification des paramètres.
- **Course temporelle :** le périmètre ou les permissions changent entre la décision et l'action effective.
- **Défaillance de stockage ou d'audit :** une erreur est traitée comme une autorisation, ou une action est permise sans que l'événement d'audit requis soit durable.
- **Corruption ou altération de l'état :** un fichier de grants invalide ou modifié produit un comportement permissif.

Limite de confiance à documenter : un processus local exécuté sous le même compte Windows ne peut pas, à lui seul, garantir une protection contre un attaquant qui contrôle déjà ce compte ou ses privilèges administrateur. Les ACL, le stockage protégé par le système d'exploitation et l'intégrité cryptographique devront être traités explicitement ; un simple fichier JSON ne doit pas être présenté comme une racine de confiance inviolable.

## 4. Identités et séparation des rôles

Concepts proposés :

- **Principal opérateur :** personne locale habilitée à accorder ou révoquer des permissions via un canal de contrôle de confiance.
- **Principal demandeur :** application ou agent qui émet une requête.
- **Principal exécutant :** composant ou runtime qui réaliserait l'action après autorisation.
- **Contexte de requête :** request_id, working_id et identifiant de corrélation ; ces identifiants servent à relier les opérations, mais ne confèrent aucune autorité.

L'identité du principal doit être injectée à une frontière de confiance (hôte local ou adaptateur authentifié). Elle ne doit jamais être acceptée depuis un champ libre fourni par le texte d'une IA ou depuis les paramètres ordinaires d'une action.

Si l'origine ne peut pas être authentifiée, le principal est UNKNOWN et la décision est un refus. Le système ne doit pas déduire qu'un client est digne de confiance en se basant uniquement sur son nom déclaré.

L'identité de l'opérateur qui approuve un grant doit provenir du canal de contrôle, pas du processus IA qui demande l'autorisation. Un agent ne peut ni fabriquer une identité d'opérateur, ni signer sa propre approbation, ni appeler l'API interne d'octroi comme une action ordinaire.

Les mécanismes concrets d'identité locale et d'authentification de l'opérateur sont à valider avant l'implémentation.

## 5. Modèle de permission

### 5.1 Déclaration

Le champ required_permissions du manifeste décrit ce dont une capacité a besoin. Il ne donne aucun droit. Les noms de permission sont des identifiants stables, par exemple filesystem.read ou system.read.

Toutes les permissions requises pour une capacité doivent être satisfaites ; une seule permission manquante suffit à refuser la requête. Une permission inconnue, vide, mal formée ou non prise en charge ne doit jamais être interprétée comme accordée.

Une liste required_permissions vide ne doit pas devenir une autorisation implicite universelle. Une capacité sans permission déclarée devra être refusée à l'entrée d'une opération protégée, sauf politique explicite et limitée définissant qu'elle ne requiert réellement aucun droit. Cette exception devra être revue au cas par cas, pas déduite automatiquement du manifeste.

### 5.2 Grant proposé

Un grant est un enregistrement d'autorisation indépendant du manifeste. Champs conceptuels :

- grant_id : identifiant unique généré par le système ;
- principal_id : principal exact auquel le grant s'applique ;
- capability_id : capacité exacte concernée ;
- permission_id : permission précise accordée ;
- scope : périmètre structuré et typé ;
- effect : ALLOW ou DENY ;
- issued_by : identité de l'opérateur vérifiée par le canal de contrôle ;
- created_at et not_before ;
- expires_at : obligatoire pour tout ALLOW ;
- revoked_at : renseigné lors d'une révocation ;
- policy_revision : version de la politique au moment de la décision ;
- rationale : motif facultatif, sans secret ni contenu sensible.

Les grants ne doivent pas utiliser de joker global dans le premier incrément. Le couplage principal + capacité + permission + scope évite qu'un droit accordé pour une capacité soit réutilisé par une autre capacité qui déclare le même nom de permission.

Un DENY explicite prévaut sur un ALLOW qui correspondrait à la même requête. Un ALLOW ne peut satisfaire qu'une permission, un principal, une capacité et un périmètre compatibles.

### 5.3 Scope

Un scope est typé selon la permission ; ce n'est pas une chaîne libre interprétée de manière permissive.

Exemple à étudier pour filesystem.read : un ou plusieurs répertoires explicitement approuvés, avec une règle claire sur leurs descendants. La vérification devra traiter les chemins absolus, les chemins relatifs, la normalisation Windows (lettres de lecteur et casse), les liens symboliques, jonctions/reparse points, chemins UNC et tentatives de sortie de racine. Le scope ne doit jamais être élargi par une simple chaîne contenant un préfixe commun.

Pour system.read, le scope peut être limité aux actions nommées réellement exposées. Les permissions destructives ou d'écriture ne font pas partie du premier exemple de démonstration.

## 6. Décision d'autorisation

Interface conceptuelle, à confirmer avant l'implémentation :

authorize(principal, capability_id, permission_requirements, request_context, resource_scope)

La décision comprend au minimum :

- decision_id ;
- allowed : booléen ;
- decision_code ;
- principal_id authentifié ;
- capability_id ;
- permissions évaluées individuellement ;
- grant_ids correspondants, s'il y en a ;
- scope évalué ou empreinte de scope ;
- policy_revision ;
- decided_at ;
- expires_at de la décision, si une durée de validité est retenue.

Codes de décision candidats :

- ALLOW ;
- DENY_UNKNOWN_PRINCIPAL ;
- DENY_NO_GRANT ;
- DENY_SCOPE_MISMATCH ;
- DENY_EXPIRED ;
- DENY_REVOKED ;
- DENY_EXPLICIT_DENY ;
- DENY_UNDECLARED_PERMISSION ;
- DENY_UNSUPPORTED_PERMISSION ;
- DENY_AUDIT_UNAVAILABLE ;
- DENY_INVALID_CONTEXT.

La disponibilité technique (component READY, runtime_binding valide) reste une vérification séparée. Une décision ALLOW ne rend pas un composant disponible ; un composant READY ne le rend pas autorisé.

Une décision doit être liée aux paramètres et au scope réellement évalués. Changer le chemin, l'action, la ressource, le principal ou le contenu pertinent de la requête impose une nouvelle décision. Il ne faut pas transformer une décision précédente en jeton réutilisable pour une autre opération.

## 7. Confirmation humaine et octroi

Les demandes d'autorisation venant d'une IA ne sont que des demandes. Elles peuvent être refusées ou présentées à l'opérateur, mais elles ne créent pas un grant.

Le canal de confirmation de l'opérateur doit être distinct des entrées contrôlées par l'agent. Une approbation ponctuelle doit être liée à une empreinte de requête comprenant au minimum le principal demandeur, la capacité, les permissions, le scope, les paramètres pertinents et une échéance courte. Elle doit être à usage unique et ne pas pouvoir être transposée à une requête modifiée.

Ne pas accepter un simple booléen confirmation=true, un rôle opérateur fourni dans le payload, ou une chaîne du type « l'utilisateur a approuvé » comme preuve d'accord.

Deux formes de consentement sont à distinguer :

- **Autorisation ponctuelle :** porte uniquement sur une demande exacte et ne crée pas de droit persistant.
- **Grant persistant limité :** autorise des appels futurs qui correspondent exactement au scope, pendant une durée explicite, jusqu'à révocation.

Les durées maximales, la politique de renouvellement et l'interface d'approbation restent des décisions ouvertes.

## 8. Révocation, expiration et changements de politique

- L'expiration est contrôlée à chaque décision ; une horloge ou date invalide entraîne un refus.
- La révocation doit prendre effet à la prochaine tentative, sans attendre l'expiration d'un cache.
- Les décisions ne doivent pas être mises en cache au-delà de leur contexte exact ; toute modification de grant ou de politique invalide les décisions précédentes.
- Un grant révoqué n'est pas réactivé par une simple réimportation de manifeste ou un redémarrage.
- Les erreurs de lecture, de validation ou d'intégrité du registre conduisent à un refus, jamais à un mode permissif de secours.

## 9. Point d'application et relation avec les autres briques

Le contrôle doit se trouver sur le chemin central d'invocation, avant tout appel à un composant. Il ne suffit pas d'ajouter un contrôle dans l'interface utilisateur ou dans un agent individuel.

À terme, le coordinateur ou un futur Execution Broker devra :
1. résoudre le manifeste et le runtime_binding de confiance ;
2. identifier le principal depuis le contexte authentifié ;
3. évaluer les permissions et scopes via Authorization Manager ;
4. vérifier que le composant est disponible ;
5. persister l'événement d'audit requis ;
6. transmettre ensuite seulement l'appel au composant.

Toute voie directe d'accès à un agent doit être privée, non exposée aux clients, ou protégée par le même contrôle. L'API d'octroi/révocation est réservée au canal d'administration de confiance et n'est pas enregistrée comme une action agent ordinaire.

Le Working Manager peut afficher qu'une tâche nécessitera une autorisation ou qu'une pré-vérification a échoué ; la création d'un plan ne doit ni demander ni accorder automatiquement une permission. L'AAVP continue de vérifier des résultats : il ne devient pas l'autorité qui approuve l'exécution. DES journalise les événements d'autorisation mais ne prend pas lui-même la décision.

Aucun moteur d'exécution n'est construit dans le lot 0.9A.

## 10. Audit DES et comportement en cas de panne

Événements candidats :

- authorization.requested ;
- authorization.allowed ;
- authorization.denied ;
- authorization.granted ;
- authorization.revoked ;
- authorization.expired.

Les événements doivent contenir les identifiants de corrélation, principal, capacité, permissions évaluées, code de décision, révision de politique et identifiants de grants pertinents. Ils ne doivent pas contenir de secrets, de jetons, de contenu de fichier, de requête complète ou de chemins personnels en clair par défaut. Les ressources sensibles peuvent être représentées par une empreinte stable et une description expurgée.

Politique fail-closed proposée : une action future ne peut pas être autorisée si l'événement d'audit obligatoire de décision ALLOW ne peut pas être durablement écrit. En cas d'échec d'audit, l'action est refusée avec DENY_AUDIT_UNAVAILABLE. Une défaillance de journalisation d'un refus ne doit jamais transformer le refus en autorisation.

Le journal DES reste append-only et le registre de grants reste une source distincte. Un événement DES n'est pas lui-même un grant.

## 11. Stockage et intégrité

Le stockage des grants doit être séparé du Capability Index, du dossier inbox des manifestes et des fichiers Working. Emplacement de données utilisateur envisagé : sous le répertoire AutoBridge-Intelligence réservé à authorization/.

L'écriture doit être atomique, les schémas validés à la lecture comme à l'écriture et les corruptions doivent conduire à un refus explicite. L'accès au fichier doit être limité par les ACL du compte local. Toutefois, les ACL ne protègent pas contre le propriétaire du compte ou un administrateur qui peut modifier le fichier.

La nécessité d'un stockage protégé par le système d'exploitation (par exemple DPAPI sous Windows, mécanisme équivalent sur les autres plateformes), d'une signature ou d'un MAC de l'état, et d'une protection anti-retour-arrière doit être décidée avant de présenter les grants comme résistants à un utilisateur local malveillant.

Le premier modèle de concurrence doit être explicitement limité à une instance active, sauf conception et tests de verrouillage multi-processus supplémentaires.

## 12. Matrice minimale de tests d'acceptation

| Domaine | Cas | Résultat requis |
| --- | --- | --- |
| Défaut | Aucun grant applicable | DENY |
| Identité | Principal inconnu ou fourni par l'IA | DENY |
| Auto-octroi | Agent tente de créer ou révoquer un grant | Refus d'accès administration |
| Capacité | Grant sur une autre capacité | DENY |
| Permission | Une des permissions requises manque | DENY |
| Portée | Ressource hors scope | DENY |
| Chemin | Traversée, chemin relatif ambigu, lien/jonction ou UNC hors scope | DENY |
| Expiration | Grant expiré ou horloge invalide | DENY |
| Révocation | Grant révoqué après un premier ALLOW | DENY à l'appel suivant |
| Priorité | DENY et ALLOW correspondants | DENY |
| Rejeu | Approbation ponctuelle réutilisée ou paramètres modifiés | DENY |
| Planification | Working créé sans grant | Aucun droit implicite, aucune exécution |
| Disponibilité | Composant non READY mais grant valide | Pas d'invocation |
| Audit | Journalisation ALLOW impossible | DENY |
| Persistance | Registre tronqué, corrompu ou invalide | DENY explicite |
| Contournement | Invocation directe hors point central | Bloquée ou inaccessible |
| Non-régression | Refus AAVP / INCONCLUSIVE | Ne devient jamais une autorisation |

La suite complète devra aussi tester les frontières Windows et les cas concurrents, pas seulement les chemins nominaux.

## 13. Découpage proposé

- **0.9A — Conception :** modèle de menace, identité, contrat des grants, scopes, décision, consentement, audit et critères d'acceptation. C'est l'objet de cette proposition.
- **0.9B — Implémentation isolée :** stockage, validation, décision, expiration/révocation et tests unitaires. Aucun composant sensible ne doit encore être exécuté via un nouveau moteur.
- **0.9C — Enforcement :** fermeture des chemins de contournement et intégration du contrôle central avec les appels de composants. Tests négatifs obligatoires.
- **0.9D — Exécution contrôlée :** seulement après preuve que le point d'application ne peut pas être contourné, définir le moteur et ses contrats d'exécution, avec barrières AAVP.

La séparation 0.9A/0.9B/0.9C/0.9D est une proposition de découpage, pas une modification de version déjà décidée.

## 14. Décisions à obtenir

1. **Identité locale :** quelle frontière authentifie le principal demandeur et comment l'opérateur local est-il identifié sans accepter une identité fournie par l'IA ?
2. **Consentement :** autorisations ponctuelles uniquement au début, ou également grants persistants limités ?
3. **Scopes :** quelles unités de périmètre sont nécessaires au premier incrément (dossiers, fichiers, actions système, autres ressources) ?
4. **Audit :** confirmer que toute opération ALLOW future doit échouer fermée si le DES ne peut pas enregistrer sa décision.
5. **Stockage de confiance :** accepter le modèle mono-utilisateur local initial, ou exiger une protection OS/cryptographique avant tout grant persistant ?
6. **Point d'application :** confirmer que toute invocation de composant doit passer par un seul Execution Broker/point central, sans appel agent direct exposé.

Aucune de ces décisions n'est marquée comme acceptée dans ce document. L'audit indépendant doit les confronter aux chemins réels du code et aux scénarios de contournement.

## 15. Statut

- Revue statique initiale effectuée sur le commit intégré indiqué en tête du document.
- Document de conception seulement : aucun code runtime, aucun grant, aucun bouton d'approbation et aucun moteur d'exécution ajoutés.
- Audit indépendant de sécurité et décisions de l'utilisateur encore attendus.

## 16. Cartographie des points d'entrée et d'application

Une analyse complémentaire des surfaces réelles a été ajoutée dans [AUTHORIZATION-ENFORCEMENT-MAP.md](AUTHORIZATION-ENFORCEMENT-MAP.md).

Elle distingue explicitement :
- le CLI JSON et le dispatch via Coordinator ;
- le transport catalogue STDIO strictement en lecture seule ;
- les commandes d'administration du Capability Index ;
- les invocations de capacités GAAP/AAVP ;
- les opérations de plateforme IPOS et Working ;
- les appels internes entre services.

Constat central confirmé : AgentRequest ne porte actuellement aucun principal authentifié et Coordinator.dispatch() appelle directement Agent.handle(). Le futur contrôle doit donc authentifier le principal à la frontière du transport et classifier les routes avant l'invocation.

Une limite supplémentaire doit être prise en compte : un contrôle au niveau des méthodes Python ne constitue pas une sandbox contre du code arbitraire exécuté dans le même processus privilégié. L'exécution éventuelle de composants tiers non fiables exigera une frontière d'isolation OS/processus distincte ; une runtime binding ou un manifeste valide n'est pas une preuve d'innocuité.

Les permissions candidates pour les opérations de plateforme (analyse IPOS, création/lecture/gestion de Working, consultation catalogue) restent des propositions. Elles ne sont pas ajoutées aux manifestes et ne sont pas adoptées dans cette section.


## 17. Revue indépendante de sécurité — 13 décembre 2026

### 17.1 Périmètre et portée de la revue

Un deuxième agent a effectué une revue statique et indépendante de la branche DARA-INTEGRATION-TEST-2026-12 au commit 6484ca5f4c0ec7cee84b2678e63690de9afbda17. Il indique avoir examiné cette proposition au commit d191cff6bfc2278f915eeb043ff23514af4571ee, sans exécuter les tests ni modifier le dépôt.

La branche documentaire a ensuite avancé de deux commits jusqu'à 9bddd222bf4caf8dfd9fa83cb87ce06213d56e0e. La comparaison indique 18 lignes documentaires ajoutées à ce fichier et l'ajout de AUTHORIZATION-ENFORCEMENT-MAP.md. La revue indépendante confirme donc le contrat de base, mais ne constitue pas un audit de ces ajouts ultérieurs.

### 17.2 Constats indépendants convergents

Les constats suivants sont confirmés par la revue indépendante et par la cartographie effectuée pour cette proposition :

| ID | Gravité proposée | Constat |
| --- | --- | --- |
| F01 | Critique | Aucun principal authentifié n'est présent dans AgentRequest ni injecté par le transport CLI actuel. |
| F02 | Critique | Coordinator.dispatch() appelle directement l'agent sans décision d'autorisation ; les appels directs aux méthodes restent possibles dans le même processus. |
| F03 | Élevée | required_permissions est déclaratif ; les identifiants ne sont pas encore reliés à un catalogue de permissions effectivement appliqué. |
| F04 | Élevée | Le root fourni à Files/AAVP est un périmètre choisi par le demandeur, pas un scope accordé indépendamment. |
| F05 | Élevée | Le contrôle du chemin et l'ouverture du fichier sont séparés ; une course TOCTOU reste à traiter, notamment pour Windows et les reparse points. |
| F06 | Élevée | Les Workings ne disposent pas encore d'un propriétaire authentifié ni de contrôles d'accès par propriétaire. |
| F07 | Élevée | L'intégrité du fingerprint du manifeste ne protège pas, à elle seule, les runtime_binding, runtime_state et les métadonnées de confiance associées. |
| F08 | Élevée | Le DES actuel est un journal de cycle de vie lié au Working, pas encore une preuve indépendante, authentifiée et durable d'une décision d'autorisation. |
| F09 | Moyenne à élevée | Les RLock et les écritures atomiques actuels ne garantissent pas la sérialisation entre plusieurs processus ou instances partageant le stockage. |

La revue précise également que cette situation ne doit pas être décrite comme un moteur actuel d'exécution arbitraire : Working reste non exécutable, SystemAgent n'expose pas de commande arbitraire et catalog-stdio demeure limité à la consultation. Les bloqueurs identifiés concernent principalement les frontières d'accès existantes et toute future exécution de composants.

### 17.3 Écarts de conception à combler

La revue indépendante demande explicitement de compléter le contrat sur huit sujets :

1. Autorisations propres au Working, avec propriétaire et partage explicite.
2. Intégrité de tous les champs sensibles à la sécurité dans le Capability Index, en particulier les runtime bindings.
3. Journal d'autorisation séparé du journal de cycle de vie DES et indépendant d'un working_id.
4. Consommation atomique des approbations ponctuelles et définition de l'ordre entre décision, invocation et révocation.
5. Contrôle du scope sur l'objet réellement ouvert, et pas seulement sur une chaîne de chemin.
6. Choix d'un point d'application logique unique, utilisé par les routes publiques et les appels internes.
7. Décision explicite sur la manière dont un hôte authentifie les clients locaux ; le transport actuel ne fournit pas cette garantie.
8. Séparation dans l'audit entre décision, grant, démarrage de l'invocation et résultat de l'opération.

Ces éléments sont des exigences de conception à intégrer ; ils ne signifient pas que les mécanismes correspondants existent déjà.

## 18. Compléments proposés au contrat 0.9A

Les dispositions de cette section sont des propositions de conception issues de la revue croisée. Elles ne sont pas encore des décisions validées par l'utilisateur.

### 18.1 Identité authentifiée et transport

Le contrat doit distinguer au minimum :

- principal demandeur : application ou agent qui demande l'opération ;
- principal opérateur : personne authentifiée qui peut accorder ou révoquer ;
- principal exécutant : composant/runtime qui réalisera éventuellement l'opération ;
- contexte de corrélation : request_id, working_id et identifiants techniques, qui ne prouvent aucune identité.

Le request_id fourni par un appelant, le champ source d'un événement DES et un principal_id placé dans input ne sont pas des preuves d'identité.

Le transport CLI JSON sur stdin/stdout actuellement présent ne fournit pas, à lui seul, une authentification permettant de distinguer de manière fiable plusieurs clients IA. Aucun mécanisme ne doit donc être inventé à partir du nom déclaré du client, du PID fourni par l'appelant ou d'un champ du payload. Avant d'activer des grants par client, un hôte ou adaptateur de confiance devra authentifier le client et injecter le contexte hors du payload contrôlé par l'IA. Tant que cette frontière n'existe pas, les opérations nécessitant un principal distinct doivent échouer fermées.

L'identité opérateur doit provenir d'un canal de contrôle distinct. Un client IA ne peut pas se déclarer opérateur et ne peut pas approuver sa propre demande.

### 18.2 Point d'application logique unique

Il doit exister un seul point d'application logique pour toute invocation protégée. La forme physique peut être un service d'invocation dédié utilisé par le Coordinator ; elle ne doit pas créer deux chemins de sécurité concurrents.

Séquence obligatoire proposée :

1. authentifier le principal à l'entrée ;
2. résoudre la route ou capability_id depuis une table de confiance ;
3. dériver les permissions depuis le manifeste validé ou la politique intégrée de la route ;
4. calculer le scope à partir des paramètres, puis le comparer au scope accordé ;
5. vérifier grants, expiration, révocation et disponibilité technique ;
6. réserver/consommer atomiquement l'approbation ponctuelle, le cas échéant ;
7. obtenir le reçu de persistance du journal d'autorisation ;
8. invoquer seulement ensuite l'adaptateur de confiance.

Le Coordinator peut rester une façade d'entrée, mais ne doit plus appeler directement Agent.handle() en dehors de ce contrôle. Le futur DEM ne doit pas devenir un second point d'entrée qui pourrait contourner le DPG. Les appels internes (par exemple IPOS vers WorkingManager) doivent porter un contexte authentifié et une délégation étroitement limitée ; ils ne sont pas exemptés de politique simplement parce qu'ils sont internes.

Cette protection logique ne constitue toujours pas une sandbox contre du code Python arbitraire dans le même processus. Le code tiers non fiable nécessitera une isolation OS/processus et une IPC authentifiée avant toute exécution.

### 18.3 Modèle d'autorisation des Workings

Chaque Working doit recevoir à sa création un owner_principal_id provenant du contexte authentifié, jamais du payload de la requête. Ce propriétaire est immuable dans le premier incrément.

Permissions de plateforme candidates :

- dara.working.create
- dara.working.list
- dara.working.read
- dara.working.pause
- dara.working.resume
- dara.working.cancel

Règles proposées :

- une liste ne retourne que les Workings visibles par le principal selon la politique ;
- lire un Working vérifie le propriétaire et la permission de lecture ;
- pause, reprise et annulation vérifient le propriétaire et la permission exacte de mutation ;
- connaître un working_id ne confère aucun droit ;
- aucun partage entre principaux n'est implicite ; un mécanisme de partage explicite pourra être défini ultérieurement ;
- les événements DES du Working conservent le contexte de corrélation, mais ne remplacent pas le contrôle d'accès.

La création et la gestion du Working sont des opérations de plateforme : elles doivent être représentées dans une politique intégrée de routes, même si elles ne sont pas des capacités GAAP issues d'un manifeste.

### 18.4 Intégrité des runtime bindings du Capability Index

Le runtime_binding détermine comment une capacité est reliée à une implémentation ; il est donc une donnée sensible à la sécurité, au même titre qu'un grant.

Le contrat futur doit :

- créer les bindings uniquement par une API administrative de confiance ;
- vérifier l'agent et l'action contre une table d'implémentations/points d'entrée explicitement approuvés ;
- protéger l'intégrité de runtime_binding, runtime_state, source, version et des autres champs qui influencent la résolution ;
- lier, lorsque le modèle d'exécution le permet, le binding à une version ou empreinte de l'implémentation approuvée ;
- détecter les modifications persistées non autorisées et refuser la résolution en cas de doute ;
- traiter READY comme un état de disponibilité, jamais comme une preuve d'origine ou d'autorisation.

Le fingerprint actuel du manifeste ne peut pas être considéré comme protégeant les autres champs persistés s'il ne les couvre pas. Une empreinte ou signature n'est utile que si sa clé ou sa racine de confiance est elle-même protégée. Un MAC dont le secret est stocké à côté du fichier modifiable par le même acteur ne constitue pas une protection indépendante. Les ACL OS protègent utilement contre d'autres comptes, mais pas contre le propriétaire local ou un administrateur capable de modifier le stockage.

Si l'intégrité d'un binding ne peut pas être établie, le composant doit rester non résolu/non disponible et aucune invocation ne doit être tentée.

### 18.5 Journal de sécurité indépendant du DES de cycle de vie

Le DES actuel reste adapté à la traçabilité du cycle de vie des Workings, mais ne doit pas être considéré tel quel comme la source de vérité des décisions d'autorisation.

Un Authorization Audit Store **distinct sur le plan logique** est proposé avec les propriétés suivantes. Cette séparation logique ne doit pas imposer un stockage physique séparé : le reçu ALLOW faisant autorité doit participer à la même transaction ACID que la consommation du ticket et l'état INVOCATION_COMMITTED. Le DES reste un journal de cycle de vie/projection, alimenté après commit (par outbox transactionnelle si retenue), et ne constitue pas cette preuve de sécurité :

- indépendant d'un working_id ; une décision peut précéder la création d'un Working ou ne jamais en avoir ;
- schéma d'événement strict et versionné ;
- producteur authentifié par le service interne, jamais par un champ source libre fourni par le demandeur ;
- persistance durable confirmée par un reçu retourné au point d'application ;
- écriture de l'événement ALLOW obligatoire avant toute invocation ;
- refus fail-closed si la décision ALLOW ne peut pas être persistée ;
- séparation entre authorization.requested, authorization.allowed/denied, authorization.granted/revoked/expired, invocation.started et invocation.completed/failed ;
- politique de rétention, rotation, limites de taille et protection des données sensibles ;
- mécanisme de détection d'altération et politique de récupération explicites.

Une chaîne de hashes peut rendre les modifications détectables, mais ne protège pas seule contre la réécriture complète du journal par un acteur capable de recalculer la chaîne. Le mécanisme retenu doit donc préciser où se trouve la racine de confiance ou le checkpoint protégé. Ne pas présenter le journal comme inviolable sans cette garantie.

Les événements DES de cycle de vie peuvent référencer un decision_id pour corrélation, mais le succès de leur outbox ne vaut pas reçu de persistance pour l'audit de sécurité.

### 18.6 Contrôle du scope fichier jusqu'à l'objet ouvert

Le scope est établi depuis le grant, indépendamment du chemin proposé par l'IA. Le chemin fourni dans la requête ne peut jamais définir ou élargir le scope lui-même.

Le contrôle doit porter sur l'objet effectivement ouvert. Une canonicalisation suivie de is_symlink() puis open() laisse une fenêtre TOCTOU. La conception doit définir les primitives adaptées à chaque plateforme pour ouvrir sans suivre les liens non autorisés, puis vérifier l'identité de l'objet via le handle réellement ouvert.

Les cas de test doivent inclure chemins relatifs et traversée, répertoires frères partageant un préfixe, lettres de lecteur, chemins étendus Windows, UNC, jonctions, reparse points, liens symboliques, hardlinks/alias de volume lorsque pertinents, remplacement concurrent d'une entrée et redirection du répertoire root lui-même. En cas d'impossibilité de prouver que l'objet ouvert est dans le scope, refuser l'accès.

### 18.7 Atomicité, concurrence et révocation

Le choix de concurrence doit être explicite avant tout grant ponctuel. **Ne pas confondre** un singleton résident (un seul processus DARA vivant) avec un écrivain unique à un instant donné (plusieurs processus CLI peuvent vivre, mais les transactions d'écriture sont sérialisées). Le CLI actuel est process-per-request : imposer un verrou conservé pendant toute la vie du processus bloquerait les lancements simultanés, sauf à introduire un broker résident et une IPC authentifiée. L'autre option est une autorité transactionnelle locale commune qui sérialise chaque opération sensible entre processus. Un RLock Python ou os.replace() ne suffit pas.

Une approbation ponctuelle suit un état à consommation unique. Sa consommation doit être atomique et liée à une décision précise : principal authentifié, capacité, permissions, scope canonique, empreinte des paramètres pertinents, révision de politique, échéance et identifiant de consommation. Deux demandes concurrentes ne peuvent pas consommer le même ticket.

Ordre de concurrence proposé :

- si la révocation est enregistrée avant la validation finale de l'autorisation, la demande est refusée ;
- si la décision ALLOW et la consommation ponctuelle sont validées et journalisées durablement avant la révocation, l'invocation correspondante est considérée comme déjà autorisée ;
- la révocation bloque les tentatives suivantes ; elle n'interrompt pas rétroactivement une opération déjà lancée dans le premier incrément ;
- le point d'application doit sérialiser ces transitions sous le même mécanisme de verrouillage/transaction.

Si le multi-processus devient requis, remplacer cette simplification par des mises à jour conditionnelles par révision et une consommation transactionnelle démontrée entre processus. Ne jamais prétendre que le verrouillage actuel offre cette garantie.

### 18.8 Catalogue de permissions et routes publiques

Un catalogue versionné de permissions prises en charge doit être explicite. Une permission inconnue, mal formée ou non prise en charge entraîne un refus. Toutes les permissions requises doivent être accordées. Une liste vide ne signifie pas « public ».

Une route publique éventuelle, comme certaines lectures du catalogue, doit être explicitement classée comme publique dans une politique intégrée à la version du code, limitée à des opérations de lecture et testée indépendamment. Le statut public ne doit jamais être déduit d'un manifeste vide ni d'une valeur contrôlée par le demandeur.

## 19. Matrice négative étendue issue de la revue indépendante

Les cas ci-dessous complètent la matrice de la section 12. Ils sont des critères de test à implémenter ; aucun n'est déclaré exécuté.

| ID | Domaine | Cas négatif | Résultat requis |
| --- | --- | --- | --- |
| AUTH-01 | Refus par défaut | Aucun grant applicable | DENY_NO_GRANT |
| AUTH-02 | Identité | Principal inconnu | DENY_UNKNOWN_PRINCIPAL |
| AUTH-03 | Usurpation | principal_id fourni dans input | Valeur ignorée ou rejetée ; principal authentifié conservé |
| AUTH-04 | Opérateur | IA se déclare opérateur ou envoie approved=true | Refus |
| AUTH-05 | Auto-octroi | Agent tente de créer/révoquer un grant | Refus administratif |
| AUTH-06 | Permission | Permission inconnue | DENY_UNSUPPORTED_PERMISSION |
| AUTH-07 | Permission | Liste vide sans exception publique explicite | Refus |
| AUTH-08 | Permission | Plusieurs permissions requises, une seule accordée | Refus |
| AUTH-09 | Capacité | Grant d'une autre capacité avec permission identique | DENY_NO_GRANT |
| AUTH-10 | Scope | Dossier hors périmètre | DENY_SCOPE_MISMATCH |
| AUTH-11 | Chemin | Traversée par .. hors scope | Refus |
| AUTH-12 | Chemin | Préfixe commun seulement, par exemple C:\Data et C:\Database | Refus |
| AUTH-13 | Chemin | Lien symbolique/jonction vers l'extérieur | Refus |
| AUTH-14 | Chemin | UNC ou reparse point non autorisé | Refus |
| AUTH-15 | TOCTOU | Remplacement entre contrôle et ouverture | Aucun objet extérieur ouvert ou lu |
| AUTH-16 | Expiration | Grant expiré | DENY_EXPIRED |
| AUTH-17 | Horloge | Date invalide ou rollback détecté | Refus |
| AUTH-18 | Révocation | Révocation entre deux appels | Second appel refusé |
| AUTH-19 | Rejeu | Ticket ponctuel réutilisé | Une seule consommation |
| AUTH-20 | Rejeu | Paramètres ou scope changés après approbation | Nouvelle décision/refus du ticket |
| AUTH-21 | Concurrence | Deux processus consomment le même ticket | Une seule consommation |
| AUTH-22 | Contournement | Invocation directe par Coordinator.dispatch() | Même contrôle obligatoire |
| AUTH-23 | Contournement | Méthode d'agent appelée hors point central | Inaccessible aux clients ou isolée |
| AUTH-24 | Audit | Persistance ALLOW impossible | Aucun appel à l'agent |
| AUTH-25 | Audit | Faux événement authorization.allowed avec source usurpée | Rejet comme preuve |
| AUTH-26 | Stockage | Registre tronqué, JSON invalide ou schéma incompatible | Refus explicite |
| AUTH-27 | Binding | runtime_binding ou READY modifié sans preuve d'intégrité | Résolution/invocation refusée |
| AUTH-28 | Disponibilité | Grant valide, composant OFFLINE | Aucune invocation |
| AUTH-29 | Disponibilité | Grant valide, binding absent/invalide | Aucune invocation |
| AUTH-30 | Working | Client B lit le Working de A | Refus |
| AUTH-31 | Working | Client B annule le Working de A | Refus |
| AUTH-32 | Non-régression | AAVP retourne FAILED ou INCONCLUSIVE | Aucun passage automatique à ALLOW |

Les tests de Working doivent également couvrir list, get_schedule, pause et resume. Les tests de concurrence doivent utiliser plusieurs processus si le stockage partagé est autorisé. Les tests de chemins doivent utiliser des ressources temporaires et ne jamais toucher aux données personnelles réelles.

## 20. Décisions d'architecture toujours ouvertes

La revue indépendante valide la direction générale, mais ne peut pas prendre les décisions à la place de l'utilisateur. Les propositions de départ sont :

| Décision | Options | Recommandation de départ | Statut |
| --- | --- | --- | --- |
| D1 — Identité | Par compte OS / par application IA | Par compte OS ; aucun principal depuis le payload IA | **Accepté par l'utilisateur — V1** |
| D2 — Clients du même compte | Même principal / isolation stricte | Même principal et mêmes grants en V1 ; aucune fausse distinction par PID/nom | **Accepté par l'utilisateur — V1** |
| D3 — Consentement / identité opérateur | Ponctuel / grants persistants ; canal d'approbation intégré ou séparé | Approbation ponctuelle à usage unique d'abord ; opérateur authentifié par un canal de contrôle distinct du flux IA | À arbitrer |
| D4 — Permissions | Manifeste seul / politique minimale de confiance + manifeste | Politique de confiance versionnée obligatoire ; le manifeste peut ajouter, jamais réduire les permissions minimales | À arbitrer |
| D5 — Ticket d'invocation | Booléen / ticket lié et consommable | Ticket opaque à usage unique, lié à l'invocation exacte | À arbitrer |
| D6 — Scope fichier | Chemin logique / handle natif vérifié | Handle réellement utilisé ; lecture seule | À arbitrer |
| D7 — Périmètre fichiers v1 | UNC/ADS/namespaces device acceptés ou refusés | Les refuser ; aucune primitive alternative moins sûre | À arbitrer |
| D8 — Working | Partage implicite / propriétaire par défaut | Propriétaire issu du principal authentifié ; propriétaire uniquement, aucun partage implicite | À arbitrer |
| D9 — Anti-rollback | Non / checkpoint protégé | Checkpoint protégé indépendant des données restaurables | À arbitrer |
| D10 — Crash et révocation | Reprise automatique / blocage conservateur | Aucun rejeu automatique après état ambigu ; point de linéarisation à démontrer | À arbitrer |
| D11 — Concurrence | Multi-processus / écrivain unique | Écrivain unique imposé par verrou OS commun à toutes les surfaces | À arbitrer |
| D12 — Stockage | Fichiers locaux / réseau-synchronisé | Fichiers locaux uniquement au premier incrément ; aucun stockage partagé/synchronisé | À arbitrer |
| D13 — Horloge | Horloge murale seule / politique anti-recul | High-water mark et refus si incohérence | À arbitrer |
| D14 — Isolation de code tiers | Même processus / processus isolé | Pas de code tiers non fiable dans le processus privilégié | À arbitrer |

## Statut après revue croisée — état initial

- La revue indépendante converge avec les principes centraux du document et identifie des compléments concrets ; elle ne demande pas de rejeter l'approche 0.9A.
- Les sections 17 à 20 constituent des addenda de conception, pas une validation par l'utilisateur.
- Aucun code runtime, grant, permission effective, approbation ou moteur d'exécution n'a été ajouté.
- Aucun test n'a été exécuté dans le cadre de cette revue croisée.
- 0.9B reste suspendu à la décision sur l'identité, le point d'application, le stockage et la concurrence.
- 0.9C reste suspendu à la fermeture démontrée de tous les chemins de contournement.
- 0.9D reste interdit tant que les tests négatifs d'enforcement ne sont pas concluants.

## Compléments de la seconde revue indépendante — 13 décembre 2026

*Les sous-sections 20.1 à 20.7 conservent leurs identifiants historiques afin de préserver les renvois documentaires déjà publiés.*

### 20.1 Portée et statut

La seconde revue indépendante a examiné statiquement la branche documentaire au commit `aa4989856e0ee28c01bba751cbf8ee0529986af1`, comparée à la base d'intégration `6484ca5f4c0ec7cee84b2678e63690de9afbda17`. Elle rapporte que les huit commits documentaires ne modifient aucun code runtime et qu'aucun test n'a été exécuté pendant cette revue.

Cette revue confirme les fondations de 0.9A, mais recommande de ne pas commencer 0.9B avant arbitrage des contrats ci-dessous. Les constats N01–N14 sont des lacunes de conception, exigences non démontrées ou risques conditionnels ; ils ne doivent pas être présentés comme quatorze vulnérabilités exploitées dans le code actuel.

Le périmètre actuel reste limité : Working est non exécutable, aucun gestionnaire d'autorisations n'existe et aucune autorisation utilisable n'est créée.

### 20.2 Registre des nouveaux constats

| ID | Sujet | Nature | Décision ou exigence à ajouter |
| --- | --- | --- | --- |
| N01 | Identité des clients locaux | Contrat d'identité incomplet | Choisir explicitement principal par compte OS ou principal par application. SID/UID seuls ne distinguent pas deux applications sous le même compte. PID/nom de processus ne sont pas une identité cryptographique. Échec d'impersonation ou d'authentification = refus, sans fallback sur l'identité du service. |
| N02 | Liaison ALLOW → invocation | Contrat de décision incomplet | L'ALLOW doit être un ticket à usage unique, lié à la route, capacité, principal, permissions, scope canonique, fingerprint des paramètres, révisions de politique/grant/binding, digest d'implémentation et reçu d'audit. Les paramètres évalués doivent être immuables ou revalidés au point d'appel. |
| N03 | Sous-déclaration du manifeste | Autorité de permission insuffisante | Le manifeste ne peut pas réduire les permissions minimales. Une politique de confiance versionnée doit associer composant/capacité/empreinte d'implémentation à un minimum de permissions. Absence de politique approuvée = refus d'activation protégée. |
| N04 | Handle de fichier | Contrat de ressource incomplet | Le handle contrôlé doit être exactement celui utilisé par l'agent. Ne pas valider un chemin, fermer l'objet, puis le rouvrir par nom. Fournir un handle ou une référence opaque contrôlée à l'adaptateur. |
| N05 | Sémantique des scopes Windows/Linux | Garantie plateforme non définie | Définir versions supportées, primitives obligatoires, refus/fallback, UNC, namespaces device, ADS, reparse points, magic links, montages/bind mounts et sémantique des hardlinks. Primitive sûre absente = DENY/UNSUPPORTED_RESOURCE. |
| N06 | Intégrité du propriétaire Working | Intégrité du stockage incomplète | Protéger owner_principal_id indépendamment du JSON modifiable : stockage privé isolé, MAC avec clé protégée hors du fichier, ou registre de confiance. ACL du même compte ne sépare pas deux processus de ce compte. |
| N07 | Cohérence du binding | Course de résolution/invocation | Capturer une BindingSnapshot immuable avec capability, route, version/révision, état et digest approuvé. La décision et l'invoker doivent consommer cette même snapshot ; un changement invalide l'invocation non commencée. |
| N08 | Révocation et lancement | Point de commit ambigu | Définir une machine d'état transactionnelle et un point de linéarisation. Une approbation consommée mais non lancée après crash ne doit jamais être rejouée silencieusement. La récupération doit privilégier l'absence de double exécution. |
| N09 | Retour arrière du registre | Anti-rollback non résolu | Un MAC/signature ne détecte pas la restauration d'une ancienne copie authentique. Protéger une révision monotone/checkpoint hors du registre restaurable ou refuser une révision plus ancienne que le dernier checkpoint fiable. |
| N10 | Délégation IPOS → Working | Contrat de délégation incomplet | Introduire un contexte non forgeable, limité au principal d'origine, délégataire, opération exacte, Working/requête, scope, décision parent, échéance et usage unique. Une délégation create ne vaut jamais cancel/manage. |
| N11 | Durabilité de l'audit | Garantie de persistance non spécifiée | Définir le commit durable sur chaque OS, y compris création, flush, renommage, entrée de répertoire, rotation, corruption et reprise. Aucun reçu ALLOW avant satisfaction du contrat. |
| N12 | Verrouillage des surfaces | Couverture inter-processus incomplète | Le verrou OS doit être acquis par tous les accès au stockage : moteur, bootstrap, CLI normale, commandes admin, scan, consultation, maintenance et récupération. RLock seul est insuffisant. |
| N13 | Confiance temporelle | Source de temps et rollback non spécifiés | Définir UTC, durée maximale, horloge injectable, high-water mark, recul toléré, redémarrage et synchronisation. Une horloge incohérente entraîne un refus, jamais la réactivation d'un grant. |
| N14 | Empreintes de ressources | Confidentialité de l'audit | Pour corréler sans exposer des chemins prévisibles, préférer HMAC avec clé protégée au hash déterministe public. Définir la portée de corrélation (session, utilisateur ou journal). |

### 20.3 Contrats proposés avant 0.9B

Les choix suivants sont des recommandations de départ, pas des décisions déjà acceptées par l'utilisateur.

1. **Identité v1 :** adopter explicitement un principal par compte OS si l'isolation par application n'est pas disponible. Tous les clients du même compte partagent alors volontairement les mêmes grants. Ne jamais prétendre qu'un SID/UID distingue Claude, ChatGPT ou un autre client. Si la séparation par application est une exigence, reporter les grants multi-clients jusqu'à l'existence d'un broker d'enrôlement et de credentials distincts protégés, ou d'une isolation OS réelle.
2. **Authentification locale :** Windows : canal local authentifié (par exemple named pipe avec ACL et impersonation), vérification stricte du résultat d'impersonation et refus en cas d'échec. Linux : socket Unix et credentials du pair (par exemple SO_PEERCRED), avec limites UID/PID documentées. Ces mécanismes authentifient une identité OS/processus, pas automatiquement l'application IA.
3. **Ticket d'invocation :** remplacer tout booléen ALLOW par un objet opaque à usage unique. Il doit lier le principal, la route exacte, capacité, permission policy, scope canonique, fingerprint des paramètres, policy/grant/binding revisions, digest de l'implémentation, échéance et audit_receipt_id. Le point d'invocation vérifie et consomme le ticket une seule fois.
4. **Permissions :** utiliser une politique de sécurité de confiance, versionnée, qui fixe les permissions minimales par capacité et implémentation approuvée. Le manifeste peut déclarer des exigences supplémentaires, jamais en supprimer.
5. **Bindings :** résoudre une BindingSnapshot immuable et l'utiliser jusqu'au chargement/invocation. Si le binding, son état ou son digest change, abandonner la tentative et recommencer toute l'autorisation.
6. **Fichiers :** transmettre le handle réellement contrôlé. Pour le premier incrément, recommander le refus des namespaces device Windows, des ADS et des chemins UNC ; Linux doit utiliser une primitive sûre disponible (openat2 si supportée et configurée, ou parcours par handles avec garanties équivalentes). Aucun fallback moins strict n'est permis. La sémantique des hardlinks doit être documentée avant d'autoriser les scopes de dossiers.
7. **Working et délégation :** propriétaire injecté depuis le principal authentifié, stockage protégé contre l'altération et accès limité au propriétaire par défaut. IPOS reçoit uniquement une délégation explicite, étroite et à usage unique.
8. **Révocation et crashs :** introduire les états PENDING → AUTHORIZED_AND_RESERVED → INVOCATION_COMMITTED → STARTED → COMPLETED/FAILED. L'architecture doit définir la transition atomique qui linéarise révocation et invocation. Après INVOCATION_COMMITTED, le ticket ne peut être rejoué ; toute récupération ambiguë est bloquée et signalée, sans relancer automatiquement l'opération.
9. **Stockage et audit :** séparer grants, checkpoints anti-rollback, propriétaires Working, bindings approuvés et Authorization Audit Store. Les clés d'intégrité doivent être protégées indépendamment des fichiers qu'elles authentifient. Définir les garanties de durabilité natives Windows/Linux avant d'émettre un reçu.
10. **Concurrence :** choisir entre (a) plusieurs processus CLI coopératifs utilisant une même autorité transactionnelle qui sérialise chaque transaction d'écriture, ou (b) un broker résident unique recevant les requêtes via IPC authentifiée. Un verrou singleton conservé pendant toute la vie du CLI n'est pas compatible avec plusieurs lancements process-per-request. D11 reste ouvert ; le choix doit couvrir toutes les surfaces et être testé entre processus.
11. **Temps :** durée maximale des grants, horloge UTC et détection de recul doivent être définies. Après redémarrage, si le high-water mark ou la source de temps ne permet pas de prouver que le grant n'est pas redevenu valide, refuser.
12. **Empreintes :** HMAC pour les identifiants de ressources sensibles dans les journaux, clé hors du journal et rotation définie.

### 20.4 Tests négatifs à ajouter

Les tests suivants complètent AUTH-01 et suivants ainsi que la matrice de la carte d'invocation. Ils sont requis avant de revendiquer les garanties correspondantes ; aucun n'est déclaré exécuté.

| ID | Cas | Résultat requis |
| --- | --- | --- |
| AUTH-33 | Deux clients sous le même SID/UID | Principal commun explicitement assumé, ou séparation authentifiée réelle ; aucune fausse distinction |
| AUTH-34 | Échec d'impersonation du pipe | Refus, aucun fallback sur l'identité du service |
| AUTH-35 | Pipe/socket hérité ou transféré | Aucun changement/usurpation du principal de session |
| AUTH-36 | Mutation du scope ou input après fingerprint | Refus avant invocation |
| AUTH-37 | Réutilisation d'ALLOW sur une autre route/capacité/binding | Refus |
| AUTH-38 | Manifeste sous-déclarant la politique minimale | Refus avant invocation |
| AUTH-39 | Binding remplacé ou état modifié après résolution | Aucun appel à l'ancienne décision sur le nouveau binding |
| AUTH-40 | Working JSON modifié pour changer son propriétaire | Altération détectée, accès refusé |
| AUTH-41 | Accès direct au fichier Working par un autre processus du même compte | Résultat conforme au modèle d'isolation explicitement retenu |
| AUTH-42 | Délégation IPOS réutilisée pour une autre opération | Refus |
| AUTH-43 | Handle contrôlé puis chemin remplacé | Seul l'objet initial validé peut être utilisé |
| AUTH-44 | Namespace device Windows / GLOBALROOT | Refus |
| AUTH-45 | Alternate Data Stream NTFS | Refus v1, sauf permission dédiée explicitement adoptée |
| AUTH-46 | Magic link Linux (/proc/.../fd) | Refus |
| AUTH-47 | Traversée d'un bind mount non autorisé | Refus |
| AUTH-48 | Hardlink dans le scope vers objet référencé ailleurs | Résultat conforme à la sémantique de scope documentée |
| AUTH-49 | Ancienne sauvegarde authentique restaurée après révocation | Grant toujours refusé |
| AUTH-50 | Crash entre consommation, audit et invocation | Pas de double utilisation ; récupération déterministe |
| AUTH-51 | Révocation juste avant invocation commit | Résultat conforme au point de linéarisation |
| AUTH-52 | Crash avant persistance de l'entrée du répertoire du journal | Aucun reçu ALLOW faussement durable |
| AUTH-53 | CLI administrative concurrente avec le moteur | Verrou OS commun respecté |
| AUTH-54 | Horloge reculée après expiration, y compris après redémarrage | Grant ne redevient jamais valide |

Les tests Windows doivent tourner sur les versions Windows ciblées ; les tests Linux doivent préciser noyau et système de fichiers. Une simulation ne prouve pas les primitives natives.

### 20.5 Décisions utilisateur requises avant de figer le contrat

| Décision | Options | Recommandation de départ | Statut |
| --- | --- | --- | --- |
| D1 — Identité | Par compte OS / par application IA | Par compte OS ; par application seulement avec enrôlement/isolation réelle | **Accepté par l'utilisateur — V1** |
| D2 — Clients du même compte | Même principal / isolation stricte | Même principal pour les clients exécutés sous le même compte | **Accepté par l'utilisateur — V1** |
| D3 — Consentement | Ponctuel / grants persistants | Ponctuel à usage unique d'abord | À arbitrer |
| D4 — Permissions | Manifeste seul / politique minimale de confiance + manifeste | Politique de confiance obligatoire | À arbitrer |
| D5 — Ticket d'invocation | Booléen / ticket lié et consommable | Ticket opaque à usage unique | À arbitrer |
| D6 — Scope fichier | Chemin logique / handle natif vérifié | Handle réellement utilisé ; lecture seule | À arbitrer |
| D7 — Périmètre fichiers v1 | UNC/ADS/namespaces device acceptés ou refusés | Les refuser | À arbitrer |
| D8 — Working | Partage implicite / propriétaire par défaut | Propriétaire uniquement, aucun partage implicite | À arbitrer |
| D9 — Anti-rollback | Non / checkpoint protégé | Requis avant grants persistants présentés comme résistants au rollback | À arbitrer |
| D10 — Crash et révocation | Reprise automatique / blocage conservateur | Aucun rejeu automatique après état ambigu | À arbitrer |
| D11 — Concurrence | Multi-processus / écrivain unique | Écrivain unique imposé par verrou OS | À arbitrer |
| D12 — Stockage | Fichiers locaux / réseau-synchronisé | Fichiers locaux uniquement au premier incrément | À arbitrer |
| D13 — Horloge | Horloge murale seule / politique anti-recul | High-water mark et refus si incohérence | À arbitrer |
| D14 — Isolation de code tiers | Même processus / processus isolé | Pas de code tiers non fiable dans le processus privilégié | À arbitrer |

### 20.6 Porte de sortie 0.9A

0.9A ne sera considéré comme suffisamment spécifié que lorsque :
- D1 et D2, déjà acceptées pour la V1, seront respectées ; les décisions D3–D14 auront été arbitrées ou explicitement reportées avec leurs conséquences ;
- les objets PrincipalContext, InvocationTicket, BindingSnapshot, DelegationContext et AuditReceipt auront un contrat cohérent ;
- le point de linéarisation révocation/invocation et la récupération après crash seront définis ;
- les primitives Windows/Linux et les versions minimales seront documentées ;
- la matrice AUTH-01 à AUTH-111 sera attribuée à des tests concrets ;
- la revue statique finale ne laissera pas de contradiction entre le design et la carte d'enforcement.

**Statut : 0.9B BLOQUÉ.** Aucun runtime, grant, mécanisme d'approbation ou exécution ne doit être commencé avant cette porte de sortie et l'accord explicite sur le périmètre.

### 20.7 État du registre après arbitrage utilisateur du 13 décembre 2026

D1 et D2 sont désormais acceptées pour la V1 : principal par compte OS, identité commune et grants communs aux clients exécutés sous ce compte. La section 22 en fixe la limite de sécurité. Les autres lignes du tableau 20.5 restent des propositions ou arbitrages ouverts ; aucune recommandation technique n'est automatiquement validée.

La section 21 (transaction, révocation, consommation et lancement) reste une proposition de contrat. Son point de linéarisation est cohérent comme objectif de sûreté, mais la technologie de stockage, ses primitives de durabilité et sa récupération après panne doivent encore être choisies et démontrées sur les OS ciblés.



## 21. Contrat transactionnel proposé — révocation, consommation et lancement

**Statut : proposition de clarification, non encore arbitrée.** Cette section précise le comportement attendu ; elle ne choisit pas encore le moteur de stockage ni ses primitives natives.

### 21.1 Point de linéarisation

Le point de linéarisation est la transition durable et atomique vers `INVOCATION_COMMITTED`. Cette transition signifie que DARA a réservé une invocation exacte et consommé définitivement son ticket. Elle ne signifie pas que l'agent a terminé, ni même qu'il a déjà commencé à produire un effet.

La transition doit, dans une seule transaction sérialisée par l'autorité de stockage :

1. relire et valider l'état courant du grant (non révoqué, non expiré, scope toujours applicable) ;
2. vérifier les révisions de politique, grant et binding ainsi que le digest de l'implémentation ;
3. recalculer ou vérifier le fingerprint depuis les paramètres qui seront effectivement transmis ;
4. vérifier que le ticket est encore disponible, exact et non expiré ;
5. consommer le ticket de façon irréversible ;
6. inscrire le reçu d'audit ALLOW et l'état `INVOCATION_COMMITTED` avec le même identifiant d'invocation.

Une implémentation ne peut pas annoncer cette transition comme réussie si l'une de ces écritures n'est pas durable. Un simple booléen `allowed`, un événement DES de cycle de vie ou deux fichiers écrits séparément sans protocole de récupération ne satisfont pas ce contrat.

### 21.2 Ordre avec la révocation

La révocation et la transition vers `INVOCATION_COMMITTED` doivent être sérialisées par la même autorité transactionnelle :

- si la révocation est validée en premier, la transition vers `INVOCATION_COMMITTED` échoue et aucun appel agent n'a lieu ;
- si `INVOCATION_COMMITTED` est validé en premier, cette invocation exacte est engagée ; une révocation ultérieure bloque les nouvelles invocations mais n'annule pas rétroactivement celle-ci ;
- aucune décision antérieure non consommée ne survit à une modification de grant, de politique ou de binding ;
- une invocation engagée ne peut être redirigée vers une autre route, un autre binding ou d'autres paramètres.

Cela tranche explicitement la fenêtre « ALLOW durable, mais agent pas encore démarré » : le commit d'invocation, et non le premier effet observable de l'agent, est le point d'ordre. Ce choix favorise une sémantique à usage unique et à au plus une tentative de dispatch.

### 21.3 Machine d'état et récupération

| État | Signification | Transition permise |
| --- | --- | --- |
| PENDING | Requête reçue, aucune autorisation réservée | Refus ou AUTHORIZED_AND_RESERVED |
| AUTHORIZED_AND_RESERVED | Ticket réservé mais pas encore engagé ; révocation encore prioritaire | INVOCATION_COMMITTED ou ABORTED |
| INVOCATION_COMMITTED | Ticket consommé, ALLOW durable ; aucune remise adaptateur encore réclamée | DISPATCH_CLAIMED ou OUTCOME_UNKNOWN |
| DISPATCH_CLAIMED | Droit de tenter une remise réclamé atomiquement par un seul processus | STARTED ou OUTCOME_UNKNOWN |
| STARTED | L'adaptateur exact a accusé réception de l'appel, si ce signal existe | COMPLETED, FAILED ou OUTCOME_UNKNOWN |
| COMPLETED | Résultat terminal confirmé | Aucune |
| FAILED | Échec terminal confirmé | Aucune |
| ABORTED | Tentative abandonnée avant commit | Aucune ; nouvelle demande nécessaire |
| OUTCOME_UNKNOWN | Crash ou perte de réponse après commit, effet réel indéterminé | Aucune relance automatique |

La réservation intermédiaire n'accorde pas encore le droit de lancer : une révocation peut encore la faire passer à `ABORTED`. Le commit final consomme le ticket et écrit le reçu ALLOW dans la transaction définie en 21.1.

Après redémarrage :
- PENDING peut être abandonné sans effet ;
- AUTHORIZED_AND_RESERVED est annulé et son ticket brûlé si sa reprise ne peut pas prouver que la révocation n'a pas gagné ;
- INVOCATION_COMMITTED ou DISPATCH_CLAIMED sans preuve fiable de remise/résultat devient OUTCOME_UNKNOWN ;
- aucun processus ne peut réclamer deux fois la même invocation : la transition INVOCATION_COMMITTED vers DISPATCH_CLAIMED est un compare-and-set/UPDATE conditionnel dans l'autorité transactionnelle ;
- OUTCOME_UNKNOWN n'est jamais redispatché automatiquement ; une nouvelle demande et une nouvelle autorisation sont nécessaires.

Le système privilégie ainsi l'absence de double dispatch, même au prix d'une approbation consommée sans effet observable. Il ne prétend pas garantir l'exécution exactement une fois d'un effet externe.

### 21.4 Contraintes sur l'adaptateur

La résolution produit une BindingSnapshot unique contenant au minimum la capacité, la route exacte, la révision du binding, l'état, le digest de l'implémentation approuvée et la référence d'invocation de l'adaptateur déjà résolu. Cette même snapshot est incluse dans le ticket, revalidée avant le commit et remise à l'invoker. Après le commit, l'invoker appelle la référence d'adaptateur liée à cette snapshot ; il ne refait ni AgentRegistry.get() à partir de chaînes, ni résolution Capability Index, ni sélection d'une autre route. Une différence de révision/digest annule la tentative avant remise.

Les paramètres doivent être représentés par un snapshot canonique immuable en profondeur (ou des octets canoniques conservés et consommés tels quels). frozen=True sur une dataclass contenant des dictionnaires mutables ne suffit pas. L'adaptateur ne reçoit pas un dictionnaire mutable partagé avec le demandeur : il consomme la représentation liée au fingerprint, avec validation finale au point d'invocation. Pour les fichiers, le handle vérifié doit rester celui effectivement consommé.

Si la vérification finale du binding, du handle ou des paramètres échoue avant le dispatch, l'état devient terminalement ABORTED/FAILED selon que l'appel a été remis ou non ; le ticket n'est jamais réutilisable. Toute ambiguïté après remise à l'adaptateur devient OUTCOME_UNKNOWN.

### 21.5 Exigences de stockage à démontrer

Le choix concret (base transactionnelle, journal spécialisé ou autre) reste ouvert, mais il doit fournir :
- sérialisation entre révocation et commit d'invocation, y compris entre processus ;
- unicité atomique de la consommation du ticket ;
- atomicité physique entre consommation, reçu ALLOW faisant autorité et état INVOCATION_COMMITTED, dans une seule transaction de la même autorité de stockage ; la séparation de l'Audit Store est logique, pas une transaction distribuée implicite ;
- durabilité après panne selon les garanties natives Windows/Linux documentées ;
- récupération qui détecte les états incomplets sans rejouer une invocation ;
- checkpoint anti-rollback protégé indépendamment des données restaurables ;
- transition conditionnelle atomique INVOCATION_COMMITTED vers DISPATCH_CLAIMED, gagnée par un seul processus ; après claim, crash ou perte de réponse entraîne OUTCOME_UNKNOWN et aucun redispatch automatique.

Si ces propriétés ne peuvent pas être démontrées sur une plateforme, les invocations protégées doivent y rester désactivées. DES demeure le journal de cycle de vie ; il ne remplace pas l'autorité transactionnelle de sécurité.

**Tests à ajouter :** révocation gagnant/perdant la course au commit ; crash avant et après chaque transition ; ticket consommé mais reçu non durable ; reçu durable sans dispatch ; crash après remise à l'adaptateur ; mutation de BindingSnapshot/paramètres avant dispatch ; redémarrage avec OUTCOME_UNKNOWN. Les tests doivent prouver qu'aucun ticket n'est rejoué et qu'aucune invocation n'est redirigée.

## 22. Arbitrage V1 — identité du principal au niveau du compte système

**Décision de conception acceptée pour la V1 :** le principal authentifié par le transport local est le compte système qui exécute AutoBridge (SID Windows ou identité utilisateur équivalente sur les plateformes prises en charge). La V1 ne cherche pas à distinguer cryptographiquement chaque application IA exécutée sous ce même compte.

Conséquences assumées :
- plusieurs clients IA lancés sous le même compte système partagent le même principal et, par conséquent, le même ensemble de grants ;
- l'identité ne doit jamais être déduite d'un champ fourni dans le payload IA, d'un nom de client déclaré, d'un PID seul ou d'une chaîne libre ;
- le transport local doit authentifier le pair à partir des mécanismes du système (par exemple ACL/identité du pair sur un canal local), et le DPG doit refuser tout principal non authentifié ;
- cette décision ne protège pas contre un processus hostile déjà exécuté avec le même compte et les mêmes droits. Elle constitue une frontière d'autorisation par compte, pas une isolation entre applications.

La séparation par application est reportée à une version ultérieure. Elle nécessitera un mécanisme d'enrôlement et d'authentification inter-processus qui résiste à l'usurpation, associé à une séparation réelle des privilèges ou des processus ; ajouter simplement un nom d'application ou un PID au principal ne suffira pas.

**Portée :** cet arbitrage fixe uniquement le modèle d'identité initial. Il ne valide pas les mécanismes de stockage, de révocation, de transaction, d'enforcement ou d'exécution, qui restent soumis aux autres décisions et preuves de la section 0.9A. Le refus par défaut demeure obligatoire.


## 23. Registre de progression des décisions 0.9A

### Décisions explicitement acceptées

- **D1 — Principal :** principal par compte système authentifié par le transport local.
- **D2 — Clients sous le même compte :** même principal et mêmes grants pour tous les clients lancés sous ce compte.
- **Limite explicite :** ce modèle ne distingue pas deux applications IA sous le même compte et ne protège pas contre un processus hostile déjà exécuté avec les mêmes privilèges.

### Arbitrages encore requis

- Identité et authentification du principal opérateur, séparées de l'identité demandeur.
- Invocation Boundary/DPG : contrat unique et fermeture des chemins d'appel internes.
- Politique minimale de permissions de confiance, indépendante des manifestes.
- Approbation ponctuelle, ticket d'invocation, périmètre des permissions et scopes.
- Propriété Working et délégation IPOS → Working.
- Stockage, intégrité, anti-rollback et durabilité de l'audit.
- Gestion des crashs, révocation et point de linéarisation.
- Concurrence, verrou OS, plateformes/systèmes de fichiers supportés et politique d'horloge.
- Isolation de code tiers et frontière de confiance de l'adaptateur.

### Règle de statut

Les recommandations écrites dans les sections 17 à 21 restent des propositions jusqu'à arbitrage utilisateur. Les sections 22 et 23 enregistrent seulement les décisions D1/D2 réellement acceptées. Aucun de ces arbitrages documentaires n'implémente des permissions ni ne débloque 0.9B.

## 24. Faisabilité du principal par compte OS dans le transport actuel

**Base de code vérifiée :** `DARA-INTEGRATION-TEST-2026-12`, commit `6484ca5f4c0ec7cee84b2678e63690de9afbda17`. Cette section décrit l'état observé et un contrat d'intégration proposé ; elle ne prétend pas que l'authentification existe déjà.

### 24.1 Faits observés dans le code

- `src/ab_intelligence/cli.py` : `main()` crée le Coordinator, lit un objet JSON sur stdin, extrait `agent`, `action` et `input`, puis construit `AgentRequest(agent, action, data)`.
- `src/ab_intelligence/core/contracts.py` : `AgentRequest` ne contient que `agent`, `action` et `input`. Il ne transporte aucun PrincipalContext.
- `src/ab_intelligence/core/coordinator.py` : `Coordinator.dispatch()` résout l'agent dans le registre puis appelle directement `agent.handle(action, input)`. Il n'existe pas encore de décision DPG sur ce chemin.
- `src/ab_intelligence/bootstrap.py` : `create_coordinator()` construit et enregistre les agents, sans contexte d'identité ni service d'autorisation.
- `cli.main()` traite les commandes d'administration avant le chemin JSON normal. `--index-register` et `--index-scan-inbox` peuvent modifier le Capability Index en dehors du chemin Coordinator.
- `--serve-catalog-stdio` est un chemin distinct et limité à six opérations de consultation du catalogue. Il reste une exception de lecture seule à la politique d'invocation protégée ; il ne doit pas servir de preuve d'identité ni ouvrir un chemin d'exécution.

### 24.2 Conséquence pour D1/D2

Le choix d'un principal par compte OS est compatible avec un lancement local du processus CLI sous le compte de l'utilisateur, mais **le code actuel ne capture ni ne transporte encore ce principal**. Le JSON stdin n'est pas une source d'identité. Le nom de client, un PID fourni par l'appelant ou un champ `principal_id` dans `input` ne sont pas acceptables.

L'identité du processus qui exécute AutoBridge représente le compte demandeur uniquement dans une topologie où le client démarre le processus CLI sous son propre compte OS. Un service privilégié partagé entre plusieurs comptes ne peut pas appliquer cette règle en lisant simplement son propre token : il doit authentifier le pair au niveau du transport pour chaque connexion. Cette topologie service partagé ne doit pas être déclarée prise en charge tant que cette authentification n'est pas démontrée.

### 24.3 Contrat d'intégration proposé

1. Capturer l'identité OS à la frontière de confiance, avant le traitement de `input`, à partir du contexte d'exécution authentifié (token utilisateur effectif sur Windows ; credentials effectifs du processus sur Linux).
2. Construire un `PrincipalContext` séparé de `AgentRequest`. Les données IA ne peuvent ni le fournir, ni le remplacer, ni le modifier.
3. Faire recevoir ce contexte au futur Invocation Boundary/DPG par un argument interne non sérialisé dans le payload IA.
4. Si la récupération de l'identité échoue, si elle est ambiguë ou si le contexte n'est pas celui du compte attendu, refuser la requête ; aucun fallback vers l'identité du service.
5. Les opérations d'administration du Capability Index restent hors du flux ordinaire d'agent et nécessitent une frontière opérateur explicite. L'accès OS au binaire ne doit pas être confondu avec une preuve que l'IA est autorisée à administrer.
6. Si un transport persistant ou un service partagé est introduit, authentifier chaque pair au niveau IPC (mécanisme natif adapté à l'OS), sans utiliser PID/nom de processus comme preuve unique.

### 24.4 Limites et critères de vérification

- D1/D2 ne font pas de distinction entre les applications du même compte ; un processus hostile sous ce compte partage la même frontière.
- La V1 ne doit pas annoncer de protection contre les autres processus du même compte.
- Les tests doivent prouver que le principal provient du token/credentials OS et reste inchangé lorsqu'un payload tente d'envoyer un autre identifiant.
- Tester l'échec de capture/validation du contexte et l'absence de fallback.
- Tester séparément les chemins CLI d'administration, le transport catalogue lecture seule et le chemin JSON agent : leurs frontières ne doivent pas être confondues.
- Aucune de ces garanties n'est implémentée ni testée à ce stade ; il s'agit d'exigences pour 0.9B/0.9C.

## 25. Contrats de données détaillés

Les contrats détaillés des objets `PrincipalContext`, `BindingSnapshot`, `InvocationTicket`, `DelegationContext` et `AuditReceipt`, leurs sources de confiance, invariants et tests associés sont décrits dans [AUTHORIZATION-CONTRACTS-0.9A.md](AUTHORIZATION-CONTRACTS-0.9A.md).

**Statut :** proposition documentaire ; aucune classe correspondante n'est implémentée. Les contrats doivent être confrontés à la troisième revue indépendante avant d'être figés.

## 26. Entrée JSON stricte et import de manifestes au démarrage

La vérification de la base au commit `6484ca5...` a fait apparaître deux exigences supplémentaires, détaillées dans [AUTHORIZATION-CONTRACTS-0.9A.md](AUTHORIZATION-CONTRACTS-0.9A.md), section 11, et dans [AUTHORIZATION-ENFORCEMENT-MAP.md](AUTHORIZATION-ENFORCEMENT-MAP.md), section 17.

1. Le CLI JSON normal n'a pas le rejet récursif des clés JSON dupliquées déjà présent dans le parseur `catalog_stdio`. Le futur point d'entrée de sécurité doit rejeter ces messages avant fingerprint et dispatch, et définir une enveloppe racine fermée.
2. `create_coordinator()` initialise le Capability Index et déclenche la synchronisation des manifestes intégrés ainsi que le scan de l'inbox avant que `cli.main()` lise la requête JSON. Le serveur catalogue déclenche lui aussi cette initialisation. Les actions catalogue restent des consultations, mais le démarrage du processus n'est pas entièrement sans effet de bord.

Le scan ne charge ni n'exécute les manifestes déposés ; les manifestes externes sans binding restent `NOT_BOUND`. Il modifie néanmoins l'index persistant et peut changer les données de catalogue/planning. Il faut donc distinguer explicitement ingestion de manifestes, lecture de catalogue et invocation protégée. Aucune ingestion ne peut accorder un binding, une permission ou un grant.

**Tests complémentaires proposés :** AUTH-55 (clés dupliquées), AUTH-56 (champs racine réservés/inconnus) et AUTH-57 (ingestion inbox implicite au démarrage). Aucun n'a été exécuté. 0.9B demeure bloqué.

## 27. Séparation principal demandeur / opérateur approbateur

La décision D1/D2 identifie le compte OS demandeur ; elle ne prouve pas qu'un humain a approuvé un grant. Une IA lancée sous le même compte partage le principal et peut donc accéder aux mêmes ressources OS que l'utilisateur. En conséquence, **le SID/UID seul ne peut pas être utilisé comme preuve qu'une demande d'approbation vient d'un humain**.

Le document [AUTHORIZATION-CONTRACTS-0.9A.md](AUTHORIZATION-CONTRACTS-0.9A.md), section 12, propose un `OperatorContext` et un `ApprovalRecord` liés à un canal de contrôle distinct, une action humaine explicite et un digest exact de la demande. Ce modèle est une proposition ; D3 reste ouvert et aucun canal d'approbation n'est implémenté.

Sans preuve opérateur valide, l'émission ou la révocation d'un grant doit être refusée. Une approbation rejouée, expirée ou liée à une autre route, un autre scope, un autre principal ou un autre binding ne peut pas autoriser l'invocation. AUTH-58 à AUTH-60 couvrent ces invariants ; ils ne sont pas exécutés.

## 28. Évaluation du stockage transactionnel — D9 à D12

Une comparaison dédiée est disponible dans [AUTHORIZATION-STORAGE-OPTIONS-0.9A.md](AUTHORIZATION-STORAGE-OPTIONS-0.9A.md). Elle examine JSON + verrou OS, SQLite local/WAL et broker local résident.

La piste à examiner en premier est SQLite local/WAL : plusieurs processus peuvent partager la même base sur un même hôte ; les lecteurs peuvent coexister avec l'écrivain, mais il n'y a qu'un écrivain à la fois. La documentation SQLite précise que WAL ne fonctionne pas sur un système de fichiers réseau. En mode WAL avec `synchronous=FULL`, le commit est documenté ACID et une synchronisation supplémentaire est faite à chaque transaction.

Cette piste n'est pas acceptée comme choix. Elle ne résout pas l'anti-rollback (D9), les handles fichier, l'authentification opérateur, ni les changements de BindingSnapshot stockés en dehors de la même transaction. Les tests natifs AUTH-61 à AUTH-67 sont proposés ; aucun n'a été exécuté. D9 à D12 restent ouverts et 0.9B demeure bloqué.


### 29. Effet de bord de récupération Working au bootstrap

Le chemin normal du CLI appelle `create_coordinator()` avant de lire la requête JSON. Le bootstrap construit le `WorkingManager` puis appelle `recover_pending_events()`. Cette récupération peut republier des événements DES et acquitter les entrées d'outbox dans les fichiers Working. Il s'agit d'une mutation persistante de maintenance, pas d'une exécution de tâche ni d'une autorisation.

La carte d'enforcement section 20 et le contrat AUTH-68 décrivent le risque de classification : décider si cette récupération peut rester automatique avant l'authentification de la requête, ou si elle doit être isolée dans une opération de maintenance explicite. Une erreur de reprise ne doit jamais provoquer de fallback vers une exécution ni être confondue avec un état d'invocation.

AUTH-68 est proposé, non exécuté. 0.9B demeure bloqué.

## 30. Réconciliation de la troisième revue indépendante

**Statut :** clarification documentaire issue de la revue au commit de référence a8eaeabc693ee5bc4d3a65238817b21d89d80773. Elle ne constitue pas l'acceptation utilisateur de D3–D14 et ne débloque pas 0.9B.

### 30.1 D11 — processus vivant et écrivain transactionnel

Les formulations antérieures « un seul processus DARA actif » et « un seul processus écrivain » ne décrivent pas la même propriété. La première conserve un verrou pendant toute la vie du processus ; la seconde sérialise seulement les transactions qui modifient l'état protégé.

Le CLI normal traite une requête par processus. La conception doit donc retenir explicitement l'une de ces topologies, sans les mélanger :

- **CLI multi-processus + autorité transactionnelle commune :** plusieurs processus peuvent vivre ; chaque mutation de sécurité prend une transaction d'écriture dans la même base locale. La transaction relit l'état courant après acquisition du verrou d'écriture. Aucun état chargé avant le verrou ne peut être réécrit comme s'il était encore courant.
- **Broker résident :** un processus détient le stockage et reçoit les requêtes des CLI par IPC authentifiée. Le broker doit authentifier chaque pair ; son propre compte OS ne devient pas automatiquement le principal du demandeur.
- **Singleton à vie sans broker :** les processus supplémentaires doivent attendre ou échouer. Ce choix n'est pas compatible avec des lancements CLI simultanés et doit être annoncé comme une limitation fonctionnelle.

L'étude AUTHORIZATION-STORAGE-OPTIONS-0.9A.md recommande d'évaluer SQLite local WAL comme candidat pour la première topologie, mais cette technologie n'est pas acceptée. D11 reste ouvert jusqu'au choix explicite et aux tests multiprocessus.

### 30.2 R02 — audit distinct logiquement, transaction commune physiquement

« Audit Store distinct » signifie que l'audit d'autorisation a un schéma, une finalité, des règles d'accès et une autorité logique séparés du DES de cycle de vie. Cela ne signifie pas que le reçu ALLOW peut être écrit dans un fichier ou une base indépendante après la consommation du ticket.

L'autorité transactionnelle doit engager atomiquement :
- la vérification/révision du grant et de sa révocation ;
- la consommation unique du ticket ;
- l'état INVOCATION_COMMITTED ;
- le reçu ALLOW faisant autorité ;
- éventuellement une entrée d'outbox destinée à projeter ensuite l'événement vers DES.

Le DES peut être alimenté après commit. Il ne peut pas remplacer le reçu transactionnel, et une copie d'audit séparée ne peut pas être présentée comme atomique sans protocole distribué explicitement conçu, testé et documenté. La voie préférée à étudier est donc une séparation logique des tables/services dans une même autorité transactionnelle physique.

### 30.3 R03 — identité exacte entre capacité, route, binding et adaptateur

La chaîne d'invocation doit être résolue une seule fois depuis une source de confiance. La BindingSnapshot doit représenter le résultat complet de cette résolution, pas seulement un digest descriptif. Elle lie :
- capability_id et route exacte ;
- agent/action réellement enregistrés ;
- révision et état du binding ;
- version et digest de l'implémentation approuvée ;
- référence de l'adaptateur résolu pour cette invocation.

Le ticket référence le digest de cette snapshot. L'invoker reçoit cette même snapshot et l'adaptateur déjà résolu ; il n'effectue aucune nouvelle résolution de route à partir du payload après le commit. Si l'architecture ne peut pas conserver une référence d'adaptateur sûre jusqu'à la remise, elle doit revalider la révision et prouver que le dispatch utilise exactement le même mapping. Une différence entraîne un refus avant l'appel.

### 30.4 Claim du dispatch et limite de garantie

La transition INVOCATION_COMMITTED vers DISPATCH_CLAIMED doit être atomique et conditionnelle à l'état courant. Un seul processus peut la gagner. Seul le gagnant peut effectuer l'unique tentative de remise à l'adaptateur.

Un crash après DISPATCH_CLAIMED, ou une perte de réponse qui empêche de savoir si la remise a eu lieu, conduit à OUTCOME_UNKNOWN. Aucun autre processus ni mécanisme de récupération ne réessaie l'appel. La garantie visée est **au plus une tentative de dispatch**, pas une exécution exactement une fois de l'effet externe. Le prix accepté peut être une invocation consommée sans effet observable.

### 30.5 Paramètres et ressources effectivement consommés

Le fingerprint doit porter sur une représentation canonique déterministe et immuable en profondeur. Les dictionnaires/listes mutables ne deviennent pas immuables parce qu'ils sont contenus dans une dataclass gelée. Le même snapshot canonique doit être la source des paramètres consommés par l'adaptateur.

Pour les ressources fichiers, il faut distinguer l'identité de l'objet référencé par le handle et la stabilité de son contenu pendant la lecture. La V1 ne doit pas annoncer une photographie stable du contenu si un autre processus peut modifier le même objet pendant l'opération. Tant que les primitives natives et cette sémantique ne sont pas définies, les scopes fichiers concernés restent désactivés.

### 30.6 Tests complémentaires — identifiants réservés

Les identifiants AUTH-55 à AUTH-68 sont déjà attribués dans les contrats existants. Les cas de la troisième revue sont donc renumérotés ici sans écraser cette traçabilité :

| ID | Cas complémentaire | Résultat requis |
| --- | --- | --- |
| AUTH-69 | Deux processus CLI démarrent et modifient l'autorité de sécurité simultanément | Transactions sérialisées ; aucun blocage singleton implicite ni mise à jour perdue |
| AUTH-70 | Crash entre consommation du ticket, reçu ALLOW et état d'invocation | Un seul commit physique ou aucun ; aucun état partiellement autorisé |
| AUTH-71 | Route autorisée puis binding/référence d'adaptateur remplacé avant dispatch | Aucun appel à une cible différente de la snapshot engagée |
| AUTH-72 | Deux processus réclament le même dispatch | Un seul gagne DISPATCH_CLAIMED et une seule tentative de remise est possible |
| AUTH-73 | Mutation d'un objet imbriqué après calcul du fingerprint | L'adaptateur ne reçoit jamais des paramètres différents du snapshot engagé |
| AUTH-74 | Contenu du fichier modifié pendant sa lecture via un autre handle | Résultat conforme à la sémantique de stabilité explicitement retenue ; sinon scope refusé |

Ces tests sont proposés et non exécutés. Ils doivent compléter, et non remplacer, AUTH-01 à AUTH-68.

### 30.7 Décisions encore ouvertes et statut

Cette réconciliation ne choisit pas à la place de l'utilisateur :
- D3 : approbation ponctuelle ou grants persistants, identité opérateur et canal ;
- D4 : autorité de la politique minimale de permissions ;
- D5 : format et stockage du ticket ;
- D6/D7 : activation, périmètre et sémantique des scopes fichiers ;
- D8 : propriété Working et délégation ;
- D9 : racine de confiance anti-rollback ;
- D10 : contrat final de crash, révocation et dispatch ;
- D11 : multi-processus transactionnel ou broker résident ;
- D12 : emplacement et périmètre de stockage ;
- D13 : expiration et recul de l'horloge ;
- D14 : isolation des composants tiers.

**Verdict maintenu : 0.9B BLOQUÉ.** Aucun runtime d'autorisation n'est implémenté par cette clarification. Aucun test n'est déclaré exécuté.

## 31. Protocole transactionnel approfondi

Le document [AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md](AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md) développe les exigences de la section 21 en séquences transactionnelles, modèle de données, machine d'état, courses, politique d'erreur, matrice de crash et tests AUTH-75 à AUTH-100.

Il clarifie en particulier :
- la distinction entre réservation, commit INVOCATION_COMMITTED et claim DISPATCH_CLAIMED ;
- l'atomicité physique du ticket, du reçu ALLOW et de l'état d'invocation, avec un Audit Store distinct logiquement du DES ;
- la sérialisation des écrivains sans imposer nécessairement un processus unique vivant ;
- la cohérence requise entre BindingSnapshot, route exacte et adaptateur réellement appelé ;
- l'absence de récupération automatique ou de redispatch après une invocation engagée ou réclamée ;
- les limites du protocole lorsqu'un effet métier ou externe se trouve hors de la base transactionnelle.

Ce document est un contrat proposé et complémentaire, pas une décision technologique. SQLite WAL reste un candidat d'étude. D3–D14 restent ouverts, et 0.9B demeure bloqué.

 
## 32. Résultats de l'audit technique adversarial G1

La revue G1 a vérifié la base `DARA-INTEGRATION-TEST-2026-12` au commit `6484ca5f4c0ec7cee84b2678e63690de9afbda17` et la documentation au HEAD historique `b90113057480ff432c0a1dbd05151be6b129e463`. La branche documentaire a depuis avancé avec le protocole transactionnel, sans changement de la base de code examinée.

Les constats à intégrer avant toute implémentation sont détaillés dans la section 24 de [AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md](AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md) : le binding n'est pas consommé par le dispatch réel ; les routes Working présentées comme lectures peuvent publier DES et sauvegarder le Working ; IPOS reçoit un WorkingManager complet sans DelegationContext ; AAVP contrôle un chemin séparément du handle ouvert ; l'import de manifestes n'est pas strict sur les clés répétées ni borné sur le handle contrôlé ; les verrous Capability Index, Working et DES ne sérialisent pas des processus indépendants.

Le protocole attribue AUTH-101 à AUTH-111 aux tests complémentaires de G1, car AUTH-75 à AUTH-100 avaient déjà été réservés par la mission C1. La correspondance avec les identifiants historiques G1 est conservée dans la section 24.10.

Ces écarts sont des exigences de conception/refactorisation, pas des preuves d'exécution non autorisée par un DPG existant. Aucun test n'a été exécuté par cette revue. **0.9B reste bloqué.**
