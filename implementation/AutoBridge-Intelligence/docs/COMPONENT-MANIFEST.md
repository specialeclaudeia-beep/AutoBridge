# Contrat universel des composants — Manifest 1.0

Ce document définit la fiche commune utilisée par les composants AutoBridge Intelligence :

- `AAAP` : programme d'assistance automatisé sans IA intégrée ;
- `PASA` : programme automatisé intégrant une IA spécialisée ;
- `AAVP` : programme de vérification des résultats ;
- `AI_AGENT` : véritable agent d'intelligence artificielle.

Le contrat est publié dans `src/ab_intelligence/schemas/component-manifest.schema.json`. Les exemples initiaux se trouvent dans `src/ab_intelligence/manifests/`.

## 1. Identité d'un composant

| Champ | Obligatoire | Signification |
|---|---:|---|
| `manifest_version` | Oui | Version du format de fiche, indépendante de la version du composant. |
| `component_id` | Oui | Identifiant stable et unique, par exemple `aaap.files`. |
| `name` | Oui | Nom lisible du composant. |
| `category` | Oui | `AAAP`, `PASA`, `AAVP` ou `AI_AGENT`. |
| `version` | Oui | Version du composant au format `MAJOR.MINOR.PATCH`. |
| `description` | Oui | Description de son rôle. |
| `capabilities` | Oui | Liste des fonctions réellement exposées. |
| `dependencies` | Oui | Identifiants des composants requis. |
| `limitations` | Oui | Limites et opérations non prises en charge. |
| `tags` | Oui | Mots-clés de classement et de recherche. |

Le préfixe de `component_id` dépend de la catégorie : `aaap.`, `pasa.`, `aavp.` ou `ai_agent.`.

## 2. Déclaration des capacités

Chaque capacité contient :

- `capability_id` : identifiant stable de la fonction ;
- `activation_names` : noms d'activation et alias que le IPOS peut reconnaître ;
- `description` : fonction exacte ;
- `inputs` : schéma JSON des paramètres attendus ;
- `outputs` : schéma JSON du résultat ;
- `required_permissions` : permissions nécessaires.

Les noms d'activation doivent être uniques dans tout le Capability Index. Cette unicité sera contrôlée par le registre lors de l'étape suivante.

## 3. Permissions : déclaration n'est pas autorisation

`required_permissions` indique les permissions dont une capacité a besoin. Ce champ ne les lui accorde pas.

Le futur registre conservera séparément les permissions effectivement accordées. Un composant ne peut pas s'autoriser lui-même en modifiant sa fiche.

## 4. Disponibilité : état géré par le registre

L'état opérationnel n'est volontairement pas déclaré dans le manifeste. Le composant ne peut pas se déclarer lui-même `READY`.

Le registre central gérera séparément les états tels que `REGISTERED`, `VALIDATED`, `READY`, `BUSY`, `OFFLINE`, `DISABLED` ou `BLOCKED`.

## 5. Déclaration : métadonnées, pas exécution

Un manifeste décrit un composant ; il ne constitue jamais une instruction d'exécution. Le IPOS ne doit pas importer ou exécuter un chemin de code simplement parce qu'il apparaît dans une fiche.

L'association entre une fiche validée et une implémentation réellement installée sera contrôlée par le registre et le mécanisme de chargement, séparément du manifeste.

## 6. Visibilité pour les IA externes

Le manifeste est conçu pour alimenter un catalogue consultable par les IA externes. Le futur index pourra en publier une vue adaptée, avec les capacités, les paramètres, les résultats, les limites et les permissions requises.

Les détails internes, secrets, chemins privés et permissions effectivement accordées ne doivent pas être exposés dans ce catalogue public.

## 7. Exemples présents

- `src/ab_intelligence/manifests/aaap.system.json` : informations système en lecture seule ;
- `src/ab_intelligence/manifests/aaap.files.json` : recherche de noms de fichiers en lecture seule.

Ces deux fiches documentent les deux composants déjà présents dans la fondation 0.1. Elles ne leur ajoutent aucune nouvelle capacité.

## 8. Enregistrement dans le Capability Index (depuis 0.3)

Le Capability Index conserve les manifestes validés, refuse les doublons globaux et calcule la disponibilité. Les nouvelles fiches placées dans le dossier utilisateur `components/inbox/` sont découvertes automatiquement au démarrage ou avec `--index-scan-inbox`.

Une fiche nouvellement inscrite est `VALIDATED` et non exécutable. Le statut `READY` exige une association d'exécution locale de confiance, définie hors du manifeste. Les IA externes peuvent consulter la vue publique via l'agent `catalog`, mais ne peuvent pas inscrire ou modifier les composants par cette interface.
Voir `docs/CAPABILITY-INDEX.md`.
