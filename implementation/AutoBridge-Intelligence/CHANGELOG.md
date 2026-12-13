# Changelog

## 0.8.0 — AAVP Result Contract Verifier

- Ajout de `aavp.contract.validate`, un AAVP qui contrôle la structure et les types d'un résultat à partir du contrat de sortie enregistré dans le Capability Index.
- Le schéma n'est jamais fourni par l'appelant ; il provient du registre local validé.
- Ajout d'une résolution des contrats de sortie par identifiant de capacité.
- Liaison locale de confiance du nouvel AAVP et publication dans le Capability Index.
- Le plan `files.search` résout désormais sa vérification bloquante `aavp.contract.validate`.
- Validation bornée à 32 niveaux, 10 000 valeurs inspectées et 100 erreurs rapportées ; les mots-clés de schéma non pris en charge donnent `INCONCLUSIVE`.
- Aucune exécution automatique de tâche n'est ajoutée ; le Working reste en planification/revue.

## 0.7.0 — Working Manager

- Ajout du gestionnaire Working avec un espace persistant par requête.
- Ajout de `ipos.create_working` pour transformer une analyse/plan IPOS en Working.
- Ajout de l'agent `working` pour lister, consulter, ordonnancer, mettre en pause, reprendre et annuler des Workings.
- Validation du graphe : tâches uniques, dépendances valides, acyclicité, priorités et tâches AAVP.
- Calcul des vagues de dépendances et des candidats parallèles.
- Actualisation des capacités auprès du Capability Index.
- Conservation stricte du mode planification : aucune exécution et aucune permission ne sont déclenchées.
- Ajout de tests de persistance, isolation, dépendances, parallélisme, AAVP et API.

## Intégration DES / Working — premier incrément (branche de développement)

- Injection du DES dans le Working Manager depuis le bootstrap.
- Ajout d'une outbox persistante dans le fichier JSON du Working, sauvegardée atomiquement avec chaque transition.
- Ajout d'une publication DES idempotente par `event_id`, avec rejet d'un identifiant réutilisé pour un contenu différent.
- Émission des événements de création, pause, reprise, annulation et actualisation persistée du planning.
- Rejeu des outboxes en attente au démarrage et lors des opérations ultérieures ; reprise sûre après interruption avant publication ou après écriture DES mais avant acquittement.
- Ajout de tests de rejeu, absence de doublons et récupération au démarrage.
- Aucun dispatch, aucune exécution de tâche et aucune permission nouvelle.

## DES 0.1.0 — fondation initiale

- Ajout d'un journal d'événements JSONL append-only, ordonné par Working.
- Ajout des abonnements locaux avec filtrage par type et rapport des erreurs de callback.
- Ajout de validations de format, limites de charge utile, détection des séquences incohérentes et tests de concurrence intra-processus.
- La publication durable et la lecture du journal sont séparées des notifications en mémoire ; un consommateur durable doit utiliser le curseur du journal.
