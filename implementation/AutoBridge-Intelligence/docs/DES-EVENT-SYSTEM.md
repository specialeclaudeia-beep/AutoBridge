# DARA Event System (DES) — fondation 0.1.0

## Objectif

DES fournit un journal d'événements persistant, ordonné par Working, et un mécanisme de notification local aux composants abonnés. Le premier raccordement au Working Manager utilise une outbox durable ; il ne crée toujours aucun moteur d'exécution.

## Contrat

Chaque événement utilise `DARA_EVENT_1.0` et contient :

- `event_id` : identifiant stable, unique dans le journal du Working ;
- `sequence` : numéro croissant, attribué à la persistance ;
- `occurred_at` : horodatage UTC de l'ajout au journal ;
- `working_id` : Working concerné ;
- `event_type` : nom normalisé, par exemple `working.created` ;
- `source` : composant émetteur ;
- `payload` : objet JSON limité à 64 Kio.

Les événements sont écrits dans un fichier JSON Lines distinct par Working. Le journal est append-only via cette API : aucune action de modification ou de suppression n'est exposée. La lecture prend en charge un curseur `after_sequence` et une limite bornée.

## Publication idempotente

- `publish()` conserve son comportement strict : un identifiant déjà utilisé dans le journal du Working est rejeté.
- `publish_idempotent()` est destiné aux reprises de l'outbox. Si le même `event_id` existe avec le même Working, le même type, la même source et le même payload, DES retourne l'événement existant sans réécriture et sans seconde notification.
- Si le même identifiant réapparaît avec un contenu différent, DES retourne une erreur ; le conflit n'est jamais masqué.
- Lors d'une reprise idempotente, un suffixe terminal sans séparateur `\\n` est traité comme une écriture JSONL incomplète et retiré avant le rejeu. Une ligne terminée mais invalide reste une corruption et déclenche une erreur.
- L'idempotence s'applique à un journal de Working. Les séquences sont indépendantes entre Workings.

## Notifications

Un consommateur local peut s'abonner à tous les événements ou à un type précis. Les notifications ont lieu après l'écriture durable du journal. Une erreur de callback est rapportée dans `delivery_errors` et ne retire pas l'événement déjà persisté. Les abonnements sont en mémoire et disparaissent à l'arrêt du processus.

Le journal est la source durable de vérité. Les callbacks sont des notifications en mémoire, pas une livraison transactionnelle à un consommateur : un consommateur qui doit garantir sa propre reprise doit lire le journal avec son curseur. Une répétition idempotente ne déclenche pas une nouvelle notification.

## Intégration avec Working Manager

Le Working Manager conserve une liste `event_outbox` dans le même enregistrement JSON que l'état du Working.

1. Il prépare le nouvel état, incrémente sa révision et ajoute l'événement à l'outbox.
2. Il sauvegarde l'ensemble en une seule écriture atomique du fichier Working.
3. Il transmet ensuite l'événement à `publish_idempotent()`.
4. Après confirmation que le journal DES contient l'événement, il retire l'entrée de l'outbox et sauvegarde l'accusé.
5. Si la publication échoue, l'entrée reste en attente. Si le journal a été écrit mais que l'accusé Working n'a pas été sauvegardé, la reprise retrouve le même événement et ne le duplique pas.

Le premier périmètre couvre `working.created`, `working.paused`, `working.resumed`, `working.cancelled` et `working.schedule.updated` lorsqu'une actualisation de planification est effectivement persistée. Le bootstrap rejoue les outboxes en attente au démarrage ; les opérations de consultation et de gestion réessaient également les entrées en attente.

Les callbacks en échec ne gardent pas l'outbox bloquée une fois l'événement durablement journalisé : le consommateur doit traiter `delivery_errors` et, pour une garantie durable, relire le journal.

## Sécurité et limites

- Le chemin du journal est dérivé uniquement d'un identifiant `WORK-` validé.
- Les charges utiles doivent être JSON standard et respecter la limite de taille. Les événements Working n'embarquent pas la requête originale, les chemins locaux ou le contenu complet de l'analyse.
- Le journal détecte les lignes incomplètes, les séquences incohérentes et les identifiants dupliqués.
- La synchronisation est assurée entre threads d'une même instance. La coordination multi-processus n'est pas implémentée ; le premier raccordement suppose un processus DARA actif à la fois.
- L'outbox et l'état métier sont atomiques dans le fichier Working. Le journal DES est un autre fichier : il n'existe pas de transaction physique unique entre les deux fichiers. La reprise + idempotence ferment la fenêtre de duplication/perte au niveau applicatif, sous l'hypothèse d'un stockage local fiable.
- DES n'accorde aucune permission, ne lance aucun composant et ne modifie pas les tâches pour les exécuter. `execution_enabled` et `execution_started` restent faux.
- Les événements de début/résultat/échec d'exécution, les barrières AAVP actives, DPG et DEM restent hors périmètre.

## Tests

`tests/test_event_system.py` couvre la persistance, le séquencement, les curseurs, les abonnements, les callbacks défaillants, l'unicité, la validation des entrées, les limites, les publications concurrentes dans un processus et les répétitions idempotentes.
