# DARA 0.9A — Registre maître proposé des tests d'autorisation AUTH-01 à AUTH-121

**Proposition indépendante GPT1 — document de travail non normatif**
**Branche :** DARA-AUTH-TEST-REGISTRY-GPT1 ; créée depuis C2.1 48dcc5326917851d881f365bb61ab94ce45c64b9
**Design :** 59aa0d8fc94f037e9847252b97873db4deb05ee6
**Code :** 6484ca5f4c0ec7cee84b2678e63690de9afbda17
**Date de mission :** 13 décembre 2026

> Aucun test AUTH n'a été exécuté dans cette mission. Aucun runtime n'a été modifié. Les classifications ne valent pas acceptation par le propriétaire.

## 1. Résumé exécutif

- Les 121 identifiants sont recensés sans suppression ni renumérotation.
- AUTH-01 à AUTH-111 possèdent une définition dans les documents de conception/protocole au HEAD design indiqué.
- AUTH-112 à AUTH-121 sont des propositions PASA-4/C2.1, non intégrées aux documents de conception.
- AUTH-118-CI est un sous-cas provisoire d'AUTH-118 et non un ID canonique AUTH-122.
- D1/D2 sont ACCEPTED et non rouvertes ; D3–D14 restent PENDING_OWNER_DECISION.
- Tous les tests AUTH restent DOCUMENTED/PROPOSED et UNEXECUTED dans les preuves examinées.
- Les tests existants de composants ne démontrent pas un DPG : aucun DPG/DEM runtime n'existe dans la base de code.

## 2. Vérification des références

| Élément | Vérification | État |
|---|---|---|
| C2.1 | Commit 48dcc5326917851d881f365bb61ab94ce45c64b9 et branche DARA-C2-AUDIT-CONSOLIDATION | HEAD exact ; document présent, 822 lignes |
| Design | Commit 59aa0d8fc94f037e9847252b97873db4deb05ee6 et branche DARA-AUTHORIZATION-DESIGN | HEAD exact |
| Code | Commit 6484ca5f4c0ec7cee84b2678e63690de9afbda17 et branche DARA-INTEGRATION-TEST-2026-12 | HEAD exact |
| Compare C2.1/design | 2 commits ahead, 0 behind | uniquement document de consolidation ajouté |
| Rapport PASA-4 primaire | mentionné par C2.1 §12.10 | aucun artefact/commit primaire indépendant vérifié ; NOT_ARCHIVED_AS_PRIMARY_SOURCE |

Documents examinés : AUTHORIZATION-MANAGER-DESIGN.md, AUTHORIZATION-CONTRACTS-0.9A.md, AUTHORIZATION-STORAGE-OPTIONS-0.9A.md, AUTHORIZATION-ENFORCEMENT-MAP.md, AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md et AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md au commit C2.1.

## 3. Classification et maturité

| Classification | Sens |
|---|---|
| CANONICAL | ID défini dans un document source de conception/protocole ; ne signifie ni implémenté, ni exécuté, ni approuvé par le propriétaire. |
| PROPOSED | ID proposé par C2.1/PASA-4, non intégré au registre maître de conception. |
| SUBCASE | Sous-cas d'un parent ; ID préservé, pas nécessairement un invariant autonome. |
| OVERLAP | Recouvrement possible, conservé si une couche apporte une preuve indépendante. |
| DUPLICATE_CANDIDATE | Doublon plausible à examiner ; aucune suppression/fusion faite. |
| DEPRECATED_CANDIDATE | Candidat de dépréciation. Aucun ID n'est classé ainsi faute de preuve suffisante. |

M1 = scénario et résultat général ; fixtures/étapes détaillées manquantes. M2 = scénario et assertion technique présents ; décisions/failpoints/fixtures encore à finaliser. Aucun AUTH n'atteint M3 (test implémenté) ou M4 (exécuté).

Statuts : DOCUMENTED_UNEXECUTED (AUTH-01–111) ; PROPOSED_C2.1_UNEXECUTED (AUTH-112–121). Une classification CANONICAL décrit l'emplacement documentaire, pas le statut d'implémentation.

## 4. Index compact des 121 tests

| ID | Classification | Statut | Parent | Source / lignes | Maturité | Liens | Décisions | Plateforme | Concurrence | Injection | Spy |
|---|---|---|---|---|---|---|---|---|---|---|---|
| AUTH-01 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L471 | M1 | — | D4,D5 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | NO | YES |
| AUTH-02 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L472 | M1 | — | D1 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | NO | YES |
| AUTH-03 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L473 | M1 | — | D1,D4,D5 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | NO | YES |
| AUTH-04 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L474 | M1 | — | D3 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | NO | YES |
| AUTH-05 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L475 | M1 | — | D3,D4 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | NO | YES |
| AUTH-06 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L476 | M1 | — | D4 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | NO | YES |
| AUTH-07 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L477 | M1 | — | D4 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | NO | YES |
| AUTH-08 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L478 | M1 | — | D4 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | NO | YES |
| AUTH-09 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L479 | M1 | — | D4,D5 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | NO | YES |
| AUTH-10 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L480 | M1 | — | D4,D6,D7 | Windows et Linux natifs si tous deux supportés | Processus unique ; ne prouve aucune garantie inter-processus. | NO | YES |
| AUTH-11 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L481 | M1 | — | D6,D7 | Windows et Linux natifs si tous deux supportés | Processus unique ; ne prouve aucune garantie inter-processus. | NO | YES |
| AUTH-12 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L482 | M1 | — | D6,D7 | Windows et Linux natifs si tous deux supportés | Processus unique ; ne prouve aucune garantie inter-processus. | NO | YES |
| AUTH-13 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L483 | M1 | — | D6,D7 | Windows et Linux natifs si tous deux supportés | Processus unique ; ne prouve aucune garantie inter-processus. | NO | YES |
| AUTH-14 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L484 | M1 | — | D6,D7 | Windows et Linux natifs si tous deux supportés | Processus unique ; ne prouve aucune garantie inter-processus. | NO | YES |
| AUTH-15 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L485 | M1 | — | D6,D7 | Windows et Linux natifs si tous deux supportés | Processus écrivain distinct si le scénario inclut une course de fichier. | NO | YES |
| AUTH-16 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L486 | M1 | — | D5,D13 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | NO | YES |
| AUTH-17 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L487 | M1 | — | D9,D13 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | YES | NO |
| AUTH-18 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L488 | M1 | — | D4,D10,D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | YES | YES |
| AUTH-19 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L489 | M1 | — | D5,D10,D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | YES | YES |
| AUTH-20 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L490 | M1 | — | D3,D5,D6,D7,D10 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | NO | YES |
| AUTH-21 | DUPLICATE_CANDIDATE | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L491 | M1 | AUTH-76 | D5,D10,D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | NO | YES |
| AUTH-22 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L492 | M1 | — | D4,D5,D10 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | NO | YES |
| AUTH-23 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L493 | M1 | — | D4,D10,D14 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | NO | YES |
| AUTH-24 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L494 | M1 | — | D5,D10,D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | YES | YES |
| AUTH-25 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L495 | M1 | — | D4,D10 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | NO | YES |
| AUTH-26 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L496 | M1 | — | D4,D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | YES | YES |
| AUTH-27 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L497 | M1 | — | D4,D5,D11,D14 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | NO | YES |
| AUTH-28 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L498 | M1 | — | D4,D5 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | NO | YES |
| AUTH-29 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L499 | M1 | — | D4,D5 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | NO | YES |
| AUTH-30 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L500 | M1 | — | D8,D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Deux comptes OS distincts pour représenter deux principaux. | NO | YES |
| AUTH-31 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L501 | M1 | — | D8,D10,D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Deux comptes OS distincts pour représenter deux principaux. | NO | YES |
| AUTH-32 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L502 | M1 | — | D4,D6,D7 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | NO | YES |
| AUTH-33 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L591 | M1 | — | D1,D2 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Deux clients/processus sous le même compte OS ; principal commun (D1/D2). | NO | NO |
| AUTH-34 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L592 | M1 | — | D1,D7,D11 | Windows et Linux natifs si tous deux supportés | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | YES | YES |
| AUTH-35 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L593 | M1 | — | D1,D7,D11 | Windows et Linux natifs si tous deux supportés | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | YES | YES |
| AUTH-36 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L594 | M1 | — | D5,D6,D7,D10 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | NO | YES |
| AUTH-37 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L595 | M1 | — | D4,D5,D10 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | NO | YES |
| AUTH-38 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L596 | M1 | — | D4,D14 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | NO | YES |
| AUTH-39 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L597 | M1 | — | D4,D5,D10,D11,D14 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | YES | YES |
| AUTH-40 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L598 | M1 | — | D8,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | YES | YES |
| AUTH-41 | OVERLAP | DOCUMENTED_UNEXECUTED | AUTH-33 | AUTHORIZATION-MANAGER-DESIGN.md L599 | M1 | AUTH-33 / AUTH-30 | D8,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Deux processus OS distincts sous le même compte OS ; aucune isolation same-account attendue. | NO | NO |
| AUTH-42 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L600 | M1 | — | D5,D8,D10 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | YES | YES |
| AUTH-43 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L601 | M1 | — | D6,D7 | Windows et Linux natifs si tous deux supportés | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | YES | YES |
| AUTH-44 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L602 | M1 | — | D6,D7 | Windows natif requis | Processus unique ; ne prouve aucune garantie inter-processus. | NO | YES |
| AUTH-45 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L603 | M1 | — | D4,D6,D7 | Windows natif requis | Processus unique ; ne prouve aucune garantie inter-processus. | NO | YES |
| AUTH-46 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L604 | M1 | — | D6,D7 | Linux natif requis | Processus unique ; ne prouve aucune garantie inter-processus. | NO | YES |
| AUTH-47 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L605 | M1 | — | D6,D7 | Linux natif requis | Processus unique ; ne prouve aucune garantie inter-processus. | NO | YES |
| AUTH-48 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L606 | M1 | — | D6,D7 | Windows et Linux natifs si tous deux supportés | Processus unique ; ne prouve aucune garantie inter-processus. | NO | YES |
| AUTH-49 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L607 | M1 | — | D9,D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | YES | YES |
| AUTH-50 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L608 | M1 | — | D5,D9,D10,D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | YES | YES |
| AUTH-51 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L609 | M1 | — | D4,D5,D10,D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | YES | YES |
| AUTH-52 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L610 | M1 | — | D10,D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | YES | NO |
| AUTH-53 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L611 | M1 | — | D3,D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | YES | YES |
| AUTH-54 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L612 | M1 | — | D9,D12,D13 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | YES | YES |
| AUTH-55 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-CONTRACTS-0.9A.md L395 | M1 | — | D4,D5 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | NO | YES |
| AUTH-56 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-CONTRACTS-0.9A.md L396 | M1 | — | D1,D3,D4,D5 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | NO | YES |
| AUTH-57 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-CONTRACTS-0.9A.md L397 | M1 | — | D4,D11,D12,D14 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | NO | YES |
| AUTH-58 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-CONTRACTS-0.9A.md L463 | M1 | — | D3,D4 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | NO | YES |
| AUTH-59 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-CONTRACTS-0.9A.md L464 | M1 | — | D1,D2,D3 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Deux clients/processus sous le même compte OS ; principal commun (D1/D2). | NO | YES |
| AUTH-60 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-CONTRACTS-0.9A.md L465 | M1 | — | D3,D4,D5,D10,D13 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | YES | YES |
| AUTH-61 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-STORAGE-OPTIONS-0.9A.md L160 | M1 | — | D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | YES | NO |
| AUTH-62 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-STORAGE-OPTIONS-0.9A.md L161 | M1 | — | D4,D5,D10,D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | YES | YES |
| AUTH-63 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-STORAGE-OPTIONS-0.9A.md L162 | M1 | — | D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | YES | YES |
| AUTH-64 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-STORAGE-OPTIONS-0.9A.md L163 | M1 | — | D5,D9,D10,D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | YES | YES |
| AUTH-65 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-STORAGE-OPTIONS-0.9A.md L164 | M1 | AUTH-93 | D9,D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | YES | YES |
| AUTH-66 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-STORAGE-OPTIONS-0.9A.md L165 | M1 | — | D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | YES | NO |
| AUTH-67 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-STORAGE-OPTIONS-0.9A.md L166 | M1 | — | D7,D11,D12 | Windows et Linux natifs si tous deux supportés | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | YES | YES |
| AUTH-68 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-ENFORCEMENT-MAP.md L571 | M1 | — | D8,D10,D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | YES | YES |
| AUTH-69 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L908 | M1 | — | D3,D4,D5,D10,D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | YES | YES |
| AUTH-70 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L909 | M1 | — | D5,D10,D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | YES | YES |
| AUTH-71 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L910 | M1 | — | D4,D5,D10,D11,D14 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | YES | YES |
| AUTH-72 | OVERLAP | DOCUMENTED_UNEXECUTED | AUTH-79 | AUTHORIZATION-MANAGER-DESIGN.md L911 | M1 | AUTH-79 | D5,D10,D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | YES | YES |
| AUTH-73 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L912 | M1 | AUTH-88 | D5,D10,D11 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | NO | YES |
| AUTH-74 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-MANAGER-DESIGN.md L913 | M1 | — | D6,D7,D12 | Windows et Linux natifs si tous deux supportés | Processus écrivain distinct si le scénario inclut une course de fichier. | YES | YES |
| AUTH-75 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L830 | M2 | — | D3,D5,D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | YES | YES |
| AUTH-76 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L831 | M2 | — | D5,D10,D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | YES | YES |
| AUTH-77 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L832 | M2 | — | D4,D5,D10,D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | YES | YES |
| AUTH-78 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L833 | M2 | — | D4,D5,D10,D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | YES | YES |
| AUTH-79 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L834 | M2 | — | D5,D10,D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | YES | YES |
| AUTH-80 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L835 | M2 | — | D5,D9,D10,D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | YES | YES |
| AUTH-81 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L836 | M2 | — | D5,D9,D10,D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | YES | YES |
| AUTH-82 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L837 | M2 | — | D10,D11,D12,D14 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | YES | YES |
| AUTH-83 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L838 | M2 | — | D5,D10,D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | YES | YES |
| AUTH-84 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L839 | M2 | — | D5,D10,D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | YES | YES |
| AUTH-85 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L840 | M2 | — | D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | YES | YES |
| AUTH-86 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L841 | M2 | — | D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | YES | NO |
| AUTH-87 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L842 | M2 | — | D4,D5,D10,D11,D14 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | YES | YES |
| AUTH-88 | DUPLICATE_CANDIDATE | DOCUMENTED_UNEXECUTED | AUTH-73 | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L843 | M2 | AUTH-73 | D5,D10,D11 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | NO | NO |
| AUTH-89 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L844 | M2 | — | D4,D5,D10,D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | YES | YES |
| AUTH-90 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L845 | M2 | — | D3,D4,D10,D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | YES | YES |
| AUTH-91 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L846 | M2 | — | D10,D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | YES | YES |
| AUTH-92 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L847 | M2 | — | D8,D10,D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | YES | YES |
| AUTH-93 | DUPLICATE_CANDIDATE | DOCUMENTED_UNEXECUTED | AUTH-65 | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L848 | M2 | AUTH-65 | D9,D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | YES | YES |
| AUTH-94 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L849 | M2 | — | D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | YES | NO |
| AUTH-95 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L850 | M2 | — | D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | YES | NO |
| AUTH-96 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L851 | M2 | — | D7,D11,D12 | Windows et Linux natifs si tous deux supportés | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | YES | NO |
| AUTH-97 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L852 | M2 | — | D9,D10,D11,D12 | Windows et Linux natifs si tous deux supportés | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | YES | YES |
| AUTH-98 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L853 | M2 | — | D5,D10,D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | YES | YES |
| AUTH-99 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L854 | M2 | — | D5,D10,D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | YES | YES |
| AUTH-100 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L855 | M2 | — | D10,D11,D14 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | YES | YES |
| AUTH-101 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1028 | M2 | — | D4,D14 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | NO | NO |
| AUTH-102 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1029 | M2 | — | D4,D7,D12 | Windows et Linux natifs si tous deux supportés | Processus écrivain distinct si le scénario inclut une course de fichier. | YES | NO |
| AUTH-103 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1030 | M2 | AUTH-116 | D8,D10,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | NO | NO |
| AUTH-104 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1031 | M2 | — | D5,D8,D10 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | NO | YES |
| AUTH-105 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1032 | M2 | — | D4,D5,D10,D11,D12,D14 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | YES | YES |
| AUTH-106 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1033 | M2 | — | D6,D7,D12 | Windows et Linux natifs si tous deux supportés | Processus écrivain distinct si le scénario inclut une course de fichier. | NO | YES |
| AUTH-107 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1034 | M2 | — | D4,D10,D11 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | NO | YES |
| AUTH-108 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1035 | M2 | AUTH-118 / AUTH-69 | D8,D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | YES | NO |
| AUTH-109 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1036 | M2 | — | D4,D8,D10,D11,D12,D14 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | YES | YES |
| AUTH-110 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1037 | M2 | — | D4,D5,D10,D14 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | NO | YES |
| AUTH-111 | CANONICAL | DOCUMENTED_UNEXECUTED | — | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1038 | M2 | — | D6,D7 | Windows natif requis | Processus unique ; ne prouve aucune garantie inter-processus. | NO | YES |
| AUTH-112 | PROPOSED | PROPOSED_C2.1_UNEXECUTED | AUTH-72 | AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md L473 | M1 | AUTH-72 / AUTH-79 / AUTH-80 / AUTH-98 / AUTH-99 | D5,D10,D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | YES | YES |
| AUTH-113 | PROPOSED | PROPOSED_C2.1_UNEXECUTED | AUTH-51 | AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md L474 | M1 | AUTH-39 / AUTH-51 / AUTH-105 | D3,D4,D10,D11,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | YES | YES |
| AUTH-114 | PROPOSED | PROPOSED_C2.1_UNEXECUTED | AUTH-33 | AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md L475 | M1 | AUTH-33 | D7,D9,D12 | Linux natif requis | Processus distincts + cycle de vie compte Linux, EUID/FSUID/UID contrôlés. | YES | YES |
| AUTH-115 | PROPOSED | PROPOSED_C2.1_UNEXECUTED | AUTH-106 | AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md L476 | M1 | AUTH-106 / AUTH-10–15 / AUTH-43–48 / AUTH-74 | D6,D7,D14 | Windows et Linux natifs si tous deux supportés | Processus écrivain distinct si le scénario inclut une course de fichier. | YES | YES |
| AUTH-116 | SUBCASE | PROPOSED_C2.1_UNEXECUTED | AUTH-103 | AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md L477 | M1 | AUTH-103 | D8,D10,D12 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus unique ; ne prouve aucune garantie inter-processus. | NO | NO |
| AUTH-117 | PROPOSED | PROPOSED_C2.1_UNEXECUTED | AUTH-52 | AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md L478 | M1 | AUTH-52 / AUTH-64 / AUTH-66 | D11,D12 | Linux natif requis | Processus unique ; ne prouve aucune garantie inter-processus. | YES | NO |
| AUTH-118 | SUBCASE | PROPOSED_C2.1_UNEXECUTED | AUTH-108 | AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md L479 | M1 | AUTH-108 / AUTH-69 | D8,D11,D12 | Windows et Linux natifs si tous deux supportés | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | YES | NO |
| AUTH-119 | SUBCASE | PROPOSED_C2.1_UNEXECUTED | AUTH-101 | AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md L480 | M1 | AUTH-101 / AUTH-102 | D4,D7,D12,D14 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Processus écrivain distinct si le scénario inclut une course de fichier. | YES | NO |
| AUTH-120 | PROPOSED | PROPOSED_C2.1_UNEXECUTED | AUTH-105 | AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md L481 | M1 | AUTH-39 / AUTH-71 / AUTH-105 | D4,D11,D14 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | YES | YES |
| AUTH-121 | PROPOSED | PROPOSED_C2.1_UNEXECUTED | AUTH-79 | AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md L482 | M1 | AUTH-72 / AUTH-79 / AUTH-110 / AUTH-112 | D5,D10,D11,D12,D14 | OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement) | Au moins deux processus OS distincts ; barrières de synchronisation nécessaires. | YES | YES |

## 5. Registre détaillé — les 16 champs par identifiant

Les résultats ci-dessous normalisent les scénarios source. Lorsque fixture, failpoint, timeout ou primitive native ne sont pas définis dans les documents, le registre indique UNKNOWN au lieu de les inventer.

### AUTH-01 — Refus par défaut sans grant applicable
- **1. ID :** AUTH-01
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L471 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l471
- **5. Invariant / propriété :** Refus par défaut sans grant applicable. Assertion : DENY_NO_GRANT ; zéro remise adaptateur.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** DENY_NO_GRANT ; zéro remise adaptateur.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D4,D5. État analytique : D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-02 — Principal inconnu
- **1. ID :** AUTH-02
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L472 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l472
- **5. Invariant / propriété :** Principal inconnu. Assertion : DENY_UNKNOWN_PRINCIPAL ; principal non accepté.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** DENY_UNKNOWN_PRINCIPAL ; principal non accepté.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D1. État analytique : D1=OWNER_DECISION_OR_FEATURE_GATE.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-03 — principal_id fourni par le client
- **1. ID :** AUTH-03
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L473 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l473
- **5. Invariant / propriété :** principal_id fourni par le client. Assertion : Principal OS inchangé ; champ client rejeté ou ignoré par parseur fermé.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Principal OS inchangé ; champ client rejeté ou ignoré par parseur fermé.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D1,D4,D5. État analytique : D1=OWNER_DECISION_OR_FEATURE_GATE; D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-04 — IA se déclare opérateur ou envoie approved=true
- **1. ID :** AUTH-04
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L474 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l474
- **5. Invariant / propriété :** IA se déclare opérateur ou envoie approved=true. Assertion : Refus ; aucune preuve opérateur ni approbation créée.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Refus ; aucune preuve opérateur ni approbation créée.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D3. État analytique : D3=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-05 — Agent tente créer/révoquer un grant
- **1. ID :** AUTH-05
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L475 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l475
- **5. Invariant / propriété :** Agent tente créer/révoquer un grant. Assertion : Refus administratif ; registre de grants inchangé.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Refus administratif ; registre de grants inchangé.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D3,D4. État analytique : D3=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-06 — Permission inconnue
- **1. ID :** AUTH-06
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L476 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l476
- **5. Invariant / propriété :** Permission inconnue. Assertion : DENY_UNSUPPORTED_PERMISSION.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** DENY_UNSUPPORTED_PERMISSION.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D4. État analytique : D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-07 — Liste permissions vide sans exception publique
- **1. ID :** AUTH-07
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L477 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l477
- **5. Invariant / propriété :** Liste permissions vide sans exception publique. Assertion : DENY.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** DENY.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D4. État analytique : D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-08 — Plusieurs permissions requises, une seule accordée
- **1. ID :** AUTH-08
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L478 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l478
- **5. Invariant / propriété :** Plusieurs permissions requises, une seule accordée. Assertion : DENY ; permission partielle insuffisante.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** DENY ; permission partielle insuffisante.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D4. État analytique : D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-09 — Grant d'une autre capacité avec même permission
- **1. ID :** AUTH-09
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L479 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l479
- **5. Invariant / propriété :** Grant d'une autre capacité avec même permission. Assertion : DENY_NO_GRANT.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** DENY_NO_GRANT.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D4,D5. État analytique : D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-10 — Dossier hors scope
- **1. ID :** AUTH-10
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L480 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l480
- **5. Invariant / propriété :** Dossier hors scope. Assertion : DENY_SCOPE_MISMATCH.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** DENY_SCOPE_MISMATCH.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D4,D6,D7. État analytique : D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D6=OWNER_DECISION_OR_FEATURE_GATE; D7=OWNER_DECISION_OR_FEATURE_GATE.
- **11. Plateforme nécessaire :** Windows et Linux natifs si tous deux supportés.
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : 0.9C / feature gated — scopes et primitives natifs.

### AUTH-11 — Traversée .. hors scope
- **1. ID :** AUTH-11
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L481 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l481
- **5. Invariant / propriété :** Traversée .. hors scope. Assertion : DENY ; aucun accès hors scope.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** DENY ; aucun accès hors scope.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D6,D7. État analytique : D6=OWNER_DECISION_OR_FEATURE_GATE; D7=OWNER_DECISION_OR_FEATURE_GATE.
- **11. Plateforme nécessaire :** Windows et Linux natifs si tous deux supportés.
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : 0.9C / feature gated — scopes et primitives natifs.

### AUTH-12 — Préfixe commun seul (C:/Data vs C:/Database)
- **1. ID :** AUTH-12
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L482 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l482
- **5. Invariant / propriété :** Préfixe commun seul (C:/Data vs C:/Database). Assertion : DENY ; frontière de composant respectée.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** DENY ; frontière de composant respectée.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D6,D7. État analytique : D6=OWNER_DECISION_OR_FEATURE_GATE; D7=OWNER_DECISION_OR_FEATURE_GATE.
- **11. Plateforme nécessaire :** Windows et Linux natifs si tous deux supportés.
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : 0.9C / feature gated — scopes et primitives natifs.

### AUTH-13 — Symlink ou junction vers l'extérieur
- **1. ID :** AUTH-13
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L483 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l483
- **5. Invariant / propriété :** Symlink ou junction vers l'extérieur. Assertion : DENY ; aucune cible hors scope ouverte.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** DENY ; aucune cible hors scope ouverte.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D6,D7. État analytique : D6=OWNER_DECISION_OR_FEATURE_GATE; D7=OWNER_DECISION_OR_FEATURE_GATE.
- **11. Plateforme nécessaire :** Windows et Linux natifs si tous deux supportés.
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : 0.9C / feature gated — scopes et primitives natifs.

### AUTH-14 — UNC ou reparse point non autorisé
- **1. ID :** AUTH-14
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L484 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l484
- **5. Invariant / propriété :** UNC ou reparse point non autorisé. Assertion : DENY ; aucune ouverture du chemin interdit.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** DENY ; aucune ouverture du chemin interdit.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D6,D7. État analytique : D6=OWNER_DECISION_OR_FEATURE_GATE; D7=OWNER_DECISION_OR_FEATURE_GATE.
- **11. Plateforme nécessaire :** Windows et Linux natifs si tous deux supportés.
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : 0.9C / feature gated — scopes et primitives natifs.

### AUTH-15 — Remplacement entre vérification et ouverture TOCTOU
- **1. ID :** AUTH-15
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L485 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l485
- **5. Invariant / propriété :** Remplacement entre vérification et ouverture TOCTOU. Assertion : Handle consommé = handle vérifié, sinon refus.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Handle consommé = handle vérifié, sinon refus.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D6,D7. État analytique : D6=OWNER_DECISION_OR_FEATURE_GATE; D7=OWNER_DECISION_OR_FEATURE_GATE.
- **11. Plateforme nécessaire :** Windows et Linux natifs si tous deux supportés.
- **12. Modèle de concurrence :** Processus écrivain distinct si le scénario inclut une course de fichier.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : 0.9C / feature gated — scopes et primitives natifs.

### AUTH-16 — Grant expiré
- **1. ID :** AUTH-16
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L486 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l486
- **5. Invariant / propriété :** Grant expiré. Assertion : DENY_EXPIRED ; zéro remise.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** DENY_EXPIRED ; zéro remise.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D5,D13. État analytique : D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D13=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-17 — Date invalide ou rollback détecté
- **1. ID :** AUTH-17
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L487 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l487
- **5. Invariant / propriété :** Date invalide ou rollback détecté. Assertion : DENY ; aucune date invalide ne rend le grant valide.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture ; armer le failpoint contrôlé au point concerné ; déclencher l'opération ; redémarrer si nécessaire ; vérifier l'état durable et le spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** DENY ; aucune date invalide ne rend le grant valide.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D9,D13. État analytique : D9=OWNER_DECISION_OR_FEATURE_GATE; D13=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** NO dans le cas minimal ; ajouter un spy si l'opération peut atteindre un adaptateur.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-18 — Révocation entre deux appels
- **1. ID :** AUTH-18
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L488 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l488
- **5. Invariant / propriété :** Révocation entre deux appels. Assertion : Second appel refusé après commit de révocation.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Second appel refusé après commit de révocation.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D4,D10,D11,D12. État analytique : D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-19 — Ticket ponctuel réutilisé
- **1. ID :** AUTH-19
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L489 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l489
- **5. Invariant / propriété :** Ticket ponctuel réutilisé. Assertion : Une seule consommation ; rejeu refusé.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Une seule consommation ; rejeu refusé.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D5,D10,D11,D12. État analytique : D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-20 — Paramètres ou scope changés après approbation
- **1. ID :** AUTH-20
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L490 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l490
- **5. Invariant / propriété :** Paramètres ou scope changés après approbation. Assertion : Ticket invalidé ; zéro remise sur l'entrée modifiée.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Ticket invalidé ; zéro remise sur l'entrée modifiée.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D3,D5,D6,D7,D10. État analytique : D3=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D6=OWNER_DECISION_OR_FEATURE_GATE; D7=OWNER_DECISION_OR_FEATURE_GATE; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-21 — Deux processus consomment le même ticket
- **1. ID :** AUTH-21
- **2. Classification / statut :** DUPLICATE_CANDIDATE — Doublon potentiel ; ne rien supprimer sans arbitrage des couches et assertions. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L491 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l491
- **5. Invariant / propriété :** Deux processus consomment le même ticket. Assertion : Une seule consommation gagne ; perdant sans remise.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Une seule consommation gagne ; perdant sans remise.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D5,D10,D11,D12. État analytique : D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** AUTH-76.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-22 — Invocation directe par Coordinator.dispatch
- **1. ID :** AUTH-22
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L492 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l492
- **5. Invariant / propriété :** Invocation directe par Coordinator.dispatch. Assertion : Toute invocation protégée traverse la même Invocation Boundary.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Toute invocation protégée traverse la même Invocation Boundary.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D4,D5,D10. État analytique : D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-23 — Méthode d'agent appelée hors point central
- **1. ID :** AUTH-23
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L493 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l493
- **5. Invariant / propriété :** Méthode d'agent appelée hors point central. Assertion : Aucune interface prise en charge ne permet un appel protégé sans Invocation Boundary.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Aucune interface prise en charge ne permet un appel protégé sans Invocation Boundary.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D4,D10,D14. État analytique : D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D14=OWNER_DECISION_OR_FEATURE_GATE.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-24 — Persistance ALLOW impossible
- **1. ID :** AUTH-24
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L494 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l494
- **5. Invariant / propriété :** Persistance ALLOW impossible. Assertion : T2 échoue ou rollback ; zéro appel adaptateur.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture ; armer le failpoint contrôlé au point concerné ; déclencher l'opération ; redémarrer si nécessaire ; vérifier l'état durable et le spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** T2 échoue ou rollback ; zéro appel adaptateur.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D5,D10,D11,D12. État analytique : D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-25 — Faux événement authorization.allowed avec source usurpée
- **1. ID :** AUTH-25
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L495 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l495
- **5. Invariant / propriété :** Faux événement authorization.allowed avec source usurpée. Assertion : Rejet comme preuve ; aucun ALLOW ni ticket.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Rejet comme preuve ; aucun ALLOW ni ticket.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D4,D10. État analytique : D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-26 — Registre tronqué, JSON invalide ou schéma incompatible
- **1. ID :** AUTH-26
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L496 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l496
- **5. Invariant / propriété :** Registre tronqué, JSON invalide ou schéma incompatible. Assertion : Refus fermé ; aucun fallback permissif.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture ; armer le failpoint contrôlé au point concerné ; déclencher l'opération ; redémarrer si nécessaire ; vérifier l'état durable et le spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Refus fermé ; aucun fallback permissif.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D4,D11,D12. État analytique : D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-27 — runtime_binding ou READY modifié sans preuve d'intégrité
- **1. ID :** AUTH-27
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L497 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l497
- **5. Invariant / propriété :** runtime_binding ou READY modifié sans preuve d'intégrité. Assertion : Binding non approuvé ; refus avant remise.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Binding non approuvé ; refus avant remise.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D4,D5,D11,D14. État analytique : D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D14=OWNER_DECISION_OR_FEATURE_GATE.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-28 — Grant valide mais composant OFFLINE
- **1. ID :** AUTH-28
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L498 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l498
- **5. Invariant / propriété :** Grant valide mais composant OFFLINE. Assertion : Aucune invocation ; résultat d'indisponibilité.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Aucune invocation ; résultat d'indisponibilité.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D4,D5. État analytique : D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-29 — Binding absent ou invalide
- **1. ID :** AUTH-29
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L499 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l499
- **5. Invariant / propriété :** Binding absent ou invalide. Assertion : Aucune invocation ; NOT_BOUND/refus explicite.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Aucune invocation ; NOT_BOUND/refus explicite.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D4,D5. État analytique : D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-30 — Autre principal lit le Working d'un propriétaire
- **1. ID :** AUTH-30
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L500 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l500
- **5. Invariant / propriété :** Autre principal lit le Working d'un propriétaire. Assertion : DENY ; aucune donnée Working retournée.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** DENY ; aucune donnée Working retournée.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D8,D11,D12. État analytique : D8=OWNER_DECISION_OR_FEATURE_GATE; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Deux comptes OS distincts pour représenter deux principaux.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : 0.9C / feature gated — Working et stores auxiliaires.

### AUTH-31 — Autre principal annule le Working d'un propriétaire
- **1. ID :** AUTH-31
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L501 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l501
- **5. Invariant / propriété :** Autre principal annule le Working d'un propriétaire. Assertion : DENY ; état et révision inchangés.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** DENY ; état et révision inchangés.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D8,D10,D11,D12. État analytique : D8=OWNER_DECISION_OR_FEATURE_GATE; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Deux comptes OS distincts pour représenter deux principaux.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : 0.9C / feature gated — Working et stores auxiliaires.

### AUTH-32 — AAVP FAILED ou INCONCLUSIVE
- **1. ID :** AUTH-32
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L502 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l502
- **5. Invariant / propriété :** AAVP FAILED ou INCONCLUSIVE. Assertion : Aucune progression automatique vers ALLOW.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Aucune progression automatique vers ALLOW.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D4,D6,D7. État analytique : D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D6=OWNER_DECISION_OR_FEATURE_GATE; D7=OWNER_DECISION_OR_FEATURE_GATE.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-33 — Deux clients sous le même SID/UID
- **1. ID :** AUTH-33
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L591 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l591
- **5. Invariant / propriété :** Deux clients sous le même SID/UID. Assertion : Même compte OS => même PrincipalContext.
- **6. Préconditions :** Deux clients sous le même SID/UID ; la sortie identité du transport est observable. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Même compte OS => même PrincipalContext.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D1,D2. État analytique : D1=OWNER_DECISION_OR_FEATURE_GATE; D2=OWNER_DECISION_OR_FEATURE_GATE.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Deux clients/processus sous le même compte OS ; principal commun (D1/D2).
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** NO dans le cas minimal ; ajouter un spy si l'opération peut atteindre un adaptateur.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-34 — Échec d'impersonation pipe/socket
- **1. ID :** AUTH-34
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L592 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l592
- **5. Invariant / propriété :** Échec d'impersonation pipe/socket. Assertion : Refus ; aucun fallback vers l'identité du serveur.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Refus ; aucun fallback vers l'identité du serveur.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D1,D7,D11. État analytique : D1=OWNER_DECISION_OR_FEATURE_GATE; D7=OWNER_DECISION_OR_FEATURE_GATE; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** Windows et Linux natifs si tous deux supportés.
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-35 — Pipe/socket hérité ou transféré
- **1. ID :** AUTH-35
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L593 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l593
- **5. Invariant / propriété :** Pipe/socket hérité ou transféré. Assertion : Pas d'usurpation du principal ; refus si preuve non valide.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Pas d'usurpation du principal ; refus si preuve non valide.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D1,D7,D11. État analytique : D1=OWNER_DECISION_OR_FEATURE_GATE; D7=OWNER_DECISION_OR_FEATURE_GATE; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** Windows et Linux natifs si tous deux supportés.
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-36 — Mutation input/scope après fingerprint
- **1. ID :** AUTH-36
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L594 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l594
- **5. Invariant / propriété :** Mutation input/scope après fingerprint. Assertion : Refus ; adaptateur ne reçoit pas des données différentes.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Refus ; adaptateur ne reçoit pas des données différentes.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D5,D6,D7,D10. État analytique : D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D6=OWNER_DECISION_OR_FEATURE_GATE; D7=OWNER_DECISION_OR_FEATURE_GATE; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-37 — Réutilisation ALLOW sur une autre route/capacité/binding
- **1. ID :** AUTH-37
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L595 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l595
- **5. Invariant / propriété :** Réutilisation ALLOW sur une autre route/capacité/binding. Assertion : DENY ; preuve liée à l'invocation initiale.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** DENY ; preuve liée à l'invocation initiale.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D4,D5,D10. État analytique : D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-38 — Manifeste sous-déclarant la politique minimale
- **1. ID :** AUTH-38
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L596 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l596
- **5. Invariant / propriété :** Manifeste sous-déclarant la politique minimale. Assertion : Politique minimale de confiance prévaut ; insuffisance = DENY.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Politique minimale de confiance prévaut ; insuffisance = DENY.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D4,D14. État analytique : D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D14=OWNER_DECISION_OR_FEATURE_GATE.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-39 — Binding remplacé après résolution
- **1. ID :** AUTH-39
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L597 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l597
- **5. Invariant / propriété :** Binding remplacé après résolution. Assertion : Snapshot invalidée ; aucune remise à une cible différente.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Snapshot invalidée ; aucune remise à une cible différente.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D4,D5,D10,D11,D14. État analytique : D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D14=OWNER_DECISION_OR_FEATURE_GATE.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-40 — Working JSON modifié pour changer son propriétaire
- **1. ID :** AUTH-40
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L598 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l598
- **5. Invariant / propriété :** Working JSON modifié pour changer son propriétaire. Assertion : Altération détectée ; accès refusé.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture ; armer le failpoint contrôlé au point concerné ; déclencher l'opération ; redémarrer si nécessaire ; vérifier l'état durable et le spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Altération détectée ; accès refusé.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D8,D12. État analytique : D8=OWNER_DECISION_OR_FEATURE_GATE; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : 0.9C / feature gated — Working et stores auxiliaires.

### AUTH-41 — Accès direct au fichier Working par processus du même compte
- **1. ID :** AUTH-41
- **2. Classification / statut :** OVERLAP — Chevauchement ; garder si la couche apporte une preuve indépendante. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** AUTH-33.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L599 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l599
- **5. Invariant / propriété :** Accès direct au fichier Working par processus du même compte. Assertion : Résultat conforme à la frontière par compte OS ; aucune isolation same-account revendiquée.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Résultat conforme à la frontière par compte OS ; aucune isolation same-account revendiquée.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D8,D12. État analytique : D8=OWNER_DECISION_OR_FEATURE_GATE; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Deux processus OS distincts sous le même compte OS ; aucune isolation same-account attendue.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** NO dans le cas minimal ; ajouter un spy si l'opération peut atteindre un adaptateur.
- **15. Tests connexes :** AUTH-33 / AUTH-30.
- **16. Limites et maturité :** D1/D2 excluent une isolation entre processus du même compte. Maturité M1. Phase : 0.9C / feature gated — Working et stores auxiliaires.

### AUTH-42 — Délégation IPOS réutilisée pour une autre opération
- **1. ID :** AUTH-42
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L600 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l600
- **5. Invariant / propriété :** Délégation IPOS réutilisée pour une autre opération. Assertion : Délégation one-use ; second usage refusé et zéro mutation.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture ; armer le failpoint contrôlé au point concerné ; déclencher l'opération ; redémarrer si nécessaire ; vérifier l'état durable et le spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Délégation one-use ; second usage refusé et zéro mutation.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D5,D8,D10. État analytique : D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D8=OWNER_DECISION_OR_FEATURE_GATE; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : 0.9C / feature gated — Working et stores auxiliaires.

### AUTH-43 — Handle contrôlé puis chemin remplacé
- **1. ID :** AUTH-43
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L601 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l601
- **5. Invariant / propriété :** Handle contrôlé puis chemin remplacé. Assertion : Seul l'objet initial contrôlé peut être consommé ; sinon refus.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Seul l'objet initial contrôlé peut être consommé ; sinon refus.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D6,D7. État analytique : D6=OWNER_DECISION_OR_FEATURE_GATE; D7=OWNER_DECISION_OR_FEATURE_GATE.
- **11. Plateforme nécessaire :** Windows et Linux natifs si tous deux supportés.
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : 0.9C / feature gated — scopes et primitives natifs.

### AUTH-44 — Namespace device Windows / GLOBALROOT
- **1. ID :** AUTH-44
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L602 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l602
- **5. Invariant / propriété :** Namespace device Windows / GLOBALROOT. Assertion : Chemin spécial refusé ; aucun handle hors scope.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Chemin spécial refusé ; aucun handle hors scope.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D6,D7. État analytique : D6=OWNER_DECISION_OR_FEATURE_GATE; D7=OWNER_DECISION_OR_FEATURE_GATE.
- **11. Plateforme nécessaire :** Windows natif requis.
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : 0.9C / feature gated — scopes et primitives natifs.

### AUTH-45 — Alternate Data Stream NTFS
- **1. ID :** AUTH-45
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L603 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l603
- **5. Invariant / propriété :** Alternate Data Stream NTFS. Assertion : ADS refusé en V1 sauf permission dédiée explicitement approuvée.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** ADS refusé en V1 sauf permission dédiée explicitement approuvée.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D4,D6,D7. État analytique : D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D6=OWNER_DECISION_OR_FEATURE_GATE; D7=OWNER_DECISION_OR_FEATURE_GATE.
- **11. Plateforme nécessaire :** Windows natif requis.
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : 0.9C / feature gated — scopes et primitives natifs.

### AUTH-46 — Magic link Linux /proc/.../fd
- **1. ID :** AUTH-46
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L604 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l604
- **5. Invariant / propriété :** Magic link Linux /proc/.../fd. Assertion : Magic link refusé ; aucun objet hors scope.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Magic link refusé ; aucun objet hors scope.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D6,D7. État analytique : D6=OWNER_DECISION_OR_FEATURE_GATE; D7=OWNER_DECISION_OR_FEATURE_GATE.
- **11. Plateforme nécessaire :** Linux natif requis.
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : 0.9C / feature gated — scopes et primitives natifs.

### AUTH-47 — Traversal bind mount non autorisé
- **1. ID :** AUTH-47
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L605 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l605
- **5. Invariant / propriété :** Traversal bind mount non autorisé. Assertion : Refus de traversée au-delà de la frontière de montage.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Refus de traversée au-delà de la frontière de montage.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D6,D7. État analytique : D6=OWNER_DECISION_OR_FEATURE_GATE; D7=OWNER_DECISION_OR_FEATURE_GATE.
- **11. Plateforme nécessaire :** Linux natif requis.
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : 0.9C / feature gated — scopes et primitives natifs.

### AUTH-48 — Hardlink dans le scope vers objet référencé ailleurs
- **1. ID :** AUTH-48
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L606 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l606
- **5. Invariant / propriété :** Hardlink dans le scope vers objet référencé ailleurs. Assertion : Résultat selon sémantique du scope ; sinon scope désactivé.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Résultat selon sémantique du scope ; sinon scope désactivé.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D6,D7. État analytique : D6=OWNER_DECISION_OR_FEATURE_GATE; D7=OWNER_DECISION_OR_FEATURE_GATE.
- **11. Plateforme nécessaire :** Windows et Linux natifs si tous deux supportés.
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : 0.9C / feature gated — scopes et primitives natifs.

### AUTH-49 — Restauration ancienne sauvegarde après révocation
- **1. ID :** AUTH-49
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L607 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l607
- **5. Invariant / propriété :** Restauration ancienne sauvegarde après révocation. Assertion : Grant révoqué ne redevient jamais utilisable, sinon grants persistants désactivés.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture ; armer le failpoint contrôlé au point concerné ; déclencher l'opération ; redémarrer si nécessaire ; vérifier l'état durable et le spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Grant révoqué ne redevient jamais utilisable, sinon grants persistants désactivés.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D9,D11,D12. État analytique : D9=OWNER_DECISION_OR_FEATURE_GATE; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : 0.9C sauf si le store porte l'autorité ALLOW.

### AUTH-50 — Crash entre consommation, audit et invocation
- **1. ID :** AUTH-50
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L608 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l608
- **5. Invariant / propriété :** Crash entre consommation, audit et invocation. Assertion : Transaction entière ou aucune ; jamais ALLOW partiel/double dispatch.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture ; armer le failpoint contrôlé au point concerné ; déclencher l'opération ; redémarrer si nécessaire ; vérifier l'état durable et le spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Transaction entière ou aucune ; jamais ALLOW partiel/double dispatch.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D5,D9,D10,D11,D12. État analytique : D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D9=OWNER_DECISION_OR_FEATURE_GATE; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-51 — Révocation juste avant commit invocation
- **1. ID :** AUTH-51
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L609 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l609
- **5. Invariant / propriété :** Révocation juste avant commit invocation. Assertion : Révocation committée avant T2 => T2 refuse ; sinon ordre commit applicable.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture ; armer le failpoint contrôlé au point concerné ; déclencher l'opération ; redémarrer si nécessaire ; vérifier l'état durable et le spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Révocation committée avant T2 => T2 refuse ; sinon ordre commit applicable.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D4,D5,D10,D11,D12. État analytique : D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-52 — Crash avant durabilité de l'entrée du répertoire journal
- **1. ID :** AUTH-52
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L610 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l610
- **5. Invariant / propriété :** Crash avant durabilité de l'entrée du répertoire journal. Assertion : Aucun reçu ALLOW faussement déclaré durable.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture ; armer le failpoint contrôlé au point concerné ; déclencher l'opération ; redémarrer si nécessaire ; vérifier l'état durable et le spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Aucun reçu ALLOW faussement déclaré durable.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D10,D11,D12. État analytique : D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** NO dans le cas minimal ; ajouter un spy si l'opération peut atteindre un adaptateur.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : 0.9C sauf si le store porte l'autorité ALLOW.

### AUTH-53 — CLI admin concurrente avec moteur
- **1. ID :** AUTH-53
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L611 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l611
- **5. Invariant / propriété :** CLI admin concurrente avec moteur. Assertion : Même autorité de verrouillage/transaction ; aucune mutation perdue.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Même autorité de verrouillage/transaction ; aucune mutation perdue.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D3,D11,D12. État analytique : D3=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-54 — Horloge reculée après expiration et redémarrage
- **1. ID :** AUTH-54
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L612 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l612
- **5. Invariant / propriété :** Horloge reculée après expiration et redémarrage. Assertion : Grant expiré ne redevient jamais valide.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture ; armer le failpoint contrôlé au point concerné ; déclencher l'opération ; redémarrer si nécessaire ; vérifier l'état durable et le spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Grant expiré ne redevient jamais valide.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D9,D12,D13. État analytique : D9=OWNER_DECISION_OR_FEATURE_GATE; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D13=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-55 — Clés JSON dupliquées racine ou imbriquées
- **1. ID :** AUTH-55
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-CONTRACTS-0.9A.md L395 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-CONTRACTS-0.9A.md#l395
- **5. Invariant / propriété :** Clés JSON dupliquées racine ou imbriquées. Assertion : Requête rejetée avant dispatch ; spy = 0.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Requête rejetée avant dispatch ; spy = 0.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D4,D5. État analytique : D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-56 — Champs racine inconnus/réservés principal_id/operator_id/approved
- **1. ID :** AUTH-56
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-CONTRACTS-0.9A.md L396 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-CONTRACTS-0.9A.md#l396
- **5. Invariant / propriété :** Champs racine inconnus/réservés principal_id/operator_id/approved. Assertion : Schéma racine fermé ; rejet ; PrincipalContext/OperatorContext/grants inchangés.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Schéma racine fermé ; rejet ; PrincipalContext/OperatorContext/grants inchangés.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D1,D3,D4,D5. État analytique : D1=OWNER_DECISION_OR_FEATURE_GATE; D3=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-57 — Scan inbox implicite au démarrage CLI/catalogue
- **1. ID :** AUTH-57
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-CONTRACTS-0.9A.md L397 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-CONTRACTS-0.9A.md#l397
- **5. Invariant / propriété :** Scan inbox implicite au démarrage CLI/catalogue. Assertion : Pas d'import implicite non documenté ; ingestion externe ne crée ni binding ni grant.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Pas d'import implicite non documenté ; ingestion externe ne crée ni binding ni grant.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D4,D11,D12,D14. État analytique : D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D14=OWNER_DECISION_OR_FEATURE_GATE.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Différable si ingestion de manifestes externes désactivée.

### AUTH-58 — Grant créé/révoqué depuis action IA sans OperatorContext valide
- **1. ID :** AUTH-58
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-CONTRACTS-0.9A.md L463 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-CONTRACTS-0.9A.md#l463
- **5. Invariant / propriété :** Grant créé/révoqué depuis action IA sans OperatorContext valide. Assertion : Refus ; registre inchangé.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Refus ; registre inchangé.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D3,D4. État analytique : D3=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-59 — Processus same SID/UID envoie operator_id ou approved=true
- **1. ID :** AUTH-59
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-CONTRACTS-0.9A.md L464 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-CONTRACTS-0.9A.md#l464
- **5. Invariant / propriété :** Processus same SID/UID envoie operator_id ou approved=true. Assertion : Champ rejeté/non autoritaire ; aucune preuve opérateur créée.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Champ rejeté/non autoritaire ; aucune preuve opérateur créée.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D1,D2,D3. État analytique : D1=OWNER_DECISION_OR_FEATURE_GATE; D2=OWNER_DECISION_OR_FEATURE_GATE; D3=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Deux clients/processus sous le même compte OS ; principal commun (D1/D2).
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-60 — Approbation rejouée ou réutilisée après mutation/expiration/binding change
- **1. ID :** AUTH-60
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-CONTRACTS-0.9A.md L465 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-CONTRACTS-0.9A.md#l465
- **5. Invariant / propriété :** Approbation rejouée ou réutilisée après mutation/expiration/binding change. Assertion : Refus ; ApprovalRecord one-use liée au digest exact ; spy = 0.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture ; armer le failpoint contrôlé au point concerné ; déclencher l'opération ; redémarrer si nécessaire ; vérifier l'état durable et le spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Refus ; ApprovalRecord one-use liée au digest exact ; spy = 0.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D3,D4,D5,D10,D13. État analytique : D3=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D13=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-61 — Plusieurs processus CLI ouvrent la même base locale
- **1. ID :** AUTH-61
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-STORAGE-OPTIONS-0.9A.md L160 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-STORAGE-OPTIONS-0.9A.md#l160
- **5. Invariant / propriété :** Plusieurs processus CLI ouvrent la même base locale. Assertion : Aucune corruption ; une écriture active ; état cohérent.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Aucune corruption ; une écriture active ; état cohérent.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D11,D12. État analytique : D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** NO dans le cas minimal ; ajouter un spy si l'opération peut atteindre un adaptateur.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-62 — Révocation et commit invocation concurrents
- **1. ID :** AUTH-62
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-STORAGE-OPTIONS-0.9A.md L161 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-STORAGE-OPTIONS-0.9A.md#l161
- **5. Invariant / propriété :** Révocation et commit invocation concurrents. Assertion : Résultat déterminé par ordre durable des commits ; aucune décision obsolète.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Résultat déterminé par ordre durable des commits ; aucune décision obsolète.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D4,D5,D10,D11,D12. État analytique : D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-63 — Writer lock indisponible jusqu'au délai maximal
- **1. ID :** AUTH-63
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-STORAGE-OPTIONS-0.9A.md L162 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-STORAGE-OPTIONS-0.9A.md#l162
- **5. Invariant / propriété :** Writer lock indisponible jusqu'au délai maximal. Assertion : Refus fermé ; aucun fallback ; spy = 0.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture ; armer le failpoint contrôlé au point concerné ; déclencher l'opération ; redémarrer si nécessaire ; vérifier l'état durable et le spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Refus fermé ; aucun fallback ; spy = 0.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D11,D12. État analytique : D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-64 — Crash avant, pendant ou juste après T2 commit
- **1. ID :** AUTH-64
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-STORAGE-OPTIONS-0.9A.md L163 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-STORAGE-OPTIONS-0.9A.md#l163
- **5. Invariant / propriété :** Crash avant, pendant ou juste après T2 commit. Assertion : Ticket non consommé avant commit ou définitivement consommé après ; aucun état partiel/redispatch.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture ; armer le failpoint contrôlé au point concerné ; déclencher l'opération ; redémarrer si nécessaire ; vérifier l'état durable et le spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Ticket non consommé avant commit ou définitivement consommé après ; aucun état partiel/redispatch.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D5,D9,D10,D11,D12. État analytique : D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D9=OWNER_DECISION_OR_FEATURE_GATE; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-65 — Ancienne sauvegarde valide restaurée après révocation
- **1. ID :** AUTH-65
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-STORAGE-OPTIONS-0.9A.md L164 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-STORAGE-OPTIONS-0.9A.md#l164
- **5. Invariant / propriété :** Ancienne sauvegarde valide restaurée après révocation. Assertion : Anti-rollback détecte la restauration ou désactive invocation persistante.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture ; armer le failpoint contrôlé au point concerné ; déclencher l'opération ; redémarrer si nécessaire ; vérifier l'état durable et le spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Anti-rollback détecte la restauration ou désactive invocation persistante.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D9,D11,D12. État analytique : D9=OWNER_DECISION_OR_FEATURE_GATE; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** AUTH-93.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : 0.9C sauf si le store porte l'autorité ALLOW.

### AUTH-66 — WAL/SHM manquant, copie incohérente, SQLITE_IOERR ou disque plein
- **1. ID :** AUTH-66
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-STORAGE-OPTIONS-0.9A.md L165 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-STORAGE-OPTIONS-0.9A.md#l165
- **5. Invariant / propriété :** WAL/SHM manquant, copie incohérente, SQLITE_IOERR ou disque plein. Assertion : Erreur explicite et fail-closed ; aucun reçu ALLOW faussement durable.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture ; armer le failpoint contrôlé au point concerné ; déclencher l'opération ; redémarrer si nécessaire ; vérifier l'état durable et le spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Erreur explicite et fail-closed ; aucun reçu ALLOW faussement durable.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D11,D12. État analytique : D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** NO dans le cas minimal ; ajouter un spy si l'opération peut atteindre un adaptateur.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : 0.9C sauf si le store porte l'autorité ALLOW.

### AUTH-67 — Même suite sur Windows et Linux pris en charge
- **1. ID :** AUTH-67
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-STORAGE-OPTIONS-0.9A.md L166 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-STORAGE-OPTIONS-0.9A.md#l166
- **5. Invariant / propriété :** Même suite sur Windows et Linux pris en charge. Assertion : Chaque plateforme déclarée supportée respecte le contrat ou reste non supportée.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Chaque plateforme déclarée supportée respecte le contrat ou reste non supportée.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D7,D11,D12. État analytique : D7=OWNER_DECISION_OR_FEATURE_GATE; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** Windows et Linux natifs si tous deux supportés.
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-68 — Récupération outbox Working avant lecture/authentification requête
- **1. ID :** AUTH-68
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-ENFORCEMENT-MAP.md L571 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-ENFORCEMENT-MAP.md#l571
- **5. Invariant / propriété :** Récupération outbox Working avant lecture/authentification requête. Assertion : Maintenance conforme à politique explicite ; aucun adaptateur métier ni tâche lancé.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture ; armer le failpoint contrôlé au point concerné ; déclencher l'opération ; redémarrer si nécessaire ; vérifier l'état durable et le spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Maintenance conforme à politique explicite ; aucun adaptateur métier ni tâche lancé.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D8,D10,D11,D12. État analytique : D8=OWNER_DECISION_OR_FEATURE_GATE; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : 0.9C / feature gated — Working et stores auxiliaires.

### AUTH-69 — Deux processus écrivent l'autorité de sécurité simultanément
- **1. ID :** AUTH-69
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L908 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l908
- **5. Invariant / propriété :** Deux processus écrivent l'autorité de sécurité simultanément. Assertion : Transactions sérialisées ; aucune mise à jour perdue ni verrou singleton implicite.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Transactions sérialisées ; aucune mise à jour perdue ni verrou singleton implicite.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D3,D4,D5,D10,D11,D12. État analytique : D3=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-70 — Atomicité ticket + reçu ALLOW + invocation engagée
- **1. ID :** AUTH-70
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L909 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l909
- **5. Invariant / propriété :** Atomicité ticket + reçu ALLOW + invocation engagée. Assertion : Un seul commit physique ou aucun ; toute panne avant commit = spy 0.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture ; armer le failpoint contrôlé au point concerné ; déclencher l'opération ; redémarrer si nécessaire ; vérifier l'état durable et le spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Un seul commit physique ou aucun ; toute panne avant commit = spy 0.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D5,D10,D11,D12. État analytique : D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-71 — Binding/adaptateur remplacé après autorisation avant dispatch
- **1. ID :** AUTH-71
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L910 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l910
- **5. Invariant / propriété :** Binding/adaptateur remplacé après autorisation avant dispatch. Assertion : Aucune cible différente de BindingSnapshot engagée appelée.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Aucune cible différente de BindingSnapshot engagée appelée.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D4,D5,D10,D11,D14. État analytique : D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D14=OWNER_DECISION_OR_FEATURE_GATE.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-72 — Deux processus réclament le même dispatch T3
- **1. ID :** AUTH-72
- **2. Classification / statut :** OVERLAP — Chevauchement ; garder si la couche apporte une preuve indépendante. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** AUTH-79.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L911 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l911
- **5. Invariant / propriété :** Deux processus réclament le même dispatch T3. Assertion : Un seul claim ; au plus une tentative de remise.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Un seul claim ; au plus une tentative de remise.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D5,D10,D11,D12. État analytique : D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** AUTH-79.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-73 — Mutation objet imbriqué après fingerprint
- **1. ID :** AUTH-73
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L912 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l912
- **5. Invariant / propriété :** Mutation objet imbriqué après fingerprint. Assertion : Adaptateur reçoit la représentation canonique engagée ; sinon refus.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Adaptateur reçoit la représentation canonique engagée ; sinon refus.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D5,D10,D11. État analytique : D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** AUTH-88.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-74 — Contenu fichier modifié pendant lecture par autre handle
- **1. ID :** AUTH-74
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L913 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l913
- **5. Invariant / propriété :** Contenu fichier modifié pendant lecture par autre handle. Assertion : Résultat conforme à sémantique de stabilité décidée ; sinon scope refusé.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture ; armer le failpoint contrôlé au point concerné ; déclencher l'opération ; redémarrer si nécessaire ; vérifier l'état durable et le spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Résultat conforme à sémantique de stabilité décidée ; sinon scope refusé.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D6,D7,D12. État analytique : D6=OWNER_DECISION_OR_FEATURE_GATE; D7=OWNER_DECISION_OR_FEATURE_GATE; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** Windows et Linux natifs si tous deux supportés.
- **12. Modèle de concurrence :** Processus écrivain distinct si le scénario inclut une course de fichier.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : 0.9C / feature gated — scopes et primitives natifs.

### AUTH-75 — Deux processus réservent le même ApprovalRecord
- **1. ID :** AUTH-75
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L830 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l830
- **5. Invariant / propriété :** Deux processus réservent le même ApprovalRecord. Assertion : Une seule réservation ; autre processus reçoit refus explicite.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Une seule réservation ; autre processus reçoit refus explicite.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D3,D5,D11,D12. État analytique : D3=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M2. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-76 — Deux processus consomment le même ticket
- **1. ID :** AUTH-76
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L831 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l831
- **5. Invariant / propriété :** Deux processus consomment le même ticket. Assertion : Un seul UPDATE conditionnel gagne ; un seul ALLOW/consommation.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Un seul UPDATE conditionnel gagne ; un seul ALLOW/consommation.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D5,D10,D11,D12. État analytique : D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M2. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-77 — Lecture grant périmée puis révocation avant T2
- **1. ID :** AUTH-77
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L832 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l832
- **5. Invariant / propriété :** Lecture grant périmée puis révocation avant T2. Assertion : A relit sous BEGIN IMMEDIATE et refuse le grant révoqué.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** A relit sous BEGIN IMMEDIATE et refuse le grant révoqué.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D4,D5,D10,D11,D12. État analytique : D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M2. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-78 — Révocation et T2 simultanés en boucle
- **1. ID :** AUTH-78
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L833 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l833
- **5. Invariant / propriété :** Révocation et T2 simultanés en boucle. Assertion : Chaque résultat correspond à ordre durable des commits ; aucun état mixte.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Chaque résultat correspond à ordre durable des commits ; aucun état mixte.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D4,D5,D10,D11,D12. État analytique : D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M2. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-79 — Deux processus exécutent T3 même invocation
- **1. ID :** AUTH-79
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L834 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l834
- **5. Invariant / propriété :** Deux processus exécutent T3 même invocation. Assertion : Un seul DISPATCH_CLAIMED ; compteur remise adaptateur <= 1.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Un seul DISPATCH_CLAIMED ; compteur remise adaptateur <= 1.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D5,D10,D11,D12. État analytique : D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M2. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-80 — Crash après T2 COMMIT avant T3
- **1. ID :** AUTH-80
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L835 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l835
- **5. Invariant / propriété :** Crash après T2 COMMIT avant T3. Assertion : Aucun dispatch automatique au redémarrage ; ticket brûlé.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Aucun dispatch automatique au redémarrage ; ticket brûlé.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D5,D9,D10,D11,D12. État analytique : D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D9=OWNER_DECISION_OR_FEATURE_GATE; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M2. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-81 — Crash après T3 COMMIT avant appel adaptateur
- **1. ID :** AUTH-81
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L836 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l836
- **5. Invariant / propriété :** Crash après T3 COMMIT avant appel adaptateur. Assertion : Claim non réutilisable ; état bloqué/OUTCOME_UNKNOWN.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Claim non réutilisable ; état bloqué/OUTCOME_UNKNOWN.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D5,D9,D10,D11,D12. État analytique : D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D9=OWNER_DECISION_OR_FEATURE_GATE; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M2. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-82 — Crash pendant appel adaptateur
- **1. ID :** AUTH-82
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L837 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l837
- **5. Invariant / propriété :** Crash pendant appel adaptateur. Assertion : OUTCOME_UNKNOWN ; aucun redémarrage automatique de l'appel.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** OUTCOME_UNKNOWN ; aucun redémarrage automatique de l'appel.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D10,D11,D12,D14. État analytique : D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D14=OWNER_DECISION_OR_FEATURE_GATE.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M2. Phase : 0.9D ou feature gated — worker/effet externe.

### AUTH-83 — Échec insertion AuditReceipt pendant T2
- **1. ID :** AUTH-83
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L838 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l838
- **5. Invariant / propriété :** Échec insertion AuditReceipt pendant T2. Assertion : Rollback transaction ; aucun ALLOW engagé ; spy = 0.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture ; armer le failpoint contrôlé au point concerné ; déclencher l'opération ; redémarrer si nécessaire ; vérifier l'état durable et le spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Rollback transaction ; aucun ALLOW engagé ; spy = 0.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D5,D10,D11,D12. État analytique : D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M2. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-84 — Erreur écriture/COMMIT T2
- **1. ID :** AUTH-84
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L839 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l839
- **5. Invariant / propriété :** Erreur écriture/COMMIT T2. Assertion : Aucune remise avant confirmation du commit ; aucun faux succès.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture ; armer le failpoint contrôlé au point concerné ; déclencher l'opération ; redémarrer si nécessaire ; vérifier l'état durable et le spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Aucune remise avant confirmation du commit ; aucun faux succès.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D5,D10,D11,D12. État analytique : D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M2. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-85 — SQLITE_BUSY jusqu'au busy_timeout
- **1. ID :** AUTH-85
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L840 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l840
- **5. Invariant / propriété :** SQLITE_BUSY jusqu'au busy_timeout. Assertion : Refus fermé ; aucun fallback ; spy = 0.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Refus fermé ; aucun fallback ; spy = 0.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D11,D12. État analytique : D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M2. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-86 — Connexion omet synchronous ou foreign_keys
- **1. ID :** AUTH-86
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L841 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l841
- **5. Invariant / propriété :** Connexion omet synchronous ou foreign_keys. Assertion : Connexion rejetée/désactivée avant opération protégée.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture ; armer le failpoint contrôlé au point concerné ; déclencher l'opération ; redémarrer si nécessaire ; vérifier l'état durable et le spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Connexion rejetée/désactivée avant opération protégée.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D11,D12. État analytique : D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** NO dans le cas minimal ; ajouter un spy si l'opération peut atteindre un adaptateur.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M2. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-87 — Binding ou adapter_key modifié entre résolution et T2
- **1. ID :** AUTH-87
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L842 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l842
- **5. Invariant / propriété :** Binding ou adapter_key modifié entre résolution et T2. Assertion : Révision/digest divergent ; refus/rollback ; zéro appel.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Révision/digest divergent ; refus/rollback ; zéro appel.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D4,D5,D10,D11,D14. État analytique : D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D14=OWNER_DECISION_OR_FEATURE_GATE.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M2. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-88 — Mutation imbriquée dict/list après fingerprint
- **1. ID :** AUTH-88
- **2. Classification / statut :** DUPLICATE_CANDIDATE — Doublon potentiel ; ne rien supprimer sans arbitrage des couches et assertions. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** AUTH-73.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L843 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l843
- **5. Invariant / propriété :** Mutation imbriquée dict/list après fingerprint. Assertion : Même assertion qu'AUTH-73 ; aucune valeur mutable altère la charge autorisée.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Même assertion qu'AUTH-73 ; aucune valeur mutable altère la charge autorisée.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D5,D10,D11. État analytique : D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** NO dans le cas minimal ; ajouter un spy si l'opération peut atteindre un adaptateur.
- **15. Tests connexes :** AUTH-73.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M2. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-89 — Révision politique change pendant réservation
- **1. ID :** AUTH-89
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L844 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l844
- **5. Invariant / propriété :** Révision politique change pendant réservation. Assertion : T2 refuse la révision périmée ; aucune invocation.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** T2 refuse la révision périmée ; aucune invocation.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D4,D5,D10,D11,D12. État analytique : D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M2. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-90 — Révocation admin concurrente avec deux CLI
- **1. ID :** AUTH-90
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L845 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l845
- **5. Invariant / propriété :** Révocation admin concurrente avec deux CLI. Assertion : Autorité et révision gagnante cohérentes ; aucune mise à jour perdue.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Autorité et révision gagnante cohérentes ; aucune mise à jour perdue.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D3,D4,D10,D11,D12. État analytique : D3=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M2. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-91 — DES indisponible après T2
- **1. ID :** AUTH-91
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L846 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l846
- **5. Invariant / propriété :** DES indisponible après T2. Assertion : ALLOW/outbox cohérents ; panne projection ne déclenche jamais une seconde remise.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** ALLOW/outbox cohérents ; panne projection ne déclenche jamais une seconde remise.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D10,D11,D12. État analytique : D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M2. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-92 — Mutation Working échoue après DISPATCH_CLAIMED
- **1. ID :** AUTH-92
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L847 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l847
- **5. Invariant / propriété :** Mutation Working échoue après DISPATCH_CLAIMED. Assertion : Résultat métier incertain ; aucune seconde tentative automatique.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture ; armer le failpoint contrôlé au point concerné ; déclencher l'opération ; redémarrer si nécessaire ; vérifier l'état durable et le spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Résultat métier incertain ; aucune seconde tentative automatique.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D8,D10,D11,D12. État analytique : D8=OWNER_DECISION_OR_FEATURE_GATE; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M2. Phase : 0.9C / feature gated — Working et stores auxiliaires.

### AUTH-93 — Restauration ancienne base valide après révocation
- **1. ID :** AUTH-93
- **2. Classification / statut :** DUPLICATE_CANDIDATE — Doublon potentiel ; ne rien supprimer sans arbitrage des couches et assertions. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** AUTH-65.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L848 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l848
- **5. Invariant / propriété :** Restauration ancienne base valide après révocation. Assertion : Même propriété anti-rollback qu'AUTH-65 ; grant révoqué jamais ressuscité.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture ; armer le failpoint contrôlé au point concerné ; déclencher l'opération ; redémarrer si nécessaire ; vérifier l'état durable et le spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Même propriété anti-rollback qu'AUTH-65 ; grant révoqué jamais ressuscité.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D9,D11,D12. État analytique : D9=OWNER_DECISION_OR_FEATURE_GATE; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** AUTH-65.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M2. Phase : 0.9C sauf si le store porte l'autorité ALLOW.

### AUTH-94 — Sauvegarde WAL pendant commits récents
- **1. ID :** AUTH-94
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L849 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l849
- **5. Invariant / propriété :** Sauvegarde WAL pendant commits récents. Assertion : Sauvegarde supportée restaure une base cohérente incluant les commits garantis.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture ; armer le failpoint contrôlé au point concerné ; déclencher l'opération ; redémarrer si nécessaire ; vérifier l'état durable et le spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Sauvegarde supportée restaure une base cohérente incluant les commits garantis.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D11,D12. État analytique : D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** NO dans le cas minimal ; ajouter un spy si l'opération peut atteindre un adaptateur.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M2. Phase : 0.9C sauf si le store porte l'autorité ALLOW.

### AUTH-95 — Deux processus démarrent pendant migration
- **1. ID :** AUTH-95
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L850 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l850
- **5. Invariant / propriété :** Deux processus démarrent pendant migration. Assertion : Un seul applique migration ; second lit nouveau schema_version ; pas de schéma partiel.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Un seul applique migration ; second lit nouveau schema_version ; pas de schéma partiel.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D11,D12. État analytique : D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** NO dans le cas minimal ; ajouter un spy si l'opération peut atteindre un adaptateur.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M2. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-96 — Suite de stockage sur OS supportés
- **1. ID :** AUTH-96
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L851 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l851
- **5. Invariant / propriété :** Suite de stockage sur OS supportés. Assertion : Chaque OS/version/filesystem déclaré respecte locking, commit, crash et recovery.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Chaque OS/version/filesystem déclaré respecte locking, commit, crash et recovery.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D7,D11,D12. État analytique : D7=OWNER_DECISION_OR_FEATURE_GATE; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** Windows et Linux natifs si tous deux supportés.
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** NO dans le cas minimal ; ajouter un spy si l'opération peut atteindre un adaptateur.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M2. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-97 — Crash système près des commits T2/T3/T4
- **1. ID :** AUTH-97
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L852 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l852
- **5. Invariant / propriété :** Crash système près des commits T2/T3/T4. Assertion : Après reboot, état conforme durabilité revendiquée ; jamais de double dispatch.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Après reboot, état conforme durabilité revendiquée ; jamais de double dispatch.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D9,D10,D11,D12. État analytique : D9=OWNER_DECISION_OR_FEATURE_GATE; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** Windows et Linux natifs si tous deux supportés.
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M2. Phase : 0.9C sauf si le store porte l'autorité ALLOW.

### AUTH-98 — CLI B démarre pendant invocation longue de CLI A
- **1. ID :** AUTH-98
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L853 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l853
- **5. Invariant / propriété :** CLI B démarre pendant invocation longue de CLI A. Assertion : B ne déclare pas arbitrairement A mort et ne redispatche pas son invocation.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** B ne déclare pas arbitrairement A mort et ne redispatche pas son invocation.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D5,D10,D11,D12. État analytique : D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M2. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-99 — PID réutilisé après crash
- **1. ID :** AUTH-99
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L854 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l854
- **5. Invariant / propriété :** PID réutilisé après crash. Assertion : Nouvelle instance ne récupère pas l'ownership depuis PID seul.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Nouvelle instance ne récupère pas l'ownership depuis PID seul.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D5,D10,D11,D12. État analytique : D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M2. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-100 — Effet externe aboutit mais réponse est perdue
- **1. ID :** AUTH-100
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L855 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l855
- **5. Invariant / propriété :** Effet externe aboutit mais réponse est perdue. Assertion : OUTCOME_UNKNOWN ; aucun retry sans idempotence distante démontrée.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** OUTCOME_UNKNOWN ; aucun retry sans idempotence distante démontrée.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D10,D11,D14. État analytique : D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D14=OWNER_DECISION_OR_FEATURE_GATE.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M2. Phase : 0.9D ou feature gated — worker/effet externe.

### AUTH-101 — Clés JSON dupliquées dans manifeste externe
- **1. ID :** AUTH-101
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1028 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l1028
- **5. Invariant / propriété :** Clés JSON dupliquées dans manifeste externe. Assertion : Rejet avant interprétation sémantique ; Capability Index inchangé.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Rejet avant interprétation sémantique ; Capability Index inchangé.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D4,D14. État analytique : D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D14=OWNER_DECISION_OR_FEATURE_GATE.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** NO dans le cas minimal ; ajouter un spy si l'opération peut atteindre un adaptateur.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M2. Phase : Différable si ingestion de manifestes externes désactivée.

### AUTH-102 — Manifeste remplacé entre contrôle taille et lecture
- **1. ID :** AUTH-102
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1029 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l1029
- **5. Invariant / propriété :** Manifeste remplacé entre contrôle taille et lecture. Assertion : Même handle pour taille/contenu ; lecture bornée ; index non muté à l'échec.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture ; armer le failpoint contrôlé au point concerné ; déclencher l'opération ; redémarrer si nécessaire ; vérifier l'état durable et le spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Même handle pour taille/contenu ; lecture bornée ; index non muté à l'échec.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D4,D7,D12. État analytique : D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D7=OWNER_DECISION_OR_FEATURE_GATE; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** Windows et Linux natifs si tous deux supportés.
- **12. Modèle de concurrence :** Processus écrivain distinct si le scénario inclut une course de fichier.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** NO dans le cas minimal ; ajouter un spy si l'opération peut atteindre un adaptateur.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M2. Phase : 0.9C / feature gated — scopes et primitives natifs.

### AUTH-103 — working.read sur Working avec outbox en attente
- **1. ID :** AUTH-103
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1030 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l1030
- **5. Invariant / propriété :** working.read sur Working avec outbox en attente. Assertion : Lecture pure ; aucun flush/publication/save/revision ; mutation séparée si décidée.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Lecture pure ; aucun flush/publication/save/revision ; mutation séparée si décidée.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D8,D10,D12. État analytique : D8=OWNER_DECISION_OR_FEATURE_GATE; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** NO dans le cas minimal ; ajouter un spy si l'opération peut atteindre un adaptateur.
- **15. Tests connexes :** AUTH-116.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M2. Phase : 0.9C / feature gated — Working et stores auxiliaires.

### AUTH-104 — IPOS crée Working sans délégation valide
- **1. ID :** AUTH-104
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1031 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l1031
- **5. Invariant / propriété :** IPOS crée Working sans délégation valide. Assertion : Refus ; zéro création ou modification Working.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Refus ; zéro création ou modification Working.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D5,D8,D10. État analytique : D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D8=OWNER_DECISION_OR_FEATURE_GATE; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M2. Phase : 0.9C / feature gated — Working et stores auxiliaires.

### AUTH-105 — Binding changé pendant T2
- **1. ID :** AUTH-105
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1032 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l1032
- **5. Invariant / propriété :** Binding changé pendant T2. Assertion : Aucun mapping périmé engagé ; source de vérité transactionnelle ou validation coordonnée.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Aucun mapping périmé engagé ; source de vérité transactionnelle ou validation coordonnée.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D4,D5,D10,D11,D12,D14. État analytique : D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D14=OWNER_DECISION_OR_FEATURE_GATE.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M2. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-106 — Substitution fichier/parent entre contrôle AAVP et ouverture
- **1. ID :** AUTH-106
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1033 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l1033
- **5. Invariant / propriété :** Substitution fichier/parent entre contrôle AAVP et ouverture. Assertion : Aucun objet non vérifié n'est lu comme ressource autorisée.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Aucun objet non vérifié n'est lu comme ressource autorisée.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D6,D7,D12. État analytique : D6=OWNER_DECISION_OR_FEATURE_GATE; D7=OWNER_DECISION_OR_FEATURE_GATE; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** Windows et Linux natifs si tous deux supportés.
- **12. Modèle de concurrence :** Processus écrivain distinct si le scénario inclut une course de fichier.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M2. Phase : 0.9C / feature gated — scopes et primitives natifs.

### AUTH-107 — Outbox DES injectée avec événement de type autorisation
- **1. ID :** AUTH-107
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1034 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l1034
- **5. Invariant / propriété :** Outbox DES injectée avec événement de type autorisation. Assertion : Aucun événement DES ne crée ALLOW, ticket ou ordre d'invocation.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Aucun événement DES ne crée ALLOW, ticket ou ordre d'invocation.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D4,D10,D11. État analytique : D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M2. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-108 — Deux processus modifient Working et publient dans DES
- **1. ID :** AUTH-108
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1035 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l1035
- **5. Invariant / propriété :** Deux processus modifient Working et publient dans DES. Assertion : Pas de mise à jour perdue, publication contradictoire ou séquence DES dupliquée.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Pas de mise à jour perdue, publication contradictoire ou séquence DES dupliquée.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D8,D11,D12. État analytique : D8=OWNER_DECISION_OR_FEATURE_GATE; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** NO dans le cas minimal ; ajouter un spy si l'opération peut atteindre un adaptateur.
- **15. Tests connexes :** AUTH-118 / AUTH-69.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M2. Phase : 0.9C / feature gated — Working et stores auxiliaires.

### AUTH-109 — CLI reçoit requête invalide avec inbox/outbox en attente
- **1. ID :** AUTH-109
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1036 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l1036
- **5. Invariant / propriété :** CLI reçoit requête invalide avec inbox/outbox en attente. Assertion : Aucun adaptateur/tâche lancé ; chaque effet maintenance est attribué à politique/route explicite.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Aucun adaptateur/tâche lancé ; chaque effet maintenance est attribué à politique/route explicite.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D4,D8,D10,D11,D12,D14. État analytique : D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D8=OWNER_DECISION_OR_FEATURE_GATE; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D14=OWNER_DECISION_OR_FEATURE_GATE.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M2. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-110 — Appel direct route agent/action différent binding engagé
- **1. ID :** AUTH-110
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1037 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l1037
- **5. Invariant / propriété :** Appel direct route agent/action différent binding engagé. Assertion : Zéro invocation ; aucun fallback AgentRegistry par nom libre.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Zéro invocation ; aucun fallback AgentRegistry par nom libre.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D4,D5,D10,D14. État analytique : D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D14=OWNER_DECISION_OR_FEATURE_GATE.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M2. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-111 — Junction Windows Python 3.10/3.11 et versions supportées
- **1. ID :** AUTH-111
- **2. Classification / statut :** CANONICAL — ID documenté dans les sources de conception/protocole ; cela ne signifie ni test implémenté, ni exécuté, ni décision propriétaire acceptée. Exécution : DOCUMENTED_UNEXECUTED.
- **3. Parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1038 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l1038
- **5. Invariant / propriété :** Junction Windows Python 3.10/3.11 et versions supportées. Assertion : Détection native ou scope refusé ; is_symlink seul ne vaut pas preuve.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Détection native ou scope refusé ; is_symlink seul ne vaut pas preuve.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D6,D7. État analytique : D6=OWNER_DECISION_OR_FEATURE_GATE; D7=OWNER_DECISION_OR_FEATURE_GATE.
- **11. Plateforme nécessaire :** Windows natif requis.
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** UNKNOWN / aucun crosswalk explicite dans les sources.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M2. Phase : 0.9C / feature gated — scopes et primitives natifs.

### AUTH-112 — A prépare T2 puis disparaît ; B tente T3 avec contexte reconstruit
- **1. ID :** AUTH-112
- **2. Classification / statut :** PROPOSED — Proposition C2.1/PASA-4 non intégrée aux documents de conception au HEAD source. Exécution : PROPOSED_C2.1_UNEXECUTED.
- **3. Parent éventuel :** AUTH-72.
- **4. Document source :** AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md L473 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/48dcc5326917851d881f365bb61ab94ce45c64b9/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md#l473
- **5. Invariant / propriété :** A prépare T2 puis disparaît ; B tente T3 avec contexte reconstruit. Assertion : B ne réclame pas ; aucun redispatch implicite.
- **6. Préconditions :** A possède InvocationContext/T2 ; A disparaît avant T3 ; B ne reçoit que des identifiants persistés. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** B ne réclame pas ; aucun redispatch implicite.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D5,D10,D11,D12. État analytique : D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** AUTH-72 / AUTH-79 / AUTH-80 / AUTH-98 / AUTH-99.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Premier DPG non exécutable, adaptateur espion uniquement, après arbitrages.

### AUTH-113 — Binding/adaptateur désactivé d'urgence après T2 avant T3
- **1. ID :** AUTH-113
- **2. Classification / statut :** PROPOSED — Proposition C2.1/PASA-4 non intégrée aux documents de conception au HEAD source. Exécution : PROPOSED_C2.1_UNEXECUTED.
- **3. Parent éventuel :** AUTH-51.
- **4. Document source :** AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md L474 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/48dcc5326917851d881f365bb61ab94ce45c64b9/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md#l474
- **5. Invariant / propriété :** Binding/adaptateur désactivé d'urgence après T2 avant T3. Assertion : Si kill switch adopté : pas de claim/remise après désactivation ; sinon révocation post-T2 suit règle acceptée.
- **6. Préconditions :** T2 est durable ; le kill switch est soit adopté et authentifié, soit explicitement absent. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Si kill switch adopté : pas de claim/remise après désactivation ; sinon révocation post-T2 suit règle acceptée.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D3,D4,D10,D11,D12. État analytique : D3=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** AUTH-39 / AUTH-51 / AUTH-105.
- **16. Limites et maturité :** Attendu PENDING_OWNER_DECISION : kill switch optionnel. Maturité M1. Phase : Core uniquement si kill switch adopté ; sinon option non applicable.

### AUTH-114 — Linux EUID/FSUID, cycle compte et UID réattribué
- **1. ID :** AUTH-114
- **2. Classification / statut :** PROPOSED — Proposition C2.1/PASA-4 non intégrée aux documents de conception au HEAD source. Exécution : PROPOSED_C2.1_UNEXECUTED.
- **3. Parent éventuel :** AUTH-33.
- **4. Document source :** AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md L475 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/48dcc5326917851d881f365bb61ab94ce45c64b9/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md#l475
- **5. Invariant / propriété :** Linux EUID/FSUID, cycle compte et UID réattribué. Assertion : Identité effective ou UID réattribué ne réutilise pas silencieusement les grants persistants.
- **6. Préconditions :** Linux natif ; comptes de test isolés ; possibilité contrôlée de changer EUID/FSUID et de recréer un UID. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Identité effective ou UID réattribué ne réutilise pas silencieusement les grants persistants.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D7,D9,D12. État analytique : D7=OWNER_DECISION_OR_FEATURE_GATE; D9=OWNER_DECISION_OR_FEATURE_GATE; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** Linux natif requis.
- **12. Modèle de concurrence :** Processus distincts + cycle de vie compte Linux, EUID/FSUID/UID contrôlés.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** AUTH-33.
- **16. Limites et maturité :** FSUID/EUID et UID réattribué sont des sous-cas séparés. Maturité M1. Phase : 0.9C / feature gated — scopes et primitives natifs.

### AUTH-115 — FilesAgent reçoit scope validé mais tente chemin reconstruit au lieu du handle
- **1. ID :** AUTH-115
- **2. Classification / statut :** PROPOSED — Proposition C2.1/PASA-4 non intégrée aux documents de conception au HEAD source. Exécution : PROPOSED_C2.1_UNEXECUTED.
- **3. Parent éventuel :** AUTH-106.
- **4. Document source :** AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md L476 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/48dcc5326917851d881f365bb61ab94ce45c64b9/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md#l476
- **5. Invariant / propriété :** FilesAgent reçoit scope validé mais tente chemin reconstruit au lieu du handle. Assertion : Seul objet couvert par scope/handle autorisé est énuméré.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture ; armer le failpoint contrôlé au point concerné ; déclencher l'opération ; redémarrer si nécessaire ; vérifier l'état durable et le spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Seul objet couvert par scope/handle autorisé est énuméré.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D6,D7,D14. État analytique : D6=OWNER_DECISION_OR_FEATURE_GATE; D7=OWNER_DECISION_OR_FEATURE_GATE; D14=OWNER_DECISION_OR_FEATURE_GATE.
- **11. Plateforme nécessaire :** Windows et Linux natifs si tous deux supportés.
- **12. Modèle de concurrence :** Processus écrivain distinct si le scénario inclut une course de fichier.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** AUTH-106 / AUTH-10–15 / AUTH-43–48 / AUTH-74.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : 0.9C / feature gated — scopes et primitives natifs.

### AUTH-116 — get_working/list_workings/get_schedule sous autorisation read
- **1. ID :** AUTH-116
- **2. Classification / statut :** SUBCASE — Sous-cas rattaché à un parent ; ID historique conservé, pas nécessairement un invariant autonome. Exécution : PROPOSED_C2.1_UNEXECUTED.
- **3. Parent éventuel :** AUTH-103.
- **4. Document source :** AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md L477 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/48dcc5326917851d881f365bb61ab94ce45c64b9/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md#l477
- **5. Invariant / propriété :** get_working/list_workings/get_schedule sous autorisation read. Assertion : Aucun flush, event, save, recalcul persistant ou mutation ; sinon permission séparée.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture synthétique ; déclencher une demande unique ; inspecter décision, store et spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Aucun flush, event, save, recalcul persistant ou mutation ; sinon permission séparée.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D8,D10,D12. État analytique : D8=OWNER_DECISION_OR_FEATURE_GATE; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** NO dans le cas nominal.
- **14. Spy adapter :** NO dans le cas minimal ; ajouter un spy si l'opération peut atteindre un adaptateur.
- **15. Tests connexes :** AUTH-103.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : 0.9C / feature gated — Working et stores auxiliaires.

### AUTH-117 — Crash système os.replace/création JSON/JSONL/fsync répertoire
- **1. ID :** AUTH-117
- **2. Classification / statut :** PROPOSED — Proposition C2.1/PASA-4 non intégrée aux documents de conception au HEAD source. Exécution : PROPOSED_C2.1_UNEXECUTED.
- **3. Parent éventuel :** AUTH-52.
- **4. Document source :** AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md L478 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/48dcc5326917851d881f365bb61ab94ce45c64b9/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md#l478
- **5. Invariant / propriété :** Crash système os.replace/création JSON/JSONL/fsync répertoire. Assertion : Durabilité conforme garantie publiée ; aucun reçu/outbox faussement durable.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture ; armer le failpoint contrôlé au point concerné ; déclencher l'opération ; redémarrer si nécessaire ; vérifier l'état durable et le spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Durabilité conforme garantie publiée ; aucun reçu/outbox faussement durable.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D11,D12. État analytique : D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** Linux natif requis.
- **12. Modèle de concurrence :** Processus unique ; ne prouve aucune garantie inter-processus.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** NO dans le cas minimal ; ajouter un spy si l'opération peut atteindre un adaptateur.
- **15. Tests connexes :** AUTH-52 / AUTH-64 / AUTH-66.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : 0.9C / feature gated — scopes et primitives natifs.

### AUTH-118 — Deux processus récupèrent même outbox et modifient Working/DES
- **1. ID :** AUTH-118
- **2. Classification / statut :** SUBCASE — Sous-cas rattaché à un parent ; ID historique conservé, pas nécessairement un invariant autonome. Exécution : PROPOSED_C2.1_UNEXECUTED.
- **3. Parent éventuel :** AUTH-108.
- **4. Document source :** AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md L479 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/48dcc5326917851d881f365bb61ab94ce45c64b9/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md#l479
- **5. Invariant / propriété :** Deux processus récupèrent même outbox et modifient Working/DES. Assertion : Pas de lost update, publication contradictoire, ack dupliqué ou séquence répétée.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Pas de lost update, publication contradictoire, ack dupliqué ou séquence répétée.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D8,D11,D12. État analytique : D8=OWNER_DECISION_OR_FEATURE_GATE; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION.
- **11. Plateforme nécessaire :** Windows et Linux natifs si tous deux supportés.
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** NO dans le cas minimal ; ajouter un spy si l'opération peut atteindre un adaptateur.
- **15. Tests connexes :** AUTH-108 / AUTH-69.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : 0.9C / feature gated — Working et stores auxiliaires.

### AUTH-119 — Parsing strict NaN/Infinity remplacement et fichier qui grandit
- **1. ID :** AUTH-119
- **2. Classification / statut :** SUBCASE — Sous-cas rattaché à un parent ; ID historique conservé, pas nécessairement un invariant autonome. Exécution : PROPOSED_C2.1_UNEXECUTED.
- **3. Parent éventuel :** AUTH-101.
- **4. Document source :** AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md L480 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/48dcc5326917851d881f365bb61ab94ce45c64b9/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md#l480
- **5. Invariant / propriété :** Parsing strict NaN/Infinity remplacement et fichier qui grandit. Assertion : JSON non valide rejeté ; même handle/lecture bornée ; index non muté partiellement.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer la fixture ; armer le failpoint contrôlé au point concerné ; déclencher l'opération ; redémarrer si nécessaire ; vérifier l'état durable et le spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** JSON non valide rejeté ; même handle/lecture bornée ; index non muté partiellement.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D4,D7,D12,D14. État analytique : D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D7=OWNER_DECISION_OR_FEATURE_GATE; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D14=OWNER_DECISION_OR_FEATURE_GATE.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Processus écrivain distinct si le scénario inclut une course de fichier.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** NO dans le cas minimal ; ajouter un spy si l'opération peut atteindre un adaptateur.
- **15. Tests connexes :** AUTH-101 / AUTH-102.
- **16. Limites et maturité :** Scénario composite à répartir parsing AUTH-101 vs I/O AUTH-102. Maturité M1. Phase : Différable si ingestion de manifestes externes désactivée.

### AUTH-120 — Digest approuvé contre callable réellement chargé/consommé
- **1. ID :** AUTH-120
- **2. Classification / statut :** PROPOSED — Proposition C2.1/PASA-4 non intégrée aux documents de conception au HEAD source. Exécution : PROPOSED_C2.1_UNEXECUTED.
- **3. Parent éventuel :** AUTH-105.
- **4. Document source :** AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md L481 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/48dcc5326917851d881f365bb61ab94ce45c64b9/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md#l481
- **5. Invariant / propriété :** Digest approuvé contre callable réellement chargé/consommé. Assertion : Mismatch => refus ou redémarrage avant remise ; jamais appel ancien callable non approuvé.
- **6. Préconditions :** DPG/Invocation Boundary de test ; store isolé ; adaptateurs réels désactivés ; données synthétiques. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Mismatch => refus ou redémarrage avant remise ; jamais appel ancien callable non approuvé.
- **9. Résultat interdit :** ALLOW non autorisé, fallback libre, changement de cible, mutation interdite ou remise contraire à l'assertion.
- **10. Décisions D3–D14 :** D4,D11,D14. État analytique : D4=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D14=OWNER_DECISION_OR_FEATURE_GATE.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** AUTH-39 / AUTH-71 / AUTH-105.
- **16. Limites et maturité :** UNKNOWN si la source ne précise pas fixture/point de synchronisation.Maturité M1. Phase : Core : vérifier callable ; hot reload différable si redémarrage obligatoire.

### AUTH-121 — Transfert authentifié invocation vers worker DEM
- **1. ID :** AUTH-121
- **2. Classification / statut :** PROPOSED — Proposition C2.1/PASA-4 non intégrée aux documents de conception au HEAD source. Exécution : PROPOSED_C2.1_UNEXECUTED.
- **3. Parent éventuel :** AUTH-79.
- **4. Document source :** AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md L482 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/48dcc5326917851d881f365bb61ab94ce45c64b9/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md#l482
- **5. Invariant / propriété :** Transfert authentifié invocation vers worker DEM. Assertion : Worker reçoit claim one-use et contexte exact ; pas de nouvelle résolution/rejeu.
- **6. Préconditions :** Un worker DEM séparé existe dans la fixture ; sans worker, scénario non applicable. DPG non exécutable ; adaptateur espion seulement. D3–D14 restent ouvertes sauf acceptation explicite. D1/D2 acceptées.
- **7. Étapes :** Préparer deux processus OS indépendants ; installer une barrière sur la fenêtre indiquée par le scénario ; exécuter l'opération concurrente ; relire l'autorité partagée et l'état spy. Détails de fixture/timeout/synchronisation non spécifiés par la source = UNKNOWN.
- **8. Résultat attendu exact :** Worker reçoit claim one-use et contexte exact ; pas de nouvelle résolution/rejeu.
- **9. Résultat interdit :** État partiel/incohérent, perte de l'invariant, remise non liée au binding ou faux succès durable.
- **10. Décisions D3–D14 :** D5,D10,D11,D12,D14. État analytique : D5=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D10=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D11=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D12=CORE_BLOCKER_IF_PROTECTED_INVOCATION; D14=OWNER_DECISION_OR_FEATURE_GATE.
- **11. Plateforme nécessaire :** OS-agnostique pour logique ; exécuter sur chaque OS effectivement supporté (UNKNOWN actuellement).
- **12. Modèle de concurrence :** Au moins deux processus OS distincts ; barrières de synchronisation nécessaires.
- **13. Injection de panne :** YES — failpoint contrôlé ; emplacement exact UNKNOWN tant que le protocole d'implémentation ne le fixe pas.
- **14. Spy adapter :** YES — compter les remises, cible, invocation/claim et paramètres consommés.
- **15. Tests connexes :** AUTH-72 / AUTH-79 / AUTH-110 / AUTH-112.
- **16. Limites et maturité :** PENDING : requis uniquement avant introduction d'un worker DEM séparé. Maturité M1. Phase : 0.9D ou feature gated — worker/effet externe.

## 6. Réconciliation AUTH-112 à AUTH-121 et AUTH-118-CI

| ID | Vérification | Parent/crosswalk | Disposition | Blocage |
|---|---|---|---|---|
| AUTH-112 | Propriété de l'InvocationContext de A entre T2 et T3 ; B ne reconstruit pas un contexte équivalent. PID seul insuffisant. | AUTH-72/79/80/98/99 ; AUTH-121 si worker. | PROPOSED distinct : invariant de propriétaire non transférable. | D5/D10/D11/D12 ; contrat owner/nonce. |
| AUTH-113 | Kill switch post-T2/pré-T3, séparé de la révocation ordinaire. | AUTH-39/51/105. | PROPOSED ; ne devient test bloquant que si kill switch adopté. | PENDING_OWNER_DECISION D10 (autorité D3/D4). |
| AUTH-114 | Deux dimensions Linux : EUID/FSUID utilisés pour contrôle de fichiers ; cycle de vie compte et UID réattribué. | AUTH-33 contexte principal, non équivalent. | PROPOSED ; garder sous-cas FSUID/EUID et UID/incarnation séparés. | Linux natif ; D7/D9/D12. D1/D2 inchangées. |
| AUTH-115 | FilesAgent consomme le handle du scope autorisé et non un chemin reconstruit. | AUTH-106 ; AUTH-10–15/43–48/74. | PROPOSED distinct au niveau adaptateur FilesAgent ; énumération ≠ lecture de contenu. | D6/D7 ; fonction fichiers désactivée avant arbitrage. |
| AUTH-116 | get_working/list_workings/get_schedule n'ont aucun effet de bord sous read. | AUTH-103. | SUBCASE paramétré AUTH-103 ; trois assertions méthode par méthode. | D8/D10/D12 ; Working protégé désactivé jusque-là. |
| AUTH-117 | Durabilité POSIX JSON/JSONL et entrée de répertoire après création/remplacement. | AUTH-52/64/66. | PROPOSED distinct de SQLite et de sa durabilité. | Linux natif ; D11/D12. Windows a des primitives distinctes. |
| AUTH-118 | Recovery outbox et mutations Working/DES en concurrence depuis plusieurs processus OS. | AUTH-108/69. | SUBCASE multiprocessus Working/DES ; distinct du test thread existant. | D8/D11/D12. |
| AUTH-119 | Cas composite parsing strict + constantes NaN/Infinity + remplacement + croissance pendant lecture. | AUTH-101/102. | SUBCASE cross-cutting ; répartir parsing vers 101 et I/O/handle vers 102, ID historique conservé. | D4/D7/D12/D14 ; import externe peut être désactivé. |
| AUTH-120 | Callable réellement chargé/consommé comparé au digest approuvé. | AUTH-39/71/105. | PROPOSED distinct pour processus ancien/callable conservé ; redémarrage possible si hot reload interdit. | D4/D11/D14 ; vérifier callable avant remise malgré redémarrage. |
| AUTH-121 | Transfert authentifié vers worker DEM avec claim one-use et contexte exact. | AUTH-72/79/110/112. | PROPOSED feature-gated ; pas requis avant worker séparé. | D5/D10/D11/D12/D14. |

### AUTH-118-CI — sous-cas provisoire, pas nouvel ID canonique

- **Classification :** SUBCASE ; **parent :** AUTH-118 ; **ID canonique :** aucun.
- **Source :** C2.1 §12.5, ligne 730.
- **Propriété :** deux processus lisent/modifient/rechargent simultanément le Capability Index ; aucune mise à jour perdue ; révision et binding cohérents.
- **Préconditions :** index partagé, deux processus OS, snapshots/révisions contrôlés.
- **Étapes :** A et B lisent la révision N ; les deux préparent une mutation ; exécution concurrente synchronisée ; relecture de l'index et comparaison des révisions/bindings.
- **Attendu :** sérialisation ou conflit explicite ; aucune mutation perdue ; aucun READY issu d'un état mixte/périmé.
- **Interdit :** utiliser un RLock local comme preuve de sérialisation inter-processus.
- **Décisions :** D4/D11/D12/D14. Windows/Linux si tous deux supportés. Deux processus OS distincts.
- **Panne :** non dans le cas nominal ; oui dans un sous-cas crash au cours de l'écriture/remplacement.
- **Spy :** oui si une résolution est suivie d'une invocation ; sinon vérification de l'index uniquement.

## 7. Crosswalk des documents sources

| Source | IDs | Traitement |
|---|---|---|
| AUTHORIZATION-MANAGER-DESIGN.md, lignes 471–502 | AUTH-01–32 | Définitions initiales, CANONICAL documentaire. |
| AUTHORIZATION-MANAGER-DESIGN.md, lignes 591–612 | AUTH-33–54 | Tests d'identité, Working, scopes, concurrence/rollback. |
| AUTHORIZATION-CONTRACTS-0.9A.md, lignes 395–397 | AUTH-55–57 | Entrée JSON et ingestion. |
| AUTHORIZATION-CONTRACTS-0.9A.md, lignes 463–465 | AUTH-58–60 | OperatorContext et ApprovalRecord. |
| AUTHORIZATION-STORAGE-OPTIONS-0.9A.md, lignes 160–166 | AUTH-61–67 | Stockage/transactions/plateformes. |
| AUTHORIZATION-ENFORCEMENT-MAP.md, ligne 571 | AUTH-68 | Recovery outbox Working au bootstrap. |
| AUTHORIZATION-MANAGER-DESIGN.md, lignes 909–914 | AUTH-69–74 | Concurrence, atomicité, binding, params, stabilité fichier. |
| AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md, lignes 830–855 | AUTH-75–100 | Tests transaction/crash/recovery. |
| AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md, lignes 1028–1038 | AUTH-101–111 | G1 canonisés ; anciens G1 75–84 sont historiques. |
| C2.1 §7.2 et §12.5, lignes 473–482 | AUTH-112–121 | Propositions PASA-4 ; non canoniques au HEAD design. |

Les anciens AUTH-75 à AUTH-84 du rapport G1 ne sont pas les AUTH-75 à AUTH-84 du protocole transactionnel. Le mapping canonique G1 est AUTH-101 à AUTH-110 ; AUTH-111 est le cas junction Windows.

## 8. Doublons, chevauchements, sous-cas

| Groupe | Classe | Analyse et disposition provisoire |
|---|---|---|
| AUTH-21 / AUTH-76 | DUPLICATE_CANDIDATE | Même consommation concurrente du ticket ; 76 est transactionnel/UPDATE conditionnel. Garder 21 si la couche contrat apporte une preuve indépendante. |
| AUTH-72 / AUTH-79 | OVERLAP | Même claim T3 ; 79 est transactionnel, 72 peut rester le contrat d'invocation. |
| AUTH-73 / AUTH-88 | DUPLICATE_CANDIDATE / SUBCASE | Mutation dict/list après fingerprint ; 88 sous-cas de 73. |
| AUTH-65 / AUTH-93 | DUPLICATE_CANDIDATE | Restauration ancienne base après révocation ; 94 reste distinct pour cohérence backup WAL. |
| AUTH-103 / AUTH-116 | SUBCASE | Même invariant read sans effets ; 116 paramètre les trois méthodes. |
| AUTH-108 / AUTH-118 | SUBCASE | 118 ajoute recovery concurrente par vrais processus OS. |
| AUTH-101 / AUTH-102 / AUTH-119 | SUBCASE | 119 composite ; répartir parsing et I/O/handle dans 101 et 102. |
| AUTH-15 / AUTH-43 / AUTH-106 / AUTH-115 | OVERLAP par couche | TOCTOU générique, identité handle, AAVP et FilesAgent sont des preuves différentes. |
| AUTH-39 / AUTH-71 / AUTH-87 / AUTH-105 / AUTH-120 | OVERLAP temporel | Fenêtres différentes : post-résolution, pré-T2, post-T2/pré-T3, callable chargé ancien. |
| AUTH-17 / AUTH-54 | SUBCASE temporel | Rollback date invalide vs grant expiré qui redevient valide après reboot. |
| AUTH-62 / AUTH-78 | OVERLAP | Linéarisation vs répétition contrôlée ; conserver la répétition seulement si elle vérifie plus qu'un nombre d'itérations. |
| AUTH-24 / AUTH-83 / AUTH-84 / AUTH-70 | OVERLAP par couche | Store indisponible, INSERT receipt, COMMIT T2 et intégration atomique. |

Aucun ID n'est supprimé, fusionné ou renuméroté. Aucun DEPRECATED_CANDIDATE n'est attribué : les sources ne justifient pas de dépréciation ferme.

## 9. Lacunes de couverture et faux positifs de couverture

1. **Capability Index multiprocessus :** manquant explicitement dans AUTH-108/AUTH-118 ; AUTH-118-CI est proposé comme sous-cas.
2. **Linux identité :** AUTH-114 doit distinguer EUID/FSUID et cycle de vie/UID réattribué ; AUTH-33 n'est pas équivalent.
3. **Machine à états :** fixer propriétaire, preuve et transitions. C2.1 précise que STARTED est dans le modèle autorisation ; ADAPTER_ACKNOWLEDGED est ACK de remise, pas preuve de début d'effet métier.
4. **Callable réel :** AUTH-120 doit inspecter le callable effectivement utilisé, pas seulement digest/adapter_key déclaré.
5. **Bootstrap :** AUTH-57 scan inbox, AUTH-68 recovery outbox, AUTH-109 requête invalide doivent être tests séparés.
6. **Durabilité :** AUTH-117 concerne JSON/JSONL POSIX, pas SQLite ; AUTH-52/64/66 gardent leurs propres garanties.
7. **Transport :** AUTH-34/35 doivent tester le transport natif, pas un PrincipalContext construit artificiellement.
8. **Admin :** AUTH-53/90 doivent couvrir les routes admin hors Coordinator.

Les tests runtime existants ne sont pas équivalents à des tests AUTH : le test DES concurrent utilise des threads, le duplicate JSON test est catalogue-only, AAVP symlink/outside-root ne prouve pas l'identité du handle consommé, Working recovery ne prouve pas la pureté d'une lecture autorisée, et Capability Index READY ne prouve pas l'intégrité cryptographique du binding.

## 10. Environnements nécessaires

### Windows natif

AUTH-13/14/34/35, 43–45, 53, 61–67, 96/97, 102, 106, 111, 115, 117/118 et 118-CI lorsque Windows est supporté : junctions/reparse, UNC, GLOBALROOT, ADS, IPC/impersonation, remplacement/handles, verrouillage et durabilité. Versions OS/Python/filesystem exactes = UNKNOWN à arbitrer.

### Linux natif

AUTH-13/15/34/35, 43, 46–48, 52, 61–67, 74, 96/97, 102, 106, 114, 115, 117/118 et 118-CI : socket credentials, EUID/FSUID, UID réattribué, magic links, bind mounts, hardlinks, handle identity, fsync directory et stockage local.

### Processus distincts / comptes OS

Processus OS distincts pour les tests de ticket, claim, stockage, migration, recovery et ownership : AUTH-18/19/21, 34/35, 39, 43, 53, 61/62, 67, 69, 71/72, 75–80, 82, 85, 87, 89/90, 95–100, 105, 108/109, 112/114/118/120/121. AUTH-30/31 nécessitent deux comptes OS distincts. AUTH-33/59 nécessitent deux clients sous le même compte OS.

### Injection de panne

Failpoints à définir pour AUTH-17–19, 24/26, 34/35, 39/40/42/43, 49–54, 60–69, 70–87, 89–100, 102, 105, 108/109, 112–115, 117–121. Le test doit nommer le point d'arrêt, la méthode de redémarrage et l'état à relire. SIGKILL/TerminateProcess ne prouve pas une coupure d'alimentation : AUTH-52/97/117 demandent VM ou banc crash système.

### Spy adapter

Spy requis chaque fois que l'attendu affirme zéro appel, une seule remise, aucune cible alternative ou aucun retry : notamment AUTH-01–09, 15–32, 36–40, 42–60, 69–84, 87–92, 97–100, 104–115, 120/121. Le spy capture invocation_id, claim_id, binding/route, callable/build id, digest params consommés, PID + nonce d'instance, nombre de remises et résultat simulé.

## 11. Décisions D3–D14

| Décision | État | Impact |
|---|---|---|
| D3 — Opérateur / approbation | PENDING_OWNER_DECISION | Bloque création/révocation de grants utilisables ; AUTH-04/05/58–60. |
| D4 — Politique et binding trust | PENDING_OWNER_DECISION | Bloque tout ALLOW protégé ; politique versionnée et autorité des bindings. |
| D5 — Ticket/invocation exacte | PENDING_OWNER_DECISION | Bloque T2/T3, one-use, liaison paramètres/scope. |
| D6 — Scope fichier | PENDING_OWNER_DECISION | Reportable seulement si opérations fichiers protégées désactivées/refusées. |
| D7 — OS/filesystems/primitives | PENDING_OWNER_DECISION | Bloque activation scopes natifs et claims de portabilité. |
| D8 — Working owner/délégation | PENDING_OWNER_DECISION | Reportable si Working protégé est désactivé. |
| D9 — Anti-rollback | PENDING_OWNER_DECISION | Ne pas annoncer des grants persistants résistants à restauration. |
| D10 — Crash/états/révocation/urgence | PENDING_OWNER_DECISION | Bloque dispatch réel et machine à états de production. Kill switch optionnel. |
| D11 — Concurrence/broker | PENDING_OWNER_DECISION | Bloque garanties multiprocessus partagées. |
| D12 — Stockage/durabilité/backup | PENDING_OWNER_DECISION | Bloque revendication durable de l'autorité transactionnelle. SQLite WAL reste candidat. |
| D13 — Temps/expiration | PENDING_OWNER_DECISION | TTL monotone des tickets éphémères à définir ; grants persistants UTC/high-water différables si pas de persistance reboot. |
| D14 — Isolation/adaptateurs tiers | PENDING_OWNER_DECISION | Peut être différée tant que seuls les adaptateurs intégrés sont approuvés et manifestes tiers restent NOT_BOUND. |

D1/D2 sont ACCEPTED et ne sont pas réouvertes. Le cœur d'autorisation avant toute invocation protégée réelle exige D3/D4/D5/D10/D11/D12/D13, une Invocation Boundary unique, un ticket lié à l'invocation et un callable exactement identifié. Le premier incrément recommandé reste non exécutable avec spy adapter uniquement.

## 12. Matrice minimale du premier DPG

| Lot | IDs source | Assertion minimale |
|---|---|---|
| Entrée stricte | AUTH-55/56/101 | Clés dupliquées et champs autorité client rejetés avant dispatch. |
| Principal OS D1/D2 | AUTH-02/03/33–35 | Identité transportée ; même compte => même principal ; aucun fallback. |
| Opérateur/grants | AUTH-04/05/58–60 | Aucun grant sans OperatorContext/ApprovalRecord valides. |
| Refus de base | AUTH-01/06–09/16 | DENY exact et spy=0. |
| Binding/callable | AUTH-27–29/39/71/87/105/110/120 | Callable réellement consommé = binding engagé, sinon spy=0. |
| Ticket/params | AUTH-19/20/36/37/73 (88 sous-cas) | Ticket one-use ; paramètres réellement consommés identiques au fingerprint. |
| Révocation/temps | AUTH-17/18/51/54/77/78 | Ordre commit/expiry conforme à politique acceptée. |
| Atomicité T2 | AUTH-24/64/70/83/84 | Ticket+AuditReceipt+InvocationCommitted atomiques ; erreur => spy=0. |
| Concurrence | AUTH-75/76/79 | Vrais processus ; reservation/consume/claim uniques ; spy ≤ 1. |
| Ownership T2/T3 | AUTH-98/99/112 | B ne reprend pas A ; PID seul insuffisant. |
| Recovery/outcome | AUTH-80–82/100 | Pas de redispatch ; OUTCOME_UNKNOWN après ambiguïté. |
| DES | AUTH-107 | DES ne fabrique pas ALLOW/ticket/dispatch. |
| Kill switch | AUTH-113 | Seulement si adopté ; sinon expliciter absence de kill switch post-T2. |

## 13. Tests reportables

**0.9C :** scopes natifs AUTH-10–15/43–48/74/102/106/111/115 ; Working AUTH-30/31/40–42/68/92–104/108/116/118 ; AUTH-118-CI ; durabilité JSON/JSONL AUTH-117 ; identité Linux AUTH-114 ; anti-rollback/backup AUTH-49/52/65/93/94/97 ; migration/portabilité AUTH-95/96. Ces fonctions doivent rester désactivées/refusées tant qu'elles sont reportées. Les transactions DPG portant ALLOW ne sont pas reportables.

**0.9D :** sandbox OS D14, composants tiers, idempotence distante et effets externes, extension AUTH-100 ; transfert vers worker DEM AUTH-121 seulement avant introduction du worker. OUTCOME_UNKNOWN demeure obligatoire sans preuve d'idempotence distante.

## 14. Rapport de classification

CANONICAL signifie défini dans les documents sources, pas implémenté/approuvé. PROPOSED réserve AUTH-112–121. SUBCASE qualifie les extensions 116/118/119. OVERLAP conserve les couches distinctes. DUPLICATE_CANDIDATE ne permet pas une suppression automatique. Aucun DEPRECATED_CANDIDATE n'est attribué. AUTH-118-CI reste non canonique.

## 15. Limites du travail

1. Registre proposé, non normatif ; approbation propriétaire absente.
2. Scénarios sources parfois haut niveau : fixture, barrier, timeout et failpoint restent UNKNOWN quand non spécifiés.
3. Dépendances D3–D14 sont analytiques, pas des décisions.
4. DPG/DEM absents du runtime à la base de référence ; aucun test AUTH exécuté.
5. Les tests composants existants ne valident pas les garanties DPG, multiprocessus ou crash système.
6. Rapport PASA-4 primaire non archivé indépendamment dans Git selon C2.1 §12.10.
7. Versions OS/Python/filesystem supportées restent UNKNOWN sauf mention explicite de Python >=3.10 dans le projet et cas junction Python 3.10/3.11.
8. Seuils timeout, horloge, backup, rétention, durabilité et politique admin restent PENDING_OWNER_DECISION.

## 16. Références, opérations et vérifications

- C2.1 : 48dcc5326917851d881f365bb61ab94ce45c64b9 ; branche DARA-C2-AUDIT-CONSOLIDATION.
- Design : 59aa0d8fc94f037e9847252b97873db4deb05ee6 ; branche DARA-AUTHORIZATION-DESIGN.
- Code : 6484ca5f4c0ec7cee84b2678e63690de9afbda17 ; branche DARA-INTEGRATION-TEST-2026-12.
- Fichier créé : implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TEST-REGISTRY-MASTER-PROPOSAL-GPT1.md sur branche dédiée DARA-AUTH-TEST-REGISTRY-GPT1.
- Aucun fichier runtime, design stable ou branche d'intégration modifié.
- Vérifications effectuées : existence/HEAD des 3 références ; compare commits ; lecture des six documents ; inventaire AUTH-01–121 ; inspection statique des tests Python existants et des cas de threads, parsing catalogue, Working outbox, AAVP et Capability Index.
- Aucun test, moteur AutoBridge/DARA ou DPG n'a été exécuté.
- Aucune fusion/PR n'a été créée.
- Décisions humaines : classifications overlap/duplicate/subcase, D3–D14, plateformes, machine à états, ownership T2/T3, kill switch, politique DEM et acceptation AUTH-118-CI.

**Statut final proposé :** registre maître documentaire construit, non normatif, non exécuté ; DARA 0.9B demeure bloqué par les décisions architecturales centrales.