# Working Manager — protocole 0.7

## Rôle

Un `Working` est un espace de travail persistant associé à une requête et à un plan IPOS. Il conserve son propre contexte, sa copie de plan, ses tâches, leur graphe de dépendances, les candidats parallèles et son état. Plusieurs Workings peuvent coexister sans partager leur contexte.

Le Working Manager est une infrastructure de coordination, pas un AAAP, un PASA, un AAVP ou un AI Agent. Il n'est pas inscrit comme composant dans le Capability Index. Il conserve la requête et l'analyse originales, une photographie du plan IPOS (`plan_snapshot`) et une copie de travail des tâches.

## Création

Une IA externe ne peut pas soumettre librement un graphe arbitraire au gestionnaire. La création passe par `ipos.create_working` : IPOS analyse la requête, construit le plan avec le Capability Index, puis remet ce plan au Working Manager.

Chaque plan est vérifié avant stockage : protocole, types de tâches, identifiants uniques, activations, priorités, dépendances existantes, références AAVP et absence de cycle. Les plans déjà exécutés sont refusés.

Chaque Working est stocké dans un fichier JSON distinct sous `%LOCALAPPDATA%/AutoBridge-Intelligence/workings/` sur Windows (ou le répertoire de données utilisateur sur les autres systèmes). L'écriture est atomique via fichier temporaire et remplacement.

## États

- `WAITING_FOR_INPUT` : l'analyse IPOS contient une information requise.
- `WAITING_FOR_CAPABILITIES` : au moins une tâche ne possède pas de composant prêt dans le Capability Index.
- `READY_FOR_REVIEW` : les composants du plan sont résolus et le plan peut être examiné.
- `PAUSED` : Working suspendu.
- `CANCELLED` : Working annulé.

Les états futurs `RUNNING`, `COMPLETED` et `FAILED` sont réservés au futur moteur d'exécution et à son protocole de réception de résultats ; cette version ne les attribue pas.

## Ordonnancement

Le graphe est traité par tri topologique. Chaque vague contient les tâches dont les dépendances sont dans des vagues antérieures ; les tâches d'une même vague sont indépendantes les unes des autres du point de vue du graphe et constituent des candidates au parallélisme.

Le planificateur actualise la résolution de chaque activation à partir du Capability Index. Il expose les tâches actuellement disponibles, les tâches bloquées et la raison du blocage. Une tâche non résolue, un composant non prêt ou une information manquante ne devient jamais candidate.

Les tâches de vérification AAVP restent des tâches explicites. Une vérification doit référencer sa tâche cible et dépendre de celle-ci. Une tâche qui dépend d'une vérification bloquante est placée dans une vague ultérieure.

## Limites de la version 0.7

- Aucun AAAP, PASA, AAVP ou AI Agent n'est lancé par le Working Manager.
- `execution_enabled` et `execution_started` restent toujours `false`.
- `currently_available` signifie « candidat dont les prérequis sont actuellement satisfaits », pas « autorisé à exécuter ».
- Une autorisation effective et un moteur d'exécution distincts restent nécessaires avant toute exécution réelle.
- Les écritures sont atomiques et protégées par un verrou dans le processus ; la coordination multi-processus n'est pas encore implémentée.

## API locale

Création par IPOS :

```json
{
  "agent": "ipos",
  "action": "create_working",
  "input": {
    "request_id": "REQ-001",
    "text": "Find files named report.pdf in C:\\Docs"
  }
}
```

Consultation et gestion :

- `working.list_workings` : `status` facultatif, `limit` facultatif.
- `working.get_working` : `working_id`.
- `working.get_schedule` : `working_id`.
- `working.pause_working` : `working_id`.
- `working.resume_working` : `working_id`.
- `working.cancel_working` : `working_id`.

Aucune action `execute` ou `dispatch` n'est exposée.


Depuis la version 0.8, le plan `files.search` référence un AAVP de contrat (`aavp.contract.validate`) résolu dans le Capability Index. La tâche de vérification reste bloquante et dépend de la tâche de recherche.



## Intégration DES — premier incrément

Quand il est configuré par le bootstrap, le Working Manager dispose d'un `DAREventSystem`. Chaque transition persistée ajoute son événement à `event_outbox` dans le même enregistrement que l'état du Working :

- création : `working.created` ;
- pause : `working.paused` ;
- reprise : `working.resumed` ;
- annulation : `working.cancelled` ;
- actualisation réellement persistée du statut ou de la résolution des tâches : `working.schedule.updated`.

Un appel qui ne change pas l'état (par exemple une deuxième pause) ne crée pas un nouvel événement. Le payload contient seulement l'identifiant de requête, la révision, l'ancien et le nouvel état, l'heure de transition, le nombre de tâches et, pour une actualisation, les identifiants des tâches modifiées. La requête originale, les chemins locaux et le contenu de l'analyse ne sont pas copiés dans le journal DES.

### Sauvegarde, publication et reprise

1. Le nouvel état et l'entrée outbox sont sauvegardés ensemble par l'écriture atomique du JSON Working.
2. Le Working Manager publie l'entrée au DES avec un `event_id` stable via `publish_idempotent()`.
3. L'entrée outbox est supprimée uniquement après confirmation que l'événement est présent dans le journal DES.
4. Si le DES est indisponible, l'entrée reste en attente et le Working conserve son état validé ; le retour expose `event_delivery_status=PENDING` et le nombre d'événements en attente.
5. Le bootstrap appelle `recover_pending_events()` au démarrage. Les lectures/consultations et les actions de gestion retentent également la publication des entrées en attente.
6. Si le DES a journalisé l'événement mais que l'acquittement du Working échoue, la reprise réutilise le même identifiant : DES retourne l'événement existant sans l'ajouter ni renotifier les abonnés.

Les Workings créés avant l'intégration, qui ne contiennent pas de champ outbox, restent lisibles. Ils ne reçoivent pas rétroactivement d'événements de création.

### Limites maintenues

- L'outbox et l'état Working sont atomiques dans un fichier. Le journal DES est un autre fichier ; la garantie repose sur la reprise et l'idempotence, pas sur une transaction multi-fichiers.
- Le stockage et les verrous restent conçus pour une seule instance DARA active. Aucun verrou inter-processus ni arbitrage de plusieurs processus n'est fourni.
- Le premier raccordement ne publie que le cycle de vie du Working et les actualisations de planification. Il n'existe toujours aucun événement d'exécution ou de résultat de tâche.
- `execution_enabled` et `execution_started` restent faux ; les tâches ne sont ni dispatchées ni lancées.
