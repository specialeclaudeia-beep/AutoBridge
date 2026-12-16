# DARA-F04-01 · Reprise des Workings et contrôle de l'outbox O1

16 décembre 2026 · Branche locale `DARA-F04-01` · PROPOSAL — NOT APPROVED

**Les douze dommages du mandat ont été reproduits puis isolés.** Pour chacun, deux initialisations successives du coordinateur laissent le fichier défectueux intact et son journal vide. Les deux voisins récupèrent chacun trois événements dans l'ordre, une seule fois. La restauration des octets d'origine rend au troisième Working sa disponibilité et permet de livrer ses propres événements.

## Provenance et périmètre

| Référence | Valeur |
| --- | --- |
| Dépôt source local | `reprise02`, branche `DARA-C15-C16-02` |
| Parent imposé et vérifié | `01a0990474e6ccf5a5741628065f02442cb19de1` |
| Arbre du parent | `0081635cea5a05b6cee338976b2b359add2e2b2d` |
| Environnement | Windows, CPython 3.15.2, MSC v.1951, AMD64 |
| Référence avant correction | 193 sur 193 |
| Référence après correction | 193 sur 193 |
| Nouveaux tests séparés | 26 sur 26 |
| Total distinct après correction | 219 réussites, zéro échec, zéro erreur, zéro test ignoré |

La base a été contrôlée propre avant copie. Le travail a eu lieu dans un clone local indépendant, sans liens physiques vers les objets de la base. Le SHA du commit contenant ce rapport, son parent, son arbre et les SHA-256 sont fournis dans le manifeste de livraison. On peut relire les identifiants par `git log -1 --format="%H %P %T"` dans le clone livré.

Références lues avant modification — [mandat GPT2](https://app.notion.com/p/43882c44f6f681818011da0d4370f6a8), [critères F04](https://app.notion.com/p/43782c44f6f6814eb576f8c112423622), [sept dommages, section 4 de Claude](https://app.notion.com/p/43782c44f6f681358524e899c2ae8261) et [observation O1](https://app.notion.com/p/43882c44f6f6813ead16c425e3754c31).

## Ce que la sonde a observé

Chaque scénario prépare trois Workings distincts sur stockage temporaire. Une interruption simulée du DES laisse les événements de création, pause et reprise en attente. Seul le fichier central, après tri des identifiants, est modifié par le test. Aucune tâche n'est exécutée. Les triplets comptent les événements persistés par fichier dans l'ordre voisin gauche, fichier central, voisin droit.

| Dommage | Avant correction | Après correction et diagnostic |
| --- | --- | --- |
| JSON tronqué | Arrêt, 3 / 0 / 0 | 3 / 0 / 3 · INVALID_WORKING_JSON |
| Fichier vide | Arrêt, 3 / 0 / 0 | 3 / 0 / 3 · INVALID_WORKING_JSON |
| Dernière accolade absente | Arrêt, 3 / 0 / 0 | 3 / 0 / 3 · INVALID_WORKING_JSON |
| UTF-8 invalide | Arrêt, 3 / 0 / 0 | 3 / 0 / 3 · INVALID_WORKING_UTF8 |
| JSON non objet | Arrêt, 3 / 0 / 0 | 3 / 0 / 3 · INVALID_WORKING_STRUCTURE |
| Identifiant interne discordant | Arrêt, 3 / 0 / 0 | 3 / 0 / 3 · INVALID_WORKING_STRUCTURE |
| Protocole Working inconnu | Arrêt, 3 / 0 / 0 | 3 / 0 / 3 · INCOMPATIBLE_PROTOCOL |
| Outbox nulle, texte, liste de textes | Arrêt dans les trois cas, 3 / 0 / 0 | 3 / 0 / 3 dans chaque cas · INVALID_EVENT_OUTBOX |
| Entrée incomplète `{}` | Démarrage, 3 / 0 / 3, erreur de champ absorbée comme panne de livraison | 3 / 0 / 3 · INVALID_EVENT_OUTBOX et accès bloqué |
| Entrée valide puis texte | Arrêt, 3 / 1 / 0 et fichier réécrit | 3 / 0 / 3 · INVALID_EVENT_OUTBOX et aucun acquittement partiel |

La sonde avant correction montre onze interruptions et une entrée incomplète non diagnostiquée. Le SHA-256 change dans le dernier cas uniquement. Les journaux de sonde indiquent les deux empreintes de chaque essai. Comparer les empreintes **au sein du même essai** car les identifiants et heures proviennent de nouveaux jeux de données temporaires.

## Diagnostic et choix techniques

1. `create_coordinator` appelle `recover_pending_events` avant d'enregistrer les agents. Une erreur de décodage ou d'enveloppe interrompait toute la boucle. La lecture de démarrage contournait les contrôles D1. La reprise utilise maintenant les mêmes contrôles de fichier, structure et outbox que la lecture, le calendrier, les transitions et la consultation historique.
2. La liste et la reprise interceptent uniquement `WorkingStructureError` à la lecture du fichier concerné. La ligne de liste indique `UNAVAILABLE`, le motif et un détail comportant l'identifiant issu du nom de fichier. La consultation, le planning, la pause, la reprise et l'annulation refusent le fichier avant mutation. Une demande historique E1 bien formée renvoie INCONCLUSIVE. Les règles de validation des demandes et de gel des cibles sont inchangées.
3. Le résumé retourné par `recover_pending_events()` est également disponible dans `coordinator.registry.get("working").manager.last_recovery`. Il conserve les compteurs existants et ajoute les diagnostics `unavailable_workings` et les identifiants `delivery_pending`. Les compteurs de livraison concernent les files valides. Une file illisible n'est pas assimilée à une file livrée ou à une panne du DES. La liste relit chaque fichier, sans exclusion permanente.
4. Le DES et Working partagent le contrôle pur `validate_event_data`. L'identifiant, le type, la source, la charge utile JSON et sa limite de 64 Kio sont validés pour chaque entrée. Working vérifie aussi la présence des quatre champs et l'unicité des identifiants dans la file. Le contrôle porte sur toute la liste avant publication et sur la liste enrichie avant sauvegarde d'une transition. Une clé d'outbox dupliquée est refusée. Une ancienne absence d'outbox et une liste vide restent admises.
5. Le gestionnaire conserve les entrées en cas d'interruption de transport signalée par OSError lors de la publication. Le DES local remonte ses erreurs de journal par EventSystemError, y compris si son répertoire ne peut être créé. Les pannes de lecture, énumération, acquittement et les erreurs inattendues ne sont pas classées comme corruption locale. Le répertoire Working absent reste un premier démarrage normal. La reprise idempotente conserve les identifiants et l'ordre après un échec d'acquittement.
6. L'isolation est logique. Le correctif n'efface, ne déplace et ne répare aucun fichier invalide. Après restauration contrôlée par le test, une nouvelle initialisation publie les trois événements d'origine et une reprise supplémentaire n'en publie aucun. Le contrôle historique du résultat fictif valide retrouve PASSED.

## Tests, fichiers et remise

- `src/ab_intelligence/core/working_manager.py` — lecture et diagnostics par fichier, contrôle O1, reprise et liste.
- `src/ab_intelligence/core/event_system.py` — validation partagée et erreur de création du répertoire du journal.
- `tests/test_f04.py` — douze scénarios complets et quatorze contrôles complémentaires. Ces derniers couvrent notamment les champs DES, les doublons, les anciens fichiers, D1, les interruptions, la corruption du journal, les erreurs de stockage et la reprise après acquittement impossible.
- `docs/DARA-F04-01.md` — présent rapport.

Le ZIP contient le patch différentiel, ce rapport, les journaux des essais Windows, la sonde reproductible et le manifeste. Pour la contre-vérification, partir de la racine d'une copie isolée au parent indiqué. Contrôler le SHA-256 du patch, lancer `git apply --check DARA-F04-01.patch` puis `git apply --index DARA-F04-01.patch` dans cette copie. Comparer `git write-tree` à l'arbre annoncé. Les deux commandes suivantes partent ensuite de `implementation/AutoBridge-Intelligence`.

### 193 tests existants

```powershell
@'
import os, sys, tempfile, unittest, platform
from pathlib import Path
def offline(event, args):
    if event.startswith("socket.") and event != "socket.gethostname":
        raise RuntimeError("Network operation denied: " + event)
sys.addaudithook(offline)
sys.path[:0] = ["src", "tests"]
print(sys.version, sys.platform, flush=True)
with tempfile.TemporaryDirectory() as root:
    os.environ.update(LOCALAPPDATA=root, XDG_DATA_HOME=root)
    loader = unittest.defaultTestLoader
    suite = unittest.TestSuite(loader.discover("tests", pattern=p.name)
                               for p in sorted(Path("tests").glob("test_*.py")) if p.name != "test_f04.py")
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    sys.exit(not result.wasSuccessful() or result.testsRun != 193 or bool(result.skipped))
'@ | python -I -B -S -X utf8 -
if ($LASTEXITCODE) { exit $LASTEXITCODE }
```

### 26 tests du lot

```powershell
@'
import os, sys, tempfile, unittest, platform
from pathlib import Path
def offline(event, args):
    if event.startswith("socket.") and event != "socket.gethostname":
        raise RuntimeError("Network operation denied: " + event)
sys.addaudithook(offline)
sys.path[:0] = ["src", "tests"]
print(sys.version, sys.platform, flush=True)
with tempfile.TemporaryDirectory() as root:
    os.environ.update(LOCALAPPDATA=root, XDG_DATA_HOME=root)
    suite = unittest.defaultTestLoader.discover("tests", pattern="test_f04.py")
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    sys.exit(not result.wasSuccessful() or not result.testsRun or bool(result.skipped))
'@ | python -I -B -S -X utf8 -
if ($LASTEXITCODE) { exit $LASTEXITCODE }
```

Pour la sonde avant correction, ajouter uniquement `tests/test_f04.py` à une copie de la base et y lancer le script de sonde du ZIP depuis le même répertoire projet. Les sept fichiers F04 et cinq outboxes O1 sont simulés successivement. Un démarrage signifie ici un nouvel appel à `create_coordinator`, avec de nouvelles instances et relecture du disque. Les tests comparent les séquences, identifiants et contenus complets des journaux, les filtres, les accès et l'empreinte du fichier, son horodatage et les noms présents.

## Limites et NON_EXECUTED

- Les essais utilisent exclusivement des données fictives temporaires. Python est isolé des paquets du site. L'audit refuse les événements `socket.*` sauf la lecture locale du nom d'hôte. Aucun réseau n'est nécessaire aux tests. Ce contrôle n'est pas un audit réseau de Windows.
- Les contrôles d'outbox portent sur sa structure et les règles de publication DES. Ils n'authentifient pas l'auteur d'une donnée. Les conflits avec des événements déjà journalisés restent des erreurs DES. Le mécanisme ne fournit pas de transaction entre fichiers, ni de garantie entre plusieurs écrivains concurrents.
- Une panne globale peut interrompre le démarrage. Il est intentionnel de la laisser visible. Les événements non acquittés restent à reprendre après résolution de la panne.
- NON_EXECUTED par Codex pour ce lot — Linux, autres versions de Python, essais multiprocessus concurrents, scripts et campagne indépendants de Claude, panne matérielle réelle. La sonde locale n'est pas une exécution de son archive.
- O2, O3, C-11 et DEM sont exclus. Aucune intervention sur le moteur AutoBridge, aucune exécution réelle de tâche, aucun push et aucune fusion.
