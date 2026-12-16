# DARA-F04-02 — Journaux individuels et transitions persistées

16 décembre 2026 · Branche locale `DARA-F04-02` · PROPOSAL — NOT APPROVED

[Mandat GPT2](https://app.notion.com/p/43882c44f6f6818095bccc3bf1794b4d) et [contre-vérification de Claude](https://app.notion.com/p/43882c44f6f681e1b727c65efca3c261) lus intégralement. E-01 suit l'option B. C-01 est conservé.

## Base et périmètre

Copie Git locale isolée, sans liens physiques, depuis la copie propre DARA-F04-01. Parent `2c23045b38591e45de18994676e94e0764413347`, arbre `99253c89d2502cbf5805ae32e324ea6ccc86e7b7`. Les identifiants du nouveau commit et de son arbre figurent dans le manifeste externe produit après le commit. Les cinq fichiers du correctif sont sous `implementation/AutoBridge-Intelligence`.

| Fichier | Modification |
|---|---|
| `src/ab_intelligence/core/event_system.py` | Lecture des lignes complètes, erreurs typées, vérification des identifiants et du contenu avant livraison |
| `src/ab_intelligence/core/working_manager.py` | Isolation, compteurs, protection des transitions, réponse après persistance et acquittement |
| `tests/test_f04.py` | Partage de la préparation des trois plans et adaptation d'un seul verdict |
| `tests/test_f04_02.py` | 24 tests complémentaires |
| `docs/DARA-F04-02.md` | Présent rapport |

## Reproduction et observations

Sondes locales avec fichiers fictifs temporaires sous Windows, CPython 3.15.2. Chaque démarrage construit un nouveau coordinateur et relit le disque dans le même processus. Trois plans triés par identifiant contiennent chacun trois événements en attente, création, pause et reprise. Le défaut S1 ou S2 est introduit sur le plan central. S3 part des trois journaux livrés, déplace temporairement le dossier DES de test et met un fichier ordinaire à sa place. Les journaux 01 et 03 du ZIP contiennent les sorties avant et après.

| Sonde | Parent F04-01 | F04-02 |
|---|---|---|
| S1, ligne terminée `broken` | Deux démarrages et trois variantes de liste en erreur, voisins [3, 0] | Deux démarrages réussis, `INVALID_JOURNAL_LINE`, voisins [3, 3] |
| S2, identifiant déjà utilisé avec une autre charge | Même blocage, voisins [3, 0] | Deux démarrages réussis, `EVENT_ID_CONFLICT`, voisins [3, 3] |
| S3, pause et dossier DES indisponible | `ok=false` sans résultat malgré `PAUSED`, révision 4 et une entrée durable | `ok=true`, `PAUSED`, révision 4, `PENDING`, `DES_STORAGE_ERROR` de portée `GLOBAL` |

En S1 et S2, le bilan du premier démarrage compte six événements récupérés, celui du second zéro. Les trois entrées du plan concerné restent en attente. Le fichier Working et le journal concerné restent identiques octet pour octet. La liste complète inclut le diagnostic. Le filtre `UNAVAILABLE` isole cet identifiant et `READY_FOR_REVIEW` ne renvoie que les deux voisins. Les demandes directes de lecture, calendrier, pause, reprise et annulation échouent avec identifiant et cause. Le test restaure le journal temporaire à son état initial vide. Trois événements sont alors récupérés, puis zéro, avec contrôle des séquences, identifiants, types, sources et charges.

En S3, après restauration du dossier, les deux démarrages retrouvent quatre événements au total avec une seule pause de révision 4 et le même identifiant que dans l'outbox. Le plan reste en pause. Aucun nouvel appel de transition n'est nécessaire.

## E-01 — Frontière entre dommage local et panne générale

Le lecteur DES sépare les octets par fin de ligne avant décodage UTF-8. Il contrôle le JSON, les clés dupliquées, l'enveloppe, le Working, la séquence entière, la présence de l'horodatage, les champs DES, les limites de charge et l'unicité des identifiants. Une ligne terminée invalide lève `JournalDataError`. Une réutilisation idempotente contradictoire lève `EventIdConflict`. La comparaison tient compte du type des valeurs JSON, notamment de la différence entre `true` et `1`, en ignorant l'ordre des clés. Les accès au stockage DES utilisent `JournalStorageError`. Ces classes dérivent de `EventSystemError`. Aucune sélection par texte d'erreur.

Les lots de plusieurs entrées sont comparés au journal DES avant le premier envoi. Un conflit tardif conserve aussi le préfixe, y compris une entrée déjà présente à l'identique. Les transitions contrôlent le journal avant la sauvegarde. DES vérifie à nouveau lors de la publication sous son verrou. Le suffixe final sans séparateur reste non engagé. La publication idempotente peut le retirer après contrôle des lignes engagées et de l'identifiant. La lecture stricte signale une ligne incomplète. Aucun remplacement du contenu contradictoire, aucune régénération de son identifiant et aucun acquittement fictif.

Working traduit les deux causes locales en `WorkingJournalError`. La récupération et la liste exposent le diagnostic `UNAVAILABLE` avec `working_id`, `reason` et `detail`. Le nombre en attente reste visible. Aucun drapeau de blocage définitif n'est écrit. Une nouvelle tentative relit le journal. Le contrôle porte sur les livraisons et les transitions, sans balayage systématique des journaux des plans sans événement en attente. La validation historique AAVP conserve sa source de preuve Working indépendante du journal.

Les erreurs générales de lecture ou d'écriture du stockage remontent en récupération et en liste. Le témoin S4 intercepte effectivement `Path.iterdir` sur le répertoire Working en démarrage, liste et récupération. Un refus de lecture du journal et le remplacement du répertoire DES par un fichier sont testés. Un `EventSystemError` non classé dont le message ressemble à une corruption reste visible. C-01 maintient le contrôle D1 avant publication. Le fichier incohérent conserve ses entrées, sans journal créé.

## E-02 — Sens du résultat Working

L'enveloppe `AgentResponse` est conservée. L'extension proposée concerne uniquement le résultat. La création, la pause, la reprise, l'annulation et le changement de calendrier passent par la même sauvegarde. Le transport et l'acquittement interviennent ensuite. Chaque acquittement est enregistré sur une copie avant d'avancer la file en mémoire.

| Situation | Réponse observée ou règle appliquée |
|---|---|
| Échec de la sauvegarde initiale | `ok=false`, résultat absent. Le test d'échec de remplacement vérifie l'ancien fichier et l'absence de publication. |
| État enregistré, livraison ou acquittement en attente | `ok=true`, état et révision durables, `event_delivery_status=PENDING` et diagnostic. Reprendre uniquement la livraison. |
| Livraison acquittée | `DELIVERED`, outbox vide et absence de diagnostic de panne. |

Extrait représentatif du résultat S3, détail abrégé pour retirer le chemin temporaire Windows.

```json
{
  "ok": true,
  "agent": "working",
  "action": "pause_working",
  "result": {
    "status": "PAUSED",
    "revision": 4,
    "event_delivery_status": "PENDING",
    "event_delivery_error": {
      "code": "DES_STORAGE_ERROR",
      "scope": "GLOBAL",
      "detail": "JournalStorageError: Impossible de persister l'événement …"
    }
  },
  "error": null
}
```

`event_delivery_error` décrit la tentative courante dans la réponse. Il ne nécessite aucune écriture de secours. `GLOBAL` signale un incident de stockage DES ou d'acquittement Working (`WORKING_ACK_ERROR`) à traiter hors du plan. `TRANSPORT_ERROR` de portée `TRANSPORT` couvre une interruption brute du transport. Une anomalie locale apparue après la sauvegarde porte la portée `WORKING` et le code E-01. Si le plan pourrait alors sembler disponible, `status=UNAVAILABLE` masque cette disponibilité dans la réponse et `persisted_status` donne l'état enregistré. Le calendrier ne propose aucune tâche dans le test correspondant. Les états PAUSED et CANCELLED sont déjà bloquants.

Une pause répétée pendant la panne conserve le fichier et le même identifiant. En cas d'échec de l'acquittement après publication, PENDING signifie que l'acquittement reste à confirmer. La reprise idempotente retrouve l'événement sans seconde notification dans le test S6.

## Essais et contre-vérification

| Campagne Windows | Résultat |
|---|---|
| Parent, référence originale | 219/219 |
| F04-02, référence avec un verdict adapté | 219/219 |
| F04-02, nouveaux tests séparés | 24/24 |
| Total distinct après modification | 243/243 |

Seul `test_completed_corrupt_journal_line_is_not_hidden` change de verdict. Il exigeait une exception au démarrage de tout le coordinateur. Il exige désormais un démarrage réussi, un diagnostic du plan central, les six événements des voisins et une erreur explicite de lecture DES du journal invalide. Les 218 autres attentes sont conservées, dont les douze cas F04/O1 et les tests C-15/C-16. Les tests complémentaires couvrent notamment S1 à S6 avec sondes locales, C-01, le conflit dans un lot, le suffixe incomplet et les cinq transitions.

Pour la contre-vérification, extraire le ZIP hors dépôt. Dans une copie propre du parent imposé, vérifier le manifeste, les empreintes et l'arbre initial. Depuis la racine de cette copie utiliser PowerShell, en adaptant le chemin du dossier extrait.

```powershell
$lot = (Resolve-Path '..\Claude-F04-02').Path
git rev-parse HEAD 'HEAD^{tree}'
git status --porcelain
git apply --check "$lot/DARA-F04-02.patch"
if ($LASTEXITCODE) { exit 1 }
git apply --index "$lot/DARA-F04-02.patch"
if ($LASTEXITCODE) { exit 1 }
git write-tree
Set-Location implementation/AutoBridge-Intelligence
python -I -S -B -X utf8 "$lot/tests_isoles.py" ref
if ($LASTEXITCODE) { exit 1 }
python -I -S -B -X utf8 "$lot/tests_isoles.py" new
if ($LASTEXITCODE) { exit 1 }
python -I -S -B -X utf8 "$lot/sonde.py"
```

Comparer `git write-tree` à l'arbre du manifeste. Le patch reproduit les fichiers et l'arbre, sans créer le commit. Pour les observations avant correction, lancer uniquement la référence et la sonde dans le répertoire projet du parent intact. Les identifiants et les horodatages varient à chaque lancement. Les journaux du ZIP consignent aussi la reconstruction séparée.

## Limites et NON_EXECUTED

- Données fictives en répertoires temporaires. Python isolé, sans installation, avec audit refusant les événements socket sauf la lecture locale du nom d'hôte. Ce contrôle ne constitue pas un audit réseau du système.
- NON_EXECUTED dans ce lot par Codex — Linux, autres versions de Python, campagne indépendante de Claude, plusieurs écrivains concurrents, panne physique et arrêt forcé du système. Les redémarrages des sondes recréent les objets dans le processus.
- Aucune transaction entre fichiers, authentification cryptographique ou garantie de concurrence interprocessus. Le contrôle de lot s'appuie sur le journal local DAREventSystem. Un adaptateur de transport dépourvu de journal ne fournit pas cette vérification préalable.
- O2, O3, S11, S12, C-11 et DEM hors lot. Aucun moteur AutoBridge, aucune tâche réelle, aucun push et aucune fusion.
