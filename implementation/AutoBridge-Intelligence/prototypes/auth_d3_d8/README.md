# Prototype AUTH D3 à D8 — options décidées par Gwenaël le 17/12/2026

Prototype isolé écrit par Claude le 16 décembre 2026. **Le 17 décembre, Gwenaël a répondu oui aux 15 questions D3 à D14** :
les valeurs par défaut sont les options adoptées (`ADOPTED_V1`). Les autres valeurs ne servent qu'aux sondes de comparaison.
Ce prototype reste un prototype : il n'est pas fusionné et ne remplace pas le mandat 0.9B.
Aucun fichier de `src/ab_intelligence` n'est modifié ; le prototype enveloppe les objets officiels (base `f7a1890`).
Par défaut, **aucune action protégée n'est possible** : il n'existe pas encore de canal d'approbation de confiance.

## Une décision = un réglage (`auth_proto/options.py`)

| Décision | Réglage | Adopté le 17/12 (défaut) | Option rejetée, gardée pour comparaison |
| --- | --- | --- | --- |
| D3 approbation | `d3_approval`, `d3_approval_ttl_s` | `ONE_SHOT`, 300 s | `PERSISTENT` (droit « toujours », révocable ; D9/D13 non conçus) |
| D4 permissions | `d4_permissions` | `POLICY_PLUS_MANIFEST` | `MANIFEST_ONLY` |
| D5 forme | `d5_authorization` | `SINGLE_USE_TICKET` | `BOOLEAN` (rejouable, montré exprès) |
| D6 portée | `d6_file_scope` | `LOCAL_READ_ONLY` | `LOCAL_READ_WRITE`, `INCLUDE_NETWORK` |
| D7 chemin | `d7_path_check`, `d7_allow_reparse_points` | `OPENED_HANDLE`, `False` | `TEXT` |
| D8 Working | `d8_working` | `OWNER_PRIVATE` | `SHARED` |

| D13 horloge | `ClockGuard` (tickets.py) | Refus si l'heure du PC recule ; durées en horloge monotone | — |
| D10 reprise | ticket brûlé avant l'appel | Aucun rejeu après panne | — |

## Ce que fait la frontière (`auth_proto/boundary.py`)

- Un seul point pour `Coordinator.dispatch` **et** l'accès Python `coordinator.registry.get(nom).handle(...)` (limite INVOCATION-01) :
  le registre exposé ne rend que des agents gardés et refuse `register()` après construction.
- Route protégée (`files.search`, `aavp.verify_file`) : principal capturé par l'hôte (SID/UID) → politique minimale (D4)
  → contrôle de forme du chemin (D6) → ouverture et chemin final réel par handle, liens et jonctions refusés (D7)
  → écran d'approbation (D3) → ticket opaque lié à l'empreinte exacte (D5) → tout est recalculé, ticket consommé
  atomiquement, **un** appel → contrôle de la cible après l'appel.
- Working (D8) : table de propriété hors payload ; un autre compte reçoit le même refus qu'un Working inexistant.
- Administration (`auth_proto/admin.py`) : lecture sans scan du dossier d'arrivée ; `--index-register` et
  `--index-scan-inbox` exigent une approbation montrant l'empreinte des manifestes.

## Lancer

```
py -3.13 run_all.py          # Windows (aussi -3.10, -3.11, -3.12)
python3.13 run_all.py        # Linux
```

Sorties dans `resultats/`. Les sondes `--cible base` mesurent le code officiel seul : les écarts y sont attendus.

## Limites connues

- Python en processus unique : un code qui instancie `FilesAgent()` lui-même contourne tout (sonde INV-07) → D14.
- Canal d'approbation : seulement **simulé** (`SimulatedOperator`). Le vrai canal (bureau sécurisé, Windows Hello) reste à choisir.
- Les agents rouvrent encore la cible par son nom : la fenêtre entre contrôle et ouverture est réduite (contrôle avant
  et après l'appel), pas supprimée. Lire avec le même handle demande de modifier les agents (0.9C).
- Code Windows (SID, `GetFinalPathNameByHandleW`, jonctions, 8.3, lecteurs mappés) écrit mais **non exécuté** ici :
  `sondes/sonde_windows.py` le vérifie sur un vrai Windows.
- Tickets, droits persistants et propriété en mémoire ou JSON local : pas de stockage transactionnel (D11/D12), pas d'ACL NTFS.
- `list_workings` filtré après une lecture limitée à 200 Working.
