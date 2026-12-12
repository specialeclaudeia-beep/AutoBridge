# Protocole autonome du catalogue — AB_CATALOG_STDIO_1.0

## Objectif

Ce protocole permet à un client externe de consulter le Capability Index sans dépendre d'AutoBridge. Il constitue une interface autonome et testable, qui pourra être appelée plus tard par un adaptateur de communication.

## Transport

- Transport : entrée/sortie standard d'un processus local (`stdin` / `stdout`).
- Encodage : UTF-8.
- Format : JSON Lines ; une requête JSON par ligne, une réponse JSON par ligne.
- Le processus traite plusieurs requêtes jusqu'à la fermeture de son entrée standard.
- Aucun port réseau n'est ouvert.
- Aucun message de diagnostic n'est écrit sur `stdout`.
- Taille maximale d'une requête : 1 000 000 octets.

Lancement (le processus attend des lignes JSON sur stdin jusqu'à EOF) :

```powershell
python -m ab_intelligence --serve-catalog-stdio
```

Pour tester sans saisir manuellement le protocole, lancer `python examples\catalog_client_demo.py`.

## Format d'une requête

```json
{
  "protocol": "AB_CATALOG_STDIO_1.0",
  "request_id": "client-0001",
  "action": "search_capabilities",
  "input": {
    "query": "search files"
  }
}
```

Les quatre champs sont obligatoires. Aucun champ supplémentaire n'est accepté. `request_id` est une chaîne non vide limitée à 128 caractères. Les clés JSON dupliquées sont rejetées.

## Actions autorisées

| Action | Paramètres acceptés | Utilité |
|---|---|---|
| `index_status` | aucun | État public du registre |
| `list_components` | `category`, `status`, `available_only` | Lister/filtrer les composants |
| `search_capabilities` | `query`, `category` | Rechercher une capacité |
| `get_component_details` | `component_id` | Lire la fiche publique d'un composant |
| `resolve_activation` | `activation_name` | Résoudre un nom d'activation |
| `export_public_catalogue` | aucun | Exporter le catalogue public |

Toute autre action est refusée. Ce protocole ne propose aucune opération d'inscription, de modification, de permission, de lancement ou d'exécution de composant.

## Format d'une réponse

Succès :

```json
{
  "protocol": "AB_CATALOG_STDIO_1.0",
  "request_id": "client-0001",
  "ok": true,
  "result": {"matches": []},
  "error": null
}
```

Erreur :

```json
{
  "protocol": "AB_CATALOG_STDIO_1.0",
  "request_id": "client-0001",
  "ok": false,
  "result": null,
  "error": {
    "code": "UNSUPPORTED_ACTION",
    "message": "Action de consultation inconnue ou non autorisée."
  }
}
```

Codes d'erreur principaux : `MALFORMED_JSON`, `INVALID_JSON`, `INVALID_REQUEST`, `UNSUPPORTED_PROTOCOL`, `UNSUPPORTED_ACTION`, `INVALID_INPUT`, `REQUEST_TOO_LARGE`, `INVALID_ENCODING`, `INTERNAL_ERROR`.

## Sécurité et limites

- Le service instancie uniquement l'agent `catalog`, pas le coordinateur d'exécution des AAAP.
- Les actions sont limitées par une liste blanche explicite.
- Les entrées non reconnues sont refusées.
- Les données locales internes (chemins de stockage, liaisons runtime, permissions effectivement accordées) ne sont pas ajoutées à la vue publique.
- Une réponse `READY` décrit l'état du composant ; elle n'accorde pas l'autorisation de l'exécuter.
- Une fiche de composant reste une déclaration de données et n'est jamais chargée comme code.

## Exemple de client

Après installation du projet :

```powershell
python examples\catalog_client_demo.py
```

Cet exemple simule un client externe en lançant le processus catalogue, en envoyant plusieurs requêtes JSON Lines et en lisant les réponses. Il ne communique pas avec AutoBridge et n'exécute aucun composant référencé par le catalogue.
