# DARA 0.9A — contrats de données de sécurité

**Statut :** proposition de contrat documentaire, non implémentée et non encore intégralement arbitrée.  
**Branche :** `DARA-AUTHORIZATION-DESIGN`.  
**Base de code de référence :** `DARA-INTEGRATION-TEST-2026-12`, commit `6484ca5f4c0ec7cee84b2678e63690de9afbda17`.  
**Décisions utilisateur déjà acceptées :** D1 et D2 uniquement — principal par compte OS ; les clients sous le même compte partagent le principal et les grants.  
**Hors périmètre :** aucun runtime, aucun grant réel, aucune approbation, aucun dispatch d'agent et aucune exécution.

Ce document transforme les exigences des sections 4–11, 18–24 du document principal en contrats de données vérifiables. Les champs et invariants présentés sont des propositions normatives pour la conception. Ils ne doivent pas être interprétés comme des classes ou garanties existantes.

## 1. Principes communs aux cinq contrats

Les cinq objets concernés sont :

1. `PrincipalContext` — qui demande, selon l'identité OS authentifiée ;
2. `BindingSnapshot` — quelle route et quelle implémentation de confiance seront appelées ;
3. `InvocationTicket` — quelle invocation exacte a été autorisée et peut être consommée une seule fois ;
4. `DelegationContext` — quel sous-ensemble d'une autorisation peut être utilisé par un composant interne délégué ;
5. `AuditReceipt` — quelle décision et quel engagement ont été durablement enregistrés.

Invariants communs proposés :

- **Source de confiance explicite :** chaque champ d'autorité est produit par une frontière identifiée. Aucun champ d'autorité n'est copié depuis le texte libre ou le payload JSON d'une IA.
- **Versionnement :** chaque objet persistant porte un `schema_version`. Un schéma inconnu, une version future, un champ obligatoire absent ou un champ critique supplémentaire non reconnu conduit à un refus ou à une migration explicite, jamais à une interprétation permissive.
- **Identifiants :** les identifiants de corrélation (`request_id`, `working_id`) ne confèrent aucun droit.
- **Immutabilité :** après décision, les données qui déterminent route, paramètres, périmètre, principal ou implémentation ne peuvent pas changer. Une mutation impose une nouvelle décision.
- **Séparation état/preuve :** un manifeste, un état READY, un événement DES, un nom de composant ou un ticket présent dans un payload ne constitue pas à lui seul une autorisation.
- **Échec fermé :** absence, ambiguïté, corruption, changement de révision ou erreur de validation = refus, sans fallback vers une identité ou une permission plus large.
- **Pas de promesse exactly-once :** les contrats peuvent viser au plus une tentative de dispatch et empêcher le rejeu d'un ticket ; ils ne garantissent pas qu'un effet externe a lieu exactement une fois.

## 2. `PrincipalContext`

### 2.1 Finalité et portée V1

`PrincipalContext` décrit le compte système authentifié à la frontière locale. Il n'identifie pas l'application IA qui a lancé le client. Tous les clients exécutés sous le même compte système partagent donc le même `principal_id` et les mêmes grants.

Un contexte par compte OS ne doit pas être créé à partir de `AgentRequest.input`, d'un champ JSON `principal_id`, d'un nom de client, d'un PID déclaré ou d'un nom d'exécutable.

### 2.2 Champs proposés

| Champ | Type conceptuel | Autorité productrice | Règle |
| --- | --- | --- | --- |
| `schema_version` | version entière/string | code DARA | Obligatoire ; schéma inconnu = refus |
| `principal_id` | identifiant opaque canonique | adaptateur d'identité OS | Dérivé du SID Windows ou de l'identité UID/GID pertinente sur Linux, dans l'espace local de l'installation |
| `principal_kind` | enum | adaptateur d'identité OS | `OS_ACCOUNT` en V1 |
| `os_account_ref` | référence OS normalisée | API native OS | SID Windows ou UID Linux ; jamais fourni par l'IA |
| `authentication_method` | enum contrôlé | adaptateur de transport | Méthode réellement utilisée, pas une déclaration client |
| `authenticated_at` | timestamp UTC | hôte de confiance | Horodatage local de capture |
| `transport_session_id` | identifiant de session | hôte/transport | Corrélation uniquement ; ne remplace pas `principal_id` |
| `host_installation_id` | identifiant local | installation DARA | Espace de noms local ; n'est pas une preuve d'identité |
| `context_digest` | empreinte authentifiée | service d'identité | Lie les champs fiables ; algorithme et clé restent à arbitrer |

Ne pas traiter un nom d'utilisateur affiché, un chemin de profil ou un hostname comme identifiant de sécurité. Les détails d'implémentation du calcul de `principal_id` doivent être propres à chaque OS et testés ; les grants V1 ne doivent pas migrer implicitement entre installations ou comptes.

### 2.3 Création et durée de vie

- CLI process-per-request lancé sous le compte de l'utilisateur : l'hôte capture le contexte OS réel du processus avant de traiter la requête.
- Service partagé : le compte du service n'identifie pas le demandeur. Le transport doit authentifier chaque pair connecté et produire le contexte du pair ; en l'absence de cette preuve, la topologie est refusée.
- Échec de capture, token inaccessible, impersonation échouée, credentials incohérents ou absence de session authentifiée : `UNKNOWN` puis DENY.
- Le contexte est créé par l'hôte, conservé dans le chemin interne de la requête et non sérialisé dans le payload IA.
- Le contexte ne prouve pas l'identité de l'opérateur. `OperatorContext` est une identité distincte, issue d'un canal de contrôle à concevoir.

### 2.4 Invariants et tests

- AUTH-02 / AUTH-03 : principal absent, inconnu ou injecté depuis input => refus ou champ client ignoré, sans altérer le principal OS.
- AUTH-33 : deux clients sous le même SID/UID obtiennent intentionnellement le même principal.
- AUTH-34 / AUTH-35 : échec d'impersonation, pipe/socket transféré ou session héritée non autorisée => refus ; aucun fallback vers l'identité du processus serveur.
- Test natif requis sur chaque OS supporté. Un test unitaire qui construit directement un `PrincipalContext` ne prouve pas que le transport capture la bonne identité.

## 3. `BindingSnapshot`

### 3.1 Finalité

`BindingSnapshot` fixe la cible technique exacte avant l'évaluation finale de permission. Il sépare :
- déclaration de capacité (manifeste) ;
- politique minimale de sécurité approuvée ;
- disponibilité technique (`READY`, binding présent) ;
- identité/intégrité de l'implémentation réellement résolue ;
- décision d'autorisation.

Aucun de ces états ne doit être confondu avec les autres.

### 3.2 Champs proposés

| Champ | Type conceptuel | Autorité productrice | Règle |
| --- | --- | --- | --- |
| `schema_version` | version | code DARA | Obligatoire |
| `snapshot_id` | identifiant opaque | résolveur de confiance | Unique par résolution |
| `route_id` | agent + action normalisés | registre de routes de confiance | Exact ; jamais choisi depuis un binding arbitraire |
| `capability_id` | identifiant de capacité | Capability Index validé + route policy | Doit correspondre à la route approuvée |
| `component_id` | identifiant composant | Capability Index | Référence, pas preuve suffisante |
| `manifest_digest` | digest | validateur de manifeste | Lie la déclaration exacte |
| `policy_id` / `policy_revision` | identifiant + révision | registre de politique de confiance | Fixe les permissions minimales |
| `binding_id` / `binding_revision` | identifiant + révision | résolveur du Capability Index | Version exacte du binding |
| `runtime_state` | enum | Capability Index | Doit satisfaire le prérequis technique ; READY ne vaut pas ALLOW |
| `implementation_digest` | digest | vérificateur de l'implémentation approuvée | Correspond à l'artefact réellement chargé |
| `required_permissions` | ensemble typé | politique minimale + manifeste | Union des permissions minimales de confiance et des besoins supplémentaires du manifeste |
| `snapshot_digest` | digest authentifié | résolveur de confiance | Lie tous les champs déterminants |
| `invoker_ref` | référence interne non sérialisable | registre d'invokers de confiance | Pointe vers l'objet/adaptateur effectivement appelé |

### 3.3 Règles de résolution

1. La route agent/action vient d'un registre de routes de confiance et d'une allowlist ; ne pas déduire une route d'un manifeste déposé par un client sans validation.
2. Les permissions minimales viennent d'une politique versionnée approuvée pour la capacité et l'implémentation. Le manifeste peut ajouter des permissions ; il ne peut pas réduire ce minimum.
3. Le Capability Index peut établir une disponibilité et fournir un binding, mais ne peut pas à lui seul accorder un droit.
4. Le résolveur capture une snapshot et l'Invocation Boundary vérifie que le même snapshot et le même invoker sont utilisés après la décision.
5. Le changement de binding, digest, état, manifeste, route ou politique invalide le ticket non encore engagé.
6. L'implémentation qui sera appelée doit être celle qui a été vérifiée. Valider un nom/path puis refaire une résolution par nom au moment de l'appel ne satisfait pas ce contrat.

### 3.4 Limite Python

Une référence d'invoker en mémoire n'est pas une preuve contre un attaquant qui contrôle déjà le processus Python privilégié. Le contrôle logique de l'Invocation Boundary protège le chemin pris en charge ; l'exécution de code tiers non fiable exige une frontière OS/processus distincte (D14).

### 3.5 Invariants et tests

- AUTH-27 à AUTH-29 : binding absent, invalide, non READY, substitué ou composant OFFLINE => aucun appel.
- AUTH-38 : manifeste qui sous-déclare les besoins => politique minimale conservée, refus si non satisfaite.
- AUTH-39 : binding modifié après résolution => snapshot invalidée ; aucun appel à l'ancienne décision sur la nouvelle cible.
- AUTH-22 / AUTH-23 : routes et invokers ne peuvent pas être invoqués en dehors du point central par les interfaces prises en charge.

## 4. `InvocationTicket`

### 4.1 Finalité

Le ticket lie une décision ALLOW à une seule invocation exacte. Il n'est ni un grant persistant, ni une preuve d'identité, ni un booléen que l'agent peut renvoyer, ni un token de session polyvalent.

Un ticket est interne à l'Invocation Boundary et à l'adaptateur de confiance. Il ne doit jamais être exposé au texte, au payload ou aux sorties ordinaires d'une IA.

### 4.2 Champs proposés

| Champ | Type conceptuel | Autorité productrice | Règle |
| --- | --- | --- | --- |
| `schema_version` | version | code DARA | Obligatoire |
| `ticket_id` | référence aléatoire opaque | gestionnaire d'autorisation | Aléatoire avec CSPRNG OS ; usage unique |
| `invocation_id` | identifiant unique | Invocation Boundary | Une tentative exacte |
| `principal_id` | identifiant | PrincipalContext | Copié depuis le contexte authentifié, jamais du client |
| `route_id` | route exacte | BindingSnapshot | Agent/action exacts |
| `capability_id` | identifiant | BindingSnapshot | Capacité exacte |
| `permission_set` | ensemble canonique | moteur de décision | Toutes les permissions minimales et manifestes satisfaites |
| `scope_digest` | empreinte | résolveur de scope | Lie le périmètre réellement vérifié |
| `input_digest` | empreinte canonique | Invocation Boundary | Calculée sur les paramètres validés réellement transmis |
| `policy_revision` | révision | registre de politique | Révision évaluée |
| `grant_revision` | révision | registre des grants | Révision évaluée |
| `binding_snapshot_digest` | digest | BindingSnapshot | Snapshot exacte |
| `implementation_digest` | digest | BindingSnapshot | Implémentation exacte |
| `audit_receipt_id` | identifiant | magasin d'audit transactionnel | Reçu ALLOW associé |
| `issued_at` / `expires_at` | timestamps | gestionnaire d'autorisation | Durée courte, maximale à définir (D3/D5) |
| `state` | enum | autorité transactionnelle | Réservé, engagé, consommé, annulé ou état inconnu |

Le secret de présentation (s'il existe) ne doit pas être stocké en clair avec l'enregistrement. Le choix du format reste ouvert. Le ticket ne doit pas être auto-validé sur la seule base d'une signature autonome : l'usage unique et la révocation exigent une autorité de stockage à jour.

### 4.3 Canonicalisation des paramètres

Le digest doit être calculé par l'Invocation Boundary sur la représentation structurée et validée qui sera effectivement remise à l'adaptateur, et non sur une chaîne fournie par l'IA ni sur un simple hash du texte JSON brut.

Exigences proposées :
- schéma d'entrée exact par route ; champs inconnus refusés ;
- règles explicites pour nombres, booléens, chaînes, chemins, encodage et valeurs nulles ;
- structures imbriquées normalisées et non mutables après calcul ;
- paramètres consommés par l'adaptateur exactement identiques à ceux qui ont été fingerprintés ;
- aucune reconstruction d'un chemin ou d'une cible à partir d'une chaîne après le contrôle du scope ;
- une mutation avant commit invalide la décision ; une mutation après commit est interdite par le contrat de l'adaptateur.

La canonicalisation doit être testée avec propriétés imbriquées, caractères Unicode, clés dupliquées et cas limites numériques. Un digest stable de deux encodages ambigus n'est pas une protection.

### 4.4 Consommation et cycle de vie

Le ticket est consommé dans la transaction de `INVOCATION_COMMITTED` définie en section 21 du document principal. Il est lié à un seul identifiant `invocation_id` et ne peut pas être déplacé vers une autre route, un autre principal, un autre binding ou des paramètres différents.

Après crash en état ambigu, le ticket reste brûlé et aucune relance automatique ne peut le réutiliser. Une nouvelle tentative nécessite une nouvelle demande et une nouvelle approbation.

### 4.5 Invariants et tests

- AUTH-19 / AUTH-20 : rejeu du ticket ou mutation des paramètres/scope => refus.
- AUTH-36 / AUTH-37 : mutation après fingerprint et réutilisation sur une autre route/binding => aucun dispatch.
- AUTH-50 / AUTH-51 : course révocation/consommation et crash => récupération conservatrice, jamais de double consommation.
- Le test doit compter les appels réels de l'adaptateur espion : vérifier seulement le code de décision ne suffit pas.

## 5. `DelegationContext`

### 5.1 Finalité

La délégation interne permet à un composant (par exemple IPOS) d'appeler une opération précise d'un autre service (par exemple WorkingManager) au nom d'une requête authentifiée. Elle évite que le composant délégataire devienne un confused deputy avec tous les droits du processus.

La délégation n'est pas une permission globale détenue par IPOS. Elle est dérivée d'une requête parent déjà autorisée et de la politique de l'opération enfant.

### 5.2 Champs proposés

| Champ | Type conceptuel | Autorité productrice | Règle |
| --- | --- | --- | --- |
| `schema_version` | version | code DARA | Obligatoire |
| `delegation_id` | référence opaque | Invocation Boundary | Unique |
| `parent_invocation_id` | identifiant | Invocation Boundary | Référence l'invocation parent |
| `origin_principal_id` | identifiant | PrincipalContext parent | Principal d'origine authentifié |
| `delegate_component_id` | identifiant | politique interne de confiance | Composant exact autorisé à recevoir la délégation |
| `operation_id` | enum fermé | politique interne | Opération enfant exacte, par exemple `working.create` |
| `resource_ref` | référence Working/ressource | WorkingManager | Peut être absent à la création ; jamais choisi pour élargir le scope |
| `request_digest` | digest | Invocation Boundary | Requête parent exacte |
| `scope_digest` | digest | résolveur de scope | Périmètre transmis à l'enfant |
| `parent_decision_id` | identifiant | DPG | Décision parent qui autorise la délégation |
| `expires_at` | timestamp | Invocation Boundary | Échéance courte |
| `use_limit` | entier | politique interne | Un usage dans le premier incrément |
| `state` | enum | autorité transactionnelle | Disponible/consommé/révoqué/expiré |

### 5.3 Règles d'usage

- Une délégation `working.create` ne confère pas `working.read`, `working.pause`, `working.resume`, `working.cancel` ni `working.manage`.
- Une délégation est liée à un appel parent et à un composant enfant nommé ; elle ne peut pas être utilisée par un autre agent.
- L'agent enfant valide que l'opération, l'identifiant de ressource et le digest correspondent exactement au contexte délégué.
- Toute tentative d'élargissement, de rejeu ou d'utilisation expirée est refusée.
- Les appels directs sans contexte de délégation valide sont refusés aux frontières protégées.
- La création d'un Working fixe son propriétaire depuis le principal d'origine authentifié, et non depuis un paramètre fourni à WorkingManager.
- La délégation ne remplace pas l'autorisation propre d'un futur appel utilisateur sur ce Working.

### 5.4 Invariants et tests

- AUTH-30 / AUTH-31 : un autre principal ne peut pas lire ou annuler un Working du propriétaire.
- AUTH-40 / AUTH-41 : altération du propriétaire et accès direct au stockage doivent respecter la limite du modèle par compte OS ; ne pas prétendre séparer deux processus sous le même compte.
- AUTH-42 : délégation réutilisée sur une autre opération => refus et zéro appel enfant.
- Test d'intégration IPOS → WorkingManager avec appel direct sans contexte, contexte expiré, opération changée et contexte rejoué.

## 6. `AuditReceipt`

### 6.1 Finalité et limites

`AuditReceipt` représente une preuve interne que la décision et l'engagement correspondant ont été durablement enregistrés dans l'autorité transactionnelle.

Il ne prouve pas que l'agent a terminé ni qu'un effet externe a eu lieu. Il ne doit pas être présenté comme un reçu de succès d'action.

Le journal DES de cycle de vie ne devient pas automatiquement l'autorité de sécurité. Les événements DES peuvent être une projection/notification après commit ; la transaction de sécurité doit être la source de vérité pour les états de grant, ticket et invocation.

### 6.2 Champs proposés

| Champ | Type conceptuel | Autorité productrice | Règle |
| --- | --- | --- | --- |
| `schema_version` | version | code DARA | Obligatoire |
| `audit_receipt_id` | identifiant | magasin transactionnel | Unique |
| `decision_id` | identifiant | moteur DPG | Décision concernée |
| `invocation_id` | identifiant | Invocation Boundary | Corrélation exacte |
| `outcome` | enum | moteur DPG | ALLOW ou DENY ; pas de texte arbitraire |
| `principal_id` | identifiant | PrincipalContext | Principal authentifié |
| `route_id` / `capability_id` | identifiants | BindingSnapshot | Route et capacité exactes |
| `permission_ids` | ensemble | moteur de décision | Évaluées individuellement |
| `grant_ids` | ensemble | registre des grants | Grants effectivement appliqués |
| `scope_digest` / `input_digest` | digests | résolveurs de confiance | Aucun chemin/contenu personnel en clair par défaut |
| `policy_revision` / `grant_revision` | révisions | autorités correspondantes | Versions évaluées |
| `binding_snapshot_digest` | digest | BindingSnapshot | Cible vérifiée |
| `implementation_digest` | digest | BindingSnapshot | Implémentation engagée |
| `committed_at` | timestamp | magasin transactionnel | Moment durable du commit |
| `store_commit_ref` | référence transactionnelle | magasin transactionnel | Permet de retrouver la transaction durable |
| `record_digest` | digest/MAC | magasin d'audit | Intégrité ; clé/protection à arbitrer |

### 6.3 Règles de persistance

- Pour une décision ALLOW, le reçu, la consommation du ticket et l'état `INVOCATION_COMMITTED` doivent être atomiques dans la même autorité transactionnelle (section 21).
- Si le reçu est écrit dans un second système séparé après commit, cette copie est une projection et ne peut pas servir de condition préalable rétroactive au lancement.
- Si l'autorité transactionnelle est indisponible, aucune invocation ALLOW n'est remise à l'adaptateur.
- Un reçu ALLOW est immutable ; les changements ultérieurs sont enregistrés comme événements distincts (révocation, fin, état inconnu) sans réécrire l'histoire.
- Les chemins personnels, secrets, jetons et payloads complets ne sont pas stockés en clair par défaut. Les empreintes de ressources sensibles doivent être HMAC si une corrélation est indispensable et si la clé est protégée indépendamment.
- Un événement DES `authorization.allowed` n'est pas une preuve autonome que l'ALLOW a été correctement autorisé et engagé.

### 6.4 Invariants et tests

- AUTH-24 : indisponibilité du magasin d'audit => zéro appel adaptateur.
- AUTH-25 : événement ALLOW fabriqué depuis une source client => rejet comme preuve.
- AUTH-49 / AUTH-52 : restauration d'un état ancien ou crash avant durabilité du reçu => pas de réactivation silencieuse et aucun reçu déclaré durable à tort.
- Le test doit tuer le processus aux points de panne documentés, redémarrer, relire l'autorité transactionnelle et démontrer le résultat sans rejouer un ticket.

## 7. Ordre normatif proposé de l'Invocation Boundary

Le chemin nominal futur est proposé comme suit :

1. **Entrée :** recevoir le payload ; valider le schéma et rejeter les clés dupliquées/champs inconnus.
2. **Identité :** obtenir `PrincipalContext` du transport OS authentifié ; aucun champ IA n'y contribue.
3. **Route :** résoudre l'agent/action dans un registre de confiance ; une route inconnue ou non autorisée est refusée.
4. **Binding :** créer et figer `BindingSnapshot` ; résoudre le composant et l'implémentation exacts.
5. **Paramètres :** valider selon le schéma de route, canonicaliser et figer l'objet qui sera transmis.
6. **Permissions :** former l'union des permissions minimales de la politique de confiance et des exigences manifestes additionnelles.
7. **Scope :** résoudre le scope typé sur l'objet réellement concerné ; obtenir le handle natif lorsque requis.
8. **Décision :** évaluer principal, capacité, permissions, grants, scopes, disponibilité, révisions et expiration.
9. **Réservation :** préparer un ticket d'invocation opaque, non exposé à l'IA.
10. **Commit :** transaction atomique de consommation du ticket + reçu ALLOW + état `INVOCATION_COMMITTED`.
11. **Dispatch :** appeler uniquement l'adaptateur lié à la même `BindingSnapshot` avec les paramètres gelés et les handles vérifiés.
12. **Résultat :** enregistrer COMPLETED/FAILED si le résultat est certain ; sinon OUTCOME_UNKNOWN. Ne jamais rejouer automatiquement un état ambigu.

Le refus doit survenir avant l'étape 11. Les tests de sécurité doivent vérifier le compteur d'appels de l'adaptateur, pas seulement la réponse JSON.

## 8. Matrice de provenance des champs

| Donnée | Source autorisée | Sources interdites |
| --- | --- | --- |
| `principal_id` | Token/credentials OS authentifiés | Payload IA, nom client, PID déclaré, nom d'exécutable |
| `operator_id` | Canal de contrôle opérateur authentifié | Agent IA, champ `approved`, rôle déclaré |
| `route_id` | Registre de routes de confiance | Nom arbitraire fourni sans allowlist |
| `capability_id` | BindingSnapshot résolue et politique | Paramètre libre seul |
| Permissions minimales | Politique de confiance versionnée | Manifeste seul ou liste vide interprétée public |
| Permissions supplémentaires | Manifeste validé | Payload IA |
| `scope_digest` | Résolveur de scope typé | Chemin non validé, préfixe de chaîne |
| `input_digest` | Paramètres validés que recevra l'adaptateur | Hash du texte libre seul |
| `implementation_digest` | Vérification de l'artefact réellement chargé | Nom de fichier ou version déclarée seule |
| `grant_ids` | Registre des grants validé | Agent demandeur, événement DES arbitraire |
| `audit_receipt_id` | Autorité transactionnelle | Client, agent ou ID fourni par l'IA |
| `delegation_id` | Invocation Boundary | Agent enfant ou paramètre de requête libre |

## 9. Traceabilité tests → contrats → exigences

| Groupe de tests | Contrats concernés | Garantie à démontrer |
| --- | --- | --- |
| AUTH-01 à AUTH-09 | PrincipalContext, policy, décision | Refus par défaut, identité non forgeable, permissions minimales et grants exacts |
| AUTH-10 à AUTH-15 | Scope, BindingSnapshot, handles | Aucun accès à une ressource hors périmètre ; contrôle de l'objet effectivement consommé |
| AUTH-16 à AUTH-20 | Grant, InvocationTicket, horloge | Expiration, révocation, usage unique et absence de mutation après autorisation |
| AUTH-21 à AUTH-25 | InvocationTicket, AuditReceipt, Invocation Boundary | Concurrence, centralité, audit durable avant appel ; compteur d'appels nul en cas de refus |
| AUTH-26 à AUTH-29 | BindingSnapshot, stockage, registre | Corruption/incohérence et disponibilité ne peuvent ouvrir un accès |
| AUTH-30 à AUTH-32 | PrincipalContext, DelegationContext, Working | Isolation du Working selon la limite par compte et non-progression automatique après AAVP négatif |
| AUTH-33 à AUTH-35 | PrincipalContext, transport | Identité OS correcte, même compte assumé, erreurs d'authentification fail-closed |
| AUTH-36 à AUTH-39 | InvocationTicket, BindingSnapshot, canonicalisation | Mutation ou substitution après décision invalide le dispatch |
| AUTH-40 à AUTH-42 | DelegationContext, Working, stockage | Propriété, frontière same-account documentée, délégation exacte à usage unique |
| AUTH-43 à AUTH-48 | Scope et handles natifs | TOCTOU, namespaces, ADS, magic links, montages et hardlinks testés sur OS réel |
| AUTH-49 à AUTH-54 | AuditReceipt, transaction, verrou, horloge | Anti-rollback, crash, révocation concurrente, durabilité, concurrence admin et recul temporel |
| AUTH-55 à AUTH-57 | Entrée JSON, ingestion Capability Index, initialisation CLI/catalogue | Rejet des clés dupliquées et champs d'autorité, aucune ingestion implicite non documentée avant requête ; aucun grant/binding depuis un manifeste externe |
| AUTH-58 à AUTH-60 | OperatorContext, ApprovalRecord, InvocationTicket | Aucun grant sans approbation opérateur authentifiée ; preuve liée à la demande exacte, non rejouable et expirante |
| AUTH-61 à AUTH-67 | Autorité transactionnelle, AuditReceipt, verrou, sauvegarde | Sérialisation inter-processus, crash, durabilité, refus sur erreur et restauration anti-rollback sur OS réels |
| AUTH-68 | Bootstrap Working, outbox DES, récupération au démarrage | Effets persistants de reprise avant lecture/authentification de la requête ; aucune relance de tâche |
| AUTH-69 à AUTH-74 | Concurrence multiprocessus, atomicité ALLOW, BindingSnapshot, claim, paramètres immuables et stabilité fichiers | Une seule transaction, une seule cible, un seul dispatch et une seule représentation des paramètres ; refus si les garanties ne peuvent être prouvées |
| AUTH-75 à AUTH-80 | Réservation, consommation de ticket, relecture sous writer lock, révocation, claim et atomicité | Aucun ticket réutilisé ; une seule transition gagnante ; ordre défini par les commits |
| AUTH-81 à AUTH-86 | Crash après commit/claim, erreurs SQLite et configuration des connexions | Aucun redispatch ; fail closed ; paramètres de stockage vérifiés |
| AUTH-87 à AUTH-91 | Binding, politique, administration et projection DES | La cible et la politique exactes sont revalidées ; les projections n'autorisent jamais |
| AUTH-92 à AUTH-96 | Working, sauvegarde WAL, migrations et portabilité | Résultat ambigu non rejoué ; sauvegarde cohérente ; migration sérialisée ; plateforme testée |
| AUTH-97 à AUTH-100 | Durabilité crash système, récupération multiprocessus, PID et effets externes | Aucun faux succès durable ni déduplication revendiquée sans preuve distante |
| AUTH-101 à AUTH-111 | Import strict, lecture Working sans effet, délégation IPOS, AAVP/manifestes TOCTOU, événements DES, concurrence et bootstrap | Pas de mutation non autorisée, cible cohérente, preuve par handle et stockage correctement sérialisé |

Les tests d'intégration critiques doivent avoir un adaptateur espion qui incrémente un compteur seulement lorsqu'une invocation est réellement remise. Tout cas DENY doit se terminer avec compteur égal à zéro.

## 10. Décisions restant ouvertes et dépendances

Ce document ne ferme pas D3–D14. Il rend visibles les dépendances :

- **D3 (consentement / opérateur)** : choisir le canal d'approbation opérateur et le cycle de vie des tickets ; nécessaire avant tout grant utilisable.
- **D4 (permissions)** : approuver la source versionnée des minima de permission et les exceptions publiques ; nécessaire avant toute décision ALLOW.
- **D5 (ticket)** : arbitrer le format opaque et son stockage, mais conserver les invariants de liaison, usage unique et non-exposition ; nécessaire avant commit.
- **D6–D7 (scope/fichiers)** : définir le contrat de handle et les plateformes/objets exclus ; aucun accès fichier protégé tant que les primitives natives ne sont pas testées.
- **D8 (Working)** : arbitrer la propriété par défaut et délégation exacte ; nécessaire avant accès protégé au Working.
- **D9 (anti-rollback)** : définir la racine de confiance et les restaurations supportées ; nécessaire avant de promettre une révocation persistante résistante au rollback.
- **D10 (crash/révocation)** : section 21 reste proposition ; choisir le stockage transactionnel et démontrer toutes les transitions.
- **D11 (concurrence)** : définir le verrou OS et sa portée par opération ; un verrou « singleton à vie » et un verrou « exclusif par transaction » ne sont pas équivalents.
- **D12 (stockage)** : décider explicitement si la V1 exclut les répertoires réseau/synchronisés ; le WAL SQLite n'est pas destiné à un fichier de base sur réseau.
- **D13 (temps)** : définir la durée maximale, les changements d'horloge et la reprise.
- **D14 (code tiers)** : décider si seuls les composants intégrés et approuvés dans le processus privilégié sont admis, ou exiger une isolation native avant leur invocation.

### 10.1 Critère de sortie 0.9A

La conception est prête à être soumise à une décision 0.9B uniquement quand :
- les contrats sont acceptés ou explicitement ajustés ;
- D3–D14 sont décidées ou reportées avec leurs conséquences exactes ;
- une technologie de stockage transactionnel est choisie et ses garanties Windows/Linux sont démontrables ;
- les surfaces CLI, admin, catalogue et appels internes sont toutes affectées à une politique explicite ;
- les tests AUTH-01 à AUTH-111 sont associés à des tests exécutables réels, comprenant des tests natifs, des injections de panne, des scénarios opérateur et des cas de concurrence inter-processus ;
- la revue indépendante n'identifie plus de contradiction bloquante.

**Statut actuel : 0.9B BLOQUÉ.** Ce document ne constitue pas une autorisation d'implémenter des grants, un DPG ou un moteur d'exécution.

## 11. Décodage strict et effets de bord d'initialisation

### 11.1 Faits observés dans la base

Au commit de référence :
- le chemin JSON de `cli.main()` utilise `json.loads(raw)` sans `object_pairs_hook` ; les clés dupliquées d'un objet JSON ne sont donc pas rejetées par ce point d'entrée ;
- le parseur du transport `catalog_stdio` utilise au contraire `_reject_duplicate_keys` et rejette explicitement les clés JSON dupliquées ;
- le chemin JSON normal appelle `create_coordinator()` avant de lire le JSON stdin ;
- `create_coordinator()` appelle `create_capability_index()` ; cette fonction lance `sync_builtin_manifests()` et `scan_inbox()` ;
- le lancement `--serve-catalog-stdio` appelle également `create_capability_index()` ;
- `scan_inbox()` parcourt les fichiers `*.json` du dossier d'arrivée et les enregistre dans le Capability Index ; `register_manifest()` valide le manifeste et ne lui attribue pas de runtime binding externe ; un manifeste externe reste `NOT_BOUND` et n'est pas exécutable par ce seul mécanisme.

### 11.2 Conséquences de sécurité

**Clés JSON dupliquées :** deux composants peuvent interpréter différemment une requête ayant des clés répétées. Le point d'entrée de sécurité doit rejeter les doublons à chaque niveau d'objet avant de calculer le digest des paramètres ou de construire le contexte d'invocation. Le parseur catalogue fournit déjà un modèle local de rejet explicite ; le CLI principal n'applique pas encore cette règle.

**Champs de premier niveau inconnus :** le CLI principal extrait `agent`, `action` et `input` sans rejeter explicitement toutes les clés supplémentaires. Le futur contrat doit définir une enveloppe exacte et rejeter les champs d'autorité inconnus ou réservés (`principal_id`, `operator_id`, `role`, `approved`, etc.). Même ignoré, un champ fourni par le client ne doit jamais influencer l'identité ni l'approbation.

**Initialisation et import de manifestes :** une requête ordinaire et le serveur catalogue peuvent déclencher le scan de l'inbox avant une décision d'autorisation sur la requête. Le scan ne charge ni n'exécute le code du manifeste, et les éléments externes restent NOT_BOUND ; il modifie néanmoins l'index persistant et peut changer le contenu présenté au catalogue/IPOS. Cette action doit être séparée du chemin de lecture ordinaire ou explicitement classée comme ingestion locale non privilégiée, avec limites et audit définis. Elle ne doit jamais créer de binding, de permission, de grant ou d'approbation.

### 11.3 Contrat proposé

1. Décoder une seule fois le message avec un parseur qui rejette les clés dupliquées de manière récursive.
2. Rejeter les champs racine inconnus ; définir les champs optionnels dans une version de protocole explicite.
3. Rejeter tout champ ressemblant à une identité ou une preuve d'approbation provenant du payload IA ; ne pas le recopier dans PrincipalContext ou OperatorContext.
4. Valider les paramètres selon un schéma fermé par route, puis canonicaliser la structure validée avant fingerprint.
5. Séparer l'initialisation lecture seule, la synchronisation des manifestes intégrés et l'import de l'inbox. Toute ingestion externe doit avoir un contrat et une politique distincts ; aucun scan implicite ne doit être confondu avec une invocation utilisateur.
6. Conserver la règle `NOT_BOUND` : un manifeste externe importé ne peut pas déclarer lui-même son propre invoker, sa confiance, sa politique minimale ou un grant.

### 11.4 Tests complémentaires proposés

| ID | Cas | Résultat requis |
| --- | --- | --- |
| AUTH-55 | Clés JSON dupliquées au niveau racine ou imbriqué | Requête rejetée avant dispatch ; compteur d'appels agent à zéro |
| AUTH-56 | Champs racine inconnus ou réservés (`principal_id`, `operator_id`, `approved`) | Rejet ou traitement explicitement non autoritaire ; le PrincipalContext OS reste inchangé et aucun droit n'est accordé |
| AUTH-57 | Démarrage du CLI/serveur catalogue déclenchant `scan_inbox()` avant la requête | Aucune ingestion implicite non documentée ; le chemin d'ingestion est explicite et ne crée ni binding ni grant |

Ces cas complètent AUTH-01 à AUTH-54. Ils n'ont pas été exécutés.

### 11.5 Précision sur le catalogue « lecture seule »

Les six actions du protocole `catalog_stdio` sont des actions de consultation. Toutefois, le chemin de démarrage actuel construit le Capability Index et lance son synchroniseur ainsi que le scan d'inbox avant de servir la première requête. Il est donc exact de dire que **les actions RPC catalogue sont en lecture seule**, mais inexact de présenter l'ensemble du démarrage du processus comme sans aucun effet de bord. La carte d'enforcement doit conserver cette distinction.

## 12. `OperatorContext` et preuve d'approbation humaine (D3 — ouvert)

### 12.1 Pourquoi un contrat distinct est nécessaire

Le principal demandeur V1 (D1/D2) identifie le compte OS qui exécute AutoBridge. Cela ne prouve pas qu'un humain vient d'approuver un grant. Une IA et l'interface d'administration peuvent tourner sous le même compte ; le SID/UID seul ne distingue donc pas l'action humaine de l'action d'un processus lancé sous ce compte.

Il faut distinguer au minimum :
- le `PrincipalContext` du demandeur, qui indique quel compte OS effectue la demande ;
- le `OperatorContext`, qui représente une session opérateur authentifiée par un canal de contrôle ;
- la `ApprovalRecord`, qui prouve l'approbation d'une demande exacte, pour une durée et un usage limités.

Le modèle exact d'interface et de preuve opérateur reste D3, non arbitré. Ce contrat est un garde-fou de conception, pas un choix d'interface.

### 12.2 Champs proposés — `OperatorContext`

| Champ | Type conceptuel | Autorité productrice | Règle |
| --- | --- | --- | --- |
| `schema_version` | version | code DARA | Obligatoire |
| `operator_context_id` | identifiant opaque | service de contrôle | Identifie une session d'approbation |
| `operator_subject_id` | identité opérateur | authentificateur du canal de contrôle | Liée à l'identité OS, mais ne se réduit pas à sa présence dans le processus |
| `authentication_method` | enum contrôlé | canal de contrôle | Preuve réellement obtenue ; pas un champ du payload |
| `authenticated_at` | timestamp UTC | canal de contrôle | Capture réelle |
| `expires_at` | timestamp UTC | politique opérateur | Session courte ; expiration explicite |
| `control_channel_ref` | référence opaque | broker/UI de contrôle | Canal distinct des entrées agent et non contrôlé par le texte IA |
| `presence_evidence_ref` | référence opaque | système d'authentification opérateur | Référence seulement ; jamais mot de passe, PIN ou secret en clair |

Le simple fait qu'un processus soit exécuté avec le même SID/UID que l'utilisateur n'est pas une preuve d'approbation. Il faut une action explicite obtenue par un canal de contrôle fiable, dont les propriétés anti-automatisation et la résistance au rejeu devront être documentées. Aucun mécanisme concret n'est choisi ici.

### 12.3 Champs proposés — `ApprovalRecord`

| Champ | Type conceptuel | Autorité productrice | Règle |
| --- | --- | --- | --- |
| `schema_version` | version | code DARA | Obligatoire |
| `approval_id` | identifiant opaque | service de contrôle | Unique et usage unique |
| `operator_context_id` | identifiant | OperatorContext | Session opérateur qui a confirmé |
| `decision` | enum | canal opérateur | APPROVE ou REJECT ; jamais un booléen libre fourni par l'IA |
| `request_digest` | digest canonique | Invocation Boundary | Lie route, paramètres, principal, permissions et scope exacts |
| `policy_revision` | révision | registre de politique | Révision qui a été présentée et examinée |
| `binding_snapshot_digest` | digest | BindingSnapshot | Cible technique précise présentée à l'opérateur |
| `expires_at` | timestamp UTC | service de contrôle | Approbation courte |
| `consumed_at` | timestamp | autorité transactionnelle | Consommation atomique ; une seule invocation |
| `state` | enum | autorité transactionnelle | APPROVED/REJECTED/CONSUMED/EXPIRED/REVOKED |

L'écran ou canal opérateur doit présenter les éléments compréhensibles que l'opérateur approuve : agent/action, capacité, permissions, scope réel, paramètres importants, implémentation et durée. Une phrase libre de l'IA (« l'utilisateur a approuvé ») n'est jamais suffisante.

### 12.4 Règles de refus

- Absence d'OperatorContext authentifié : aucune création, modification ou révocation de grant.
- Session opérateur expirée ou révoquée : refus.
- Approbation liée à un autre digest, route, scope, principal, binding ou policy revision : refus.
- Approbation déjà consommée : refus ; aucun rejeu.
- Approbation REJECTED : aucun ALLOW possible pour cette tentative.
- Si aucun canal opérateur fiable n'est disponible sur une plateforme, cette plateforme ne peut pas créer d'autorisation ponctuelle ou de grant persistant ; elle doit rester en lecture seule/public policy explicite.

### 12.5 Tests complémentaires proposés

| ID | Cas | Résultat requis |
| --- | --- | --- |
| AUTH-58 | Grant créé/révoqué depuis une action IA sans OperatorContext valide | Refus ; registre inchangé |
| AUTH-59 | Processus sous le même SID/UID envoie `operator_id` ou `approved=true` | Champs rejetés/non autoritaires ; aucune approbation humaine créée |
| AUTH-60 | Approbation rejouée ou réutilisée après mutation du digest, expiration ou changement de BindingSnapshot | Refus ; zéro appel adaptateur |

D3 reste ouvert : il faut arbitrer le canal d'approbation, son niveau de preuve, la durée de session et les opérations admin qu'il couvre. Ces exigences ne doivent pas être considérées comme une décision de technologie ni une preuve implémentée.


## 13. Récupération des outboxes Working au démarrage — AUTH-68

Le chemin `create_coordinator()` appelle `WorkingManager.recover_pending_events()` avant la lecture de la requête JSON dans le CLI normal. Cette opération peut republier des événements DES en attente et enregistrer les acquittements dans les fichiers Working. Elle est distincte de l'import de manifestes du Capability Index et doit être classifiée comme effet de bord persistant de bootstrap.

AUTH-68 doit vérifier le comportement avec une outbox en attente lorsque le CLI reçoit une requête invalide/non authentifiée, ainsi que les cas de corruption et d'échec de publication. La politique attendue (récupération automatique ou maintenance explicite) reste à arbitrer. Ce test ne doit pas confondre livraison d'événements avec dispatch ou reprise d'exécution.

Aucun test AUTH-68 n'a été exécuté.

## 14. Liaison normative entre BindingSnapshot, paramètres et dispatch

Cette section précise le contrat d'invocation ; elle ne prétend pas qu'il est implémenté dans le code actuel.

### 14.1 Snapshot de route et adaptateur

La résolution de la capacité doit produire une seule BindingSnapshot à partir des registres de confiance. Elle lie capability_id, agent/action exacts, révision et état du binding, version et digest de l'implémentation approuvée, ainsi que la référence de l'adaptateur résolu pour cette invocation. Le ticket référence le digest de cette snapshot.

Le commit revalide les révisions et le digest. Après commit, l'invoker utilise la référence de l'adaptateur issue de cette résolution ; il ne relance pas une recherche AgentRegistry ou Capability Index à partir des chaînes du payload. Si l'architecture ne peut conserver la référence, elle doit démontrer une revalidation atomique qui garantit exactement le même mapping. Une différence provoque un refus avant remise.

### 14.2 Snapshot canonique des paramètres

Une dataclass frozen ne rend pas immuables les dictionnaires/listes qu'elle contient. Le contrat exige une représentation canonique déterministe et immuable en profondeur, ou des octets canoniques dont le digest est engagé et que l'adaptateur consomme tels quels. Le fingerprint, le ticket et l'adaptateur doivent porter sur la même représentation. Aucune structure mutable partagée avec le demandeur ne doit pouvoir changer les paramètres après l'autorisation.

### 14.3 Transaction d'audit et de consommation

AuditReceipt est distinct du DES par sa finalité et son schéma, mais le reçu ALLOW faisant autorité doit être persisté dans la même transaction physique que la consommation du ticket et l'état INVOCATION_COMMITTED. Une projection vers un autre journal peut suivre le commit ; elle n'est pas la preuve qui autorise la remise à l'adaptateur.

### 14.4 Claim du dispatch

La transition INVOCATION_COMMITTED vers DISPATCH_CLAIMED doit être atomique et conditionnelle à l'état courant. Un seul processus peut gagner ce claim et effectuer l'unique tentative de remise. Après le claim, un crash ou une réponse ambiguë conduit à OUTCOME_UNKNOWN ; aucun redémarrage ne redispatche automatiquement. La garantie est au plus une tentative de dispatch, jamais exactement une fois pour un effet externe.

### 14.5 Limite de stabilité des fichiers

Le handle vérifié doit être celui consommé par l'adaptateur. Cette propriété ne prouve pas que le contenu reste immuable pendant la lecture si un autre processus peut modifier le même objet via un autre handle. La sémantique de lecture concurrente doit être spécifiée avant l'activation des scopes fichiers ; sinon, le scope concerné reste désactivé.

AUTH-69 à AUTH-74 complètent la matrice. Ils sont proposés et non exécutés.

## 15. Protocole transactionnel détaillé

Le document [AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md](AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md) est le développement opérationnel proposé des contrats InvocationTicket, BindingSnapshot et AuditReceipt. Il fixe les séquences T1 à T4, les conditions d'écriture, la distinction entre le commit ALLOW et le claim de dispatch, les cas de crash et les erreurs de stockage.

Les identifiants AUTH-75 à AUTH-100 sont réservés aux tests de ce protocole. Ils sont proposés, non exécutés. Le document autonome ne remplace pas les contrats d'objets de ce fichier ; il précise comment ils doivent coopérer dans une autorité transactionnelle.

Aucune implémentation, technologie de stockage ou décision D3–D14 n'est adoptée par ce renvoi. 0.9B reste bloqué.

 
## 16. Raccordement des contrats aux chemins réels — audit G1

Le rapport G1 est intégré dans la section 24 de [AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md](AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md). Il révèle des écarts de mise en œuvre qui doivent être traités avant 0.9B :
- la route agent/action choisie par le payload est indépendante du `runtime_binding` stocké dans CapabilityIndex ;
- les routes de lecture Working peuvent livrer l'outbox et écrire le fichier Working ; `get_schedule` peut recalculer et persister le planning ;
- IPOS reçoit un objet WorkingManager complet, sans délégation vérifiée à la frontière de création ;
- AAVP contrôle les chemins séparément du handle ouvert et son contrôle `unchanged_during_read` ne prouve pas la stabilité annoncée ;
- les manifestes externes ne partagent pas le parseur JSON strict du catalogue, et leur contrôle de taille est séparé de l'ouverture ;
- les stockages Capability Index, Working et DES ne disposent pas encore d'une sérialisation inter-processus commune.

### 16.1 Tests canoniques supplémentaires

Les identifiants AUTH-75 à AUTH-100 sont déjà utilisés par le protocole transactionnel. Les cas G1 AUTH-75 à AUTH-84 ont été renumérotés AUTH-101 à AUTH-110, et le cas junction Windows AUTH-111. La correspondance exacte est conservée dans la section 24.10 du protocole.

Les nouveaux tests sont proposés, non exécutés. Le critère de refus reste un résultat DENY **et** zéro remise réelle à l'adaptateur. Pour les lectures Working, les tests doivent comparer les fichiers JSON, révisions et journaux DES avant/après. Pour les tests de concurrence, utiliser de vrais processus distincts.
