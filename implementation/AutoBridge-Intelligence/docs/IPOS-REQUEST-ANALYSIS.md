# IPOS — analyse déterministe et plans (prototype 0.5)

## Objectif

Le IPOS transforme une requête en langage naturel reconnue par ses règles en une intention structurée, relève les informations manquantes, puis construit un plan de tâches à partir des capacités connues du Capability Index.

Le IPOS ne dépend d'aucun modèle d'IA. Il utilise des règles et des gabarits explicitement pris en charge. Une formulation inconnue retourne une demande de clarification au lieu d'inventer une intention.

## Interface

Agent : `ipos`

Actions :

- `supported_intents` : décrit les modèles actuellement reconnus.
- `analyze_request` : analyse une phrase et retourne l'analyse et un plan non exécutable.

Exemple d'appel JSON sur stdin :

```json
{
  "agent": "ipos",
  "action": "analyze_request",
  "input": {
    "request_id": "REQ-001",
    "text": "Install Python 3.2 from python.com in C:\\Users\\Example\\Documents\\AutoBridge-Intelligence"
  }
}
```

Les paramètres explicites facultatifs peuvent compléter les éléments absents du texte :

```json
{
  "agent": "ipos",
  "action": "analyze_request",
  "input": {
    "text": "Install Python",
    "parameters": {
      "version": "3.12",
      "destination": "C:\\Tools"
    }
  }
}
```

Si deux sources fournissent des valeurs contradictoires, le IPOS signale `AMBIGUOUS` au lieu de choisir silencieusement.

## Intentions reconnues en 0.5

### `software.install`

Champs extraits :

- `software_name`
- `software_version`
- `source_hint` (simple indication, jamais une source approuvée)
- `destination`
- `source_policy` (`OFFICIAL_SOURCE_ONLY`)

La version et la destination sont requises. Une version absente produit une information manquante dont la clé est spécifique au logiciel, par exemple `python_version`.

Le IPOS ne choisit pas lui-même un site tiers. Une source fournie par le demandeur reste une indication à vérifier.

### `files.search`

Champs extraits :

- `query`
- `root`

Le nom recherché et le répertoire sont requis.

## Catégories d'informations manquantes

- `DISCOVERABLE` : information que le système peut rechercher avec une capacité existante.
- `REQUIRED` : information qui doit être fournie par l'émetteur.
- `AMBIGUOUS` : plusieurs valeurs ou interprétations contradictoires.

La première implémentation émet actuellement `REQUIRED` et `AMBIGUOUS`. Les recherches automatiques `DISCOVERABLE` seront développées lorsque les capacités de navigation et de diagnostic correspondantes seront présentes.

## Construction du plan

Le plan utilise `AB_IPOS_PLAN_1.0`. Chaque tâche décrit :

- son identifiant ;
- son type (`EXECUTION` ou `VERIFICATION`) ;
- son activation requise ;
- le composant associé, s'il existe et est `READY` ;
- les dépendances ;
- la priorité (1 est la plus haute) ;
- les paramètres ou références de résultats ;
- le caractère bloquant d'une vérification (`gate: BLOCKING`).

Le IPOS résout les noms d'activation exacts dans le Capability Index. Il n'attribue pas un composant uniquement parce que son nom semble proche.

## États du plan

- `WAITING_FOR_INPUT` : l'émetteur doit compléter ou clarifier la requête.
- `WAITING_FOR_CAPABILITIES` : une ou plusieurs capacités requises n'existent pas ou ne sont pas prêtes.
- `READY_FOR_REVIEW` : toutes les tâches sont résolues ; le plan reste à examiner avant toute future exécution.
- `NEEDS_CLARIFICATION` : aucune intention connue n'a été reconnue.

## Limites volontaires de 0.5

- Le IPOS ne fait qu'analyser et planifier ; il n'exécute aucune tâche.
- Aucun Working persistant n'est encore créé.
- Aucune opération réseau, navigation, téléchargement ou installation n'est effectuée.
- Il ne sollicite pas directement une IA : l'interface retournera les champs à clarifier afin que le transport externe puisse les transmettre à l'IA émettrice.
- La recherche de capacités absentes se fait par identifiant d'activation exact, pas par supposition.
- Les gabarits pris en charge sont limités à `software.install` et `files.search`.

## Exemple attendu : version manquante

Pour `Installe Python dans C:\\Outils`, le IPOS relève `python_version` et produit `WAITING_FOR_INPUT`. Il ne choisit pas une version à la place du demandeur.
