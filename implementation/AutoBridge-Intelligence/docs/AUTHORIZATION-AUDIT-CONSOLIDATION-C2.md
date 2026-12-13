# DARA 0.9A — Consolidation des audits adversariaux C2

**Statut :** synthèse documentaire de travail — non normative  
**Date :** 13 décembre 2026  
**Base de code examinée :** `DARA-INTEGRATION-TEST-2026-12` — `6484ca5f4c0ec7cee84b2678e63690de9afbda17`  
**Branche de conception examinée :** `DARA-AUTHORIZATION-DESIGN` — `59aa0d8fc94f037e9847252b97873db4deb05ee6`  
**Branche C2 :** `DARA-C2-AUDIT-CONSOLIDATION`, créée depuis le HEAD documentaire ci-dessus  
**Périmètre :** documentation et code existant, revue statique uniquement

---

## 1. Verdict exécutif

Les trois revues adversariales — G1, PASA-3 (GPT3) et PASA-4 (GPT1) — convergent sur un point central : **la conception 0.9A progresse, mais elle n'est pas encore traduisible en un contrôle d'autorisation sûr par simple ajout d'un DPG autour du Coordinator actuel.**

Les audits ne démontrent pas le contournement d'un gestionnaire d'autorisations déjà opérationnel. À la référence de code examinée, il n'existe ni DPG ni DEM runtime, aucune permission utilisable n'est accordée et le Working reste non exécutable. Les constats décrivent principalement des écarts entre les contrats de sécurité envisagés et les chemins opérationnels existants.

Les sujets les plus importants sont :

1. **La cible réellement invoquée doit être exactement celle qui a été autorisée.** Le dispatch actuel utilise les champs `agent` et `action` de la requête et appelle directement l'agent du registre ; il ne consomme pas le `runtime_binding` du Capability Index.
2. **La portée d'un accès fichier doit être liée à l'objet natif réellement ouvert et utilisé.** Les APIs existantes utilisent des chemins fournis à l'agent ; AAVP vérifie un chemin puis ouvre par nom. Une validation future du chemin ne suffit pas.
3. **La propriété de l'invocation entre T2 et T3 doit être explicite.** Le protocole décrit un processus qui détient le BindingSnapshot et les handles, mais ne rend pas encore ce propriétaire non transférable dans le contrat. AUTH-112 cible ce manque.
4. **Les opérations Working dites de lecture ont des effets.** Elles peuvent publier DES, sauvegarder un Working, recalculer des états et incrémenter une révision.
5. **Les verrous actuels ne coordonnent pas plusieurs processus.** Les RLock sont locaux au processus ; la reprise au démarrage et le journal DES doivent être conçus pour les processus réellement distincts.
6. **Le protocole de cycle de vie doit être unifié.** Les audits relèvent des ambiguïtés entre claim du dispatch, démarrage de l'adaptateur, accusé de réception et résultat inconnu.
7. **Les décisions D3–D14 doivent être décomposées.** Certaines sont indispensables avant toute autorisation réelle ; d'autres peuvent être différées en désactivant explicitement les fonctions correspondantes.

**Conclusion : 0.9B reste bloqué pour l'instant.** Cela ne signifie pas que chaque fonctionnalité de DARA doit être entièrement résolue avant de commencer tout travail. Une première implémentation limitée peut être préparée après arbitrage des contrats centraux, à condition que les fonctions non résolues soient explicitement désactivées et refusées par défaut.

Aucune modification de code runtime ni aucun test n'a été exécuté dans le cadre de C2.

## 2. Références et méthode

### 2.1 Sources rapprochées

| Source | Référence examinée | Nature |
| --- | --- | --- |
| Audit G1 | Code `6484ca5f4c0ec7cee84b2678e63690de9afbda17`, documentation initiale de l'audit puis réconciliée dans la branche de conception | Audit statique adversarial |
| PASA-3 — GPT3 | Documentation `59aa0d8fc94f037e9847252b97873db4deb05ee6`, code `6484ca5f4c0ec7cee84b2678e63690de9afbda17` | Analyse des décisions D3–D14, des frontières de confiance et de l'état des contrats |
| PASA-4 — GPT1 | Mêmes références de documentation et de code | Revue adversariale complémentaire, dix constats P1–P10 |
| Vérification C2 | Branche et fichiers GitHub relus au HEAD `59aa0d8fc94f037e9847252b97873db4deb05ee6` | Recoupement indépendant en lecture seule |

Fichiers de code principalement recoupés :

- `src/ab_intelligence/core/contracts.py` et `src/ab_intelligence/core/coordinator.py` : forme de `AgentRequest` et dispatch direct ;
- `src/ab_intelligence/agents/files_agent.py` : racine fournie dans la requête, résolution par chemin et énumération de noms ;
- `src/ab_intelligence/agents/aavp_agent.py` : résolution/stat du chemin, ouverture par nom, comparaison des métadonnées avant/après ;
- `src/ab_intelligence/core/working_manager.py` : effets de lecture, outbox, récupération et persistance ;
- `src/ab_intelligence/core/event_system.py` : journal DES, verrou local et séquence ;
- `src/ab_intelligence/core/capability_index.py` et `src/ab_intelligence/core/component_manifest.py` : import et validation des manifestes ;
- `src/ab_intelligence/bootstrap.py` et `src/ab_intelligence/cli.py` : initialisation avant traitement de la requête ;
- `src/ab_intelligence/ipos/agent.py` : accès direct d'IPOS au WorkingManager.

Documents de conception principalement recoupés :

- `AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md`, notamment §§ 20–24 ;
- `AUTHORIZATION-MANAGER-DESIGN.md`, notamment §§ 20 et 32 et le registre D1–D14 ;
- `AUTHORIZATION-CONTRACTS-0.9A.md`, notamment §§ 4 et 10 ;
- `AUTHORIZATION-ENFORCEMENT-MAP.md`, notamment §§ 1–3 et 10–11 ;
- `AUTHORIZATION-STORAGE-OPTIONS-0.9A.md`.

### 2.2 Échelle de qualification

Les termes suivants sont employés de manière stricte :

- **Confirmé dans le code** : le chemin ou le comportement est directement visible dans la base de code examinée.
- **Lacune de contrat** : le protocole ne spécifie pas encore un invariant nécessaire ou ne lie pas explicitement deux étapes.
- **Conditionnel** : le scénario dépend d'une décision, d'un déploiement ou d'une capacité future non présente à cette référence.
- **Choix utilisateur** : une décision de politique ou de produit ; une recommandation technique ne vaut pas acceptation.
- **Non démontré** : le rapport décrit un risque plausible, mais la preuve d'exploitation ou le scénario opérationnel complet n'est pas établi.

Un constat « confirmé » ne signifie donc pas automatiquement « vulnérabilité exploitable ». En particulier, le DPG n'existe pas encore à la référence de code.

## 3. Matrice consolidée des constats

| ID C2 | Sujet | Sources concordantes | Qualification | Priorité avant opération protégée |
| --- | --- | --- | --- | --- |
| C2-01 | Binding et cible réelle du dispatch | G1 §24.1, PASA-3 D4/D5/D14, PASA-4 P10 | Écart confirmé entre Index et dispatch ; DPG/DEM futurs | Critique |
| C2-02 | Scope fichier et identité du handle utilisé | G1 §§24.5–24.7, PASA-3 D6/D7, PASA-4 P4 | Écart confirmé dans les APIs actuelles | Critique pour les opérations fichiers |
| C2-03 | Propriété de l'invocation entre T2 et T3 | PASA-4 P1 | Lacune du protocole ; exploitation dépend de l'implémentation future | Critique |
| C2-04 | Désactivation d'urgence après T2 | PASA-4 P2 | Décision de politique manquante, pas bug démontré | Critique avant activation |
| C2-05 | Effets de bord dans les lectures Working | G1 §24.2, PASA-3 D8, PASA-4 P5 | Comportement confirmé | Élevée pour Working |
| C2-06 | Délégation IPOS → Working | G1 §24.3–24.4, PASA-3 D8, PASA-4 P5 | Frontière interne confirmée ; modèle de propriété futur | Élevée pour Working |
| C2-07 | Concurrence multiprocessus Working/DES/Index | G1 §24.8, PASA-3 D11/D12, PASA-4 P6 | Limite confirmée des verrous locaux | Élevée avant multi-processus |
| C2-08 | Durabilité des répertoires après crash système | PASA-4 P7 | Limite POSIX confirmée, portée conditionnelle | À traiter selon garantie de durabilité |
| C2-09 | Parsing et lecture des manifestes | G1 §24.9, PASA-4 P8 | Limites confirmées ; scénario de substitution conditionnel | Élevée avant ingestion fiable |
| C2-10 | Initialisation et maintenance avant parsing/authentification | G1 §24.9, PASA-3, PASA-4 P6 | Ordre confirmé ; impact futur à définir | Élevée pour la frontière d'entrée |
| C2-11 | Identité du principal Linux | PASA-3 D1/D2, PASA-4 P3 | Contrat incomplet ; scénario conditionnel | À arbitrer avant grants persistants multi-session |
| C2-12 | Digest d'implémentation et callable réellement chargé | PASA-4 P9, G1 §24.1 | Risque conditionnel de désynchronisation | Élevée avant binding exécutable |
| C2-13 | Frontière DPG/DEM et transfert au worker | PASA-4 P10, PASA-3 D14 | Choix d'architecture et contrat incomplet | Critique avant DEM |
| C2-14 | DES : provenance des événements et non-autorité | G1 §24.8, PASA-3 D4/D9 | Risque conditionnel ; garde-fou conceptuel | À verrouiller dans la conception |
| C2-15 | Machine à états canonique | PASA-3 | Incohérence de vocabulaire/états à réconcilier | Critique avant implémentation |
| C2-16 | Isolation des composants non fiables | PASA-3 D14, PASA-4 P9/P10 | Limite d'architecture ; code tiers non exécuté actuellement | Critique avant chargement tiers |

Les détails et les tests associés sont dans les sections suivantes.

## 4. Constat détaillé

### C2-01 — Le binding enregistré n'est pas la cible réellement invoquée

**État : confirmé dans le code.**

Le contrat courant `AgentRequest` transporte `agent`, `action` et `input`. Le `Coordinator.dispatch()` récupère ensuite l'agent à partir de `request.agent` et appelle `agent.handle(request.action, request.input)`. Le dispatch normal ne résout pas la cible à partir du `runtime_binding` du Capability Index.

Le fait que le Capability Index valide un binding ou qu'un manifeste affiche un état READY ne prouve donc pas que le callable appelé par le Coordinator correspond à ce binding.

Le protocole §24.1 donne déjà la bonne direction : résoudre une fois une cible approuvée — capacité, route, adaptateur et implémentation — produire le BindingSnapshot depuis cette résolution, puis transmettre cette même cible à l'invoker. Il ne faut pas autoriser une capacité puis refaire une sélection par chaînes `agent/action` tirées de la requête.

**Exigence consolidée :**

- un seul point d'application logique ;
- aucun dispatch protégé direct vers `AgentRegistry.get(payload.agent)` ;
- une résolution exacte de la cible avant la décision ;
- le même objet/référent d'adaptateur reste lié de la décision jusqu'à l'appel ;
- aucune seconde résolution, aucun fallback par nom libre après commit ;
- le futur DEM ne doit pas introduire un deuxième chemin d'entrée.

**Tests reliés :** AUTH-105, AUTH-110 et AUTH-121.

### C2-02 — La portée fichier ne contrôle pas encore l'objet natif réellement utilisé

**État : écart confirmé pour les interfaces actuelles ; aucun bypass d'un DPG existant n'est démontré.**

`FilesAgent` accepte une valeur `root` dans la requête, la convertit en `Path`, appelle `resolve()` puis parcourt le dossier avec `rglob()`. Cette action énumère des noms, chemins et types ; elle ne lit pas le contenu des fichiers. Elle ne reçoit pas de scope natif vérifié provenant d'un grant.

AAVP procède également à des contrôles sur des chemins : il résout le chemin, consulte ses métadonnées, ouvre ensuite le chemin par nom, lit le contenu, puis consulte à nouveau le chemin. Les valeurs avant/après de taille et de date de modification ne prouvent pas à elles seules que le handle ouvert désigne le même objet que celui qui a été contrôlé. La vérification ne repose pas sur une identité d'objet établie depuis le handle utilisé.

Les audits convergent donc sur une exigence : le scope et l'objet réellement consommé doivent être liés. Un digest de scope calculé dans le DPG ne protège rien si l'adaptateur refait ensuite un `Path(root)`, un `resolve()` ou une ouverture par nom indépendante.

**Exigence consolidée :**

- définir un objet de scope canonique créé depuis une autorité de confiance ;
- ouvrir et vérifier avec des primitives natives propres à chaque plateforme ;
- l'adaptateur consomme le handle vérifié, pas une chaîne de chemin réinterprétée ;
- l'identité de l'objet, les limites de répertoire et les règles de liens/reparse points doivent être établies sur le handle réellement utilisé ;
- si le système de fichiers ou la primitive ne peut pas garantir le contrat, refuser l'opération ;
- traiter explicitement les junctions Windows, les reparse points, les liens, les hard links/alias, UNC et chemins étendus selon le modèle de menace.

**Périmètre important :** l'action actuelle de FilesAgent est une énumération de métadonnées/noms, et non une lecture de contenu. Il ne faut pas la décrire comme si elle lisait déjà arbitrairement le contenu des fichiers.

**Tests reliés :** AUTH-102, AUTH-106, AUTH-111 et AUTH-115.

### C2-03 — Le processus propriétaire de T2 doit être le seul à pouvoir réclamer T3

**État : lacune du protocole, pas vulnérabilité runtime démontrée.**

PASA-4 observe que le protocole décrit le processus qui détient le BindingSnapshot exact et les handles comme celui qui doit réclamer le dispatch. Cependant, le champ `process_instance_id` est actuellement décrit comme diagnostic et le contrat ne formalise pas encore un lien non transférable entre le processus ayant préparé l'invocation et celui qui effectue le claim T3.

Le scénario A prépare T2, disparaît, puis B tente de réclamer T3 est une hypothèse de conception à interdire ou à spécifier. Le code actuel ne possède pas encore de DPG qui permettrait de démontrer que ce scénario est réalisable.

**Exigence consolidée :** l'InvocationContext qui porte la résolution, les paramètres immuables, le binding exact et les handles doit avoir un propriétaire d'exécution explicite. Un autre processus ne doit pas pouvoir reprendre le claim en reconstruisant un contexte équivalent à partir d'identifiants publics ou persistés.

**Test relié :** AUTH-112.

### C2-04 — La révocation ordinaire après T2 et le désarmement d'urgence sont deux politiques différentes

**État : décision manquante.**

Le protocole indique qu'une révocation ordinaire validée après `INVOCATION_COMMITTED` ne retire pas rétroactivement l'autorisation de cette invocation déjà engagée. C'est cohérent avec une règle de linéarisation, mais cela ne répond pas à un autre cas : un binding ou un adaptateur est déclaré compromis entre T2 et T3.

Il faut distinguer :

1. **Révocation ordinaire d'un grant :** elle empêche les nouvelles invocations après son point de linéarisation ; elle n'annule pas automatiquement une invocation déjà engagée.
2. **Désactivation d'urgence d'un adaptateur/binding :** mécanisme séparé, prioritaire, qui peut empêcher un dispatch pas encore commencé, même si T2 a déjà été validé.
3. **Invocation déjà entrée dans l'adaptateur :** son arrêt ou l'annulation de ses effets externes est un autre contrat ; le système ne doit pas prétendre pouvoir annuler un effet irréversible sans mécanisme réel.

Ce n'est pas automatiquement un défaut du protocole si le choix final est « une invocation engagée est irrévocable ». C'est toutefois un choix de politique qui doit être explicite.

**Décision à obtenir :** le désarmement d'urgence doit-il invalider un claim pas encore consommé après T2 ? Quel acteur authentifié peut le déclencher, et comment l'événement est-il durablement tracé ?

**Test relié :** AUTH-113.

### C2-05 — Les lectures Working peuvent publier, écrire et recalculer

**État : comportement confirmé dans le code.**

Les méthodes ci-dessous ne sont pas des lectures pures :

- `get_working()` lit un enregistrement, puis appelle `_flush_outbox()`, qui peut publier un événement DES et sauvegarder l'acquittement dans le fichier Working ;
- `list_workings()` fait de même sur chaque Working parcouru, avant le filtrage par statut ;
- `get_schedule()` vide l'outbox, recalcule la résolution et les états des tâches, peut modifier la révision et `updated_at`, ajouter un événement, sauvegarder, puis vider à nouveau l'outbox.

Une permission `working.read` ne doit donc pas autoriser implicitement les effets de livraison, de récupération ou de recalcul qui sont aujourd'hui déclenchés par ces méthodes.

**Exigence consolidée :**

- rendre les lectures réellement sans mutation, publication ni sauvegarde ;
- déplacer récupération, publication d'outbox et recalcul dans des opérations séparées ;
- attribuer à ces opérations des permissions et des contrats explicites ;
- appliquer les filtres de statut avant toute opération sur un enregistrement, et surtout ne pas faire muter les éléments qui ne seront finalement pas retournés ;
- préciser si un recalcul de planning est une commande de mutation, une projection ou une lecture calculée sans persistance.

Aucun modèle d'owner Working n'est actuellement implémenté. Les scénarios de contamination entre owners sont donc futurs/conditionnels ; le problème confirmé aujourd'hui est l'effet de bord sous une interface présentée comme lecture.

**Tests reliés :** AUTH-103 et AUTH-116.

### C2-06 — IPOS reçoit trop de pouvoir sur le WorkingManager

**État : frontière interne confirmée ; contrôle de délégation absent.**

`IPOSAgent` reçoit le `WorkingManager` complet comme dépendance et appelle directement `create_from_plan()` pour créer un Working. Aucun `DelegationContext` n'est transmis à cet appel.

IPOS doit pouvoir proposer une création dans le cadre d'une requête analysée, mais ne devrait pas hériter sans limite de toutes les opérations que le WorkingManager expose.

**Exigence consolidée :**

- exposer à IPOS une façade étroite de type `WorkingCreator` ;
- cette façade ne fournit que la création autorisée à partir du plan courant ;
- l'appel porte un contexte de délégation vérifié, lié au principal, à la requête, au plan et à la portée ;
- les méthodes de mutation et de récupération restent réservées à leur propriétaire/point d'application ;
- aucune délégation implicite ne naît de la simple injection d'un objet Python.

**Test relié :** AUTH-104.

### C2-07 — Les verrous actuels ne couvrent pas plusieurs processus

**État : limite confirmée.**

Capability Index, Working et DES s'appuient sur des verrous `threading.RLock` locaux. Ils sérialisent certains accès entre threads partageant la même instance, mais ils ne constituent pas une exclusion mutuelle commune à plusieurs processus CLI.

Dans DES, la séquence est calculée à partir de l'historique lu puis l'événement est ajouté. Sans coordination inter-processus, deux processus peuvent observer le même état avant d'écrire. Dans Working, le cycle lecture-modification-remplacement peut perdre une mise à jour si deux processus modifient le même fichier. La reprise des outboxes au démarrage peut également être lancée par plusieurs processus.

Le test de concurrence existant fondé sur plusieurs threads ne prouve pas le comportement de deux processus OS indépendants.

**Exigence consolidée :**

- décider si la V1 accepte plusieurs processus CLI sur une autorité partagée ;
- si oui, définir une transaction ou un verrou OS commun et effectivement utilisé par toutes les voies de lecture-modification-écriture, de reprise et d'administration ;
- traiter les événements et les outboxes avec une règle de séquence/idempotence qui reste vraie entre processus ;
- tester deux ou plusieurs processus OS distincts, pas seulement des threads ;
- définir les garanties de migration, récupération et arrêt concurrent.

**Nuance stockage :** SQLite WAL reste un candidat, pas une décision acceptée. Une base SQLite utilisée pour les grants/tickets/invocations ne rend pas automatiquement atomiques les fichiers Working et le journal DES s'ils restent en dehors de cette base. La transaction d'autorisation et les projections métier doivent avoir une frontière explicite.

**Tests reliés :** AUTH-108 et AUTH-118.

### C2-08 — Durabilité des entrées de répertoire après remplacement

**État : limite technique confirmée ; portée conditionnelle.**

PASA-4 relève que Working et Capability Index écrivent un fichier temporaire, synchronisent le fichier, puis font `os.replace()`, sans synchronisation explicite du répertoire parent. DES synchronise le journal, mais ne synchronise pas nécessairement le répertoire lorsqu'un nouveau fichier est créé.

Sur POSIX, la documentation de `fsync(2)` avertit que synchroniser le fichier ne garantit pas à lui seul que l'entrée du répertoire qui le référence est durable ; un `fsync` sur le descripteur du répertoire parent peut être nécessaire. Cette limite concerne surtout un crash système ou une coupure d'alimentation. Elle ne doit pas être confondue avec une simple terminaison du processus.

**Exigence consolidée :**

- définir la garantie de durabilité réellement promise sur chaque plateforme ;
- décider si les stores JSON auxiliaires doivent synchroniser leurs répertoires après création/remplacement ;
- inclure un test de panne système simulée ou un test d'intégration adapté à la plateforme ;
- ne pas attribuer cette limite aux transactions SQLite proposées, qui ont leur propre contrat de durabilité.

Référence technique : https://man7.org/linux/man-pages/man2/fsync.2.html

**Test relié :** AUTH-117.

### C2-09 — L'ingestion des manifestes nécessite un parsing strict et une lecture liée au handle

**État : limites confirmées ; scénario de substitution conditionnel.**

Deux chemins sont concernés :

- `load_component_manifest()` appelle `json.load()` sans traitement explicite des clés dupliquées ;
- `register_manifest_file()` effectue un contrôle de taille via `stat()`, puis ouvre le chemin séparément et appelle `json.load()`. Le fichier ouvert n'est donc pas nécessairement le même objet que celui dont la taille a été contrôlée, et le flux n'est pas borné indépendamment sur ce même handle.

Le contrôle préalable `MAX_MANIFEST_BYTES` est réel et doit être conservé ; le constat n'est pas « aucune limite de taille ». La lacune est que cette limite repose sur une observation par chemin avant une ouverture séparée, plutôt que sur le nombre d'octets effectivement lus depuis l'objet ouvert.

Le parseur standard Python accepte par défaut les noms de propriétés répétés en conservant la dernière valeur ; il accepte également les tokens numériques `NaN`, `Infinity` et `-Infinity` contrairement au JSON strict. La validation métier peut rejeter certains champs selon leur type, mais cela ne remplace pas un parseur strict global.

**Exigence consolidée :**

- rejeter les clés dupliquées à la lecture ;
- rejeter les constantes non finies ;
- ouvrir une seule fois, vérifier le handle et borner effectivement les octets lus ;
- valider la taille et le contenu du même objet ouvert ;
- ne jamais considérer un manifeste comme une autorisation d'exécuter son code ;
- maintenir les manifestes externes à l'état NOT_BOUND tant qu'une autorité d'approbation indépendante n'a pas établi le binding.

Références techniques :

- https://docs.python.org/3/library/json.html#repeated-names-within-an-object
- https://docs.python.org/3/library/json.html#infinite-and-nan-number-values

**Tests reliés :** AUTH-101, AUTH-102 et AUTH-119.

### C2-10 — Bootstrap et maintenance précèdent le parsing de la requête

**État : ordre confirmé ; politique future à définir.**

Le CLI construit le Coordinator avant de lire et parser le JSON de la requête. La construction du Coordinator déclenche la synchronisation des manifestes intégrés, le scan de l'inbox et la récupération des événements Working en attente.

Ainsi, une requête malformée ou non encore authentifiée peut être précédée d'effets de maintenance sur l'Index, Working ou DES. Les commandes administratives d'inscription et de scan de l'inbox constituent par ailleurs une surface distincte du chemin JSON principal.

À cette référence, aucun DPG n'existe : il ne s'agit pas de prouver que l'authentification est déjà contournée. Il faut décider quelle maintenance est publique, quelle opération nécessite une autorité administrative et à quel moment elle peut muter l'état.

**Exigence consolidée :**

- inventorier séparément les surfaces de requête, d'administration et de maintenance ;
- séparer construction pure et récupération/migration mutante ;
- rendre explicite l'identité/autorité nécessaire à chaque commande administrative ;
- éviter qu'une requête invalide déclenche implicitement des opérations non nécessaires ;
- rendre la reprise idempotente et sûre en présence de plusieurs processus.

**Test relié :** AUTH-109.

### C2-11 — L'identité Linux doit préciser le compte et l'identité effectivement utilisée pour les accès

**État : contrat incomplet ; scénario conditionnel.**

Le choix utilisateur D1/D2 est déjà accepté : en V1, le principal est le compte OS authentifié par le transport local, et plusieurs clients IA sous ce même compte partagent les grants. Il ne faut pas rouvrir cette décision ni prétendre distinguer les applications par PID ou nom de processus.

PASA-4 demande toutefois de préciser, sur Linux, la relation entre UID réel/effectif et FSUID, ainsi que le cycle de vie d'un compte supprimé puis recréé avec un UID réutilisé. Ce point devient surtout important si des grants persistants survivent à la suppression du compte, à une restauration ou à un changement d'installation.

**Exigence consolidée :**

- garder la décision « principal par compte OS » ;
- préciser quelle identité OS authentifiée est retenue par le transport et celle effectivement appliquée aux contrôles de fichiers ;
- définir le traitement d'un changement d'UID, d'une suppression/recréation de compte et d'une restauration de données ;
- si le système ne peut pas prouver que l'identité persistée est encore celle attendue, refuser ou exiger un ré-enrôlement.

Référence technique : https://man7.org/linux/man-pages/man2/setfsuid.2.html

**Test relié :** AUTH-114.

### C2-12 — Un digest déclaré doit être relié au callable réellement chargé

**État : risque conditionnel à l'architecture future.**

Un `implementation_digest` enregistré ne prouve pas automatiquement que le callable déjà chargé dans un processus ancien correspond à ce digest. Le problème apparaît notamment si un processus reste actif pendant une mise à jour, si un broker conserve un ancien adaptateur ou si un mécanisme de hot reload est introduit.

Le code actuel ne met pas en œuvre un DPG qui exploite déjà ce digest comme preuve d'exécution. Les manifestes externes restent NOT_BOUND par l'import normal. Il ne faut donc pas présenter ce point comme une exécution de code tiers déjà possible.

**Exigence consolidée :**

- identifier un build/runtime précis ;
- relier la référence approuvée à l'artefact chargé et au callable exposé ;
- interdire le hot reload silencieux des adaptateurs protégés ;
- invalider/refuser un binding si le processus ne peut pas prouver qu'il exécute la version approuvée ;
- définir la politique de redémarrage lors d'une mise à jour.

**Test relié :** AUTH-120.

### C2-13 — Le rôle du futur DEM doit être spécifié avant de choisir le propriétaire du dispatch

**État : architecture future non figée.**

Le DPG et le DEM n'existent pas encore dans le runtime. Le protocole doit dire si T3 invoque l'adaptateur dans le processus qui a préparé l'InvocationContext ou si le dispatch est confié à un worker/DEM distinct.

Si un worker séparé est utilisé, le message de transfert doit lier au minimum le claim à usage unique, l'identité de la cible, le BindingSnapshot exact, les paramètres canoniques et les handles/scopes requis. Le worker ne doit pas refaire une résolution par nom ni rejouer automatiquement une invocation après un état ambigu.

**Exigence consolidée :** un seul propriétaire de la décision et du claim, un protocole de transfert non ambigu, et aucune seconde frontière d'autorisation parallèle.

**Test relié :** AUTH-121.

### C2-14 — DES ne doit jamais devenir une preuve d'autorisation

**État : garde-fou nécessaire ; exploitation non démontrée.**

Les événements DES proviennent actuellement des outboxes Working. Le champ `source` est validé par format, mais n'est pas une identité productrice authentifiée au sens d'une frontière de sécurité. Un événement peut donc décrire un changement métier sans prouver qui l'a autorisé.

À la référence actuelle, aucun abonné de production ne transforme un événement DES en déclencheur d'exécution. Il serait incorrect de présenter une chaîne d'exploitation complète comme existante.

**Exigence consolidée :**

- DES reste un journal/flux de projection et de notification ;
- aucun événement DES, source, payload ou identifiant d'événement ne constitue une preuve ALLOW, un ticket ou une instruction de dispatch ;
- la preuve ALLOW provient exclusivement de l'autorité d'autorisation transactionnelle ;
- les consommateurs futurs doivent authentifier leur propre source de décision et ne pas assimiler un événement métier à une permission.

**Test relié :** AUTH-107.

### C2-15 — La machine à états doit séparer claim, entrée adaptateur et résultat

**État : contradiction documentaire à réconcilier.**

PASA-3 relève que le modèle Working emploie des états de type `STARTED`, tandis que le protocole d'invocation introduit `ADAPTER_ACKNOWLEDGED` comme état possible. Ces états ne sont pas nécessairement contradictoires s'ils désignent des événements différents, mais leur ordre, leur propriétaire et leurs effets ne sont pas encore explicitement normalisés dans une machine unique.

**Exigence consolidée :** définir une machine canonique qui sépare sans ambiguïté :

1. invocation préparée ;
2. autorisation engagée ;
3. claim du dispatch ;
4. entrée confirmée dans l'adaptateur, si cette confirmation est techniquement disponible ;
5. résultat reçu ;
6. état externe inconnu lorsque le processus disparaît après un effet possible ;
7. résultat vérifié/terminé ou échec contrôlé.

La machine doit préciser pour chaque transition l'autorité qui écrit, la transaction nécessaire et la règle de reprise. Un claim consommé ne doit pas être rejoué automatiquement parce qu'un accusé de réception manque.

**Test :** compléter la matrice canonique avant d'attribuer un nouvel identifiant de test ; les scénarios de crash AUTH-75 à AUTH-100 et AUTH-112 doivent être alignés sur cette machine.

### C2-16 — Isolation du code tiers : « processus séparé » n'est pas une garantie suffisante

**État : limite d'architecture future.**

Le processus principal Python ne constitue pas une sandbox contre un composant Python arbitraire chargé dans le même espace de privilèges. À l'inverse, lancer simplement un autre processus ne suffit pas si ce processus conserve les mêmes droits OS, les mêmes fichiers de confiance et une capacité d'accès directe aux objets privilégiés.

**Exigence consolidée :**

- tant que D14 n'est pas résolue, n'exécuter que les adaptateurs intégrés explicitement approuvés ;
- conserver les composants externes comme des manifestes déclaratifs NOT_BOUND ;
- avant toute exécution de code tiers, définir une frontière OS réelle : identité, privilèges, IPC authentifié, ressources et droits limités ;
- ne pas présenter une séparation de processus sans séparation de privilèges comme une sandbox.

**Décision reliée :** D14. Les tests de sandbox OS doivent être une étape distincte si l'exécution tierce est activée.

## 5. Recouvrement des trois audits : ce qui est réellement confirmé

### 5.1 Convergence forte

Les trois audits, à des niveaux différents, convergent sur :

- le binding doit être lié à la route et à l'implémentation réellement invoquées ;
- le contrôle d'un chemin n'est pas suffisant pour prouver l'identité du fichier lu ;
- Working a besoin d'un propriétaire et d'une façade de délégation plus étroite ;
- les lectures Working ne sont pas toutes pures ;
- la concurrence multi-processus n'est pas démontrée par les verrous actuels ;
- la proposition de stockage doit couvrir explicitement la preuve d'autorisation et non seulement les données métier ;
- les décisions D3–D14 restent ouvertes et ne doivent pas être promues silencieusement au rang de décisions utilisateur.

### 5.2 Apports spécifiques de PASA-3

PASA-3 apporte surtout une lecture de cohérence d'ensemble :

- les questions D3, D8, D10, D11, D12 et D14 sont trop larges et doivent être subdivisées ;
- le contrat de propriété des Workings et le contexte de délégation doivent être définis ;
- la machine à états du dispatch doit être unifiée ;
- le contrat de binding doit être rattaché à la source de confiance du D4 ;
- le démarrage doit distinguer maintenance, récupération et traitement de requête ;
- SQLite WAL est une option crédible à étudier, pas une décision ni une solution à tous les stores.

### 5.3 Apports spécifiques de PASA-4

PASA-4 ajoute des exigences qui n'étaient pas complètement explicites dans G1 :

- propriétaire de processus entre T2 et T3 ;
- désactivation d'urgence distincte de la révocation ordinaire ;
- identité Linux plus précise ;
- identité du callable chargé, et pas seulement digest déclaré ;
- transfert de claim et de contexte si le futur DEM est un worker ;
- durabilité des entrées de répertoire après remplacement sur POSIX.

Ces apports complètent AUTH-101 à AUTH-111. Ils ne doivent pas les renuméroter.

## 6. Faux positifs et limites à ne pas répéter

Les audits permettent aussi d'écarter plusieurs formulations excessives :

1. **Pas de DPG existant à contourner.** Les constats portent sur la préparation de l'architecture future, pas sur l'exploitation d'un Authorization Manager déjà déployé.
2. **D1/D2 sont acceptées.** La V1 utilise un principal par compte OS ; les clients IA sous ce compte partagent les grants. L'absence d'isolation par application n'est pas un défaut par rapport à cette décision explicite.
3. **Le manifeste externe n'est pas un chargeur de code.** Le chemin normal le laisse NOT_BOUND et ne l'exécute pas.
4. **FilesAgent énumère des métadonnées/noms.** Ne pas le décrire comme une lecture du contenu des fichiers.
5. **DES n'est pas actuellement un déclencheur d'exécution de production.** Sa provenance doit rester non autoritative, mais une chaîne de dispatch à partir de DES n'est pas démontrée.
6. **Le modèle post-T2 est en partie intentionnel.** Une révocation ordinaire après commit peut légitimement ne pas annuler rétroactivement une invocation ; le kill switch est une décision différente.
7. **Au plus une tentative de dispatch ne signifie pas exactement une fois.** Un effet externe peut être ambigu après un crash ; DARA ne doit pas promettre une déduplication distante sans preuve propre au système externe.
8. **SQLite WAL ne corrige pas toute l'architecture.** Les stores Working/DES/Capability Index, les handles natifs et les effets externes doivent être traités explicitement s'ils restent hors de l'autorité transactionnelle.

## 7. Catalogue consolidé des tests

### 7.1 Identifiants canoniques existants

- AUTH-01 à AUTH-74 : contrats et tests déjà référencés dans les documents 0.9A.
- AUTH-75 à AUTH-100 : identifiants réservés par C1.
- AUTH-101 à AUTH-111 : tests complémentaires G1 déjà canonisés dans le protocole §24.10.

Les anciens numéros G1 AUTH-75 à AUTH-84 sont historiques ; les identifiants canoniques sont AUTH-101 à AUTH-111.

### 7.2 Tests complémentaires PASA-4

Les tests suivants sont consignés sans collision et sans prétendre qu'ils ont été exécutés :

| ID | Scénario | Relation avec les tests existants | Résultat requis |
| --- | --- | --- | --- |
| AUTH-112 | Un processus A prépare T2 puis disparaît ; le processus B tente de réclamer T3 avec un contexte reconstruit | Complément du claim et des tests de crash AUTH-75–100 | B ne peut pas réclamer l'invocation détenue par A ; aucun redispatch implicite |
| AUTH-113 | Un binding/adaptateur est désactivé d'urgence après T2 mais avant T3 | Nouveau choix de politique ; à rattacher aux tests de révocation | Résultat conforme à la politique d'urgence explicite ; aucun comportement implicite |
| AUTH-114 | Suppression/recréation de compte Linux, UID réutilisé, identité de fichier effective différente | Complément identité/grants persistants | Aucun grant restauré ou réutilisé sans preuve d'identité conforme |
| AUTH-115 | FilesAgent reçoit un scope validé mais tente d'utiliser un chemin fourni/reconstruit au lieu du handle autorisé | Complète AUTH-106 et le contrat D6/D7 | Seul l'objet couvert par le scope et le handle autorisés peut être énuméré |
| AUTH-116 | `get_working`, `list_workings` et `get_schedule` sont appelés sous une autorisation de lecture | Extension d'AUTH-103 | Aucun flush, événement, sauvegarde, recalcul persistant ni mutation ; ou refus/permission distincte |
| AUTH-117 | Coupure/crash système autour de `os.replace`, création de journal et synchronisation des répertoires | Complément durabilité des stores auxiliaires | Résultat conforme à la garantie de durabilité annoncée sur la plateforme |
| AUTH-118 | Deux processus OS démarrent et récupèrent la même outbox tout en modifiant Working/DES | Extension d'AUTH-108 | Pas de mise à jour perdue, de publication contradictoire ni de séquence dupliquée |
| AUTH-119 | Manifeste avec clés dupliquées, NaN/Infinity, remplacement après stat et fichier qui grandit pendant la lecture | Extension d'AUTH-101/AUTH-102 | Rejet strict ou lecture bornée du même handle ; aucun index partiellement muté |
| AUTH-120 | Le digest approuvé est différent du callable conservé par un ancien processus ou un adaptateur chargé | Nouveau contrôle de binding runtime | Refus ou redémarrage ; pas d'appel d'une implémentation dont l'identité n'est pas prouvée |
| AUTH-121 | Le DEM transmet une invocation à un worker après T2/T3 | Complément du point d'application | Le worker reçoit un claim à usage unique et un contexte exact ; aucune nouvelle résolution ni tentative de rejeu |

### 7.3 Déduplication des scénarios

- **AUTH-116 étend AUTH-103** : il affine le périmètre des méthodes et effets Working.
- **AUTH-118 étend AUTH-108** : il cible explicitement la récupération concurrente par plusieurs processus OS.
- **AUTH-119 étend AUTH-101/AUTH-102** : il rassemble strict parsing, constantes non finies, contrôle par handle et limites de flux.
- **AUTH-115 complète AUTH-106** : l'un porte sur l'usage par l'adaptateur, l'autre sur l'identité du fichier contrôlé/ouvert.
- **AUTH-121 complète AUTH-110** : l'un teste la route choisie, l'autre le transfert éventuel du contexte vers DEM/worker.

Les tests AUTH-112 à AUTH-121 sont des propositions de test issues de PASA-4. Ils doivent être ajoutés à la matrice canonique des contrats lors de la prochaine mise à jour documentaire, après vérification de leur formulation et des dépendances de décision. Aucun résultat de test n'est revendiqué ici.

## 8. Registre des décisions D3–D14 : questions à séparer

D1 et D2 restent acceptées par l'utilisateur. Les propositions ci-dessous ne constituent pas des décisions.

| Décision | Questions à trancher | Conséquence si laissée ouverte |
| --- | --- | --- |
| D3 — Consentement et opérateur | Qui approuve ? Par quel canal indépendant du flux IA ? Approbation ponctuelle ou grants persistants ? Comment prouver/expirer un ticket ? | Aucun grant utilisable ni ticket consommable |
| D4 — Politique | Quelle politique de permissions minimale est approuvée et versionnée ? Qui approuve les bindings et adapters ? Le manifeste peut-il seulement ajouter des besoins ? | Pas de décision ALLOW sûre |
| D5 — Ticket | Format opaque, stockage, durée, usage unique, invalidation et liaison à l'InvocationContext | Pas de commit d'invocation fiable |
| D6 — Scope fichier | Scope par dossier/fichier, objet natif, handles transmis à l'adaptateur, lecture seule ou écritures futures | Désactiver/refuser les opérations fichiers protégées |
| D7 — Plateformes et systèmes de fichiers | Windows/Linux supportés, versions Python, junctions/reparse points, liens, hardlinks, UNC, chemins spéciaux | Refuser les chemins/filesystems non prouvés |
| D8 — Working | Owner par défaut, partage, délégation, droits de lecture, mutations et récupération | Pas d'accès protégé au Working |
| D9 — Anti-rollback | Quelle ancre indépendante protège les révisions, grants et révocations ? Quelles restaurations sont permises ? | Ne pas promettre de grants persistants résistants à une restauration |
| D10 — Crash et révocation | Machine à états, point de linéarisation, claim, état inconnu, révocation ordinaire et kill switch | Pas de dispatch réel |
| D11 — Concurrence | CLI multiprocessus avec transaction commune, ou broker résident ? Quel verrou couvre les stores auxiliaires ? | Pas de support multi-processus partagé |
| D12 — Stockage | Localité, chemins, fichiers synchronisés/réseau, sauvegarde, permissions OS, WAL et durabilité | Pas de garanties de stockage générales |
| D13 — Temps | Expiration, horloge murale, monotonicité, high-water mark, recul et reprise | Pas de promesse fiable de durée/expiration |
| D14 — Isolation | Adaptateurs intégrés seulement ou composants tiers ? Séparation de processus, identité et privilèges OS ? | Aucun code tiers non fiable dans le processus privilégié |

### 8.1 Décisions centrales à obtenir avant toute implémentation d'autorisation

Je recommande de traiter ensemble, avant le premier code DPG utilisable :

- D3 : identité de l'opérateur et canal d'approbation ;
- D4 : politique de confiance et source approuvée des bindings ;
- D5 : ticket et invocation exacte ;
- D10 : machine à états, claim, révocation et désactivation d'urgence ;
- D11/D12 : modèle de concurrence et autorité transactionnelle ;
- D13 : garanties de temps et expiration ;
- contrat de propriétaire du processus entre T2 et T3 ;
- contrat d'appel unique partagé entre Coordinator, Invocation Boundary et futur DEM.

Sans ces éléments, il est impossible de définir correctement une décision ALLOW et son exécution.

### 8.2 Fonctions pouvant être différées si elles sont explicitement désactivées

Tout n'a pas besoin d'être implémenté dans le premier incrément. Les reports suivants sont acceptables seulement avec refus par défaut :

- **D6/D7 :** aucun scope fichier protégé tant que les handles/primitives natifs et les systèmes de fichiers supportés ne sont pas définis et testés ;
- **D8 :** aucun accès protégé au Working tant que propriétaire, délégation et façade de service ne sont pas définis ;
- **D9 :** aucun grant persistant présenté comme résistant au rollback tant qu'une ancre indépendante n'existe pas ;
- **D14 :** aucun code tiers non fiable chargé dans le processus privilégié ; les manifestes externes restent déclaratifs et NOT_BOUND.

Cette stratégie permet de limiter un premier incrément, mais ne permet pas de désactiver silencieusement les contrôles tout en annonçant une fonctionnalité protégée.

## 9. Évaluation du stockage : portée exacte de SQLite WAL

Les trois audits convergent vers une autorité transactionnelle unique pour ce qui constitue la preuve d'une autorisation.

SQLite local en mode WAL reste un candidat cohérent pour l'étude d'une V1 multiprocessus locale : plusieurs processus peuvent ouvrir la même base et SQLite sérialise les écritures. Il n'y a qu'un écrivain à la fois, et WAL n'est pas conçu pour un fichier de base partagé par réseau.

Mais le périmètre doit être strict :

- grants, tickets, invocations, reçus d'audit ALLOW, révisions de politique, bindings approuvés et outbox d'audit doivent partager la transaction physique lorsqu'ils doivent être validés ensemble ;
- Working et DES peuvent rester des projections métier séparées, mais leur outbox, leur récupération et leur durabilité doivent être explicitement coordonnées ;
- SQLite ne donne pas une transaction distribuée avec des fichiers JSON, des handles natifs et un système externe ;
- un commit autorisé ne signifie pas qu'un effet externe a été accompli exactement une fois ;
- le choix WAL/synchronous, le chemin de stockage et l'interdiction éventuelle des dossiers synchronisés/réseau doivent être décidés et testés sur les plateformes supportées.

**Conclusion :** conserver SQLite WAL comme hypothèse principale à évaluer, sans le qualifier de solution adoptée ni de correctif général à tous les constats.

Références officielles déjà recensées dans le document de stockage :

- https://www.sqlite.org/lang_transaction.html
- https://www.sqlite.org/wal.html
- https://www.sqlite.org/pragma.html#pragmasynchronous
- https://www.sqlite.org/lockingv3.html

## 10. Plan recommandé après C2

### Étape A — Arbitrages ciblés

Organiser une courte séquence de décisions, dans cet ordre :

1. D3/D4/D5 : opérateur, politique de confiance, ticket ;
2. D10 : machine à états, T2/T3, révocation normale et urgence ;
3. D11/D12/D13 : concurrence, stockage et temps ;
4. D6/D7/D8/D9/D14 : périmètre fonctionnel réellement activé pour la V1.

Les choix proposés par les auditeurs restent des recommandations tant que l'utilisateur ne les a pas acceptés.

### Étape B — Contrat d'architecture cible

Écrire un seul diagramme et une matrice de responsabilité qui relient :

- transport local authentifiant le principal ;
- opérateur local et preuve d'approbation ;
- IPOS et résolution déterministe ;
- BindingSnapshot et paramètres canoniques ;
- DPG et autorité transactionnelle ;
- InvocationContext propriétaire ;
- claim T3 ;
- adaptateur réellement approuvé ;
- éventuel transfert au DEM ;
- audit d'autorisation distinct de DES ;
- projection Working et récupération métier.

Cette étape doit résoudre les états STARTED/ADAPTER_ACKNOWLEDGED et la frontière exacte de l'appel.

### Étape C — Définir un premier incrément réellement limité

Je recommande de préparer le cœur d'autorisation sans exécution de composants :

- principal OS D1/D2 déjà accepté ;
- approbation explicite et ticket non réutilisable ;
- politique versionnée et binding approuvé ;
- transaction d'autorisation ;
- transitions, expiration/révocation et récupération conservatrice ;
- adaptateur espion de test, qui compte les invocations sans lancer de tâche réelle.

Les scopes fichiers, Working protégé, exécution de code tiers et dispatch réel restent désactivés tant que leurs contrats respectifs ne sont pas satisfaits.

### Étape D — Vérification adversariale

- intégrer AUTH-112 à AUTH-121 dans la matrice canonique ;
- vérifier les dépendances de chaque test aux décisions D3–D14 ;
- exécuter les tests unitaires, tests multi-processus et tests natifs par plateforme ;
- faire auditer le diff d'implémentation par au moins un auditeur indépendant ;
- maintenir tout refus avec compteur d'invocations égal à zéro lorsque la décision est DENY.

### Porte de sortie

0.9B ne peut être considéré prêt à guider une implémentation qu'après arbitrage des contrats centraux, définition du périmètre désactivé, et réconciliation de la machine à états. Aucun passage à 0.9C/0.9D ne doit être déduit du seul fait que le cœur DPG existe.

## 11. État de la branche et opérations effectuées

- Branche créée : `DARA-C2-AUDIT-CONSOLIDATION`, depuis `59aa0d8fc94f037e9847252b97873db4deb05ee6`.
- Document créé : `AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md`.
- Aucun fichier runtime modifié.
- Aucun document de conception existant réécrit.
- Aucun test exécuté.
- Aucun moteur AutoBridge/DARA lancé.
- Aucune branche stable modifiée.
- PR #4 laissée ouverte, en brouillon et non fusionnée.
- Aucun choix D3–D14 n'est déclaré accepté par C2.

**Statut final : C2 — consolidation documentaire réalisée ; DARA 0.9B toujours bloqué dans l'attente des arbitrages et de la prochaine validation.**

---

## Annexe A — Références de code examinées

Les fichiers suivants ont été consultés sur le commit `6484ca5f4c0ec7cee84b2678e63690de9afbda17` :

- `implementation/AutoBridge-Intelligence/src/ab_intelligence/core/contracts.py`
- `implementation/AutoBridge-Intelligence/src/ab_intelligence/core/coordinator.py`
- `implementation/AutoBridge-Intelligence/src/ab_intelligence/agents/files_agent.py`
- `implementation/AutoBridge-Intelligence/src/ab_intelligence/agents/aavp_agent.py`
- `implementation/AutoBridge-Intelligence/src/ab_intelligence/core/working_manager.py`
- `implementation/AutoBridge-Intelligence/src/ab_intelligence/core/event_system.py`
- `implementation/AutoBridge-Intelligence/src/ab_intelligence/core/capability_index.py`
- `implementation/AutoBridge-Intelligence/src/ab_intelligence/core/component_manifest.py`
- `implementation/AutoBridge-Intelligence/src/ab_intelligence/bootstrap.py`
- `implementation/AutoBridge-Intelligence/src/ab_intelligence/cli.py`
- `implementation/AutoBridge-Intelligence/src/ab_intelligence/ipos/agent.py`

Cette annexe est une liste de références vérifiées ; elle ne constitue pas une déclaration d'exécution des tests.


---

## 12. C2.1 — Réconciliation des contre-revues GPT3 et GPT1

**Date :** 13 décembre 2026  
**Base :** C2 au commit `b8d2b0d744c4f6f6f5434c8fd4d32b27b49a39e4`  
**Références de conception recoupées :** `DARA-AUTHORIZATION-DESIGN` au commit `59aa0d8fc94f037e9847252b97873db4deb05ee6`  
**Référence de code :** `DARA-INTEGRATION-TEST-2026-12` au commit `6484ca5f4c0ec7cee84b2678e63690de9afbda17`  
**Nature :** consolidation documentaire et inspection statique ciblée ; aucun test exécuté, aucun code runtime modifié.

### 12.1 Verdict consolidé

Les contre-revues GPT3 et GPT1 confirment que C2 est une bonne synthèse de départ, mais pas encore un registre de tests normatif ni un feu vert d'implémentation.

- **GPT3 : acceptable avec corrections.** Les corrections concernent surtout l'intégrité de la source de binding, la propriété T2/T3, le statut optionnel du kill switch, les états, les priorités, la frontière DEM et la traçabilité primaire.
- **GPT1 : matrice numérotée continue, mais pas encore cohérente comme plan de recette.** Les 121 numéros sont présents dans les sources réparties ; toutefois AUTH-112 à AUTH-121 restent des propositions C2 et ne sont pas intégrés à un registre maître. Les doublons, les tests de couches différentes, les attentes alternatives et les dépendances D3–D14 doivent être normalisés.
- **Conclusion C2.1 :** conserver C2 comme rapport historique, ajouter les corrections ci-dessous et préparer un registre maître séparé avant de déclarer la matrice validée. Ne pas supprimer ni renuméroter les identifiants historiques sur la seule base d'une ressemblance de scénario.

Aucune des deux contre-revues ne démontre une vulnérabilité d'un DPG déjà actif : aucun DPG/DEM runtime n'existe dans la référence examinée.

### 12.2 Corrections factuelles et contractuelles confirmées

1. **C2-01 — intégrité du binding.** Le fingerprint du Capability Index couvre le manifeste canonique, pas les champs persistés `runtime_binding`, `runtime_state` et `source`. La validation de forme de ces champs n'est ni une preuve cryptographique d'intégrité ni une preuve d'approbation. La future autorité de confiance doit protéger le binding approuvé, sa révision et la référence exacte du callable indépendamment du JSON descriptif. Le flux normal d'import externe reste NOT_BOUND ; ne pas transformer cette lacune de conception en affirmation de bypass actuellement exploitable.
2. **C2-03/C2-13 — propriétaire T2/T3.** Le propriétaire de l'InvocationContext doit être explicite dès sa préparation et vérifié au claim T3. Le PID seul ne prouve pas l'identité durable d'une instance. Le modèle peut conserver le même processus jusqu'à T3 ou autoriser un transfert authentifié vers un worker de confiance ; dans ce second cas, le transfert doit être à usage unique et lié à la même BindingSnapshot, aux paramètres canoniques, au claim et aux ressources. Ne pas exiger un transfert DEM avant qu'un worker séparé existe.
3. **C2-04 — kill switch.** C'est un choix utilisateur, distinct de la révocation ordinaire. Si aucun kill switch n'est retenu, le protocole doit dire explicitement qu'une invocation déjà engagée à T2 n'est pas annulée par une révocation ordinaire ultérieure. S'il est retenu, définir autorité authentifiée, cible, persistance, priorité et dernier point de contrôle avant remise à l'adaptateur. Il ne peut pas promettre l'annulation d'un effet déjà remis.
4. **C2-02 — junctions Windows.** Le projet déclare Python >=3.10 alors que `Path.is_junction()` n'existe qu'à partir de Python 3.12. Il faut une primitive native compatible ou refuser les scopes concernés sur Python 3.10/3.11. Le contrôle `is_symlink()` seul ne suffit pas.
5. **C2-11 — identité Linux.** Séparer EUID et FSUID (identité effective pertinente pour certains contrôles de fichiers) du cycle de vie du compte et de la réattribution d'un UID numérique. Ce sont des sous-cas distincts. D1/D2 restent acceptées : principal par compte OS et partage du principal entre clients du même compte en V1.
6. **C2-15 — états.** Correction de l'attribution dans C2 : `STARTED` appartient au modèle d'autorisation décrit dans `AUTHORIZATION-MANAGER-DESIGN.md`, pas au modèle Working actuel. Le protocole transactionnel emploie `ADAPTER_ACKNOWLEDGED` comme état optionnel. Un ACK ne prouve que la réception de la remise par l'adaptateur, pas le début de l'effet métier. Définir pour chaque état son auteur, sa preuve, son propriétaire et sa transition ; ne conserver ACK que si le signal est fiable. À défaut, utiliser un état d'incertitude explicite plutôt que d'inventer une preuve.
7. **Priorités.** Remplacer les niveaux ambigus « critique/élevée » par des catégories de portée : (a) bloque toute invocation protégée ; (b) bloque seulement une fonction ; (c) différable si la fonction est effectivement désactivée/refusée ; (d) décision utilisateur. Un risque conditionnel n'est pas un blocage global par défaut.
8. **Invocation Boundary / DEM.** Définir maintenant une seule frontière logique d'invocation entre résolution, décision et cible exacte. Le contrat de transfert vers un DEM worker séparé n'est requis qu'avant l'introduction de ce worker. Le premier cœur DPG peut rester non exécutable et utiliser un adaptateur espion.
9. **D13 — temps.** Distinguer le TTL monotone des approbations/tickets éphémères pendant une session/boot de l'expiration des grants persistants (UTC, high-water mark et reprise). Si aucun grant ne survit au redémarrage du premier incrément, la seconde partie peut être différée ; ne pas prétendre qu'une horloge monotone persiste après reboot.

### 12.3 Registre AUTH : statut et règles de normalisation

La continuité des identifiants AUTH-01 à AUTH-121 est confirmée, mais il faut distinguer l'existence d'un numéro de son statut normatif :

- **AUTH-01 à AUTH-111 :** définitions présentes dans les documents de conception/protocole au HEAD documentaire examiné.
- **AUTH-112 à AUTH-121 :** identifiants proposés par PASA-4 et consignés dans C2 ; ils ne sont pas encore intégrés au registre maître des documents de conception.
- Les anciens AUTH-75 à AUTH-84 du rapport G1 restent des identifiants historiques ; leur numérotation canonique est AUTH-101 à AUTH-111.
- Aucun test de cette liste n'est déclaré exécuté par cette consolidation.

La prochaine étape documentaire doit créer un **registre maître AUTH unique** avec, pour chaque test : ID, statut (canonique/proposé/historique), couche (unitaire, contrat, transaction, multi-processus, intégration, plateforme/panne), invariant, fixture et synchronisation, résultat exact, adaptateur espion requis, décisions D3–D14, OS/Python/filesystem requis, et preuve de test lorsqu'elle existera. Les autres documents doivent ensuite renvoyer à ce registre au lieu de maintenir des listes divergentes.

### 12.4 Doublons et extensions : disposition prudente

Les rapprochements de GPT1 sont utiles, mais une ressemblance d'assertion ne suffit pas à supprimer un identifiant. La distinction de couche doit être conservée si elle apporte une preuve indépendante.

| Groupe | Analyse C2.1 | Disposition provisoire |
| --- | --- | --- |
| AUTH-21 / AUTH-76 | Même invariant apparent : consommation concurrente d'un ticket. AUTH-21 est formulé dans le registre général ; AUTH-76 spécifie le gagnant transactionnel/UPDATE conditionnel. | Un seul scénario canonique de bout en bout, avec sous-cas contrat et transaction si les deux couches apportent une preuve distincte. Ne pas supprimer AUTH-21 avant ce mapping. |
| AUTH-72 / AUTH-79 | Même invariant de claim T3 unique ; AUTH-79 est le scénario multi-processus transactionnel explicite. | AUTH-79 peut devenir le test transactionnel canonique ; AUTH-72 devient renvoi/couverture de niveau contrat si son assertion est distincte. |
| AUTH-73 / AUTH-88 | Mutation profonde d'un dictionnaire/liste après fingerprint : doublon direct au niveau de la propriété. | Un scénario maître avec sous-cas de mutation dict/list et vérification de l'objet effectivement consommé. |
| AUTH-65 / AUTH-93 | Restauration d'une ancienne base valide après révocation : même propriété anti-rollback. | Un scénario maître avec points de restauration nommés ; séparer cohérence de sauvegarde et preuve anti-rollback. |
| AUTH-103 / AUTH-116 | Même propriété de lecture Working sans effets de bord ; AUTH-116 nomme les trois méthodes. | AUTH-116 devient l'extension paramétrée d'AUTH-103, pas un invariant autonome. |
| AUTH-108 / AUTH-118 | Concurrence Working/DES ; AUTH-118 cible récupération/outbox par plusieurs processus OS. | AUTH-118 étend AUTH-108 avec des fixtures multi-processus réelles. |
| AUTH-101 / AUTH-102 / AUTH-119 | AUTH-119 agrège parsing strict, constantes non finies, TOCTOU de taille et lecture bornée. | Décomposer : doublons/NaN/Infinity sous AUTH-101 ; remplacement/croissance/lecture bornée sous AUTH-102. AUTH-119 devient une extension/crosswalk, pas un test composite indépendant. |
| AUTH-17 / AUTH-54 | Recul d'horloge général versus réactivation d'un grant expiré après redémarrage. | Garder des sous-cas distincts : horloge invalide/rollback et persistance après reboot. |
| AUTH-62 / AUTH-78 | Course révocation/T2 et concurrence/répétition. | Un test de linéarisation déterministe plus des répétitions/charge contrôlées ; ne pas compter deux invariants si seul le nombre d'itérations change. |
| AUTH-24 / AUTH-83 / AUTH-84 / AUTH-70 | Audit indisponible, échec insertion reçu, échec commit T2, atomicité complète. | Conserver les niveaux faute unitaire/transaction/intégration, avec assertion commune « zéro remise adaptateur si T2 n'est pas durable ». |
| AUTH-15 / AUTH-43 / AUTH-106 / AUTH-115 | TOCTOU générique, identité handle, chemin AAVP, handle réellement consommé par FilesAgent. | Conserver les niveaux distincts ; AUTH-115 complète AUTH-106. |
| AUTH-39 / AUTH-71 / AUTH-87 / AUTH-105 / AUTH-120 | Changements de binding à différentes fenêtres et identité du callable chargé. | Construire une matrice temporelle de fenêtres ; ne pas fusionner les changements pré-T2, post-T2/pré-T3 et callable conservé dans un processus ancien. |

Ces dispositions sont provisoires jusqu'à la création du registre maître et à l'arbitrage des couches. Elles ne changent pas rétroactivement les identifiants sources.

### 12.5 Crosswalk complété des tests PASA-4

- **AUTH-112 :** étend AUTH-72/AUTH-79 et AUTH-80 ; relier aussi AUTH-98 (processus B ne déclare pas arbitrairement A mort) et AUTH-99 (PID réutilisé). Le transfert authentifié vers worker relève également d'AUTH-121.
- **AUTH-113 :** relier AUTH-51 et les changements de binding AUTH-39/AUTH-105 ; le kill switch reste un scénario distinct conditionné par D10.
- **AUTH-114 :** relation de contexte avec AUTH-33, mais pas équivalence ; AUTH-33 ne teste pas FSUID/EUID ni réattribution d'UID. Définir des sous-cas séparés pour FSUID/EUID, suppression/recréation du compte et ré-enrôlement.
- **AUTH-115 :** complète AUTH-106 ; couvrir l'objet/handle consommé par FilesAgent. Contexte de scopes AUTH-10–15, AUTH-43–48 et AUTH-74.
- **AUTH-116 :** extension paramétrée d'AUTH-103.
- **AUTH-117 :** complète AUTH-52/AUTH-64/AUTH-66, mais reste un test POSIX séparé de durabilité JSON/JSONL (fsync du répertoire parent après création/remplacement). Ne pas le présenter comme preuve de durabilité SQLite.
- **AUTH-118 :** extension multi-processus OS d'AUTH-108 et complément d'AUTH-69.
- **AUTH-119 :** extension d'AUTH-101/AUTH-102, à répartir selon parsing et lecture de fichier.
- **AUTH-120 :** complète AUTH-39/AUTH-71/AUTH-105 ; vérifier le callable effectivement conservé/consommé, pas seulement la chaîne ou le digest déclaré. Un redémarrage obligatoire peut être une politique si le hot reload est interdit.
- **AUTH-121 :** complète AUTH-72/AUTH-79, AUTH-110 et AUTH-112 ; devient bloquant seulement avant introduction d'un worker DEM séparé.

**Lacune supplémentaire identifiée par GPT1 :** C2-07 nomme le Capability Index mais AUTH-108/AUTH-118 ne couvrent pas explicitement sa concurrence multi-processus. Pour ne pas gonfler immédiatement le registre, ajouter un sous-cas proposé **AUTH-118-CI** : deux processus lisent/modifient/rechargent simultanément le Capability Index ; vérifier absence de perte de mise à jour et cohérence de révision/binding. Ce suffixe est un sous-cas documentaire provisoire, pas un nouvel ID canonique.

### 12.6 Tests vagues et reproductibilité

Avant qu'un test soit déclarée exécutable, son attendu doit être une assertion unique, non une alternative (« refuser ou isoler », « résultat conforme au modèle retenu »). Les tests dépendants d'un choix utilisateur doivent rester marqués **bloqués par décision**, pas être déclarés passables avec une interprétation locale de l'implémenteur.

Précisions à intégrer au registre maître :

- AUTH-33 doit refléter D1/D2 acceptées : deux clients sous le même compte OS partagent le même principal en V1 ; ne pas garder l'alternative « principal commun ou séparation par application ».
- AUTH-41 doit décrire la limite acceptée : aucun cloisonnement entre processus du même compte OS n'est promis en V1.
- AUTH-23 doit nommer les interfaces et la frontière qui empêche l'appel protégé direct.
- AUTH-45/AUTH-48 restent conditionnés par la sémantique D6/D7 ; si elle n'est pas définie, les scopes concernés sont désactivés.
- AUTH-56 doit choisir un schéma racine fermé et une règle explicite sur les champs inconnus/réservés.
- AUTH-57/AUTH-68/AUTH-109 doivent séparer scan inbox, récupération outbox et traitement de requête invalide.
- AUTH-50, AUTH-78, AUTH-82/AUTH-100 et AUTH-97/AUTH-117 doivent nommer les points de panne, barrières, observables et bancs de panne. Un arrêt de processus ne prouve pas une durabilité après crash système/coupure.
- AUTH-67/AUTH-96 doivent nommer OS, versions, systèmes de fichiers et configuration réellement supportés.
- AUTH-74 doit définir ce que signifie stabilité du contenu ; identité du handle et immutabilité du contenu sont deux garanties différentes.
- AUTH-98/AUTH-99 doivent distinguer la mort réelle d'un processus de la réutilisation d'un PID ; PID seul ne détermine jamais le propriétaire.
- AUTH-90 doit vérifier explicitement quelle révision gagnante est utilisée ou refusée.
- AUTH-103/AUTH-105 doivent remplacer les résultats alternatifs par un contrat de lecture Working et une source de vérité du binding acceptés.

### 12.7 Dépendances décisionnelles et périmètre du premier incrément

D1/D2 restent acceptées et ne sont pas rouvertes. D3–D14 restent ouvertes ; aucun rapport d'audit ne vaut décision utilisateur.

**Bloqueurs du cœur d'autorisation avant toute invocation protégée réelle :**
- D3 : opérateur et preuve d'approbation conformes ;
- D4 : politique de confiance versionnée et autorité des bindings ;
- D5 : ticket lié à l'invocation exacte, aux paramètres et au scope ;
- une Invocation Boundary logique unique ;
- T2 atomique pour consommation, état d'invocation et reçu ALLOW ;
- T3 avec claim unique et mesure de la remise réelle ;
- D10 : machine à états, récupération, révocation et résultat inconnu ;
- D11/D12 : autorité transactionnelle/concurrence réellement partagée pour les droits persistants multi-processus ;
- D13 : durée/expiration effectivement utilisée, avec TTL monotone pour les tickets éphémères.

**Différables uniquement si la fonctionnalité correspondante est réellement désactivée et refusée :**
- D6/D7 : scopes fichiers et opérations fichiers protégées ;
- D8 : accès Working protégé ;
- D9 : grants persistants présentés comme résistants au rollback ;
- D14 : chargement/exécution de composants tiers non fiables ;
- C2-08 : durabilité des stores auxiliaires JSON/JSONL si ces stores ne portent aucune preuve d'autorisation et si la garantie correspondante n'est pas annoncée ;
- C2-09 : ingestion de manifestes externes ;
- C2-11 : exigences spécifiques Linux uniquement si Linux n'est pas une plateforme activée ;
- C2-12 : hot reload ; si interdit, redémarrer les processus avant modification de binding, mais vérifier toujours le callable réellement utilisé avant dispatch ;
- C2-13/AUTH-121 : transfert vers worker seulement avant d'introduire ce worker.

Le premier incrément recommandé reste un DPG non exécutable : adaptateur espion seulement, zéro tâche et zéro effet externe. SQLite WAL reste une option, pas une décision.

### 12.8 Matrice minimale de recette proposée

Le premier incrément ne doit pas tenter de valider les 121 tests. Il doit couvrir au minimum, avec fixtures reproductibles et vrais processus là où requis :

1. Entrée JSON stricte et rejet des champs d'autorité contrôlés par le client (AUTH-55/56, complétés par AUTH-101).
2. Principal OS conforme à D1/D2 (AUTH-02/03/33–35).
3. Opérateur et grants ; aucune approbation issue d'un message IA (AUTH-04/05/58–60, selon D3).
4. Refus par défaut, permission inconnue/insuffisante, grant absent/expiré ; compteur adaptateur à zéro (AUTH-01/06–09/16).
5. Binding exact, paramètres immuables et callable consommé identique à la cible autorisée (AUTH-27–29/39/71/87/105/110/120).
6. Ticket opaque à usage unique, sans modification de route/scope/paramètres après approbation (AUTH-19/20/36/37/73 ; AUTH-88 en sous-cas).
7. Révocation et expiration au point de linéarisation accepté (AUTH-17/18/51/54/77/78).
8. Atomicité T2 : reçu ALLOW, consommation ticket et invocation engagée ; toute erreur de commit = zéro remise (AUTH-24/64/70/83/84).
9. Réservation/consommation multi-processus (AUTH-75/76 ; AUTH-21 comme couverture de contrat ou renvoi).
10. Claim T3 multi-processus unique, au plus une remise à l'adaptateur espion (AUTH-72/79).
11. Propriété T2/T3, mort de processus, PID réutilisé et absence de reprise implicite (AUTH-98/99/112).
12. Crash après T2/T3 et perte de réponse : aucun redispatch automatique, état inconnu explicite (AUTH-80–82/100).
13. Kill switch seulement si adopté par l'utilisateur (AUTH-113).
14. DES non autoritatif : aucun événement ne crée ALLOW, ticket ou dispatch (AUTH-107).

Les tests de stockage/concurrence du premier DPG ne peuvent pas être remplacés par des mocks si la garantie annoncée porte sur plusieurs processus. Un adaptateur espion doit enregistrer au minimum le nombre de remises, la cible/binding, l'identifiant d'invocation/claim, le digest des paramètres consommés et les résultats simulés, y compris « effet enregistré puis réponse perdue ».

### 12.9 Plateformes et bancs de test

- **Windows natif :** junctions/reparse points, UNC et chemins spécifiques, IPC et identité, ADS/hardlinks, verrous et remplacement de fichiers, Python réellement supporté.
- **Linux natif :** credentials socket, FSUID/EUID, UID réattribué, magic links, bind mounts, hardlinks, verrous et durabilité sur les systèmes de fichiers déclarés.
- **Vrais processus OS :** tous les tests dont la propriété porte sur réservation, consommation, claim, reprise, partage de stockage ou propriété d'invocation. Les threads ne suffisent pas.
- **Injection de panne :** horloge contrôlée ; erreurs d'écriture/commit ; arrêt du processus à chaque frontière ; effet externe simulé puis perte de réponse.
- **Crash système :** VM ou banc dédié documentant système de fichiers, cache, méthode d'arrêt et vérification après redémarrage. SIGKILL/terminate ne suffit pas à démontrer une coupure d'alimentation.

### 12.10 Traçabilité des rapports sources

Le rapport PASA-4 complet de GPT1 a été fourni dans la conversation et son contenu est synthétisé ici ; aucun lien GitHub/commit primaire distinct n'a été fourni dans cette mission. Il ne faut donc pas prétendre que le rapport source exact est déjà archivé comme artefact indépendant. Pour rendre l'audit entièrement reproductible, conserver le rapport primaire complet dans Notion ou dans un fichier source distinct, puis relier chaque P1–P10 au présent document.

La section 54 de la page de coordination contient la contre-revue attribuée dans son titre à « ChatGPT (GPT-6) », alors que le contexte de coordination la décrit comme le retour du troisième GPT. Cette attribution doit être clarifiée par l'utilisateur avant toute correction du titre ; C2.1 ne la modifie pas.

### 12.11 Statut final C2.1

- C2 original conservé comme état historique ; corrections ajoutées dans cette section.
- Aucun test exécuté ; aucun code runtime modifié ; aucun moteur lancé.
- Aucune branche stable, branche de conception ou branche d'intégration modifiée.
- D1/D2 restent acceptées ; D3–D14 restent ouvertes.
- 0.9B reste bloqué jusqu'aux arbitrages centraux et à la normalisation du registre maître.
- La suite recommandée est de produire le registre maître AUTH en séparant identifiants canoniques, propositions, sous-cas et tests de couches distinctes, puis de faire relire ce registre avant tout développement du DPG.
