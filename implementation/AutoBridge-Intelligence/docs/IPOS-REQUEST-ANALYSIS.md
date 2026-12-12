# IPOS — analyse déterministe et plans (prototype 0.6)

## Objectif

IPOS transforme une requête reconnue par ses règles en une intention structurée, relève les informations absentes ou contradictoires, puis construit un plan non exécutable à partir des capacités connues du Capability Index.

L'analyse est déterministe et n'appelle aucun modèle d'IA. Elle ne prétend pas comprendre toute phrase libre : une formulation non reconnue, ambiguë ou multi-objectifs doit être clarifiée plutôt que transformée en plan inventé.

## Interface

Agent : `ipos`

Actions :
- `supported_intents` : décrit les modèles actuellement reconnus.
- `analyze_request` : retourne l'analyse et un plan `PLAN_ONLY`.
- `create_working` : crée un Working persistant à partir de la requête, de l'analyse et du plan.

## Intentions reconnues

### `software.install`

Champs :
- `software_name` : nom du logiciel ; les noms multi-mots sont conservés.
- `software_version` : version fournie explicitement ou via un paramètre.
- `source_hint` : indication de source fournie par l'utilisateur, jamais approuvée automatiquement.
- `destination` : dossier de destination.
- `source_policy` : `OFFICIAL_SOURCE_ONLY`, contrainte conservée dans la tâche de recherche de la source.

La version et la destination sont requises. IPOS ne choisit pas une version manquante. Pour un produit multi-mots terminé par un entier (par exemple « Visual Studio 2022 »), l'entier reste dans le nom ; pour l'utiliser comme version, il faut l'introduire explicitement par « version ». Les clauses source et destination peuvent être fournies dans l'un ou l'autre ordre lorsqu'elles sont séparables sans ambiguïté. Après une destination Windows absolue non citée, un candidat de clause source dont la valeur continue avec un autre segment séparé par un antislash ou une barre oblique (par exemple « C:\\Folder from archive\\release » ou « C:/Folder from archive/release ») est considéré comme ambigu : IPOS demande une clarification au lieu de tronquer le chemin ou d'affecter silencieusement une source. Cette vérification est limitée à ce contexte et ne traite pas toutes les barres obliques comme des séparateurs de chemin ; une valeur commençant par une URI explicite avec schéma, telle que « https://python.org/downloads », reste une source reconnue. La syntaxe séparable « in C:\\Tools from python.org » reste reconnue. Les valeurs entre guillemets sont traitées comme des segments littéraux afin que les mots-clés qu'elles contiennent ne soient pas pris pour des séparateurs. À l'intérieur d'une valeur citée, l'antislash est toujours un caractère littéral (notamment dans les chemins Windows) et n'échappe pas le guillemet fermant ; le prochain guillemet du même type ferme la valeur. Les guillemets échappés à l'intérieur d'une valeur ne font pas partie de cette grammaire.

Exemples pris en charge :
- `Install Visual Studio Code 1.90 from python.org in C:\\Tools`
- `Installe "Visual Studio Code" 1.90 dans "C:\\Program Files\\Tools"`
- `Installe Python 3.12 dans C:\\Tools depuis python.org`

### `files.search`

Champs :
- `query` : nom ou fragment recherché.
- `root` : répertoire racine de la recherche.

Le nom recherché et le répertoire sont requis. Une valeur entre guillemets reste littérale, y compris si elle contient des mots comme `in`, `install` ou `find`.

## Paramètres explicites et ambiguïté

Les paramètres explicites peuvent compléter les champs absents à l'aide des clés canoniques et des alias documentés par l'analyseur. Pour chaque intention, les paramètres doivent être des chaînes non vides. Les clés inconnues, les types incorrects, les valeurs nulles et les chaînes vides sont rejetés par une erreur d'entrée explicite.

Si deux alias alimentent le même champ avec des valeurs différentes, ou si le texte contredit le paramètre explicite, l'analyse retourne une entrée `AMBIGUOUS` avec les candidats. Une valeur extraite du texte n'est pas silencieusement écrasée par une valeur contradictoire.

Les catégories actuelles d'informations manquantes sont :
- `REQUIRED` : information nécessaire non fournie.
- `AMBIGUOUS` : contradiction ou découpage qui nécessite un choix.
- `DISCOVERABLE` reste une catégorie conceptuelle documentée ; la découverte automatique d'informations n'est pas encore fournie par ces deux parseurs.

## Demandes contenant plusieurs objectifs

Si plusieurs actions prises en charge sont détectées dans une requête (y compris plusieurs actions du même type), IPOS valide d'abord les paramètres explicites contre l'union des champs et alias reconnus par les deux intentions. Les paramètres inconnus, non textuels, nuls ou vides sont rejetés comme pour une intention unique. Si les paramètres sont valides, IPOS retourne `intent: null`, une clarification `AMBIGUOUS` et un plan sans tâches. Les paramètres valides sont conservés tels que fournis mais restent volontairement non associés à un objectif ; l'appelant doit séparer les demandes pour les affecter sans supposition. IPOS ne concatène ni ne fusionne les paramètres de plusieurs actions dans un seul objectif.

La décomposition et la planification de plusieurs objectifs sont hors périmètre du prototype 0.6.

## Construction du plan

Le plan utilise `AB_IPOS_PLAN_1.0`. Chaque tâche décrit :
- son identifiant et son type (`EXECUTION` ou `VERIFICATION`) ;
- l'activation exacte requise ;
- le composant associé lorsqu'il est présent et `READY` ;
- ses dépendances et sa priorité ;
- ses entrées ou références vers les résultats de tâches précédentes ;
- les contrôles AAVP, y compris les barrières `BLOCKING`.

IPOS résout les noms d'activation exacts dans le Capability Index. Il ne choisit pas un composant uniquement parce que son nom semble proche. Une capacité absente ou non prête reste non résolue.

Pour une installation, le premier marqueur de destination ouvre le chemin : les mots comme « in » ou « to » à l'intérieur de ce chemin ne sont pas réinterprétés comme de nouvelles clauses. Une éventuelle clause de source peut être reconnue avant ou après la destination lorsqu'elle est clairement séparée ; les séparateurs qui ne peuvent pas être distingués sans ambiguïté doivent être clarifiés.

Les plans sont non exécutables : `execution_mode=PLAN_ONLY` et `execution_started=false`. Les capacités non résolues produisent `WAITING_FOR_CAPABILITIES` ; les informations manquantes ou ambiguës produisent `WAITING_FOR_INPUT` ou `NEEDS_CLARIFICATION`.

## Working

L'action `create_working` appelle le Working Manager, qui valide et persiste le plan, son contexte, ses tâches et ses dépendances. Les Workings peuvent être consultés et leur ordonnancement actualisé ; la création d'un Working ne lance aucune tâche.

L'évolution ou la replanification d'un Working existant après une réponse de clarification n'est pas encore implémentée.

## Limites volontaires du prototype 0.6

- Deux intentions seulement : `software.install` et `files.search`.
- Pas de décomposition de plusieurs objectifs.
- Pas de classement général de capacités candidates : les deux gabarits de plan utilisent des activations connues et explicites.
- Pas de validation générique des flux de données entre les schémas d'entrée et de sortie du DAG.
- Pas de recherche automatique d'information `DISCOVERABLE`.
- Pas de replanification d'un Working existant.
- Aucun appel réseau, téléchargement, installation ou dispatch de tâche n'est effectué.
- Aucune permission n'est accordée par IPOS ; les permissions déclarées dans les manifestes restent des métadonnées.

