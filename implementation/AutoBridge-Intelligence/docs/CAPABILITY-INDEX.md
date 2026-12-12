# Capability Index — version 0.3

## Rôle

Le Capability Index est le registre central des composants connus d'AutoBridge Intelligence. Il stocke leurs manifestes, contrôle les identifiants et noms d'activation, suit leur statut et expose une vue publique consultable.

Il ne planifie pas les requêtes (ce sera le rôle du IPOS) et n'exécute pas les composants.

## Enregistrement et découverte

1. Les manifestes intégrés sont synchronisés depuis `ab_intelligence/manifests/` au démarrage.
2. Les nouveaux manifestes peuvent être déposés dans le dossier utilisateur `components/inbox/`.
3. Le dossier d'arrivée est scanné au démarrage et par `--index-scan-inbox`.
4. Une fiche valide entre dans l'index avec le statut `VALIDATED` si aucune liaison d'exécution de confiance n'existe.
5. Une nouvelle fiche ne peut pas remplacer silencieusement une fiche existante portant le même identifiant.

La validation porte sur le contrat et les métadonnées. Elle ne prouve pas qu'un binaire ou un programme tiers est digne de confiance.

## Unicité

Le registre impose l'unicité globale de :

- `component_id` ;
- `capability_id` ;
- chaque nom d'activation.

Une mise à jour de manifeste exige une opération explicite. Les fiches intégrées ne peuvent pas être remplacées par une inscription externe.

## Statuts

- `VALIDATED` : fiche valide ; aucun lien d'exécution local n'a été validé.
- `READY` : liaison locale d'exécution de confiance disponible et dépendances présentes. Cela ne vaut pas autorisation d'exécution.
- `BUSY` : composant occupé.
- `OFFLINE` : composant indisponible.
- `DISABLED` : composant désactivé.
- `BLOCKED` : composant bloqué, notamment par une dépendance absente.

Le statut `REGISTERED` est transitoire pendant l'inscription. Le registre ne permet pas à un composant de s'attribuer lui-même le statut `READY`.

## Liaison d'exécution

La liaison d'exécution est stockée séparément du manifeste. Elle est définie par la configuration locale de confiance, pas par le composant qui se déclare. En 0.3, seules les deux implémentations de démonstration déjà présentes (`files` et `system`) sont liées à l'ancien coordinateur interne.

La liaison n'est pas publiée dans le catalogue externe. Le manifeste ne peut pas demander au registre d'importer un module, d'exécuter un chemin, un script ou une commande.

## Interface publique

L'agent `catalog` expose en lecture seule :

- `index_status`
- `list_components`
- `search_capabilities`
- `get_component_details`
- `resolve_activation`
- `export_public_catalogue`

La vue publique contient les descriptions, les capacités, les entrées/sorties, les permissions requises, les dépendances, les limitations et l'état de disponibilité. `runtime_ready` signale seulement une liaison locale ; chaque opération reste soumise à une autorisation distincte. La vue publique n'expose pas les chemins locaux, les associations d'exécution internes ni les permissions effectivement accordées.

Cette interface est accessible par le protocole `AB_CATALOG_STDIO_1.0` en JSON Lines UTF-8 (`python -m ab_intelligence --serve-catalog-stdio`). Le protocole accepte plusieurs requêtes dans un processus, impose une liste blanche d'actions et rejette les paramètres inconnus. Il ne crée aucun serveur réseau et n'est pas relié à AutoBridge. Voir `CATALOG-STDIO-PROTOCOL.md`.

## Stockage

L'index persistant est stocké dans le profil utilisateur, et non dans le dépôt du projet :

- Windows : `%LOCALAPPDATA%/AutoBridge-Intelligence/index/capability-index.json` ;
- autres systèmes : `$XDG_DATA_HOME/autobridge-intelligence/` ou `~/.local/share/autobridge-intelligence/`.

Les écritures sont effectuées par remplacement atomique du fichier JSON.


## Composants intégrés en 0.6

Le catalogue inclut désormais `aavp.file_integrity`, catégorie `AAVP`, lié localement à l'agent `aavp`. Cette liaison est définie dans le code de confiance du bootstrap ; elle ne provient pas du manifeste. La capacité `aavp.file_integrity` vérifie un fichier en lecture seule dans une racine explicitement fournie.
