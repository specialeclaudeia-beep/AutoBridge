# DARA Event System (DES) — fondation 0.1.0

## Objectif

DES fournit un journal d'événements persistant, ordonné par Working, et un mécanisme de notification local aux composants abonnés. Il prépare la progression événementielle des Workings sans introduire de moteur d'exécution.

## Contrat initial

Chaque événement utilise `DARA_EVENT_1.0` et contient :

- `event_id` : identifiant unique dans le journal du Working ;
- `sequence` : numéro croissant, attribué à la persistance ;
- `occurred_at` : horodatage UTC ;
- `working_id` : Working concerné ;
- `event_type` : nom normalisé, par exemple `working.created` ;
- `source` : composant émetteur ;
- `payload` : objet JSON limité à 64 Kio.

Les événements sont écrits dans un fichier JSON Lines distinct par Working. Le journal est append-only via cette API : aucune action de modification ou de suppression n'est exposée. La lecture prend en charge un curseur `after_sequence` et une limite bornée.

## Notifications

Un consommateur local peut s'abonner à tous les événements ou à un type précis. Les notifications ont lieu après l'écriture durable du journal. Une erreur de callback est rapportée dans `delivery_errors` et ne retire pas l'événement déjà persisté. Les abonnements sont en mémoire et disparaissent à l'arrêt du processus.

## Sécurité et limites

- Le chemin du journal est dérivé uniquement d'un identifiant `WORK-` validé.
- Les charges utiles doivent être JSON standard et respecter la limite de taille.
- Le journal détecte les lignes incomplètes, les séquences incohérentes et les identifiants dupliqués.
- La synchronisation est assurée entre threads d'une même instance. La coordination multi-processus n'est pas encore implémentée.
- DES n'accorde aucune permission, ne lance aucun composant, ne change pas l'état d'un Working et ne constitue pas encore une source transactionnelle de vérité.
- Les transitions Working seront raccordées après conception d'un mécanisme outbox/transaction garantissant la cohérence entre l'état métier et le journal.

## Tests

La suite `tests/test_event_system.py` couvre la persistance, le séquencement, les curseurs, les abonnements, les callbacks défaillants, l'unicité, la validation des entrées, les limites et les publications concurrentes dans un processus.
