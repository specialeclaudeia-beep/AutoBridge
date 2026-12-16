# DARA 0.9A — évaluation du stockage transactionnel

**Statut :** étude comparative et recommandation provisoire ; aucune technologie n'est acceptée par l'utilisateur ni implémentée.  
**Branche :** `DARA-AUTHORIZATION-DESIGN`.  
**Base examinée :** `DARA-INTEGRATION-TEST-2026-12`, commit `6484ca5f4c0ec7cee84b2678e63690de9afbda17`.  
**Dépendances :** décisions D9, D10, D11 et D12 ; contrat de la section 21 de `AUTHORIZATION-MANAGER-DESIGN.md`.

Ce document traite une question limitée : comment rendre atomiques la révocation, la consommation d'un ticket, le reçu ALLOW et le passage à `INVOCATION_COMMITTED`, tout en permettant au CLI d'être lancé par plusieurs clients/processus. Il ne valide pas encore l'architecture complète de DPG.

## 1. Le vrai problème à résoudre

Le chemin CLI normal actuel est process-per-request : un processus lit une requête JSON, la traite, écrit une réponse et se termine. Plusieurs clients peuvent donc démarrer plusieurs processus concurrents.

La propriété recherchée n'est pas nécessairement « un seul processus DARA vivant ». Elle peut être :

> Plusieurs processus peuvent exister en même temps, mais toutes les mutations de sécurité sont sérialisées par une autorité transactionnelle commune ; une seule transaction peut consommer un ticket donné.

Il faut distinguer :

- **singleton à vie :** un seul processus broker possède le répertoire pendant toute son existence ;
- **verrou exclusif par transaction :** plusieurs processus peuvent vivre, mais leurs transactions d'écriture sur l'état protégé sont sérialisées ;
- **verrou applicatif local :** un `threading.RLock` protège une instance Python uniquement ; il ne synchronise pas plusieurs processus indépendants.

Le modèle actuel du Capability Index utilise un `RLock` et une sauvegarde JSON atomique par fichier. Cela ne démontre pas à lui seul une transaction inter-processus qui englobe plusieurs objets de sécurité.

## 2. Comparaison des options

### 2.1 JSON + fichiers atomiques + verrou OS

**Atouts :**
- proche des mécanismes déjà utilisés dans le Capability Index et Working ;
- données simples à inspecter ;
- pas de moteur de base de données supplémentaire.

**Limites :**
- une opération qui modifie grants, ticket, invocation et reçu d'audit ne peut pas être atomique si ces éléments vivent dans plusieurs fichiers indépendants, sauf à concevoir un journal transactionnel/récupération complet ;
- chaque accès en écriture et chaque commande administrative doivent prendre exactement le même verrou OS ;
- le protocole de crash/récupération devient un moteur transactionnel maison à spécifier et tester ;
- un simple `os.replace`, un `RLock` ou un fichier de lock n'apporte pas de lui-même les garanties de toutes les étapes.

**Conclusion :** possible, mais le coût de prouver les invariants de la section 21 risque d'être supérieur à celui d'adopter une autorité transactionnelle déjà éprouvée.

### 2.2 SQLite local en mode WAL — candidat principal à évaluer

La documentation SQLite indique que WAL permet aux lecteurs et à un écrivain de progresser concurremment, mais qu'il n'y a qu'un écrivain à la fois. Tous les processus doivent être sur le même hôte ; WAL ne fonctionne pas sur un système de fichiers réseau, car ses processus partagent un index WAL en mémoire partagée.

Avec `synchronous=FULL` en mode WAL, SQLite synchronise le WAL à chaque commit ; sa documentation décrit ce réglage comme ACID en mode WAL et indique que la synchronisation supplémentaire aide à rendre les commits durables après perte d'alimentation. Avec `synchronous=NORMAL`, un commit WAL peut être perdu après une panne système ou une coupure d'alimentation, même si la base reste cohérente.

Sources officielles :
- [SQLite — Write-Ahead Logging](https://www.sqlite.org/wal.html)
- [SQLite — PRAGMA synchronous](https://www.sqlite.org/pragma.html#pragmasynchronous)
- [SQLite — File Locking and Concurrency](https://www.sqlite.org/lockingv3.html)

**Atouts pour DARA :**
- transactions ACID dans une base locale ;
- plusieurs processus peuvent ouvrir la même base sur le même hôte ;
- un seul écrivain à la fois, avec arbitrage/attente par SQLite ;
- grants, tickets, invocations, reçus d'audit et outbox DES peuvent être stockés dans la même base et changés dans une transaction ;
- les processus CLI courts n'ont pas besoin de partager un singleton permanent si tous utilisent le même fichier SQLite et les mêmes règles transactionnelles.

**Limites qui restent à résoudre :**
- WAL est limité au même hôte et ne convient pas à un partage réseau ; les dossiers synchronisés/cloud doivent également être exclus tant qu'ils ne sont pas explicitement validés ;
- une seule transaction d'écriture à la fois peut produire `SQLITE_BUSY` ; un délai d'attente borné doit se terminer par un refus, jamais par un fallback sans contrôle ;
- tous les accès de sécurité doivent utiliser la même base et les mêmes transactions. Séparer grants, tickets et audit en plusieurs fichiers/base n'assure pas l'atomicité globale ;
- la base, ses fichiers WAL/SHM et les sauvegardes forment un état cohérent. Copier uniquement le fichier principal pendant que la base est ouverte peut omettre des transactions conservées dans le WAL ;
- `synchronous=FULL` ne résout pas la restauration volontaire ou accidentelle d'une ancienne sauvegarde authentique ;
- SQLite ne capture pas ni ne conserve un handle de fichier OS ; le handle reste dans le processus qui a vérifié la ressource ;
- l'intégrité de la base n'authentifie pas l'identité opérateur, ne crée pas un canal de confirmation humaine et ne protège pas contre un processus hostile sous le même compte OS.

### 2.3 Broker local résident + stockage transactionnel

Un broker local (service/processus résident) pourrait être l'unique propriétaire du stockage. Les clients passeraient par un transport IPC authentifié, et le broker sérialiserait les opérations.

**Atouts :**
- point de contrôle unique pour toutes les entrées ;
- évite d'exposer directement les fichiers de base à chaque client ;
- permet d'intégrer l'authentification pair par connexion.

**Limites :**
- nouveau composant de cycle de vie, installation, redémarrage, mise à jour et supervision ;
- le broker doit authentifier chaque client et ne peut pas prendre son propre compte privilégié comme identité universelle ;
- une panne du broker bloque tous les clients ;
- le stockage transactionnel reste nécessaire ; un broker qui écrit plusieurs fichiers sans transaction ne résout pas le problème.

**Conclusion :** possibilité architecturale plus large, pas nécessairement le chemin minimal pour la première version process-per-request.

## 3. Proposition de transaction si SQLite est retenu

**Ceci est une proposition conditionnelle, pas une décision technologique.**

Toutes les données de sécurité qui doivent changer ensemble devraient se trouver dans une seule base locale, par exemple `authorization.db` :

- `principals` et métadonnées d'authentification (sans secrets en clair) ;
- `grants` et révocations ;
- `policy_revisions` ou références de politiques approuvées ;
- `invocation_tickets` et état de consommation ;
- `invocations` et machine d'état ;
- `audit_receipts` ;
- `outbox_events` pour projeter les événements vers DES ;
- `schema_migrations` et révisions de stockage.

Les tables et leurs contraintes exactes restent à concevoir. La transaction finale de la section 21 pourrait suivre ce modèle :

1. ouvrir la connexion avec les paramètres de sécurité exigés et vérifier le mode de journal et de synchronisation réellement actifs ;
2. démarrer une transaction d'écriture immédiate (par exemple `BEGIN IMMEDIATE`) afin d'obtenir le droit d'écriture avant de relire les états déterminants ;
3. relire dans cette transaction le grant courant, sa révocation/expiration, les révisions de politique, le ticket non consommé et l'état d'invocation ;
4. vérifier que le digest des paramètres réellement transmis, le scope et la BindingSnapshot correspondent toujours à la demande ;
5. consommer le ticket avec une condition atomique (état encore AVAILABLE) ;
6. insérer le reçu ALLOW et le passage à `INVOCATION_COMMITTED`, avec le même `invocation_id` ;
7. ajouter l'événement de projection dans l'outbox transactionnelle ;
8. commit ; en cas d'erreur, `SQLITE_BUSY`, `SQLITE_IOERR`, disque plein ou corruption, aucun dispatch n'a lieu ;
9. uniquement après commit durable, remettre l'appel à l'adaptateur exact avec les paramètres gelés et les handles vérifiés.

La révocation doit utiliser la même base et la même classe de transaction. L'ordre d'acquisition du writer lock et le commit déterminent le gagnant de la course :
- révocation commit en premier : l'invocation voit le grant révoqué et est refusée ;
- invocation commit en premier : cette invocation unique est engagée, les suivantes seront refusées après la révocation.

**Attention :** la BindingSnapshot et le Capability Index peuvent aujourd'hui vivre hors de cette base. Une transaction SQLite ne rend pas atomiques des données extérieures. Il faudra soit déplacer les références de confiance nécessaires dans l'autorité transactionnelle, soit disposer d'un protocole de révision/verrouillage coordonné qui détecte toute modification avant le commit. Il ne faut pas prétendre que le digest seul empêche un changement concurrent de binding.

Le handle natif vérifié ne peut pas être sérialisé utilement comme ticket durable. Il reste détenu dans le processus courant. Si ce processus tombe après le commit, le handle disparaît et l'invocation est `OUTCOME_UNKNOWN` ; le ticket reste consommé et ne doit pas être rejoué.

## 4. Conséquence pour D11 — concurrence

Une base SQLite locale en WAL permet d'envisager :
- plusieurs processus CLI actifs ;
- plusieurs lecteurs simultanés ;
- un seul écrivain à la fois par base ;
- sérialisation des transactions d'écriture entre processus sur le même hôte.

Il faut définir et tester :
- un délai d'attente d'écriture borné ;
- le comportement exact sur `SQLITE_BUSY` / `SQLITE_LOCKED` ;
- absence de mode dégradé vers JSON ou mémoire ;
- l'ensemble des connexions et processus qui peuvent toucher la base ;
- les migrations de schéma sous concurrence ;
- les opérations admin, maintenance et récupération dans la même autorité transactionnelle.

Cette approche n'impose pas nécessairement qu'un seul processus vive en permanence. Elle impose que toutes les écritures de sécurité passent par la même base et soient engagées sous son contrôle transactionnel.

## 5. Conséquence pour D12 — stockage

Si WAL est retenu, la portée V1 devrait être limitée au stockage local de l'hôte. Refuser les répertoires réseau, montages partagés et répertoires synchronisés tant que les garanties du système de fichiers et du service de synchronisation ne sont pas évaluées.

Les sauvegardes et restaurations doivent utiliser une méthode qui respecte l'état cohérent SQLite. Une copie manuelle du seul fichier principal pendant que la base fonctionne n'est pas une procédure de sauvegarde valable en mode WAL.

## 6. Conséquence pour D9 — anti-rollback

SQLite garantit l'intégrité transactionnelle de son état courant dans son modèle de panne ; il ne prouve pas qu'on n'a pas restauré une ancienne copie valide de la base.

Un mécanisme de checkpoint monotone protégé indépendamment reste nécessaire si DARA veut affirmer qu'une révocation ne peut pas être annulée par la restauration d'une sauvegarde précédente. La technologie et la racine de confiance de ce checkpoint ne sont pas choisies dans ce document.

Tant que cet anti-rollback n'est pas démontré, la conception doit limiter explicitement les garanties sur la révocation après restauration. Elle ne doit pas présenter une simple signature/MAC de la base comme une protection contre le rollback.

## 7. Plan de tests natifs requis

Les tests suivants sont des critères supplémentaires ; aucun n'a été exécuté.

| ID | Test | Résultat requis |
| --- | --- | --- |
| AUTH-61 | Plusieurs processus CLI ouvrent la même base locale en lecture/écriture | Aucun état corrompu ; une seule transaction d'écriture active à la fois |
| AUTH-62 | Révocation et commit d'invocation concurrents depuis deux processus | Résultat déterminé par l'ordre durable des commits ; aucune décision obsolète |
| AUTH-63 | Writer lock indisponible jusqu'au délai maximal | Refus fermé ; aucun appel adaptateur ; aucun fallback |
| AUTH-64 | Crash injecté avant commit, pendant commit et juste après commit | Reprise cohérente ; ticket non consommé avant commit ou définitivement consommé après commit ; jamais de rejeu |
| AUTH-65 | Restauration d'une sauvegarde valide plus ancienne que la dernière révocation | Anti-rollback détecte la restauration ou les invocations protégées restent désactivées |
| AUTH-66 | WAL/SHM manquant, base copiée de manière incohérente, SQLITE_IOERR ou disque plein | Erreur explicite et fail-closed ; aucun reçu ALLOW faussement durable |
| AUTH-67 | Même suite sur les versions Windows/Linux et systèmes de fichiers retenus | Comportement des verrous, commits, crashs et récupérations conforme sur chaque plateforme supportée |

Les tests doivent utiliser de vrais processus distincts, pas seulement des threads, et injecter des arrêts à chaque frontière de commit/dispatch. Ils doivent compter les appels de l'adaptateur et démontrer zéro appel pour tout résultat refusé ou indéterminé.

## 8. Recommandation provisoire

**Option à étudier en premier :** SQLite local en WAL, une seule base pour tous les états de sécurité engagés ensemble, transactions d'écriture immédiates, `synchronous=FULL`, délai d'attente borné et refus fermé si l'accès transactionnel échoue.

Pourquoi : cette option semble mieux correspondre au CLI process-per-request que la création d'un singleton résident uniquement pour sérialiser des JSON. SQLite fournit déjà le verrouillage inter-processus et une transaction unique pour ticket/grant/reçu/invocation.

Pourquoi ce n'est pas encore une décision :
- les comportements doivent être validés sur les OS et systèmes de fichiers ciblés ;
- il reste à décider l'anti-rollback ;
- il faut résoudre la cohérence entre Capability Index/binding et base d'autorisation ;
- il faut prouver les injections de crash et les sauvegardes/restaurations ;
- l'autre GPT doit examiner les hypothèses et contester cette recommandation.

## 9. Décisions utilisateur non prises

- D9 : racine de confiance et mécanisme anti-rollback.
- D10 : contrat de reprise après panne et garantie revendiquée.
- D11 : plusieurs processus avec transactions d'écriture sérialisées, ou broker singleton.
- D12 : stockage local uniquement et exclusion des dossiers réseau/synchronisés.

Aucune de ces décisions n'est prise par ce document.

**Statut : 0.9B BLOQUÉ.** Étude et proposition seulement ; aucun code ni test runtime modifié ou exécuté.

## 10. Réconciliation de la troisième revue indépendante

### 10.1 Audit distinct logiquement, même transaction physiquement

L'Authorization Audit Store doit rester distinct du DES sur le plan logique : finalité, schéma, accès et autorité de preuve propres aux décisions de sécurité. Cette séparation ne doit pas créer un deuxième commit physique pour le reçu ALLOW. Si SQLite est retenu, les tables grants/révocations, tickets, invocations, reçus d'audit et outbox de projection DES doivent appartenir à la même base et être modifiées dans la transaction de sécurité correspondante.

Un fichier audit séparé, même écrit immédiatement après, ne satisfait pas l'atomicité ticket + reçu + INVOCATION_COMMITTED. L'outbox ne rend pas atomiques des écritures déjà séparées ; elle sert uniquement à publier une projection après un commit autoritaire.

### 10.2 D11 — clarifier la propriété recherchée

Le modèle privilégié à évaluer pour le CLI actuel est : plusieurs processus CLI peuvent vivre, mais un seul écrivain transactionnel agit à la fois sur la base locale commune. Chaque transaction prend le verrou d'écriture, relit les états déterminants sous ce verrou, applique les changements conditionnels et commit. Il ne faut jamais charger un état en mémoire avant le verrou puis le réécrire comme s'il était encore actuel.

Le broker résident reste une alternative valide si l'on souhaite que lui seul possède le stockage, mais il ajoute une couche de cycle de vie et exige l'authentification de chaque connexion IPC. Le verrou singleton à vie directement dans chaque CLI n'est pas le même modèle et bloquerait les lancements simultanés.

Cette préférence pour l'étude de SQLite local WAL reste une recommandation technique, pas une décision D11 acceptée par l'utilisateur. Il faut encore tester les vrais processus concurrents, les erreurs SQLITE_BUSY/IOERR, les arrêts brutaux et les plateformes/systèmes de fichiers retenus.

### 10.3 Claim du dispatch hors de la transaction d'autorisation

La transaction qui engage INVOCATION_COMMITTED ne doit pas être confondue avec la remise effective à l'adaptateur. Une seconde transition conditionnelle atomique INVOCATION_COMMITTED vers DISPATCH_CLAIMED doit permettre à un seul processus de gagner le droit d'effectuer une tentative de remise. Après ce claim, tout crash ou résultat ambigu devient OUTCOME_UNKNOWN et ne doit pas être redispatché automatiquement.

Le stockage ne garantit pas l'effet externe exactement une fois. Il garantit au plus une tentative de dispatch si l'état DISPATCH_CLAIMED est durable et consommé de manière conditionnelle. Un crash peut donc brûler une autorisation sans effet visible ; cette conséquence doit être explicitement acceptée dans D10.

### 10.4 État

Cette section aligne l'étude de stockage sur les clarifications documentaires du rapport tiers. Elle ne choisit pas SQLite, ne ferme pas D9–D12 et n'autorise pas 0.9B.

## 11. Protocole transactionnel complet

Le document [AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md](AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md) développe la proposition de la section 3 en quatre étapes distinctes : réservation, commit final d'autorisation, claim de dispatch, persistance du résultat.

Il précise notamment que l'Authorization Audit Store est distinct du DES logiquement, mais que le reçu ALLOW faisant autorité doit partager la transaction physique avec le ticket consommé et INVOCATION_COMMITTED. Il distingue le singleton résident du writer lock transactionnel, traite le binding extérieur au stockage et définit le comportement conservateur après crash.

La matrice AUTH-75 à AUTH-100 complète les tests de stockage et de transaction existants. Aucun de ces tests n'est déclaré exécuté. SQLite local WAL reste une option à évaluer, pas un choix accepté ; D9 à D12 demeurent ouverts.

 
## 12. Stockages auxiliaires et cohérence inter-processus révélés par G1

Le choix d'une autorité transactionnelle pour le DPG ne rend pas transactionnels les autres stockages existants. La base de code de référence conserve trois domaines persistants séparés : Capability Index JSON, Workings JSON individuels et journal DES JSONL. Chacun utilise un `threading.RLock` local à son instance Python.

### 12.1 Capability Index

Chaque processus peut charger son propre état d'index en mémoire puis réécrire le fichier complet. Le verrou `RLock` ne sérialise pas deux processus. Une mise à jour concurrente peut être perdue par le dernier remplacement. La future autorité doit contenir les bindings réellement approuvés et leurs révisions ; le Capability Index peut demeurer un catalogue descriptif, mais son JSON ne doit pas être la racine d'autorité pour la sélection d'un adaptateur.

### 12.2 Working

Les opérations de Working suivent un cycle lecture/modification/remplacement de fichier avec verrou local. Deux processus peuvent charger des versions divergentes d'un même Working. Le protocole d'autorisation ne couvre pas la mutation métier Working simplement parce qu'il a consommé un ticket. Si les Workings restent en JSON, leur cycle lecture-modification-écriture doit acquérir un verrou inter-processus commun avant la relecture et la sauvegarde, avec détection de révision ; sinon il faut envisager leur déplacement vers une autorité de stockage commune.

Les routes qui semblent consultatives peuvent également écrire : get_working/list_workings/get_schedule appellent la livraison d'outbox et sauvegardent l'acquittement ; get_schedule peut en outre mettre à jour le planning persisté. Les fonctions de lecture pures doivent être séparées des opérations de réconciliation/maintenance. Cette séparation est nécessaire quelle que soit la technologie de stockage retenue.

### 12.3 DES

Le DES append son journal après avoir chargé les événements et calculé `sequence = len(events) + 1`, sous un RLock local. Le test de concurrence existant utilise des threads ; il ne démontre pas l'unicité de séquence entre processus. Deux processus peuvent calculer la même prochaine séquence avant leurs append.

Si DES reste une projection externe, son writer doit avoir une sérialisation inter-processus réelle ou être remplacé/adossé à une table d'événements transactionnelle. L'idempotence `event_id` actuelle protège un scénario répétitif dans une instance, mais ne suffit pas à rendre atomiques les vérifications et append entre plusieurs processus. Les champs `source` et `payload` reçus de l'outbox restent des données, pas une authentification de producteur.

### 12.4 Maintenance et limites de l'autorité SQLite

Le bootstrap importe/synchronise les manifestes et récupère les outboxes avant la lecture JSON. Les commandes admin modifient l'index en dehors de Coordinator. Tous ces chemins doivent être classifiés et coordonnés ; ils ne sont pas protégés par une transaction SQLite du DPG s'ils continuent à écrire des fichiers indépendants.

Deux architectures cohérentes restent possibles : déplacer dans la même autorité transactionnelle toute donnée qui détermine une décision de sécurité, et maintenir les autres données métier/projection avec leurs propres transactions/verrous correctement bornés ; ou mettre en place un protocole coordonné inter-stores avec révisions, verrous communs, récupération et refus fail-closed. Un simple digest du Capability Index extérieur ne rend pas les commits atomiques.

Les mutations Working et DES ne doivent pas nécessairement être fusionnées dans la base DPG si elles ne constituent pas la preuve d'autorisation. Mais leur concurrence et leurs effets doivent rester corrects indépendamment, et aucun événement DES ne peut devenir une preuve ALLOW.

### 12.5 Tests de stockage ajoutés

Les cas AUTH-108 et AUTH-109 du protocole sont requis pour la concurrence Working/DES et les effets de bootstrap. AUTH-105 couvre le lien entre binding approuvé et transaction. Ils sont proposés, non exécutés. D11/D12 restent ouverts.
