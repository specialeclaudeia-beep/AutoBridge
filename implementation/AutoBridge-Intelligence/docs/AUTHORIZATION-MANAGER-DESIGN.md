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
