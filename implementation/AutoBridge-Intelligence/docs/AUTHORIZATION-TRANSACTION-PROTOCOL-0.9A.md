# DARA 0.9A — protocole transactionnel d'autorisation et de dispatch

**Statut :** proposition de protocole approfondie, non acceptée par l'utilisateur, non implémentée et non testée en runtime.  
**Branche documentaire :** DARA-AUTHORIZATION-DESIGN.  
**HEAD documentaire de départ :** b90113057480ff432c0a1dbd05151be6b129e463.  
**Base de code examinée :** DARA-INTEGRATION-TEST-2026-12, commit 6484ca5f4c0ec7cee84b2678e63690de9afbda17.  
**Portée :** transactions de sécurité, consommation unique, révocation, audit ALLOW, claim du dispatch, récupération et concurrence.  
**Dépendances de conception :** D3 à D14 restent ouvertes sauf D1/D2, déjà acceptées par l'utilisateur.  
**Décision technologique :** aucune. SQLite local WAL est analysé comme candidat, pas adopté.

---

## 1. Résumé exécutif

Le protocole doit résoudre un problème plus précis que « vérifier une permission avant d'appeler un agent ». Il doit garantir que plusieurs processus CLI ne puissent pas consommer le même ticket, qu'une révocation et une invocation concurrentes aient un ordre déterministe, que le reçu ALLOW fasse autorité seulement s'il a été persisté avec l'état d'invocation, et qu'une invocation ambiguë ne soit jamais redispatchée automatiquement.

La conception distingue quatre événements qui ne doivent pas être confondus :

1. **Réservation :** une demande exacte a satisfait les préconditions de préparation. Elle n'a pas encore acquis le droit de dispatch. Une révocation ultérieure peut encore la faire échouer.
2. **Commit d'autorisation :** le ticket est consommé, le reçu ALLOW est enregistré et l'état INVOCATION_COMMITTED est durablement engagé dans une transaction unique. C'est le point de linéarisation proposé entre révocation et autorisation.
3. **Claim du dispatch :** un seul processus gagne atomiquement le droit de tenter la remise de cette invocation à l'adaptateur. Le claim est consommé même si le processus tombe avant l'appel effectif.
4. **Résultat de l'adaptateur :** le résultat est enregistré lorsqu'il est connu. Une perte de réponse, un crash ou une erreur de persistance après la remise conduit à OUTCOME_UNKNOWN, sans rejeu.

La garantie visée est **au plus une tentative de dispatch par invocation**, sous réserve que tous les processus coopèrent avec la même autorité transactionnelle. Il ne s'agit pas d'une garantie d'exécution exactement une fois d'un effet externe.

Le modèle de concurrence envisagé pour le CLI actuel est plusieurs processus vivants et un seul écrivain transactionnel à la fois. Un singleton résident est une autre architecture, pas un synonyme de verrou transactionnel. L'autorité transactionnelle doit contenir ensemble les éléments qui forment la preuve ALLOW : état du grant/révocation, ticket, état d'invocation et reçu d'audit. Le DES de cycle de vie peut être alimenté après le commit, par projection/outbox.

La cohérence de la BindingSnapshot reste une dépendance critique : le Capability Index actuel est stocké séparément et Coordinator.dispatch() ne consomme pas le runtime_binding pour choisir sa cible. Une transaction SQLite ne peut pas rendre atomiques des données extérieures à sa base. Le contrat proposé exige donc soit une autorité de bindings approuvés intégrée au même stockage transactionnel, soit un protocole coordonné plus complexe, démontré et verrouillé par toutes les voies de modification.

**Aucune de ces propositions ne débloque 0.9B.** La conception doit être arbitrée, puis implémentée et testée séparément.

## 2. Périmètre, méthode et faits de référence

### 2.1 Références documentaires

Les documents suivants ont été consultés sur DARA-AUTHORIZATION-DESIGN :

- AUTHORIZATION-MANAGER-DESIGN.md, version vérifiée au HEAD de départ ;
- AUTHORIZATION-CONTRACTS-0.9A.md ;
- AUTHORIZATION-STORAGE-OPTIONS-0.9A.md ;
- AUTHORIZATION-ENFORCEMENT-MAP.md ;
- VISION-ROADMAP.md.

La base de code consultée est DARA-INTEGRATION-TEST-2026-12 au commit 6484ca5f4c0ec7cee84b2678e63690de9afbda17. Les constatations ci-dessous sont des lectures statiques de fichiers, pas des résultats de test.

### 2.2 Faits observés dans le code

- Le CLI normal lit une requête JSON stdin puis traite cette requête dans un processus. Plusieurs clients peuvent donc démarrer plusieurs processus CLI indépendants.
- AgentRequest transporte agent, action et input ; aucun principal authentifié n'y est intégré.
- Coordinator.dispatch() récupère l'agent depuis AgentRegistry puis appelle directement agent.handle().
- CapabilityIndex utilise un threading.RLock local à son instance et persiste son index JSON avec fichier temporaire, fsync du fichier et os.replace.
- WorkingManager utilise aussi un RLock local à son instance et sauvegarde les Workings JSON par fichier temporaire, fsync et remplacement.
- EventSystem utilise un RLock local et écrit les événements dans des journaux JSONL séparés.
- Le bootstrap crée les services et effectue des synchronisations/récupérations qui peuvent avoir des effets persistants avant le traitement de la requête.
- Les Workings et le DES ne partagent pas actuellement une transaction ACID commune avec une future autorité d'autorisation.
- Aucun Authorization Manager ou DPG d'exécution n'est présent dans la base de référence.

Conséquence : les verrous Python actuels ne coordonnent pas des processus indépendants, et les écritures atomiques de fichiers individuels ne constituent pas une transaction commune entre plusieurs fichiers ou services.

### 2.3 Ce que cette mission ne prouve pas

Cette étude ne prouve ni les garanties du système de fichiers de la machine cible, ni la configuration d'un futur runtime, ni le comportement d'une version précise de SQLite embarquée dans chaque installation Python. Ces points exigent une implémentation et des tests natifs sur les plateformes retenues.

## 3. Invariants de sécurité

Les invariants suivants sont proposés comme exigences normatives du futur protocole.

### I-01 — Principal authentifié hors payload

Le principal provient de la frontière de transport approuvée conformément à D1/D2. Aucune valeur du JSON IA ne peut le définir ou le remplacer.

### I-02 — Deny by default

Une route inconnue, une permission inconnue, un grant absent, révoqué ou expiré, un binding non approuvé, une révision incohérente ou un stockage indisponible entraîne un refus.

### I-03 — Invocation exacte

Une invocation autorisée est liée à une seule capacité, une seule route agent/action, un seul principal, un seul scope, une seule représentation canonique des paramètres, une seule BindingSnapshot, une révision de politique et un identifiant d'invocation.

### I-04 — Ticket opaque et usage unique

Le ticket n'est pas un booléen ALLOW ni une preuve autonome signée. Il correspond à un enregistrement côté autorité transactionnelle, lié à une invocation et consommable une seule fois.

### I-05 — Relecture de l'état courant sous verrou transactionnel

Toute transaction de sécurité qui prend une décision d'écriture commence par obtenir le droit d'écriture, puis relit les états déterminants. Un état chargé avant l'acquisition du writer lock ne peut pas être réutilisé comme s'il était encore courant.

### I-06 — Commit ALLOW atomique

La consommation du ticket, le passage à INVOCATION_COMMITTED et le reçu ALLOW faisant autorité sont engagés dans une seule transaction physique de la même autorité transactionnelle. Aucun dispatch n'est permis avant le succès confirmé de ce commit.

### I-07 — Claim unique du dispatch

Une transition conditionnelle atomique vers DISPATCH_CLAIMED ne peut être gagnée que par un seul processus. Le gagnant dispose d'une seule tentative de remise à l'adaptateur.

### I-08 — Pas de rejeu après ambiguïté

Après DISPATCH_CLAIMED, aucun redémarrage, autre processus ou mécanisme de récupération ne peut relancer automatiquement l'invocation. Si le résultat est inconnu, l'état reste ou devient OUTCOME_UNKNOWN.

### I-09 — Révocation ordonnée

Révocation et commit d'autorisation utilisent la même autorité transactionnelle. Celle dont le commit gagne la sérialisation détermine l'ordre. La sémantique proposée est que la révocation empêche les engagements futurs, mais n'annule pas rétroactivement une invocation déjà engagée.

### I-10 — Aucun effet externe dans une transaction SQL

Une transaction de base de données ne doit pas rester ouverte pendant un dialogue d'approbation, une opération lente ou un appel adaptateur externe. La base ne peut pas annuler un effet externe après un COMMIT.

### I-11 — Fail closed en cas d'incertitude

Une erreur d'I/O, de verrouillage, de corruption, de configuration ou de durabilité ne peut pas conduire à un fallback en mémoire, JSON non coordonné, autorisation implicite ou dispatch optimiste.

### I-12 — Limite honnête de la garantie

Le protocole peut empêcher deux processus coopératifs de gagner le même claim. Il ne peut pas garantir à lui seul l'effet externe exactement une fois. Cette dernière propriété nécessiterait une déduplication appliquée par le système qui réalise l'effet, avec une clé d'idempotence et une persistance compatibles avec cet effet.

## 4. Vocabulaire transactionnel

| Terme | Sens contractuel |
| --- | --- |
| Autorité transactionnelle | Stockage qui fait foi pour grants, révocations, tickets, invocations et reçus ALLOW |
| Réservation | État provisoire qui bloque une seconde utilisation du même objet d'approbation/ticket, sans autoriser le dispatch |
| Commit d'autorisation | Transaction durable qui consomme le ticket et engage INVOCATION_COMMITTED + reçu ALLOW |
| Claim du dispatch | Transaction durable qui donne à un seul processus le droit d'essayer la remise |
| Tentative de dispatch | Appel effectif de la référence d'adaptateur liée à la BindingSnapshot |
| Projection DES | Publication ultérieure d'un événement de cycle de vie ; non autoritaire pour l'ALLOW |
| OUTCOME_UNKNOWN | L'effet ou la remise ne peut pas être déterminé avec certitude ; aucun rejeu automatique |
| At-most-once dispatch | Au plus une tentative de remise, pas une preuve d'exécution ou d'effet une fois |

Ne pas utiliser le terme « exactly once » pour décrire le comportement externe. Le terme « consommé » doit préciser s'il s'agit du ticket, de l'approbation, du claim ou d'une ressource métier.

## 5. Modèle de stockage à comparer

### 5.1 JSON, fichiers atomiques et verrou OS

**Avantages :**
- continuité avec CapabilityIndex et WorkingManager ;
- données faciles à inspecter manuellement ;
- peu de dépendances supplémentaires.

**Limites structurelles :**
- quatre fichiers distincts ne sont pas engagés atomiquement par quatre remplacements atomiques ;
- le protocole doit inventer un journal transactionnel, un ordre d'écriture, un commit marker, une récupération après chaque point de panne et une gestion de toutes les commandes de maintenance ;
- tous les processus et toutes les surfaces doivent prendre le même verrou OS ;
- un verrou oublié sur un chemin d'administration ou de bootstrap suffit à casser l'invariant ;
- la relecture des données doit se faire sous verrou avant toute mutation ;
- la durabilité du renommage et de l'entrée du répertoire doit être traitée séparément selon Windows/Linux.

**Conclusion :** possible seulement en construisant et en prouvant un véritable moteur transactionnel maison. Un lock file plus os.replace() n'est pas un équivalent d'une transaction ACID multi-enregistrements.

### 5.2 SQLite locale en WAL

**Avantages pertinents :**
- transactions ACID dans une base unique ;
- plusieurs processus du même hôte peuvent ouvrir la même base ;
- les lecteurs peuvent continuer pendant qu'un écrivain travaille en mode WAL ;
- un seul écrivain WAL agit à la fois ;
- BEGIN IMMEDIATE permet de prendre le writer lock avant les lectures qui déterminent les mutations ;
- tables grants, tickets, invocations et audit peuvent être mises à jour ensemble.

**Limites à prendre en compte :**
- WAL exige que les processus accèdent à la base sur le même hôte ; il ne convient pas à une base partagée par des machines sur un système de fichiers réseau ;
- SQLITE_BUSY et erreurs de verrouillage restent possibles et nécessitent une politique bornée ;
- toutes les données devant participer au même commit doivent être dans la même base ; SQLite ne rend pas atomiques les fichiers externes ;
- les handles OS ne deviennent pas persistants parce que leur digest est écrit dans SQLite ;
- FULL ne protège pas contre un disque défaillant, un contrôleur qui ment sur le flush, une corruption matérielle ni la restauration volontaire d'une ancienne sauvegarde ;
- une restauration de sauvegarde cohérente ne constitue pas un anti-rollback.

**Configuration candidate, non acceptée :**
- journal_mode=WAL ;
- synchronous=FULL sur chaque connexion qui effectue une transaction critique ;
- foreign_keys=ON ;
- busy_timeout borné ;
- une seule base locale et aucune base secondaire pour les états qui doivent commuter ensemble ;
- vérification des valeurs effectives à l'ouverture, refus si elles ne correspondent pas ;
- aucun fallback vers une autre forme de stockage.

SQLite documente que BEGIN IMMEDIATE commence une transaction d'écriture immédiatement et peut échouer avec SQLITE_BUSY si un autre écrivain est déjà actif. En WAL, les écrivains sont sérialisés ; les lecteurs peuvent progresser en parallèle. FULL synchronise le WAL à chaque commit en WAL mode et fournit les garanties ACID que SQLite documente pour ce mode, sous réserve du comportement du VFS, du système de fichiers et du matériel.

### 5.3 Broker local résident

**Avantages :**
- un propriétaire central du stockage ;
- les clients ne manipulent pas directement la base ;
- un point unique pour l'authentification IPC, les migrations et la récupération ;
- sérialisation des appels par le broker possible.

**Limites :**
- installation, cycle de vie, supervision, mises à jour et redémarrage deviennent des composants du produit ;
- le broker doit authentifier chaque connexion et ne peut pas attribuer automatiquement son propre SID/UID au client ;
- une panne du broker bloque les clients ;
- un broker n'apporte pas de transaction multi-fichiers par lui-même ;
- une déduplication ou un journal de récupération restent nécessaires pour les effets externes.

**Conclusion :** architecture cohérente, mais plus lourde que le CLI process-per-request actuel.

### 5.4 Comparaison synthétique

| Propriété | JSON + lock OS | SQLite local WAL | Broker + stockage |
| --- | --- | --- | --- |
| Plusieurs processus vivants | Oui, s'ils coopèrent | Oui | Oui, comme clients |
| Un écrivain à la fois | À construire et imposer partout | Fourni pour les transactions d'écriture | Imposé par broker et stockage |
| Atomicité ticket/audit/invocation | Journal maison requis | Même transaction si même base | Dépend du stockage |
| Lecteurs pendant écriture | Protocole à construire | Oui, WAL selon limites SQLite | Dépend du stockage |
| Atomicité avec Capability Index externe | Non | Non sans intégration | Non sans intégration |
| Atomicité avec adaptateur externe | Non | Non | Non |
| Réseau/multi-hôte | À démontrer | WAL exclu | Dépend du protocole |
| Complexité opérationnelle | Haute et propriétaire | Modérée | Haute |
| Recommandation | Ne pas choisir sans moteur transactionnel formel | Candidat à évaluer en premier | Alternative à garder ouverte |

### 5.5 Position provisoire

Le meilleur candidat à évaluer pour la topologie process-per-request est SQLite locale WAL, parce qu'il permet plusieurs processus CLI et sérialise les transactions d'écriture sans imposer un singleton à vie.

Ce n'est pas une décision D11, ni un choix D10/D12. Avant adoption, il faut vérifier la version SQLite réellement livrée, les options de compilation, le comportement Windows/Linux, les dossiers de données, les sauvegardes, les migrations et les injections de crash.

## 6. Modèle de données transactionnel proposé

Les noms et colonnes suivants décrivent un contrat conceptuel. Ils ne constituent pas un schéma SQL définitif.

### 6.1 store_meta

Rôle :
- version du schéma ;
- identifiant d'instance de stockage ;
- identifiant d'installation ;
- version de format et migrations ;
- compteur de commit local pour diagnostic ;
- référence à l'ancre anti-rollback, si elle existe.

Un compteur présent uniquement dans la même base ne protège pas contre le retour à une ancienne copie de cette base. Il ne doit pas être présenté comme un anti-rollback.

### 6.2 policy_revisions

Chaque politique adoptée est immuable et versionnée. La base conserve une référence active vers une politique approuvée et son digest. Une modification de politique crée une nouvelle révision ; elle n'écrase pas silencieusement les exigences d'une invocation déjà engagée.

D4 reste ouvert : l'autorité qui approuve et publie ces révisions n'est pas encore choisie.

### 6.3 approved_bindings

Contient les seules associations autorisées à servir une invocation protégée :
- capability_id ;
- route agent/action exacte ;
- adapter_key choisi dans un registre de code approuvé ;
- binding_revision ;
- état d'approbation ;
- version/digest d'implémentation ;
- date d'entrée en vigueur et état de retrait.

La table ne doit pas permettre à un manifeste externe de créer librement un adapter_key exécutable. Le Capability Index peut rester un catalogue de découverte ; il ne constitue pas l'autorité d'approbation d'un runtime_binding.

### 6.4 grants et grant_revisions

Chaque grant est associé à un principal issu du contexte OS, à des permissions reconnues, à un scope typé et canonique, à une politique, à une échéance et à un état actif/révoqué.

Une révocation crée ou avance une révision. La ligne courante ne doit pas être réactivée par un chargement de copie en mémoire obsolète.

D3 et D9 restent ouverts. Tant qu'aucune racine anti-rollback n'est retenue, le système ne doit pas annoncer des grants persistants comme résistants à la restauration d'une ancienne base.

### 6.5 approval_records

Si D3 adopte une approbation humaine, l'enregistrement lie le geste opérateur à une demande exacte :
- approver/operator context ;
- principal demandeur ;
- capability et route ;
- permissions ;
- scope ;
- digest paramètres ;
- digest BindingSnapshot ;
- durée et date d'expiration ;
- état APPROVED, REJECTED, RESERVED, CONSUMED ou EXPIRED.

La manière d'authentifier l'opérateur et le canal d'approbation restent à décider. Le protocole refuse tout booléen approved fourni par l'IA.

### 6.6 invocation_tickets

Le ticket est un enregistrement serveur à usage unique. Son identifiant externe doit être imprévisible ; si un secret de présentation est employé, seul son hash de vérification est persisté.

Champs conceptuels :
- ticket_id ;
- invocation_id ;
- principal_id ;
- request_digest ;
- binding_snapshot_digest ;
- policy_revision ;
- grant_revision ;
- scope_digest ;
- issued_at et expires_at ;
- état RESERVED, CONSUMED, ABORTED ou EXPIRED ;
- consommé par l'identifiant d'invocation exact.

Le ticket n'est jamais exposé comme preuve de permission à l'IA. Il n'est jamais transférable à une autre route ou demande.

### 6.7 invocations

Contient :
- invocation_id unique ;
- principal_id ;
- route et capability ;
- request_digest ;
- scope_digest ;
- policy_revision et grant_revision ;
- binding_snapshot_digest et implementation_digest ;
- état courant ;
- timestamps de réservation, commit, claim et résultat ;
- dispatch_claim_id ;
- process_instance_id et informations de diagnostic ;
- code de résultat normalisé.

Une contrainte d'unicité sur invocation_id évite les doubles enregistrements. Les transitions critiques utilisent des UPDATE conditionnels sur l'état attendu et vérifient le nombre de lignes modifiées.

### 6.8 audit_receipts

L'Authorization Audit Store est distinct du DES par sa finalité et son schéma. Physiquement, le reçu ALLOW faisant autorité doit être enregistré dans la même base transactionnelle et la même transaction que la consommation du ticket et INVOCATION_COMMITTED.

Contraintes :
- receipt_id unique ;
- invocation_id unique pour le reçu ALLOW d'engagement ;
- résultat ALLOW/DENY typé ;
- principal, route, capability, permission IDs, grant IDs ;
- scope et paramètres représentés par des digests minimisant les données sensibles ;
- policy/grant/binding revisions ;
- implementation_digest ;
- committed_at et référence de commit ;
- intégrité/HMAC si retenu, avec clé protégée séparément.

Un reçu ALLOW ne prouve pas que l'agent a terminé ni qu'un effet externe a eu lieu.

### 6.9 transactional_outbox

Une ligne d'outbox peut être insérée dans la même transaction que le reçu ALLOW afin de projeter ultérieurement un événement vers DES.

La projection DES :
- peut être livrée avec répétition ;
- utilise un event_id stable et idempotent ;
- ne décide jamais de l'autorisation ;
- ne déclenche jamais une tâche ;
- ne sert pas de preuve de commit si la ligne d'outbox manque.

L'outbox ne rend pas atomiques des écritures dans plusieurs fichiers. Elle rend atomiques l'enregistrement de la décision et l'intention de publication dans la même base ; la livraison externe est ultérieure.

## 7. Canonicalisation et liaison de la demande

### 7.1 Schéma d'entrée fermé

Le parseur d'entrée de sécurité rejette :
- les clés JSON dupliquées ;
- les champs inattendus ;
- les types incohérents ;
- les profondeurs ou tailles dépassant les limites ;
- toute tentative d'injecter principal_id, operator_id, role, approved, grant_id ou un champ interne équivalent.

La validation se fait avant tout fingerprint ou décision.

### 7.2 Paramètres canoniques immuables

Une dataclass frozen contenant un dict ou une liste mutable n'est pas immuable en profondeur. Le protocole exige soit :
- une représentation canonique sérialisée en octets, déterministe et conservée jusqu'à la consommation ;
- soit un snapshot profondément immuable, validé, copié et non partagé avec le demandeur.

Le fingerprint est calculé sur la représentation exacte consommée par l'adaptateur. Il ne suffit pas de calculer le digest sur une copie puis de transmettre le dictionnaire mutable original.

Les règles de canonicalisation doivent fixer :
- encodage ;
- normalisation et types autorisés ;
- ordre des clés ;
- représentation des nombres ;
- distinction entre valeur absente et null ;
- traitement des chaînes Unicode ;
- limites de taille ;
- rejet des valeurs non JSON ou non déterministes.

### 7.3 Scope canonique

Le scope est produit par un résolveur de confiance à partir du grant, de la permission et de la ressource demandée. Le chemin brut du payload n'est jamais un scope.

Pour un scope fichier, le contrat doit lier :
- le répertoire autorisé ;
- le chemin demandé ;
- l'identité de l'objet ouvert ;
- le handle détenu ;
- la ressource réellement consommée.

Le handle OS ne peut pas être restauré à partir d'une ligne SQLite après crash. Il reste détenu dans le processus ayant ouvert la ressource. Sa disparition après crash interdit toute reprise automatique de cette invocation.

La stabilité du contenu pendant la lecture est une garantie distincte de l'identité du handle. Tant que les primitives et la sémantique ne sont pas arrêtées, les scopes fichiers restent désactivés.

## 8. BindingSnapshot et cohérence des cibles

### 8.1 Problème de base

Le Coordinator actuel route par AgentRegistry à partir d'agent/action. Le Capability Index conserve ses propres runtime_binding dans un autre stockage. La base SQLite proposée ne peut pas inclure ces enregistrements externes dans son commit sans intégration.

Un digest calculé sur un enregistrement extérieur n'empêche pas à lui seul une modification concurrente après vérification.

### 8.2 Option cible privilégiée à étudier

Faire de l'autorité transactionnelle la source de vérité des associations d'exécution approuvées :
- la Capability Index reste catalogue/descriptive pour les manifestes et la découverte ;
- une table approved_bindings contient les associations invocables et leurs révisions approuvées ;
- les modifications de binding approuvées passent par une opération administrative unique qui met à jour la table et avance sa révision dans une transaction ;
- les adapter_key ne sont résolus que par une allowlist de références de code intégrées et approuvées ;
- la résolution de l'invocation produit une BindingSnapshot complète ;
- le processus garde en mémoire une référence vers l'adaptateur effectivement résolu ;
- le ticket porte le digest de la snapshot ;
- la transaction finale compare la révision active et le digest à ceux de la snapshot.

Cette option évite de prétendre que le JSON de CapabilityIndex participe à une transaction SQLite. Elle ne résout pas la sécurité du chargement de modules tiers : D14 et l'isolation OS restent indispensables avant du code non fiable.

### 8.3 Option alternative : index externe coordonné

Conserver le Capability Index à part nécessite un protocole de cohérence commun :
- toutes les voies d'écriture doivent prendre le même verrou OS ;
- les écrivains doivent relire l'index sous verrou ;
- une révision monotone et un digest de binding doivent être vérifiés ;
- le verrou de lecture/cohérence doit rester valable jusqu'au commit et au claim ou être remplacé par une validation versionnée atomique ;
- les migrations, commandes admin, bootstrap et maintenance doivent suivre le même protocole.

Cette option est plus délicate : deux fichiers/stockages séparés ne peuvent pas être commités atomiquement par SQLite. Un crash entre la mise à jour de l'index et celle de l'autorité d'autorisation peut créer une incohérence. Le comportement doit alors être refus fermé et réparation explicite.

### 8.4 Règle de dispatch

Après INVOCATION_COMMITTED, le dispatcher n'effectue aucune nouvelle résolution d'agent/action à partir du payload IA. Il utilise la référence d'adaptateur liée à la BindingSnapshot. Si cette référence n'est plus disponible ou ne peut plus être prouvée, il ne substitue jamais une cible et n'essaie pas une autre route.

## 9. Machine d'état proposée

| État | Définition | Dispatch permis ? | Transition attendue |
| --- | --- | --- | --- |
| PENDING | Requête reçue, canonisée, aucune réservation | Non | Refus ou AUTHORIZED_AND_RESERVED |
| AUTHORIZED_AND_RESERVED | Approbation/ticket réservés, préconditions valables à cet instant | Non | INVOCATION_COMMITTED ou ABORTED |
| INVOCATION_COMMITTED | Ticket consommé, reçu ALLOW et autorisation engagés dans un commit unique | Non, pas encore | DISPATCH_CLAIMED ou état bloqué pour réconciliation |
| DISPATCH_CLAIMED | Un seul processus a acquis le droit d'une tentative de remise | Uniquement par le gagnant du claim | ADAPTER_ACKNOWLEDGED, COMPLETED/FAILED ou OUTCOME_UNKNOWN |
| ADAPTER_ACKNOWLEDGED | Accusé de réception défini par le contrat de l'adaptateur, si disponible | Déjà remis | COMPLETED, FAILED ou OUTCOME_UNKNOWN |
| COMPLETED | Résultat terminal confirmé et persisté | Non | Aucune |
| FAILED | Échec terminal dont le contrat prouve qu'aucun résultat ambigu ne subsiste | Non | Aucune |
| ABORTED | Tentative abandonnée avant commit ou définitivement sans dispatch | Non | Nouvelle demande nécessaire |
| OUTCOME_UNKNOWN | Remise/effet impossible à déterminer avec certitude | Non | Réconciliation informative seulement, jamais redispatch automatique |

### 9.1 Réservation

AUTHORIZED_AND_RESERVED n'est pas un ALLOW définitif. Elle sert à lier une approbation, un ticket et une invocation exacte, notamment si l'approbation est asynchrone ou exige une interface opérateur.

Une réservation :
- a une expiration courte ;
- ne garde pas un verrou SQL ouvert ;
- ne bloque pas une révocation ;
- ne permet pas de dispatcher ;
- doit être revérifiée à la transaction de commit ;
- est annulée si la politique, le grant, le binding, le scope ou les paramètres ont changé.

Si le chemin d'approbation est synchrone et qu'aucune réservation persistée n'est nécessaire, l'implémentation peut réduire les étapes, mais ne peut pas supprimer les vérifications de commit final.

### 9.2 Commit d'autorisation

INVOCATION_COMMITTED est le point de linéarisation proposé. Il signifie que l'autorisation d'une invocation exacte est engagée, non que l'adaptateur a commencé ou que l'effet a eu lieu.

### 9.3 Claim du dispatch

DISPATCH_CLAIMED est une étape distincte et atomique. Le commit d'autorisation ne suffit pas pour autoriser deux processus à tenter une remise.

Le processus qui gagne le claim obtient un claim_id interne et une seule possibilité d'appel. Le claim reste consommé si le processus tombe avant l'appel.

### 9.4 ADAPTER_ACKNOWLEDGED

Cet état est optionnel. Il n'existe que si l'adaptateur a un protocole explicite permettant de prouver qu'il a reçu l'invocation. Le simple fait qu'une fonction Python soit appelée ou qu'une ligne de log soit écrite n'est pas nécessairement un accusé durable.

Si aucun signal fiable n'existe, la machine peut passer de DISPATCH_CLAIMED au résultat final ou à OUTCOME_UNKNOWN, sans inventer STARTED.

### 9.5 FAILED contre OUTCOME_UNKNOWN

FAILED n'est valide que si le contrat de l'adaptateur démontre que l'opération a échoué sans effet ambigu. Si la requête a pu parvenir à un système externe, si un effet peut avoir eu lieu ou si la réponse a été perdue, l'état correct est OUTCOME_UNKNOWN.

## 10. Séquences transactionnelles

### 10.1 Phase hors transaction — préparer la demande

1. Authentifier le principal à la frontière de transport.
2. Rejeter les JSON ambigus ou non conformes.
3. Construire une représentation canonique immuable des paramètres.
4. Résoudre route, capacité, permissions minimales et scope.
5. Obtenir une BindingSnapshot de confiance et retenir la référence d'adaptateur exacte dans le processus.
6. Préparer les handles fichiers éventuels et les garder ouverts.
7. Construire le challenge d'approbation exact si D3 l'exige.

Aucune de ces opérations ne produit une autorisation durable. La résolution doit échouer fermé si une entrée n'est pas fiable.

### 10.2 Approbation opérateur

Le dialogue humain n'a pas lieu sous transaction d'écriture. Le système présente une empreinte et un résumé fidèle de la demande :
- principal demandeur ;
- action et capacité ;
- permissions ;
- scope réel ;
- paramètres importants ;
- cible/implémentation ;
- durée de validité.

Le canal doit produire une preuve liée à ce challenge précis. La méthode d'authentification opérateur reste D3 ouverte. L'IA ne peut pas fabriquer ou confirmer cette preuve.

### 10.3 T1 — réserver l'invocation

Cette transaction est utilisée si la réservation est nécessaire au cycle d'approbation. Elle doit être courte.

1. Ouvrir une connexion configurée et vérifier le mode/les options exigées.
2. Démarrer BEGIN IMMEDIATE.
3. Relire le principal, la politique, le grant, la révocation et la révision du binding dans l'autorité transactionnelle.
4. Vérifier la validité du challenge approuvé, son expiration et son digest.
5. Vérifier l'unicité de l'invocation et du ticket.
6. Insérer invocation en AUTHORIZED_AND_RESERVED.
7. Insérer ou réserver le ticket pour cette seule invocation.
8. Réserver l'ApprovalRecord par une transition conditionnelle si le modèle d'approbation le nécessite.
9. COMMIT.

Cette réservation ne permet pas le dispatch. Si le commit ne réussit pas avec certitude, aucun dispatch n'a lieu. Si la transaction échoue, elle est annulée ; toute reprise repart d'une relecture fraîche.

### 10.4 T2 — commit final d'autorisation

C'est la transaction critique. Les éléments ci-dessous doivent participer au même commit physique dans une seule base d'autorité.

1. Démarrer BEGIN IMMEDIATE avant toute lecture qui décidera de l'écriture.
2. Relire invocation et ticket ; exiger l'état réservé attendu, le bon principal, le bon invocation_id et la non-expiration.
3. Relire l'état courant du grant et de la révocation ; vérifier la révision attendue, les permissions et le scope.
4. Relire la révision active de politique et vérifier le digest de politique attendu.
5. Relire la révision de l'association approved_binding et comparer à la BindingSnapshot.
6. Vérifier le digest des paramètres qui seront réellement consommés.
7. Vérifier l'ApprovalRecord et son lien au même challenge, si D3 l'exige.
8. Vérifier que le ticket n'est ni consommé ni révoqué et qu'il est lié à ce seul invocation_id.
9. Mettre le ticket à CONSUMED par UPDATE conditionnel ; exiger exactement une ligne modifiée.
10. Consommer l'approbation ponctuelle par UPDATE conditionnel si applicable ; exiger exactement une ligne.
11. Passer invocation à INVOCATION_COMMITTED par UPDATE conditionnel ; exiger exactement une ligne.
12. Insérer le reçu ALLOW faisant autorité, avec unicité d'invocation_id.
13. Insérer l'événement outbox de projection DES si cette projection est prévue.
14. COMMIT.

Si une condition n'est plus vraie, la transaction est annulée ou écrit un état terminal de refus suivant le contrat ; aucun appel adaptateur ne se produit. Le reçu ALLOW ne doit jamais exister sans l'état INVOCATION_COMMITTED et ticket consommé dans le même commit.

### 10.5 T3 — claim du dispatch

1. Le processus qui détient encore la référence exacte de BindingSnapshot et les handles nécessaires ouvre une connexion.
2. Il démarre BEGIN IMMEDIATE.
3. Il effectue une transition conditionnelle de INVOCATION_COMMITTED vers DISPATCH_CLAIMED, en enregistrant claim_id et process_instance_id.
4. Il vérifie qu'exactement une ligne a été modifiée.
5. Il COMMIT.
6. Seulement si le commit est confirmé, ce processus peut faire une seule tentative de remise à l'adaptateur lié à la snapshot.
7. Tout autre processus qui constate DISPATCH_CLAIMED reçoit un refus de claim et ne tente aucune invocation.

Un résultat de commit ambigu signifie « ne pas appeler ». Le processus ne peut pas supposer que le claim a échoué et en créer un second.

### 10.6 Appel adaptateur

L'appel se fait hors transaction SQL. Il consomme :
- la référence d'adaptateur déjà résolue ;
- la BindingSnapshot liée au ticket ;
- les paramètres canoniques engagés ;
- les handles contrôlés, si le contrat fichiers est activé ;
- invocation_id comme corrélation, et comme clé d'idempotence seulement si l'adaptateur distant l'applique réellement.

Aucune nouvelle résolution depuis le payload, aucun changement de route, aucun nouvel input mutable et aucun fallback.

### 10.7 T4 — persister le résultat

Après un résultat certain :
1. démarrer une transaction d'écriture ;
2. relire l'invocation et vérifier claim_id ;
3. mettre à jour l'état terminal par transition conditionnelle ;
4. enregistrer les métadonnées de résultat nécessaires ;
5. ajouter une projection outbox si utile ;
6. commit.

Si la persistance du résultat échoue après que l'adaptateur a pu produire un effet, le système ne peut pas affirmer FAILED ni COMPLETED : il doit traiter le résultat comme OUTCOME_UNKNOWN. Il ne redispatche jamais pour « réparer » l'enregistrement.

## 11. Révocation et courses concurrentes

### 11.1 Règle de linéarisation proposée

La révocation d'un grant et T2 utilisent la même autorité transactionnelle et un verrou d'écriture sérialisé. L'ordre des commits décide :

- Révocation commit en premier : T2 relit le grant révoqué ou sa nouvelle révision et refuse.
- T2 commit en premier : cette invocation exacte est déjà engagée ; la révocation suivante empêche les nouveaux commits, sans annuler rétroactivement celui-ci.
- Réservation préalable : elle ne fait pas gagner la course ; T2 doit relire le grant.
- Modification de politique ou binding : toute révision différente de celle réservée entraîne le refus de T2.
- Deux T2 pour le même ticket : une seule transaction peut faire passer le ticket de RESERVED à CONSUMED ; l'autre modifie zéro ligne et échoue.
- Deux T3 pour la même invocation : une seule transition de COMMITTED à CLAIMED réussit.
- Mise à jour Working/admin : elle doit également utiliser la même autorité pour toute donnée qui détermine l'autorisation. Les données métier extérieures ne sont pas automatiquement incluses.

### 11.2 Revocation après INVOCATION_COMMITTED

La sémantique proposée conserve la règle existante : une invocation déjà engagée n'est pas rétroactivement annulée par une révocation ultérieure, même si DISPATCH_CLAIMED n'a pas encore eu lieu.

C'est une décision de sécurité importante à faire accepter dans D10. Elle peut permettre à une invocation engagée juste avant la révocation d'être remise après celle-ci. Une alternative serait de déplacer le point de linéarisation ou de rendre la révocation capable d'annuler les engagements pas encore réclamés, mais cela change le contrat et doit être étudié séparément. Ne pas modifier silencieusement cet ordre.

### 11.3 Aucun verrou SQL pendant l'appel externe

Le writer lock n'est jamais conservé pendant :
- l'attente de l'approbation ;
- un appel agent long ;
- une lecture réseau ;
- une interaction utilisateur ;
- une exécution de tâche externe.

Cela limite le blocage des autres clients. La sécurité vient de l'état durable et du claim, pas d'un verrou maintenu pendant l'effet.

## 12. Matrice de récupération après crash

| Point de panne | État durable possible | Ticket | Dispatch autorisé après redémarrage ? | Traitement |
| --- | --- | --- | --- | --- |
| Avant toute réservation | Aucun enregistrement ou PENDING | Non consommé | Non | Nouvelle demande et approbation |
| Pendant T1 avant COMMIT | Transaction non engagée | Non consommé | Non | Rollback/relecture ; aucune invocation |
| Résultat T1 ambigu | Réservation présente ou absente | Réservé ou absent | Non | Relire l'état ; ne pas supposer ; expiration/réconciliation |
| Après T1, avant T2 | AUTHORIZED_AND_RESERVED | Réservé | Non | Expiration ou ABORTED ; nouvelle approbation si nécessaire |
| Révocation pendant la réservation | Réservation présente, grant changé | Réservé | Non | T2 relit et refuse |
| Pendant T2 avant COMMIT | Transaction non engagée | Non consommé après rollback | Non | Repartir d'une relecture complète |
| Erreur de COMMIT T2 ambiguë | COMMITTED ou rollback selon état réellement durable | Consommé uniquement si commit réalisé | Non sur hypothèse | Relire par nouvelle connexion ; si doute, aucune remise ; ticket ne peut pas être réémis |
| Après T2, avant T3 | INVOCATION_COMMITTED + reçu ALLOW | Consommé | Non automatiquement | Aucune promotion automatique au redémarrage ; réconciliation, nouvelle demande pour retenter |
| Pendant T3 avant COMMIT | Pas de claim durable | Consommé | Non automatiquement | Aucune remise ; commit ou rollback à déterminer |
| T3 COMMIT ambigu | CLAIMED ou pas selon stockage | Consommé | Non | Aucun appel sur commit non confirmé ; claim constaté reste brûlé |
| Après T3, avant appel adaptateur | DISPATCH_CLAIMED | Consommé | Non | OUTCOME_UNKNOWN ou claim bloqué assimilé à inconnu ; pas de reprise |
| Pendant appel adaptateur | DISPATCH_CLAIMED/ACK | Consommé | Non | OUTCOME_UNKNOWN si résultat non certain |
| Après effet externe, avant retour local | DISPATCH_CLAIMED/ACK | Consommé | Non | OUTCOME_UNKNOWN ; pas de duplication |
| Après retour certain, avant T4 | DISPATCH_CLAIMED | Consommé | Non | Résultat non persisté ; OUTCOME_UNKNOWN au niveau durable |
| Pendant T4 avant COMMIT | Ancien état CLAIMED/ACK | Consommé | Non | Résultat durable inconnu ; ne pas rejouer |
| Après T4 COMMIT | COMPLETED ou FAILED | Consommé | Non | Réponse consultable, aucune nouvelle tentative |
| Pendant insertion du reçu dans T2 | T2 rollback complet ou commit complet | Selon commit | Non si non confirmé | Aucun état ALLOW partiel ; fail closed |
| Révocation concurrente de T2 | L'un des deux commits gagne | Ticket consommé si T2 gagne | Selon ordre défini | Relecture des révisions, aucune décision obsolète |

### 12.1 Important : absence de récupération automatique

L'état INVOCATION_COMMITTED sans claim signifie que le droit d'autorisation a été engagé et consommé, mais que l'appel n'a pas encore été réclamé. Pour la première version conservatrice, le redémarrage ne doit pas réclamer automatiquement le dispatch. L'enregistrement reste en attente de réconciliation et une nouvelle tentative nécessite une nouvelle demande et une nouvelle approbation.

DISPATCH_CLAIMED signifie qu'une tentative a pu avoir lieu. Après redémarrage, l'état est inconnu, même si le processus a pu tomber juste avant l'appel. Le ticket reste brûlé.

Un processus CLI qui démarre ne doit pas déclarer globalement toutes les invocations non terminales comme crashées : d'autres processus peuvent encore être actifs. La récupération doit être explicite et ne peut requalifier un état que si l'absence du propriétaire est démontrée par un mécanisme fiable, ou conserver l'état bloqué/inconnu sans reprise. PID seul et nom du processus ne suffisent pas à identifier durablement une instance, en raison de la réutilisation des PID.

## 13. Politique d'erreur et fail closed

| Erreur | Comportement obligatoire |
| --- | --- |
| SQLITE_BUSY à BEGIN IMMEDIATE | Attente/retry borné de la transaction entière ; à échéance, refus sans dispatch |
| SQLITE_BUSY_SNAPSHOT | Rollback et reprise depuis une transaction fraîche ; aucune utilisation du snapshot ancien |
| SQLITE_LOCKED | Diagnostiquer le conflit ; retry borné si spécifiquement sûr, sinon refus |
| SQLITE_IOERR | Aucun ALLOW/dispatch ; fermer la connexion et marquer le stockage indisponible |
| SQLITE_FULL | Rollback ; aucune invocation ; ne pas supprimer un reçu ou ticket pour libérer de l'espace |
| SQLITE_CORRUPT / NOTADB | Verrouiller les invocations protégées ; réparation/restauration contrôlée, jamais reconstituer des grants depuis un cache mémoire |
| READONLY ou permissions insuffisantes | Refus ; aucune bascule vers JSON ou mémoire |
| Migration inconnue ou schema_version futur | Refus de la version courante ; aucune migration destructive improvisée |
| PRAGMA effectif inattendu | Refus des opérations protégées |
| Fichier WAL/SHM incohérent | Procédure de récupération SQLite contrôlée ; pas de copie artisanale ou de suppression automatique de sidecar |
| Répertoire réseau/synchronisé non supporté | Refuser l'usage de la base selon le périmètre D12 |
| Expiration ou recul d'horloge non fiable | Refuser les tickets/grants durables dont la validité ne peut pas être prouvée |
| Erreur lors d'une publication DES | La décision d'autorisation reste celle du commit DB ; projection en attente via outbox, sans redispatch |

### 13.1 Retry

Un retry transactionnel peut être acceptable avant tout effet externe si :
- la transaction précédente a été clairement annulée ;
- aucun claim n'a été consommé ;
- le code repart d'une connexion/transaction fraîche ;
- toutes les conditions sont relues ;
- une limite stricte d'attente et de tentatives est appliquée.

Un retry n'est jamais acceptable pour un appel adaptateur après DISPATCH_CLAIMED, sauf si l'adaptateur distant applique une vraie déduplication pour invocation_id et que cette propriété est contractuellement testée.

### 13.2 Résultat ambigu d'un COMMIT

Si l'appel COMMIT renvoie une erreur dont le résultat durable n'est pas certain :
- ne pas effectuer le dispatch ;
- fermer la connexion concernée ;
- ouvrir une nouvelle connexion et relire l'enregistrement ;
- si l'état ne peut pas être déterminé, laisser l'invocation non réutilisable et le stockage en état de refus ;
- ne jamais générer un nouveau ticket pour la même approbation sur la base de l'hypothèse que le premier commit a échoué.

## 14. Sauvegardes, restauration et anti-rollback

SQLite transactionnel et anti-rollback sont deux sujets distincts.

- Une transaction ACID évite qu'un crash normal produise un commit partiel selon les garanties du moteur.
- Une sauvegarde cohérente restaure une base valide à un instant donné.
- La restauration d'une ancienne sauvegarde valide peut néanmoins ressusciter un grant qui était révoqué dans une version ultérieure.
- Une signature ou un MAC valide sur l'ancienne sauvegarde ne prouve pas qu'elle est la plus récente.

Pour D9, une racine d'état monotone indépendante du fichier restaurable est nécessaire si le système promet une révocation résistante au rollback. Une simple colonne commit_sequence dans la même base ne suffit pas.

Tant qu'aucune ancre indépendante n'est choisie :
- ne pas annoncer d'anti-rollback ;
- ne pas revendiquer des grants persistants comme inviolables après restauration ;
- préférer des autorisations éphémères invalidées au redémarrage si l'utilisateur accepte cette limite ;
- invalider les tickets/réservations non terminés après restauration ou incohérence ;
- désactiver les invocations protégées si l'état d'installation et l'état restauré ne peuvent être réconciliés.

Pour les sauvegardes WAL, utiliser une méthode cohérente telle que l'API de sauvegarde en ligne SQLite ou une procédure hors ligne contrôlée après fermeture correcte. Ne pas copier uniquement le fichier principal pendant que la base peut avoir des transactions récentes dans le WAL.

## 15. Durabilité et spécificités de plateforme

### 15.1 SQLite et WAL

Les sources officielles SQLite décrivent :
- BEGIN IMMEDIATE comme acquisition immédiate d'une transaction d'écriture, susceptible de retourner SQLITE_BUSY ;
- le mode WAL comme permettant lecteurs et écrivain de progresser concurremment, tout en conservant un seul écrivain ;
- WAL comme nécessitant que les processus utilisent la base sur le même hôte et ne convenant pas au système de fichiers réseau ;
- synchronous=FULL en WAL comme ajoutant une synchronisation du WAL à chaque commit et fournissant l'atomicité, cohérence, isolation et durabilité documentées par SQLite.

Ces garanties demeurent liées au VFS SQLite, au système de fichiers, aux caches et au matériel. Le projet doit tester les versions et environnements explicitement pris en charge.

### 15.2 Windows

Les tests doivent préciser :
- versions Windows supportées ;
- système de fichiers local réellement utilisé ;
- droits ACL du dossier de données et de ses sidecars ;
- ouverture simultanée par plusieurs processus ;
- concurrence entre CLI et opérations administratives ;
- comportement de FlushFileBuffers et des primitives utilisées par la VFS SQLite ;
- arrêt brutal du processus et redémarrage ;
- crash du système ou coupure d'alimentation simulée lorsque le banc matériel le permet.

LockFileEx peut verrouiller des plages d'octets, mais ne remplace pas une transaction multi-enregistrements et les verrous de plages ignorent certains accès par fichiers mappés en mémoire. Si un verrou externe au moteur est ajouté, son protocole doit être commun à toutes les voies.

### 15.3 Linux

Les tests doivent préciser :
- version du noyau ;
- distribution et libc ;
- système de fichiers local ;
- options de montage ;
- droits et propriétaires du dossier de base ;
- concurrence entre processus ;
- comportement après SIGKILL et crash système ;
- synchronisation et durabilité sur le système de fichiers retenu.

Ne pas prétendre qu'un fsync isolé sur un fichier rend durable une opération multi-fichiers ou le renommage du répertoire parent sans analyser la primitive complète. Si le protocole repose sur un verrou OS maison, il doit être consultatif et pris par toutes les voies ; SQLite est préférable à la réinvention d'un verrou transactionnel.

### 15.4 Répertoires de données

LOCALAPPDATA et XDG_DATA_HOME sont des points de départ, pas une preuve universelle que le chemin est local et non synchronisé. D12 doit définir les emplacements et filesystems acceptés. Une configuration dont la localisation ne peut pas être vérifiée doit échouer fermé pour les invocations protégées.

### 15.5 Connexions

Chaque connexion critique doit imposer et vérifier ses propres réglages :
- foreign_keys activé ;
- synchronous à la valeur de sécurité choisie ;
- journal mode compatible avec le mode retenu ;
- busy_timeout borné ;
- pas de transaction laissée ouverte entre deux opérations ;
- pas de cache d'état mutable partagé qui contourne la relecture en transaction.

L'application doit identifier et tester la version effective de SQLite. Une dépendance à une syntaxe ou fonctionnalité SQL doit fixer une version minimale explicite.

## 16. Opérations admin, migrations et maintenance

Toutes les surfaces capables de modifier les éléments de sécurité doivent utiliser la même autorité :
- création et révocation de grants ;
- approbations opérateur ;
- enregistrement/retrait des bindings approuvés ;
- changement de policy_revision ;
- création et consommation de ticket ;
- claim et fin d'invocation ;
- maintenance des invocations bloquées ;
- sauvegarde/restauration et migrations.

Les migrations sont sérialisées :
1. ouvrir la base ;
2. prendre une transaction d'écriture ;
3. relire schema_version ;
4. appliquer une migration versionnée et non destructive ;
5. écrire la nouvelle version ;
6. commit ;
7. relire et valider le schéma.
Une version plus récente ou inconnue provoque un refus, pas un downgrade automatique.

Les opérations de maintenance ne doivent pas changer un état de dispatch pour le rendre réessayable. La réconciliation est informative ou administrative et ne peut pas créer un second claim.

## 17. Interaction avec Working, DES et autres données métier

### 17.1 DES

Le DES actuel est un journal externe, pas l'autorité transactionnelle. L'outbox peut enregistrer dans la transaction de sécurité l'intention de publier un événement, puis un dispatcher le livre au DES avec event_id stable. La publication peut être répétée de manière idempotente.

Si le DES est indisponible après le commit :
- l'ALLOW et le ticket consommé restent engagés ;
- l'événement reste en outbox ;
- aucune autorisation n'est annulée ni créée par la livraison ;
- aucune tâche ne doit être relancée.

### 17.2 WorkingManager et fichiers JSON existants

Le WorkingManager actuel conserve les Workings dans des fichiers distincts. La transaction d'autorisation n'inclut donc pas atomiquement la mutation métier Working si celle-ci reste dans ce stockage.

Conséquences :
- un reçu ALLOW prouve que le droit d'essayer l'opération a été engagé, pas que le Working a été modifié ;
- si l'adaptateur tombe pendant une mise à jour JSON, le résultat métier peut devenir inconnu ;
- un second dispatch ne doit pas être tenté automatiquement ;
- D8 doit définir propriété, délégation et intégrité des Workings ;
- si un futur scénario exige l'atomicité entre autorisation et mutation Working, les données Working concernées devront partager une autorité transactionnelle ou un protocole métier d'idempotence/déduplication compatible.

### 17.3 Effets externes

Pour un effet sur un service externe, un filesystem, une API ou un autre processus, SQLite ne peut pas inclure l'effet dans sa transaction. Une clé invocation_id n'offre aucune déduplication si le destinataire ne l'enregistre et ne l'applique pas lui-même.

Une garantie plus forte requiert que le système destinataire :
- reçoive une clé d'idempotence stable ;
- persiste cette clé avec l'effet dans son propre commit ;
- renvoie le résultat associé aux répétitions ;
- conserve les clés assez longtemps ;
- traite les requêtes concurrentes avec une unicité transactionnelle.

Sans cela, OUTCOME_UNKNOWN reste la seule réponse honnête après une perte de réponse.

## 18. Courses — résultats attendus

| Course | Gagnant / règle | Résultat |
| --- | --- | --- |
| Deux CLI réservent la même approbation | UPDATE conditionnel et unicité dans T1 | Un seul lien de réservation |
| Deux CLI consomment le même ticket | Une transaction change RESERVED → CONSUMED | Une seule réussit |
| Révocation et T2 simultanés | Ordre des commits dans l'autorité | Révocation en premier = refus ; T2 en premier = invocation engagée |
| Changement de politique et T2 | Relecture de policy_revision dans T2 | Une seule révision correspond ; sinon refus |
| Changement de binding et T2 | Relecture du binding approuvé dans T2 | Toute divergence annule T2 |
| Deux CLI exécutent T3 | UPDATE conditionnel COMMITTED → CLAIMED | Un seul claim |
| Premier processus obtient claim puis crash | Claim durable non réutilisable | Pas de redispatch |
| Commande admin et invocation | Même autorité transactionnelle | Ordre déterminé par les commits |
| Un CLI a lu un état avant BEGIN IMMEDIATE | Lecture périmée ignorée, état relu sous transaction | Pas de mise à jour perdue |
| SQLITE_BUSY jusqu'à expiration | Aucun succès de transaction avant délai | Refus sans dispatch |
| Révocation après T2 mais avant T3 | Sémantique de linéarisation proposée | L'invocation déjà engagée reste autorisée ; D10 à accepter |
| Deux versions DARA utilisent deux chemins DB différents | Hors protocole | Configuration invalide ; stockage protégé désactivé |

## 19. Matrice de tests proposée

Les identifiants AUTH-01 à AUTH-74 sont déjà utilisés ou réservés dans les documents précédents. Les cas ci-dessous commencent à AUTH-75. Ils sont des propositions, non des tests exécutés.

| ID | Niveau | Scénario | Résultat requis |
| --- | --- | --- | --- |
| AUTH-75 | Multi-processus | Deux processus tentent de réserver le même ApprovalRecord | Une seule réservation ; l'autre obtient un refus explicite |
| AUTH-76 | Multi-processus | Deux processus tentent de consommer le même ticket | Un seul UPDATE conditionnel gagne ; un seul ALLOW |
| AUTH-77 | Multi-processus | Processus A lit un grant avant transaction, processus B le révoque, A démarre ensuite T2 | A relit sous BEGIN IMMEDIATE et refuse |
| AUTH-78 | Multi-processus | Révocation et T2 sont lancés simultanément en boucle | Le gagnant correspond à l'ordre durable des commits ; aucun état mixte |
| AUTH-79 | Multi-processus | Deux processus exécutent T3 pour la même invocation | Un seul DISPATCH_CLAIMED ; compteur adaptateur égal à un maximum |
| AUTH-80 | Crash process | Arrêt après T2 COMMIT et avant T3 | Aucun dispatch automatique au redémarrage ; ticket brûlé |
| AUTH-81 | Crash process | Arrêt après T3 COMMIT et avant appel adaptateur | Claim non réutilisable ; état bloqué/OUTCOME_UNKNOWN |
| AUTH-82 | Crash process | Arrêt pendant l'appel adaptateur | OUTCOME_UNKNOWN ; aucun redémarrage de l'appel |
| AUTH-83 | Transaction | Échec insertion AuditReceipt pendant T2 | Rollback de ticket et invocation ; zéro appel adaptateur |
| AUTH-84 | Transaction | Erreur d'écriture/COMMIT T2 | Aucun dispatch tant que le succès n'est pas confirmé |
| AUTH-85 | Concurrence | SQLITE_BUSY jusqu'au busy_timeout | Refus fermé ; aucun fallback |
| AUTH-86 | Configuration | Une connexion oublie synchronous ou foreign_keys | Détection à l'ouverture ; opérations protégées désactivées |
| AUTH-87 | Binding | Binding ou adapter_key modifié entre résolution et T2 | Révision/digest divergent ; zéro appel |
| AUTH-88 | Paramètres | Mutation profonde d'un dict/list après fingerprint | L'adaptateur consomme strictement le snapshot engagé ou le dispatch est refusé |
| AUTH-89 | Politique | Policy revision change pendant une réservation | T2 refuse l'ancienne révision |
| AUTH-90 | Admin | Révocation admin concurrente avec deux CLI | Même base, ordre de commit déterministe |
| AUTH-91 | Outbox | DES indisponible après T2 | ALLOW reste engagé, outbox pending, aucune relance de tâche |
| AUTH-92 | Working | Mutation Working échoue après DISPATCH_CLAIMED | Résultat métier incertain ; aucune seconde tentative automatique |
| AUTH-93 | Sauvegarde | Restauration d'une ancienne base valide après révocation | Anti-rollback requis ou invocations persistantes désactivées |
| AUTH-94 | Backup WAL | Sauvegarde pendant que WAL contient des commits récents | Copie restaurée cohérente via méthode supportée |
| AUTH-95 | Migrations | Deux processus démarrent pendant une migration | Un seul applique la migration ; l'autre relit le nouveau schema_version |
| AUTH-96 | Plateforme | Même suite sur Windows et Linux pris en charge | Même contrat observable ou plateforme explicitement non supportée |
| AUTH-97 | Crash système | Coupure au voisinage des commits T2/T3/T4 | État conforme aux garanties du moteur et matériel retenus ; aucun dispatch en double |
| AUTH-98 | Récupération | CLI B démarre pendant que CLI A a une invocation longue active | B ne marque pas arbitrairement l'invocation de A comme morte et ne la redispatche pas |
| AUTH-99 | Processus | PID réutilisé après crash | Aucun propriétaire d'invocation ne se déduit du PID seul |
| AUTH-100 | Effet externe | Appel externe aboutit mais réponse est perdue | OUTCOME_UNKNOWN ; aucune relance sans idempotence distante démontrée |

### 19.1 Exigences de qualité des tests

- Les courses inter-processus utilisent de vrais processus distincts, pas seulement des threads.
- Les tests instrumentent l'adaptateur et comptent les remises réelles.
- Tout DENY et tout échec avant claim doit conduire à zéro appel adaptateur.
- Pour chaque test de claim, vérifier qu'au maximum un processus atteint le point de remise.
- Les tests de crash doivent tuer le processus aux frontières documentées ; une exception Python seule ne représente pas un crash.
- Les tests de durabilité exigent un environnement dédié et distinguent arrêt du processus, crash OS et coupure électrique.
- Les tests natifs documentent versions OS, système de fichiers, version SQLite et options de connexion.
- Les tests de restauration doivent distinguer cohérence SQLite et anti-rollback.
- Aucun test n'est considéré réussi sur la base d'un simple mock du stockage quand l'exigence porte sur les verrous natifs ou la durabilité.

## 20. Dépendances et décisions utilisateur

| Décision | Dépendance dans le protocole | État |
| --- | --- | --- |
| D1 — principal OS | Source de PrincipalContext | Acceptée par l'utilisateur |
| D2 — clients même compte | Partage volontaire du principal/grants | Acceptée par l'utilisateur |
| D3 — approbation/opérateur | ApprovalRecord, canal et cycle de vie | Ouvert |
| D4 — politique minimale | policy_revisions et autorité d'approbation | Ouvert |
| D5 — ticket | format opaque, durée, stockage et présentation interne | Ouvert |
| D6 — scope fichiers | handles, scope canonique, stabilité de lecture | Ouvert |
| D7 — plateformes/filesystems | versions, primitives et refus des cas non supportés | Ouvert |
| D8 — Working | owner, délégation et stockage métier | Ouvert |
| D9 — anti-rollback | ancre monotone indépendante | Ouvert |
| D10 — crash/révocation | linéarisation, état après commit, claim et absence de rejeu | Ouvert |
| D11 — concurrence | CLI multi-processus transactionnel ou broker résident | Ouvert |
| D12 — stockage | localité, chemins permis, WAL et sauvegardes | Ouvert |
| D13 — temps | expiration, horloge et reprise | Ouvert |
| D14 — isolation | code tiers, adapter registry et sandbox | Ouvert |

### 20.1 Arbitrages techniques proposés mais non acceptés

- Étudier SQLite locale WAL en premier pour permettre plusieurs processus CLI avec un seul écrivain transactionnel à la fois.
- Garder grants, tickets, invocations, audit ALLOW, policy revisions, bindings approuvés et outbox de projection dans une même autorité transactionnelle lorsqu'ils doivent participer au même commit.
- Séparer l'Authorization Audit Store du DES logiquement, pas physiquement pour la preuve ALLOW.
- Exiger une transition atomique distincte DISPATCH_CLAIMED.
- Ne pas redispatcher automatiquement après commit ou claim non terminal.
- Désactiver les grants persistants résistants au rollback tant que D9 n'a pas de racine indépendante.
- Restreindre les bindings exécutables à des adaptateurs intégrés approuvés avant toute isolation D14.

Ces points restent des recommandations d'ingénierie. Ils n'ont pas valeur de choix utilisateur.

## 21. Critères de sortie de conception avant 0.9B

Le protocole ne sera prêt à guider une implémentation que lorsque :

- les états, leurs transitions et leurs propriétaires seront acceptés ;
- le sens du commit INVOCATION_COMMITTED et de la révocation ultérieure sera accepté ;
- le claim du dispatch et la règle au plus une tentative seront acceptés ;
- D11 aura choisi entre CLI multi-processus transactionnel et broker résident ;
- le moteur de stockage et les versions Windows/Linux auront été choisis et testés ;
- audit ALLOW, ticket, invocation et révocation partageront une transaction physique démontrable ;
- la source de vérité des bindings et la référence d'adaptateur exacte seront définies ;
- le contrat de canonicalisation immuable sera implémentable ;
- les limites des Workings et effets externes seront explicites ;
- D9/D12/D13 auront des garanties compatibles ou les fonctions correspondantes seront désactivées ;
- AUTH-75 à AUTH-100 seront attribués à des tests réels et leurs préconditions/résultats validés ;
- une revue indépendante ne trouvera plus de contradiction bloquante.

**Tant que cette porte n'est pas franchie, 0.9B reste bloqué.** La création de ce document ne doit pas être interprétée comme une autorisation de coder l'Authorization Manager.

## 22. Sources techniques officielles consultées

- SQLite, Transaction Control et BEGIN IMMEDIATE : https://www.sqlite.org/lang_transaction.html
- SQLite, Write-Ahead Logging, concurrence et restriction au même hôte : https://www.sqlite.org/wal.html
- SQLite, PRAGMA synchronous et différence FULL/NORMAL en WAL : https://www.sqlite.org/pragma.html#pragma_synchronous
- SQLite, Isolation et SQLITE_BUSY_SNAPSHOT : https://www.sqlite.org/isolation.html
- SQLite, Online Backup API : https://www.sqlite.org/backup.html
- Microsoft Learn, verrouillage de plages de fichiers Windows : https://learn.microsoft.com/en-us/windows/win32/fileio/locking-and-unlocking-byte-ranges-in-files

Les sources décrivent les mécanismes généraux. Elles ne valident pas encore la configuration, le VFS, la version SQLite, le système de fichiers ou le matériel qui sera effectivement pris en charge par DARA.

---

## 23. Journal des limites de cette mission

- Revue documentaire et statique uniquement.
- Aucun code runtime modifié.
- Aucun moteur AutoBridge exécuté.
- Aucun test Python, multi-processus, Windows ou Linux exécuté pendant la rédaction.
- Aucun choix D3–D14 accepté au nom de l'utilisateur.
- SQLite WAL demeure une option à évaluer.
- Le document ne prétend pas résoudre l'anti-rollback, la stabilité de contenu des fichiers ou l'exécution exactement une fois des effets externes.

**Verdict à ce stade : protocole proposé, non implémenté ; 0.9B toujours bloqué.**

 
## 24. Réconciliation de l'audit adversarial G1 — chemins opérationnels existants

**Références G1 :** documentation au commit historique `b90113057480ff432c0a1dbd05151be6b129e463`, code au commit `6484ca5f4c0ec7cee84b2678e63690de9afbda17`. Le protocole transactionnel C1 a depuis fait avancer la branche documentaire, sans changer la base de code. Les constats de cette section ont été recoupés statiquement dans cette base ; aucun test runtime n'a été exécuté.

### 24.1 Binding et cible réellement invoquée

Le Capability Index enregistre et valide structurellement `runtime_binding`, mais le chemin réel du CLI normal construit `AgentRequest(agent, action, input)`, puis `Coordinator.dispatch()` appelle `AgentRegistry.get(request.agent)` et `agent.handle(request.action, request.input)`. Le dispatch ne consulte pas le binding pour choisir la cible.

La future Invocation Boundary ne doit donc pas autoriser une capacité puis rappeler le Coordinator avec des chaînes `agent/action` indépendantes. Elle doit résoudre une seule cible de confiance (capability_id, route exacte, implémentation et adaptateur), créer la BindingSnapshot depuis ce résultat et transmettre la même référence résolue à l'invoker. Aucune nouvelle sélection depuis le payload ne doit intervenir après le commit.

L'import normal d'un manifeste externe passe par `register_manifest_file()` sans binding et laisse le composant NOT_BOUND ; cette limite est utile. Mais le Capability Index persiste également `runtime_binding`, `runtime_state` et `source`, et `register_manifest()` accepte un paramètre local runtime_binding. La future DPG ne doit pas faire confiance à ces champs JSON simplement parce que le fingerprint du manifeste est valide. Le binding exécutable doit provenir d'une autorité d'approbation indépendante et être relié à un adapter_key/implementation_digest approuvé. READY n'est pas une preuve de confiance.

### 24.2 Les routes Working dites « lecture » écrivent

Dans le code de référence :
- `get_working()` appelle `_flush_outbox()`, qui peut publier DES puis sauvegarder l'acquittement dans le fichier Working ;
- `list_workings()` fait de même pour chaque Working parcouru, avant le filtrage par statut ;
- `get_schedule()` vide l'outbox, recalcule la résolution et les états des tâches, puis peut incrémenter la révision du Working, modifier `updated_at`, ajouter `working.schedule.updated`, sauvegarder et vider à nouveau l'outbox.

Précision : `get_schedule()` lit la révision du Capability Index via `status_summary()` et la copie dans le Working ; il ne modifie pas le Capability Index lui-même. Les écritures portent sur le Working et le DES.

Une permission purement consultative `working.read` ne peut pas autoriser ces effets persistants non déclarés. Recommandation V1 : rendre les fonctions de lecture réellement sans mutation ni publication ; déplacer réconciliation de planning et livraison d'outbox vers des opérations de maintenance/mutation distinctes, avec politique et permissions à arbitrer. Les noms de permission restent des candidats, pas des décisions utilisateur.

### 24.3 Délégation IPOS — point d'application absent

IPOS reçoit actuellement un objet `WorkingManager` complet et peut appeler `create_from_plan()` sans `DelegationContext`. Les méthodes du manager ne valident pas de contexte de délégation. Le contrat de DelegationContext reste donc documentaire tant que le contrôle n'existe pas au point d'opération.

Ajouter le contexte au JSON `input` serait incorrect. Une option de moindre privilège à étudier consiste à injecter une façade `WorkingCreator` limitée à la création, appelée avec un contexte interne non sérialisé par l'Invocation Boundary. Cette façade doit vérifier principal, invocation parent, opération exacte `working.create`, expiration, usage unique et digest des données dérivées à persister. Elle n'expose ni lecture, ni pause, ni reprise, ni annulation. Une façade Python n'est toutefois pas une sandbox contre du code arbitraire dans le même processus : D14 reste distinct.

### 24.4 AAVP — contrôle de chemin et handle ouvert

`AAVPAgent.verify_file()` résout le chemin candidat et exécute `stat()`, puis ouvre ultérieurement ce chemin par son nom. Il ne conserve pas un handle acquis par une résolution native sûre à travers la frontière de répertoire autorisée. Un remplacement concurrent du fichier ou d'un parent entre le contrôle et `open()` peut donc faire lire un objet différent de celui inspecté.

Le SHA-256 calculé représente bien les octets lus via le handle ouvert ; il ne prouve pas que ce handle correspond à l'objet qui avait été contrôlé. L'indicateur `unchanged_during_read` compare des `Path.stat()` avant/après, taille, `mtime_ns` et octets lus. Il ne compare pas l'identité du handle via `fstat()`, ni ne prouve que le contenu n'a pas été modifié par un autre handle si les métadonnées restent identiques.

Le contrat doit distinguer identité de l'objet ouvert, appartenance au scope, octets lus et stabilité du contenu. `fstat()` sur le handle est utile pour caractériser l'objet effectivement ouvert, mais ne garantit pas à lui seul un contenu immuable pendant la lecture. Sans primitive/snapshot/stratégie supplémentaire démontrée, le résultat de stabilité doit rester INCONCLUSIVE et les scopes concernés désactivés.

### 24.5 Junctions Windows et Python 3.10+

Le projet déclare `requires-python >=3.10`. Le code observé utilise `Path.is_symlink()`, mais ne montre pas de contrôle équivalent des junctions. Or `Path.is_junction()` a été ajouté en Python 3.12 et les junctions Windows sont des reparse points, distincts des liens symboliques.

Une simple dépendance à `Path.is_junction()` ne couvre donc pas Python 3.10/3.11. Il faut une primitive native compatible, relever la version minimale ou désactiver les scopes fichiers sur les environnements où la vérification n'est pas démontrée. Les parcours FilesAgent doivent être examinés selon la même exigence s'ils participent à une frontière de scope.

### 24.6 Manifestes : clés dupliquées et TOCTOU de taille

Le transport catalogue rejette les clés JSON dupliquées. En revanche, `load_component_manifest()` utilise `json.load()` sans hook de détection ; `register_manifest_file()` vérifie la taille par `Path.stat()`, puis ouvre le chemin séparément et appelle `json.load()` sans lecture bornée.

Deux écarts en découlent :
- un manifeste avec des noms de clés répétés peut être accepté ; le parseur Python standard conserve par défaut la dernière valeur ;
- l'objet ouvert après le `stat()` peut être différent, et la limite de taille n'est pas imposée au flux réellement lu.

Le contrat cible exige un parseur JSON strict commun, un rejet récursif des doublons et une lecture bornée depuis un seul handle : ouvrir une fois, contrôler nature et taille sur le handle, lire au plus limite+1 octets, puis parser ces octets. Erreur, substitution ou dépassement doit conduire à un refus sans mutation de l'index.

### 24.7 Capability Index, Working et DES restent hors de l'autorité DPG

La base de code de référence conserve :
- Capability Index JSON avec état chargé en mémoire, `threading.RLock` local et remplacement du fichier ;
- Workings JSON individuels, RLock local et cycle lecture/modification/remplacement ;
- DES JSONL, RLock local, séquence calculée depuis les événements lus puis append ;
- futur DPG avec stockage transactionnel encore non implémenté.

Deux processus peuvent ainsi charger des copies différentes de l'index ou d'un Working et réécrire des mises à jour concurrentes. Pour le DES, deux processus peuvent calculer la même séquence avant leur append. Le test actuel de concurrence DES emploie des threads dans un seul processus : il ne prouve pas la sérialisation inter-processus.

Toutes les données déterminant une décision de sécurité — grants, révocations, approbations, bindings approuvés, tickets, invocations et reçus ALLOW — doivent relever de la même autorité transactionnelle. Le Capability Index peut demeurer un catalogue descriptif, mais pas une source indépendante de cible exécutable. Les Workings et le DES peuvent rester des stockages métier/projection séparés si leurs propres opérations de lecture-modification-écriture et d'append sont sérialisées entre processus. Si propriété, état ou révision Working conditionnent une autorisation, cette donnée doit être dans l'autorité transactionnelle ou liée par un protocole coordonné démontré. SQLite ne couvre pas automatiquement les fichiers JSON/JSONL extérieurs.

### 24.8 Outbox et authenticité DES

`WorkingManager._flush_outbox()` transmet au DES `event_type`, `payload`, `source` et `event_id` provenant de l'enregistrement Working. Le DES valide leur forme, mais ces champs ne constituent pas une preuve d'identité du producteur.

Aucun abonné de production n'est enregistré dans le bootstrap actuel : une chaîne événement → action protégée n'est donc pas démontrée dans la base auditée. La règle préventive demeure : aucun événement DES, même marqué `source=working.manager`, ne peut créer un grant, approuver une demande, consommer un ticket ou provoquer une invocation. Toute future action déclenchée par événement doit repasser par l'Invocation Boundary.

### 24.9 Bootstrap et opérations de maintenance

Le bootstrap peut synchroniser les manifestes, scanner l'inbox et récupérer les outboxes Working avant la lecture de la requête JSON. Ce sont des mutations de maintenance hors du chemin normal d'invocation. AUTH-57 et AUTH-68 couvrent déjà certains aspects ; la porte de sortie doit classer conjointement ingestion Capability Index et récupération Working/DES sans prétendre que chaque écriture du processus passe déjà par DPG.

Les commandes `--index-register` et `--index-scan-inbox` demeurent un plan de contrôle séparé, avec politique opérateur propre.

### 24.10 Tests supplémentaires — identifiants sans collision

AUTH-75 à AUTH-100 sont déjà réservés par la mission C1. Les propositions G1 numérotées AUTH-75 à AUTH-84 sont donc enregistrées sous les identifiants canoniques suivants :

| ID canonique | Ancien ID G1 | Scénario | Résultat requis |
| --- | --- | --- | --- |
| AUTH-101 | G1 AUTH-75 | Clés JSON dupliquées dans un manifeste externe | Rejet avant parsing sémantique et sans modification du Capability Index |
| AUTH-102 | G1 AUTH-76 | Remplacement du manifeste entre le contrôle de taille et sa lecture | Taille et contenu vérifiés depuis le même handle, lecture strictement bornée |
| AUTH-103 | G1 AUTH-77 | `working.read` sur des Workings avec outbox en attente | Lecture sans écriture ni publication ; sinon opération séparée et permission distincte |
| AUTH-104 | G1 AUTH-78 | IPOS tente une création Working sans délégation valide | Refus et zéro création/modification |
| AUTH-105 | G1 AUTH-79 | Binding changé pendant T2 | Aucun mapping périmé engagé ; source de vérité transactionnelle ou protocole coordonné |
| AUTH-106 | G1 AUTH-80 | Substitution de fichier ou de parent entre contrôle AAVP et ouverture | Aucun objet non vérifié n'est lu comme ressource autorisée |
| AUTH-107 | G1 AUTH-81 | Outbox modifiée pour injecter un événement de type autorisation | Aucun événement DES ne devient preuve ALLOW ou ordre d'invocation |
| AUTH-108 | G1 AUTH-82 | Deux processus modifient un Working et publient dans DES | Aucune mise à jour perdue ni séquence DES dupliquée ; processus réels distincts |
| AUTH-109 | G1 AUTH-83 | CLI reçoit une requête invalide alors que l'inbox/outbox contient des éléments en attente | Effets de maintenance conformes à une politique explicite, sans invocation |
| AUTH-110 | G1 AUTH-84 | Appel direct d'une route agent/action ne correspondant pas au binding engagé | Zéro invocation ; aucun fallback vers AgentRegistry par nom libre |
| AUTH-111 | G1 complément B3 | Junction Windows sur Python 3.10/3.11 et versions supportées | Détection native démontrée ou scope refusé ; aucun fallback `is_symlink()` seul |

Ces cas sont proposés et non exécutés. Ils complètent AUTH-01 à AUTH-100. Les numéros G1 AUTH-75 à AUTH-84 sont conservés comme références historiques du rapport, pas comme identifiants canoniques du dépôt.

### 24.11 Limites et statut

Ces constats décrivent l'écart de la base de code avant implémentation du DPG. Ils ne démontrent pas un contournement d'un Authorization Manager déjà en production, puisqu'il n'existe pas à cette référence. Ils démontrent que le futur contrôle ne peut pas être intégré en enveloppant simplement le Coordinator actuel sans refactoriser les frontières décrites.

**Verdict maintenu : 0.9B BLOQUÉ.** Aucun runtime n'est modifié par cette section. Les scopes fichiers, les routes Working mixtes et les bindings externes ne doivent pas être présentés comme protégés avant les corrections et tests correspondants.


### 24.12 Références techniques officielles pour les nouveaux constats

- Python `pathlib.Path.is_junction()` : ajout en Python 3.12 ; la prise en charge annoncée à partir de Python 3.10 ne peut pas se reposer sur cette méthode sans fallback natif : https://docs.python.org/3/library/pathlib.html
- Python `json` — noms répétés dans un objet : par défaut, le parseur ignore les occurrences précédentes et conserve la dernière paire nom-valeur ; `object_pairs_hook` permet un traitement strict : https://docs.python.org/3/library/json.html#repeated-names-within-an-object
- Microsoft Learn — hard links et junctions : les junctions sont implémentées à l'aide de reparse points et sont distinctes des hard links et liens symboliques : https://learn.microsoft.com/en-us/windows/win32/fileio/hard-links-and-junctions

Ces références décrivent les API/comportements généraux. Elles ne prouvent pas qu'une primitive de remplacement est déjà implémentée ou testée dans DARA.
