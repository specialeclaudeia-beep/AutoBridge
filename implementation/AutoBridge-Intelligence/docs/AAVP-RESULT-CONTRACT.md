# AAVP Result Contract Verifier

## Activation

- Identifiant du composant : `aavp.contract`
- Identifiant de capacité : `aavp.contract.validate`
- Nom d'activation : `aavp.contract.validate`
- Action locale : `aavp.validate_contract`

## Entrées

- `capability_id` : capacité dont le résultat doit être contrôlé.
- `result` : objet JSON retourné par cette capacité.

Le schéma de sortie n'est pas fourni par l'appelant. Le vérificateur le récupère dans le Capability Index.

## Contrôles

Le validateur vérifie les champs obligatoires, les propriétés supplémentaires lorsque `additionalProperties` vaut `false`, les types JSON, les schémas `items` déclarés pour les tableaux et les limites numériques `minimum` / `maximum`. Les annotations descriptives (`description`, `title`, `default`) ne changent pas la validation.

Les mots-clés inconnus ou non pris en charge ne sont pas ignorés : le résultat devient `INCONCLUSIVE`. Limites : 32 niveaux, 10 000 valeurs et 100 erreurs rapportées.

## Résultats

- `PASSED / CONTRACT_VALID` : résultat conforme au schéma pris en charge.
- `FAILED / CONTRACT_INVALID` : champs ou types incompatibles.
- `INCONCLUSIVE / CONTRACT_NOT_FOUND` : contrat cible absent.
- `INCONCLUSIVE / SCHEMA_UNSUPPORTED` : règle de schéma non prise en charge.

Cette validation confirme la structure, pas la véracité métier du contenu. Par exemple, une réponse de recherche peut respecter le contrat tout en contenant une mauvaise sélection de fichiers.

Le composant est en lecture seule : il ne modifie pas le résultat.
