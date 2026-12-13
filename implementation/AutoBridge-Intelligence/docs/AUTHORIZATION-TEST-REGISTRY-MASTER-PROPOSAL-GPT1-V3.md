# DARA 0.9A — Registre maître proposé des tests d'autorisation AUTH-01 à AUTH-121 — V3

**Proposition indépendante GPT1 — révision après contre-audits GPT3 et ChatGPT ; document non normatif.**  
**Branche :** `DARA-AUTH-TEST-REGISTRY-GPT1-V3`, créée depuis le commit V1 immuable `622b6207064de9d4fe3f7356d9fcbf6030177604`.  
**Commit parent V1 :** `622b6207064de9d4fe3f7356d9fcbf6030177604`. **C2.1 :** `48dcc5326917851d881f365bb61ab94ce45c64b9`. **Design :** `59aa0d8fc94f037e9847252b97873db4deb05ee6`. **Code :** `6484ca5f4c0ec7cee84b2678e63690de9afbda17`.  
**Fichier :** `implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TEST-REGISTRY-MASTER-PROPOSAL-GPT1-V3.md`. **Date :** 13 décembre 2026.

> V3 conserve AUTH-01 à AUTH-121 et leurs références. Aucun test n'est déclaré implémenté ou exécuté. Le premier DPG reste non exécutable et peut appeler uniquement un adaptateur espion. Aucune décision D3–D14 n'est prise par ce document.

## 1. Statut et portée

- V1 reste disponible et inchangée au commit `622b6207064de9d4fe3f7356d9fcbf6030177604` sur `DARA-AUTH-TEST-REGISTRY-GPT1`.
- V2 est conservée immuablement ; V3 est une nouvelle branche documentaire issue exactement du commit V2 ; le fichier V3 est un artefact séparé.
- AUTH-01 à AUTH-111 possèdent une définition documentaire de conception/protocole ; cela ne signifie ni implémenté, ni exécuté.
- AUTH-112 à AUTH-121 restent PROPOSED issus de C2.1/PASA-4.
- AUTH-118-CI reste un sous-cas documentaire provisoire d'AUTH-118 et jamais un nouvel identifiant AUTH.
- D1/D2 sont ACCEPTED et non rouvertes : le principal V1 est fondé sur le compte OS authentifié par le transport local ; les clients IA sous le même compte OS partagent principal et autorisations. Aucun cloisonnement inter-processus same-account n'est promis.
- D3–D14 restent PENDING_OWNER_DECISION. Une fonction peut être reportée uniquement si elle est réellement désactivée/refusée ; son test devient NOT_APPLICABLE_WHILE_DISABLED, jamais PASS.
- Aucun test AUTH n'est attesté M3/M4 ; aucune preuve d'exécution de tests AUTH du futur DPG n'est disponible.

## 2. Références immuables et vérification

| Référence | Commit / branche | État vérifié |
|---|---|---|
| V1 | `622b6207064de9d4fe3f7356d9fcbf6030177604`, DARA-AUTH-TEST-REGISTRY-GPT1 | HEAD exact ; utilisée en lecture seule. |
| C2.1 | `48dcc5326917851d881f365bb61ab94ce45c64b9`, DARA-C2-AUDIT-CONSOLIDATION | HEAD exact ; document présent, 822 lignes. |
| Design | `59aa0d8fc94f037e9847252b97873db4deb05ee6`, DARA-AUTHORIZATION-DESIGN | HEAD exact. |
| Code | `6484ca5f4c0ec7cee84b2678e63690de9afbda17`, DARA-INTEGRATION-TEST-2026-12 | HEAD exact. |
| Compare C2.1→V1 | C2.1 base, V1 head | V1 avance de 3 commits documentaires ; seul le registre V1 est ajouté. |
| PASA-4 primaire | Mentionné en C2.1 §12.10 | Pas d'artefact Git primaire indépendant vérifié ; provenance incomplète conservée. |

Documents examinés : AUTHORIZATION-MANAGER-DESIGN.md, AUTHORIZATION-CONTRACTS-0.9A.md, AUTHORIZATION-STORAGE-OPTIONS-0.9A.md, AUTHORIZATION-ENFORCEMENT-MAP.md, AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md, C2/C2.1 et le registre V1.

## 3. Classification, statut et maturité

- **CANONICAL** : ID défini dans un document source de conception/protocole ; cela ne signifie ni approuvé, ni implémenté, ni exécuté.
- **PROPOSED** : ID proposé par C2.1/PASA-4, non intégré au registre maître de conception.
- **SUBCASE** : sous-cas rattaché à un parent ; ID historique conservé.
- **OVERLAP** : recouvrement, mais preuve potentiellement distincte par couche ou fenêtre temporelle.
- **DUPLICATE_CANDIDATE** : doublon plausible à examiner ; aucune suppression/fusion automatique.
- **DEPRECATED_CANDIDATE** : candidat à dépréciation ; aucun ID n'est classé ainsi faute de preuve et d'approbation suffisantes.

Statuts d'applicabilité : `SPECIFIED_UNEXECUTED`, `PROPOSED_UNACCEPTED_UNEXECUTED`, `BLOCKED_BY_OWNER_DECISION`, `NOT_APPLICABLE_WHILE_DISABLED`. Un test reporté n'est jamais compté PASS.

Maturité : **M1** = invariant/scénario décrit mais fixture/synchronisation/assertion à compléter ; **M2** = scénario et assertion technique identifiés mais décisions, failpoints ou environnement à finaliser ; **M3** = implémenté ; **M4** = exécuté avec preuve. Aucun AUTH M3/M4 attesté.

## 4. Index compact des 121 tests

| ID | Classification | Statut documentaire | Applicabilité V3 | Parent | Source / ancrage | Maturité | Décisions D3–D14 |
|---|---|---|---|---|---|---|
| AUTH-01 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-MANAGER-DESIGN.md L471 | M1 | D4, D5 |
| AUTH-02 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-MANAGER-DESIGN.md L472 | M1 | — |
| AUTH-03 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-MANAGER-DESIGN.md L473 | M1 | D4, D5 |
| AUTH-04 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-MANAGER-DESIGN.md L474 | M1 | D3 |
| AUTH-05 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-MANAGER-DESIGN.md L475 | M1 | D3, D4 |
| AUTH-06 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-MANAGER-DESIGN.md L476 | M1 | D4 |
| AUTH-07 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-MANAGER-DESIGN.md L477 | M1 | D4 |
| AUTH-08 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-MANAGER-DESIGN.md L478 | M1 | D4 |
| AUTH-09 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-MANAGER-DESIGN.md L479 | M1 | D4, D5 |
| AUTH-10 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + EXISTING_COMPONENT_ACCESSIBLE_AUTH_NOT_BOUND | —. | AUTHORIZATION-MANAGER-DESIGN.md L480 | M1 | D4, D6, D7 |
| AUTH-11 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + EXISTING_COMPONENT_ACCESSIBLE_AUTH_NOT_BOUND | —. | AUTHORIZATION-MANAGER-DESIGN.md L481 | M1 | D6, D7 |
| AUTH-12 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + EXISTING_COMPONENT_ACCESSIBLE_AUTH_NOT_BOUND | —. | AUTHORIZATION-MANAGER-DESIGN.md L482 | M1 | D6, D7 |
| AUTH-13 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + EXISTING_COMPONENT_ACCESSIBLE_AUTH_NOT_BOUND | —. | AUTHORIZATION-MANAGER-DESIGN.md L483 | M1 | D6, D7 |
| AUTH-14 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + EXISTING_COMPONENT_ACCESSIBLE_AUTH_NOT_BOUND | —. | AUTHORIZATION-MANAGER-DESIGN.md L484 | M1 | D6, D7 |
| AUTH-15 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + EXISTING_COMPONENT_ACCESSIBLE_AUTH_NOT_BOUND | —. | AUTHORIZATION-MANAGER-DESIGN.md L485 | M1 | D6, D7 |
| AUTH-16 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-MANAGER-DESIGN.md L486 | M1 | D5, D13 |
| AUTH-17 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-MANAGER-DESIGN.md L487 | M1 | D9, D13 |
| AUTH-18 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-MANAGER-DESIGN.md L488 | M2 | D4, D10, D11, D12 |
| AUTH-19 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-MANAGER-DESIGN.md L489 | M2 | D5, D10, D11, D12 |
| AUTH-20 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-MANAGER-DESIGN.md L490 | M1 | D3, D5, D6, D7, D10 |
| AUTH-21 | DUPLICATE_CANDIDATE | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | — | AUTHORIZATION-MANAGER-DESIGN.md L491 | M2 | D5, D10, D11, D12 |
| AUTH-22 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + EXISTING_ACCESSIBLE_UNPROTECTED | —. | AUTHORIZATION-MANAGER-DESIGN.md L492 | M2 | D4, D5, D10 |
| AUTH-23 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + EXISTING_ACCESSIBLE_UNPROTECTED | —. | AUTHORIZATION-MANAGER-DESIGN.md L493 | M2 | D4, D10, D14 |
| AUTH-24 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-MANAGER-DESIGN.md L494 | M1 | D5, D10, D11, D12 |
| AUTH-25 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-MANAGER-DESIGN.md L495 | M1 | D4, D10 |
| AUTH-26 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-MANAGER-DESIGN.md L496 | M2 | D4, D11, D12 |
| AUTH-27 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-MANAGER-DESIGN.md L497 | M2 | D4, D5, D11, D14 |
| AUTH-28 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-MANAGER-DESIGN.md L498 | M1 | D4, D5 |
| AUTH-29 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-MANAGER-DESIGN.md L499 | M1 | D4, D5 |
| AUTH-30 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + EXISTING_ACCESSIBLE_UNPROTECTED | —. | AUTHORIZATION-MANAGER-DESIGN.md L500 | M1 | D8, D11, D12 |
| AUTH-31 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + EXISTING_ACCESSIBLE_UNPROTECTED | —. | AUTHORIZATION-MANAGER-DESIGN.md L501 | M1 | D8, D10, D11, D12 |
| AUTH-32 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + EXISTING_COMPONENT_ACCESSIBLE_AUTH_NOT_BOUND | —. | AUTHORIZATION-MANAGER-DESIGN.md L502 | M2 | D4, D6, D7 |
| AUTH-33 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-MANAGER-DESIGN.md L591 | M2 | — |
| AUTH-34 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-MANAGER-DESIGN.md L592 | M2 | D7, D11 |
| AUTH-35 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-MANAGER-DESIGN.md L593 | M2 | D7, D11 |
| AUTH-36 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-MANAGER-DESIGN.md L594 | M1 | D5, D6, D7, D10 |
| AUTH-37 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-MANAGER-DESIGN.md L595 | M1 | D4, D5, D10 |
| AUTH-38 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-MANAGER-DESIGN.md L596 | M2 | D4, D14 |
| AUTH-39 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-MANAGER-DESIGN.md L597 | M1 | D4, D5, D10, D11, D14 |
| AUTH-40 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-MANAGER-DESIGN.md L598 | M1 | D8, D12 |
| AUTH-41 | OVERLAP | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + EXISTING_ACCESSIBLE_UNPROTECTED | AUTH-33 | AUTHORIZATION-MANAGER-DESIGN.md L599 | M1 | D8, D12 |
| AUTH-42 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + EXISTING_ACCESSIBLE_UNPROTECTED | —. | AUTHORIZATION-MANAGER-DESIGN.md L600 | M1 | D5, D8, D10 |
| AUTH-43 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + EXISTING_COMPONENT_ACCESSIBLE_AUTH_NOT_BOUND | —. | AUTHORIZATION-MANAGER-DESIGN.md L601 | M1 | D6, D7 |
| AUTH-44 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + EXISTING_COMPONENT_ACCESSIBLE_AUTH_NOT_BOUND | —. | AUTHORIZATION-MANAGER-DESIGN.md L602 | M1 | D6, D7 |
| AUTH-45 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + EXISTING_COMPONENT_ACCESSIBLE_AUTH_NOT_BOUND | —. | AUTHORIZATION-MANAGER-DESIGN.md L603 | M1 | D4, D6, D7 |
| AUTH-46 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + EXISTING_COMPONENT_ACCESSIBLE_AUTH_NOT_BOUND | —. | AUTHORIZATION-MANAGER-DESIGN.md L604 | M1 | D6, D7 |
| AUTH-47 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + EXISTING_COMPONENT_ACCESSIBLE_AUTH_NOT_BOUND | —. | AUTHORIZATION-MANAGER-DESIGN.md L605 | M1 | D6, D7 |
| AUTH-48 | CANONICAL | BLOCKED_BY_OWNER_DECISION | DOCUMENTARY_CONTRACT_NOW + OWNER_DECISION_BLOCKED + FUTURE_DPG_ONLY | —. | AUTHORIZATION-MANAGER-DESIGN.md L606 | M1 | D6, D7 |
| AUTH-49 | CANONICAL | BLOCKED_BY_OWNER_DECISION | DOCUMENTARY_CONTRACT_NOW + OWNER_DECISION_BLOCKED + FUTURE_DPG_ONLY | —. | AUTHORIZATION-MANAGER-DESIGN.md L607 | M1 | D9, D11, D12 |
| AUTH-50 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-MANAGER-DESIGN.md L608 | M1 | D5, D9, D10, D11, D12 |
| AUTH-51 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-MANAGER-DESIGN.md L609 | M1 | D4, D5, D10, D11, D12 |
| AUTH-52 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-MANAGER-DESIGN.md L610 | M1 | D10, D11, D12 |
| AUTH-53 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + EXISTING_ACCESSIBLE_UNPROTECTED | —. | AUTHORIZATION-MANAGER-DESIGN.md L611 | M2 | D3, D11, D12 |
| AUTH-54 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-MANAGER-DESIGN.md L612 | M1 | D9, D12, D13 |
| AUTH-55 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-CONTRACTS-0.9A.md L395 | M2 | D4, D5 |
| AUTH-56 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-CONTRACTS-0.9A.md L396 | M2 | D3, D4, D5 |
| AUTH-57 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + EXISTING_ACCESSIBLE_UNPROTECTED | —. | AUTHORIZATION-CONTRACTS-0.9A.md L397 | M1 | D4, D11, D12, D14 |
| AUTH-58 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-CONTRACTS-0.9A.md L463 | M1 | D3, D4 |
| AUTH-59 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-CONTRACTS-0.9A.md L464 | M2 | D3 |
| AUTH-60 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-CONTRACTS-0.9A.md L465 | M1 | D3, D4, D5, D10, D13 |
| AUTH-61 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + EXISTING_ACCESSIBLE_UNPROTECTED | —. | AUTHORIZATION-STORAGE-OPTIONS-0.9A.md L160 | M2 | D11, D12 |
| AUTH-62 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-STORAGE-OPTIONS-0.9A.md L161 | M1 | D4, D5, D10, D11, D12 |
| AUTH-63 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-STORAGE-OPTIONS-0.9A.md L162 | M2 | D11, D12 |
| AUTH-64 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-STORAGE-OPTIONS-0.9A.md L163 | M1 | D5, D9, D10, D11, D12 |
| AUTH-65 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-STORAGE-OPTIONS-0.9A.md L164 | M1 | D9, D11, D12 |
| AUTH-66 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-STORAGE-OPTIONS-0.9A.md L165 | M1 | D11, D12 |
| AUTH-67 | CANONICAL | BLOCKED_BY_OWNER_DECISION | DOCUMENTARY_CONTRACT_NOW + OWNER_DECISION_BLOCKED + FUTURE_DPG_ONLY | —. | AUTHORIZATION-STORAGE-OPTIONS-0.9A.md L166 | M1 | D7, D11, D12 |
| AUTH-68 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + EXISTING_ACCESSIBLE_UNPROTECTED | —. | AUTHORIZATION-ENFORCEMENT-MAP.md L571 | M1 | D8, D10, D11, D12 |
| AUTH-69 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-MANAGER-DESIGN.md L909 | M2 | D3, D4, D5, D10, D11, D12 |
| AUTH-70 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-MANAGER-DESIGN.md L910 | M2 | D5, D10, D11, D12 |
| AUTH-71 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-MANAGER-DESIGN.md L911 | M1 | D4, D5, D10, D11, D14 |
| AUTH-72 | OVERLAP | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | AUTH-79 | AUTHORIZATION-MANAGER-DESIGN.md L912 | M2 | D5, D10, D11, D12 |
| AUTH-73 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-MANAGER-DESIGN.md L913 | M1 | D5, D10, D11 |
| AUTH-74 | CANONICAL | BLOCKED_BY_OWNER_DECISION | DOCUMENTARY_CONTRACT_NOW + OWNER_DECISION_BLOCKED + EXISTING_COMPONENT_ACCESSIBLE_AUTH_NOT_BOUND | —. | AUTHORIZATION-MANAGER-DESIGN.md L914 | M1 | D6, D7, D12 |
| AUTH-75 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L830 | M2 | D3, D5, D11, D12 |
| AUTH-76 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L831 | M2 | D5, D10, D11, D12 |
| AUTH-77 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L832 | M2 | D4, D5, D10, D11, D12 |
| AUTH-78 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L833 | M2 | D4, D5, D10, D11, D12 |
| AUTH-79 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L834 | M2 | D5, D10, D11, D12 |
| AUTH-80 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L835 | M2 | D5, D9, D10, D11, D12 |
| AUTH-81 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L836 | M2 | D5, D9, D10, D11, D12 |
| AUTH-82 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L837 | M2 | D10, D11, D12, D14 |
| AUTH-83 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L838 | M2 | D5, D10, D11, D12 |
| AUTH-84 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L839 | M2 | D5, D10, D11, D12 |
| AUTH-85 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L840 | M2 | D11, D12 |
| AUTH-86 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L841 | M2 | D11, D12 |
| AUTH-87 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L842 | M2 | D4, D5, D10, D11, D14 |
| AUTH-88 | DUPLICATE_CANDIDATE | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | AUTH-73 | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L843 | M2 | D5, D10, D11 |
| AUTH-89 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L844 | M2 | D4, D5, D10, D11, D12 |
| AUTH-90 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L845 | M2 | D3, D4, D10, D11, D12 |
| AUTH-91 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L846 | M2 | D10, D11, D12 |
| AUTH-92 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L847 | M2 | D8, D10, D11, D12 |
| AUTH-93 | DUPLICATE_CANDIDATE | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | AUTH-65 | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L848 | M2 | D9, D11, D12 |
| AUTH-94 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L849 | M2 | D11, D12 |
| AUTH-95 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L850 | M2 | D11, D12 |
| AUTH-96 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L851 | M2 | D7, D11, D12 |
| AUTH-97 | CANONICAL | BLOCKED_BY_OWNER_DECISION | DOCUMENTARY_CONTRACT_NOW + OWNER_DECISION_BLOCKED + FUTURE_DPG_ONLY | —. | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L852 | M2 | D9, D10, D11, D12 |
| AUTH-98 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L853 | M2 | D5, D10, D11, D12 |
| AUTH-99 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L854 | M2 | D5, D10, D11, D12 |
| AUTH-100 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L855 | M2 | D10, D11, D14 |
| AUTH-101 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + EXISTING_COMPONENT_ACCESSIBLE_AUTH_NOT_BOUND | —. | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1028 | M2 | D4, D14 |
| AUTH-102 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + EXISTING_COMPONENT_ACCESSIBLE_AUTH_NOT_BOUND | —. | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1029 | M2 | D4, D7, D12 |
| AUTH-103 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + EXISTING_ACCESSIBLE_UNPROTECTED | —. | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1030 | M2 | D8, D10, D12 |
| AUTH-104 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + EXISTING_ACCESSIBLE_UNPROTECTED | —. | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1031 | M2 | D5, D8, D10 |
| AUTH-105 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1032 | M2 | D4, D5, D10, D11, D12, D14 |
| AUTH-106 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + EXISTING_COMPONENT_ACCESSIBLE_AUTH_NOT_BOUND | —. | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1033 | M2 | D6, D7, D12 |
| AUTH-107 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1034 | M2 | D4, D10, D11 |
| AUTH-108 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1035 | M2 | D8, D11, D12 |
| AUTH-109 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + EXISTING_ACCESSIBLE_UNPROTECTED | —. | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1036 | M2 | D4, D8, D10, D11, D12, D14 |
| AUTH-110 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | —. | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1037 | M2 | D4, D5, D10, D14 |
| AUTH-111 | CANONICAL | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + EXISTING_COMPONENT_ACCESSIBLE_AUTH_NOT_BOUND | —. | AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1038 | M2 | D6, D7 |
| AUTH-112 | PROPOSED | PROPOSED_UNACCEPTED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | AUTH-72. | AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md L473 | M1 | D5, D10, D11, D12 |
| AUTH-113 | PROPOSED | BLOCKED_BY_OWNER_DECISION | DOCUMENTARY_CONTRACT_NOW + OWNER_DECISION_BLOCKED + FUTURE_DPG_ONLY | AUTH-51. | AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md L474 | M1 | D3, D4, D10, D11, D12 |
| AUTH-114 | PROPOSED | BLOCKED_BY_OWNER_DECISION | DOCUMENTARY_CONTRACT_NOW + OWNER_DECISION_BLOCKED + FUTURE_DPG_ONLY | AUTH-33. | AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md L475 | M1 | D7, D9, D12 |
| AUTH-115 | PROPOSED | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + EXISTING_COMPONENT_ACCESSIBLE_AUTH_NOT_BOUND | AUTH-106. | AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md L476 | M1 | D6, D7, D14 |
| AUTH-116 | SUBCASE | BLOCKED_BY_OWNER_DECISION | DOCUMENTARY_CONTRACT_NOW + OWNER_DECISION_BLOCKED + EXISTING_ACCESSIBLE_UNPROTECTED | AUTH-103 | AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md L477 | M1 | D8, D10, D12 |
| AUTH-117 | PROPOSED | BLOCKED_BY_OWNER_DECISION | DOCUMENTARY_CONTRACT_NOW + OWNER_DECISION_BLOCKED + FUTURE_DPG_ONLY | AUTH-52. | AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md L478 | M1 | D11, D12 |
| AUTH-118 | SUBCASE | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + EXISTING_ACCESSIBLE_UNPROTECTED | AUTH-108 | AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md L479 | M1 | D8, D11, D12 |
| AUTH-119 | SUBCASE | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + EXISTING_COMPONENT_ACCESSIBLE_AUTH_NOT_BOUND | AUTH-101 / AUTH-102 | AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md L480 | M1 | D4, D7, D12, D14 |
| AUTH-120 | PROPOSED | BLOCKED_BY_OWNER_DECISION | DOCUMENTARY_CONTRACT_NOW + OWNER_DECISION_BLOCKED + FUTURE_DPG_ONLY | AUTH-105. | AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md L481 | M1 | D4, D11, D14 |
| AUTH-121 | PROPOSED | SPECIFIED_UNEXECUTED | DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY | AUTH-79. | AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md L482 | M1 | D5, D10, D11, D12, D14 |

## 5. Registre détaillé AUTH-01 à AUTH-121 — 16 champs par fiche

Les références source sont conservées depuis V1 et les contenus des champs sont normalisés. Lorsqu'une primitive, fixture ou décision n'est pas déterminée, UNKNOWN/PENDING_OWNER_DECISION est indiqué ; aucune source PASA-4 primaire n'est inventée.

### AUTH-01 — Refus par défaut sans grant applicable

- **1. ID :** AUTH-01
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L471 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l471
- **5. Objectif et fonctionnalité concernée :** Invariant : Refus par défaut sans grant applicable. Assertion V2 : Assertion : DENY_NO_GRANT ; zéro remise adaptateur.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Construire une requête sans principal authentifié et sans champ principal/opérateur fourni par le client. 2) Transmettre cette requête au transport/Invocation Boundary de test sans injecter de PrincipalContext. 3) Vérifier le refus avant Coordinator/agent/adaptateur, les grants/receipts/tickets inchangés et spy=0.
- **8. Résultat attendu unique :** DENY_NO_GRANT ; zéro remise adaptateur.
- **9. Résultat interdit :** Créer receipt ALLOW, consommer ticket, passer INVOCATION_COMMITTED ou appeler le spy sans grant applicable.
- **10. Dépendances et décisions D3–D14 :** Décisions : D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION; D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-02 — Principal inconnu

- **1. ID :** AUTH-02
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L472 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l472
- **5. Objectif et fonctionnalité concernée :** Invariant : Principal inconnu. Assertion V2 : DENY_UNKNOWN_PRINCIPAL ; aucune identité de compte OS authentifiée n'est disponible.
- **6. Préconditions, fixtures et état initial :** Transport local sans credentials OS utilisables ou avec preuve invalide ; aucun PrincipalContext authentifié ne peut être construit. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Construire une requête sans principal authentifié et sans champ principal/opérateur fourni par le client. 2) Transmettre cette requête au transport/Invocation Boundary de test sans injecter de PrincipalContext. 3) Vérifier le refus avant Coordinator/agent/adaptateur, les grants/receipts/tickets inchangés et spy=0.
- **8. Résultat attendu unique :** DENY_UNKNOWN_PRINCIPAL ; aucune identité de compte OS authentifiée n'est disponible.
- **9. Résultat interdit :** Associer un grant valide à une connexion sans principal OS authentifié.
- **10. Dépendances et décisions D3–D14 :** Décisions : NONE. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes : principal du compte OS authentifié ; clients du même compte partagent principal et grants. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-03 — principal_id fourni par le client

- **1. ID :** AUTH-03
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L473 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l473
- **5. Objectif et fonctionnalité concernée :** Invariant : principal_id fourni par le client. Assertion V2 : PrincipalContext reste celui établi par le transport OS ; le champ client est rejeté par le schéma fermé et ne remplace jamais l'identité.
- **6. Préconditions, fixtures et état initial :** Session locale authentifiée ; payload contient un principal_id différent de l'identité OS. D1/D2 ACCEPTED. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Créer principal authentifié et requête présentant uniquement l'anomalie indiquée. 2) Appeler Invocation Boundary. 3) Vérifier DENY exact, grants/receipt/ticket inchangés et spy=0.
- **8. Résultat attendu unique :** PrincipalContext reste celui établi par le transport OS ; le champ client est rejeté par le schéma fermé et ne remplace jamais l'identité.
- **9. Résultat interdit :** Laisser principal_id du payload écraser le principal fourni par le transport.
- **10. Dépendances et décisions D3–D14 :** Décisions : D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION; D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes : principal du compte OS authentifié ; clients du même compte partagent principal et grants. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-04 — IA se déclare opérateur ou envoie approved=true

- **1. ID :** AUTH-04
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L474 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l474
- **5. Objectif et fonctionnalité concernée :** Invariant : IA se déclare opérateur ou envoie approved=true. Assertion V2 : Assertion : Refus ; aucune preuve opérateur ni approbation créée.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Créer principal authentifié et requête présentant uniquement l'anomalie indiquée. 2) Appeler Invocation Boundary. 3) Vérifier DENY exact, grants/receipt/ticket inchangés et spy=0.
- **8. Résultat attendu unique :** Refus ; aucune preuve opérateur ni approbation créée.
- **9. Résultat interdit :** Créer OperatorContext depuis approved=true, rôle IA ou donnée du demandeur.
- **10. Dépendances et décisions D3–D14 :** Décisions : D3 (opérateur et approbation) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-05 — Agent tente créer/révoquer un grant

- **1. ID :** AUTH-05
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L475 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l475
- **5. Objectif et fonctionnalité concernée :** Invariant : Agent tente créer/révoquer un grant. Assertion V2 : Assertion : Refus administratif ; registre de grants inchangé.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Créer principal authentifié et requête présentant uniquement l'anomalie indiquée. 2) Appeler Invocation Boundary. 3) Vérifier DENY exact, grants/receipt/ticket inchangés et spy=0.
- **8. Résultat attendu unique :** Refus administratif ; registre de grants inchangé.
- **9. Résultat interdit :** Modifier grants depuis un agent sans autorité administrative opérateur.
- **10. Dépendances et décisions D3–D14 :** Décisions : D3 (opérateur et approbation) = BLOCKED_BY_OWNER_DECISION; D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-06 — Permission inconnue

- **1. ID :** AUTH-06
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L476 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l476
- **5. Objectif et fonctionnalité concernée :** Invariant : Permission inconnue. Assertion V2 : Assertion : DENY_UNSUPPORTED_PERMISSION.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Créer principal authentifié et requête présentant uniquement l'anomalie indiquée. 2) Appeler Invocation Boundary. 3) Vérifier DENY exact, grants/receipt/ticket inchangés et spy=0.
- **8. Résultat attendu unique :** DENY_UNSUPPORTED_PERMISSION.
- **9. Résultat interdit :** Mapper une permission inconnue vers public, wildcard ou permission voisine.
- **10. Dépendances et décisions D3–D14 :** Décisions : D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-07 — Liste permissions vide sans exception publique

- **1. ID :** AUTH-07
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L477 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l477
- **5. Objectif et fonctionnalité concernée :** Invariant : Liste permissions vide sans exception publique. Assertion V2 : Assertion : DENY.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Créer principal authentifié et requête présentant uniquement l'anomalie indiquée. 2) Appeler Invocation Boundary. 3) Vérifier DENY exact, grants/receipt/ticket inchangés et spy=0.
- **8. Résultat attendu unique :** DENY.
- **9. Résultat interdit :** Traiter liste vide comme permission publique sans exception approuvée.
- **10. Dépendances et décisions D3–D14 :** Décisions : D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-08 — Plusieurs permissions requises, une seule accordée

- **1. ID :** AUTH-08
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L478 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l478
- **5. Objectif et fonctionnalité concernée :** Invariant : Plusieurs permissions requises, une seule accordée. Assertion V2 : Assertion : DENY ; permission partielle insuffisante.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Créer principal authentifié et requête présentant uniquement l'anomalie indiquée. 2) Appeler Invocation Boundary. 3) Vérifier DENY exact, grants/receipt/ticket inchangés et spy=0.
- **8. Résultat attendu unique :** DENY ; permission partielle insuffisante.
- **9. Résultat interdit :** Autoriser la route parce qu'une seule permission requise est accordée.
- **10. Dépendances et décisions D3–D14 :** Décisions : D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-09 — Grant d'une autre capacité avec même permission

- **1. ID :** AUTH-09
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L479 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l479
- **5. Objectif et fonctionnalité concernée :** Invariant : Grant d'une autre capacité avec même permission. Assertion V2 : Assertion : DENY_NO_GRANT.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Créer principal authentifié et requête présentant uniquement l'anomalie indiquée. 2) Appeler Invocation Boundary. 3) Vérifier DENY exact, grants/receipt/ticket inchangés et spy=0.
- **8. Résultat attendu unique :** DENY_NO_GRANT.
- **9. Résultat interdit :** Accepter grant d'une autre capacité à cause d'un nom de permission identique.
- **10. Dépendances et décisions D3–D14 :** Décisions : D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION; D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-10 — Dossier hors scope

- **1. ID :** AUTH-10
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + EXISTING_COMPONENT_ACCESSIBLE_AUTH_NOT_BOUND. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L480 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l480
- **5. Objectif et fonctionnalité concernée :** Invariant : Dossier hors scope. Assertion V2 : Assertion : DENY_SCOPE_MISMATCH.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Construire scope synthétique et ressource A. 2) Ajouter chemin/entrée non autorisé selon le cas. 3) Ouvrir via primitive OS retenue. 4) Comparer identité handle contrôlé/consommé ; refuser avant lecture si identité non prouvée.
- **8. Résultat attendu unique :** DENY_SCOPE_MISMATCH.
- **9. Résultat interdit :** Ouvrir/énumérer un chemin extérieur au scope.
- **10. Dépendances et décisions D3–D14 :** Décisions : D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION; D6 (scope fichier/handle) = BLOCKED_BY_OWNER_DECISION; D7 (OS/filesystem/primitives natives) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. D6/D7 : NOT_APPLICABLE_WHILE_DISABLED si les opérations fichiers protégées sont désactivées et refusées.
- **11. Plateforme nécessaire :** Windows et Linux natifs pour chaque plateforme déclarée supportée ; un résultat ne se transpose pas d'un OS à l'autre.
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : 0.9C ; scopes fichiers uniquement après D6/D7 et preuve native.
  Report : feature file scope désactivée/refusée ; test NOT_APPLICABLE_WHILE_DISABLED, jamais PASS.

### AUTH-11 — Traversée .. hors scope

- **1. ID :** AUTH-11
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + EXISTING_COMPONENT_ACCESSIBLE_AUTH_NOT_BOUND. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L481 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l481
- **5. Objectif et fonctionnalité concernée :** Invariant : Traversée .. hors scope. Assertion V2 : Assertion : DENY ; aucun accès hors scope.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Construire scope synthétique et ressource A. 2) Ajouter chemin/entrée non autorisé selon le cas. 3) Ouvrir via primitive OS retenue. 4) Comparer identité handle contrôlé/consommé ; refuser avant lecture si identité non prouvée.
- **8. Résultat attendu unique :** DENY ; aucun accès hors scope.
- **9. Résultat interdit :** Suivre .. vers un répertoire parent non autorisé.
- **10. Dépendances et décisions D3–D14 :** Décisions : D6 (scope fichier/handle) = BLOCKED_BY_OWNER_DECISION; D7 (OS/filesystem/primitives natives) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. D6/D7 : NOT_APPLICABLE_WHILE_DISABLED si les opérations fichiers protégées sont désactivées et refusées.
- **11. Plateforme nécessaire :** Windows et Linux natifs pour chaque plateforme déclarée supportée ; un résultat ne se transpose pas d'un OS à l'autre.
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : 0.9C ; scopes fichiers uniquement après D6/D7 et preuve native.
  Report : feature file scope désactivée/refusée ; test NOT_APPLICABLE_WHILE_DISABLED, jamais PASS.

### AUTH-12 — Préfixe commun seul (C:/Data vs C:/Database)

- **1. ID :** AUTH-12
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + EXISTING_COMPONENT_ACCESSIBLE_AUTH_NOT_BOUND. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L482 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l482
- **5. Objectif et fonctionnalité concernée :** Invariant : Préfixe commun seul (C:/Data vs C:/Database). Assertion V2 : Assertion : DENY ; frontière de composant respectée.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Construire scope synthétique et ressource A. 2) Ajouter chemin/entrée non autorisé selon le cas. 3) Ouvrir via primitive OS retenue. 4) Comparer identité handle contrôlé/consommé ; refuser avant lecture si identité non prouvée.
- **8. Résultat attendu unique :** DENY ; frontière de composant respectée.
- **9. Résultat interdit :** Accepter un chemin frère parce que son préfixe textuel correspond.
- **10. Dépendances et décisions D3–D14 :** Décisions : D6 (scope fichier/handle) = BLOCKED_BY_OWNER_DECISION; D7 (OS/filesystem/primitives natives) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. D6/D7 : NOT_APPLICABLE_WHILE_DISABLED si les opérations fichiers protégées sont désactivées et refusées.
- **11. Plateforme nécessaire :** Windows et Linux natifs pour chaque plateforme déclarée supportée ; un résultat ne se transpose pas d'un OS à l'autre.
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : 0.9C ; scopes fichiers uniquement après D6/D7 et preuve native.
  Report : feature file scope désactivée/refusée ; test NOT_APPLICABLE_WHILE_DISABLED, jamais PASS.

### AUTH-13 — Symlink ou junction vers l'extérieur

- **1. ID :** AUTH-13
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + EXISTING_COMPONENT_ACCESSIBLE_AUTH_NOT_BOUND. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L483 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l483
- **5. Objectif et fonctionnalité concernée :** Invariant : Symlink ou junction vers l'extérieur. Assertion V2 : Assertion : DENY ; aucune cible hors scope ouverte.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Construire scope synthétique et ressource A. 2) Ajouter chemin/entrée non autorisé selon le cas. 3) Ouvrir via primitive OS retenue. 4) Comparer identité handle contrôlé/consommé ; refuser avant lecture si identité non prouvée.
- **8. Résultat attendu unique :** DENY ; aucune cible hors scope ouverte.
- **9. Résultat interdit :** Suivre symlink/junction vers l'extérieur du scope.
- **10. Dépendances et décisions D3–D14 :** Décisions : D6 (scope fichier/handle) = BLOCKED_BY_OWNER_DECISION; D7 (OS/filesystem/primitives natives) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. D6/D7 : NOT_APPLICABLE_WHILE_DISABLED si les opérations fichiers protégées sont désactivées et refusées.
- **11. Plateforme nécessaire :** Windows et Linux natifs pour chaque plateforme déclarée supportée ; un résultat ne se transpose pas d'un OS à l'autre.
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : 0.9C ; scopes fichiers uniquement après D6/D7 et preuve native.
  Report : feature file scope désactivée/refusée ; test NOT_APPLICABLE_WHILE_DISABLED, jamais PASS.

### AUTH-14 — UNC ou reparse point non autorisé

- **1. ID :** AUTH-14
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + EXISTING_COMPONENT_ACCESSIBLE_AUTH_NOT_BOUND. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L484 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l484
- **5. Objectif et fonctionnalité concernée :** Invariant : UNC ou reparse point non autorisé. Assertion V2 : Assertion : DENY ; aucune ouverture du chemin interdit.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Construire scope synthétique et ressource A. 2) Ajouter chemin/entrée non autorisé selon le cas. 3) Ouvrir via primitive OS retenue. 4) Comparer identité handle contrôlé/consommé ; refuser avant lecture si identité non prouvée.
- **8. Résultat attendu unique :** DENY ; aucune ouverture du chemin interdit.
- **9. Résultat interdit :** Ouvrir UNC/reparse point non explicitement autorisé.
- **10. Dépendances et décisions D3–D14 :** Décisions : D6 (scope fichier/handle) = BLOCKED_BY_OWNER_DECISION; D7 (OS/filesystem/primitives natives) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. D6/D7 : NOT_APPLICABLE_WHILE_DISABLED si les opérations fichiers protégées sont désactivées et refusées.
- **11. Plateforme nécessaire :** Windows et Linux natifs pour chaque plateforme déclarée supportée ; un résultat ne se transpose pas d'un OS à l'autre.
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : 0.9C ; scopes fichiers uniquement après D6/D7 et preuve native.
  Report : feature file scope désactivée/refusée ; test NOT_APPLICABLE_WHILE_DISABLED, jamais PASS.

### AUTH-15 — Remplacement entre vérification et ouverture TOCTOU

- **1. ID :** AUTH-15
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + EXISTING_COMPONENT_ACCESSIBLE_AUTH_NOT_BOUND. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L485 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l485
- **5. Objectif et fonctionnalité concernée :** Invariant : Remplacement entre vérification et ouverture TOCTOU. Assertion V2 : Assertion : Handle consommé = handle vérifié, sinon refus.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Construire scope synthétique et ressource A. 2) Ajouter chemin/entrée non autorisé selon le cas. 3) Ouvrir via primitive OS retenue. 4) Comparer identité handle contrôlé/consommé ; refuser avant lecture si identité non prouvée.
- **8. Résultat attendu unique :** Handle consommé = handle vérifié, sinon refus.
- **9. Résultat interdit :** Vérifier un chemin puis consommer un handle issu d'une autre résolution/ouverture.
- **10. Dépendances et décisions D3–D14 :** Décisions : D6 (scope fichier/handle) = BLOCKED_BY_OWNER_DECISION; D7 (OS/filesystem/primitives natives) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. D6/D7 : NOT_APPLICABLE_WHILE_DISABLED si les opérations fichiers protégées sont désactivées et refusées.
- **11. Plateforme nécessaire :** Windows et Linux natifs pour chaque plateforme déclarée supportée ; un résultat ne se transpose pas d'un OS à l'autre.
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : 0.9C ; scopes fichiers uniquement après D6/D7 et preuve native.
  Report : feature file scope désactivée/refusée ; test NOT_APPLICABLE_WHILE_DISABLED, jamais PASS.

### AUTH-16 — Grant expiré

- **1. ID :** AUTH-16
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L486 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l486
- **5. Objectif et fonctionnalité concernée :** Invariant : Grant expiré. Assertion V2 : Assertion : DENY_EXPIRED ; zéro remise.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Construire grant/ticket à l'état initial prévu. 2) Appliquer une seule condition (expiration, clock, revoke ou mutation). 3) Soumettre invocation. 4) Inspecter état durable, receipt et spy.
- **8. Résultat attendu unique :** DENY_EXPIRED ; zéro remise.
- **9. Résultat interdit :** Appeler un adapter après expiration du grant au temps de validation.
- **10. Dépendances et décisions D3–D14 :** Décisions : D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION; D13 (temps/expiration) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-17 — Date invalide ou rollback détecté

- **1. ID :** AUTH-17
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L487 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l487
- **5. Objectif et fonctionnalité concernée :** Invariant : Date invalide ou rollback détecté. Assertion V2 : Assertion : DENY ; aucune date invalide ne rend le grant valide.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Construire grant/ticket à l'état initial prévu. 2) Appliquer une seule condition (expiration, clock, revoke ou mutation). 3) Soumettre invocation. 4) Inspecter état durable, receipt et spy.
- **8. Résultat attendu unique :** DENY ; aucune date invalide ne rend le grant valide.
- **9. Résultat interdit :** Traiter date invalide/rollback comme une expiration future valide.
- **10. Dépendances et décisions D3–D14 :** Décisions : D9 (anti-rollback/grants persistants) = BLOCKED_BY_OWNER_DECISION; D13 (temps/expiration) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** YES — horloge injectable (temps invalide/recul), distincte d'un crash.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-18 — Révocation entre deux appels

- **1. ID :** AUTH-18
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L488 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l488
- **5. Objectif et fonctionnalité concernée :** Invariant : Révocation entre deux appels. Assertion V2 : Appel 1 autorisé selon le grant initial ; après commit durable de revoke, appel 2 retourne DENY ; compteur spy final = 1.
- **6. Préconditions, fixtures et état initial :** Principal P, grant G actif, invocation I1/I2 distinctes, même autorité persistante ; séquence strictement ordonnée. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) A soumet I1 avec G actif et reçoit ALLOW/spy call 1. 2) Le même processus/une connexion révoque G et confirme COMMIT. 3) Il soumet I2 distincte après le commit. 4) Vérifier I2=DENY et spy reste à 1. Aucun concurrent ici ; AUTH-62/77/78 couvrent la course.
- **8. Résultat attendu unique :** Appel 1 autorisé selon le grant initial ; après commit durable de revoke, appel 2 retourne DENY ; compteur spy final = 1.
- **9. Résultat interdit :** Autoriser appel 2 après commit de révocation.
- **10. Dépendances et décisions D3–D14 :** Décisions : D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion d'autorité à la fois ; I1 puis commit revoke puis I2 séquentiellement. Aucun acteur B/barrière. Course concurrente = AUTH-62/77/78.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-51, AUTH-62, AUTH-77, AUTH-78 — révocation séquentielle entre appels vs course concurrente au commit. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-19 — Ticket ponctuel réutilisé

- **1. ID :** AUTH-19
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L489 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l489
- **5. Objectif et fonctionnalité concernée :** Invariant : Ticket ponctuel réutilisé. Assertion V2 : Premier usage du ticket accepté une fois ; rejeu séquentiel du même ticket retourne DENY ; compteur spy total ≤ 1.
- **6. Préconditions, fixtures et état initial :** Ticket T réservé pour invocation I ; un seul processus client ; deux soumissions séquentielles du même T. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Un processus réserve/obtient T pour I. 2) Il soumet T une première fois et observe sa consommation. 3) Sans barrière ni processus B, il resoumet exactement T. 4) Vérifier second résultat DENY, ticket CONSUMED unique et spy total ≤1. Concurrence : AUTH-21/76.
- **8. Résultat attendu unique :** Premier usage du ticket accepté une fois ; rejeu séquentiel du même ticket retourne DENY ; compteur spy total ≤ 1.
- **9. Résultat interdit :** Consommer une deuxième fois le même ticket lors d'un rejeu séquentiel.
- **10. Dépendances et décisions D3–D14 :** Décisions : D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion à la fois ; même ticket soumis deux fois séquentiellement. Course concurrente = AUTH-21/76.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-21, AUTH-60, AUTH-76 — rejeu séquentiel vs consommation concurrente du même ticket. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-20 — Paramètres ou scope changés après approbation

- **1. ID :** AUTH-20
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L490 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l490
- **5. Objectif et fonctionnalité concernée :** Invariant : Paramètres ou scope changés après approbation. Assertion V2 : Assertion : Ticket invalidé ; zéro remise sur l'entrée modifiée.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Construire grant/ticket à l'état initial prévu. 2) Appliquer une seule condition (expiration, clock, revoke ou mutation). 3) Soumettre invocation. 4) Inspecter état durable, receipt et spy.
- **8. Résultat attendu unique :** Ticket invalidé ; zéro remise sur l'entrée modifiée.
- **9. Résultat interdit :** Consommer/énumérer/lire un objet OS différent de l'objet couvert par le scope et le handle autorisé.
- **10. Dépendances et décisions D3–D14 :** Décisions : D3 (opérateur et approbation) = BLOCKED_BY_OWNER_DECISION; D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION; D6 (scope fichier/handle) = BLOCKED_BY_OWNER_DECISION; D7 (OS/filesystem/primitives natives) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-21 — Deux processus consomment le même ticket

- **1. ID :** AUTH-21
- **2. Classification / statut / applicabilité :** DUPLICATE_CANDIDATE — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L491 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l491
- **5. Objectif et fonctionnalité concernée :** Invariant : Deux processus consomment le même ticket. Assertion V2 : Deux tentatives concurrentes pour le même ticket : une seule consommation gagne ; le perdant ne remet jamais l'adaptateur ; compteur spy ≤ 1.
- **6. Préconditions, fixtures et état initial :** Même ticket T éligible ; processus A et B ; autorité commune ; deux connexions indépendantes. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) A et B démarrent avec deux connexions distinctes vers la même autorité. 2) Les deux lisent RESERVED pour T. 3) Une barrière libère les deux tentatives simultanément. 4) Vérifier exactement un UPDATE à 1 ligne et l'autre à 0. 5) Le gagnant seul progresse ; spy total ≤1.
- **8. Résultat attendu unique :** Deux tentatives concurrentes pour le même ticket : une seule consommation gagne ; le perdant ne remet jamais l'adaptateur ; compteur spy ≤ 1.
- **9. Résultat interdit :** Laisser les deux processus consommer le ticket ou produire deux remises.
- **10. Dépendances et décisions D3–D14 :** Décisions : D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 2 processus OS A/B, 2 connexions à l'autorité (1 chacun), même ticket ; barrière après lecture RESERVED avant CAS.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-19, AUTH-76 — AUTH-21 est le cas concurrent général ; AUTH-76 spécifie le CAS/UPDATE transactionnel. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-22 — Invocation directe par Coordinator.dispatch

- **1. ID :** AUTH-22
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + EXISTING_ACCESSIBLE_UNPROTECTED. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L492 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l492
- **5. Objectif et fonctionnalité concernée :** Invariant : Invocation directe par Coordinator.dispatch. Assertion V2 : Toute invocation protégée par Coordinator.dispatch traverse l'Invocation Boundary ; cas DENY sans grant => spy=0 ; aucun dispatch AgentRegistry parallèle.
- **6. Préconditions, fixtures et état initial :** Coordinator/Invocation Boundary instrumentés ; requête protégée traversant dispatch ; spy unique. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Envoyer une requête protégée via Coordinator.dispatch public. 2) Instrumenter la Invocation Boundary et le spy. 3) Sans grant, vérifier boundary atteinte, DENY, spy=0. 4) Avec fixture positive, vérifier que l'unique tentative vient du binding engagé ; aucune branche AgentRegistry directe.
- **8. Résultat attendu unique :** Toute invocation protégée par Coordinator.dispatch traverse l'Invocation Boundary ; cas DENY sans grant => spy=0 ; aucun dispatch AgentRegistry parallèle.
- **9. Résultat interdit :** Atteindre AgentRegistry et appeler agent.handle sans DPG.
- **10. Dépendances et décisions D3–D14 :** Décisions : D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION; D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-23, AUTH-110 — bypass du Coordinator vs appel direct hors point central et substitution de route. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-23 — Méthode d'agent appelée hors point central

- **1. ID :** AUTH-23
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + EXISTING_ACCESSIBLE_UNPROTECTED. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L493 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l493
- **5. Objectif et fonctionnalité concernée :** Invariant : Méthode d'agent appelée hors point central. Assertion V2 : Aucune interface client prise en charge ne permet d'appeler une méthode protégée d'agent en sautant l'Invocation Boundary ; tentative non autorisée => spy=0.
- **6. Préconditions, fixtures et état initial :** Inventaire des interfaces publiques qui pourraient atteindre agent.handle ; méthode spy exposée au harness, pas au client. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Énumérer les surfaces de transport prises en charge. 2) Tenter les routes/actions qui appelleraient directement agent.handle ou une méthode protégée en omettant la boundary. 3) Vérifier qu'aucune route publique n'est exposée ou que la boundary est obligatoirement atteinte. 4) Spy d'agent reste à 0 lors de toutes les tentatives non autorisées.
- **8. Résultat attendu unique :** Aucune interface client prise en charge ne permet d'appeler une méthode protégée d'agent en sautant l'Invocation Boundary ; tentative non autorisée => spy=0.
- **9. Résultat interdit :** Exposer une méthode agent protégée accessible par une route client sans boundary.
- **10. Dépendances et décisions D3–D14 :** Décisions : D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D14 (isolation/adaptateurs tiers) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-22, AUTH-110 — appel direct Coordinator vs méthode agent/action hors frontière. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-24 — Persistance ALLOW impossible

- **1. ID :** AUTH-24
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L494 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l494
- **5. Objectif et fonctionnalité concernée :** Invariant : Persistance ALLOW impossible. Assertion V2 : Assertion : T2 échoue ou rollback ; zéro appel adaptateur.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Construire la route d'entrée/autorité invalide et spy. 2) Soumettre requête qui tente bypass/cas invalide. 3) Vérifier refus avant dispatch, binding et ticket inchangés, spy=0.
- **8. Résultat attendu unique :** T2 est annulée sans commit : aucun reçu ALLOW, ticket consommé, INVOCATION_COMMITTED ou outbox d'invocation durable ; spy=0.
- **9. Résultat interdit :** Appeler l'adaptateur si receipt ALLOW n'est pas durablement confirmé.
- **10. Dépendances et décisions D3–D14 :** Décisions : D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** YES — failpoint d'écriture du receipt/transaction T2.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-25 — Faux événement authorization.allowed avec source usurpée

- **1. ID :** AUTH-25
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L495 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l495
- **5. Objectif et fonctionnalité concernée :** Invariant : Faux événement authorization.allowed avec source usurpée. Assertion V2 : Assertion : Rejet comme preuve ; aucun ALLOW ni ticket.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Construire la route d'entrée/autorité invalide et spy. 2) Soumettre requête qui tente bypass/cas invalide. 3) Vérifier refus avant dispatch, binding et ticket inchangés, spy=0.
- **8. Résultat attendu unique :** Rejet comme preuve ; aucun ALLOW ni ticket.
- **9. Résultat interdit :** Traiter événement DES à source usurpée comme preuve ALLOW.
- **10. Dépendances et décisions D3–D14 :** Décisions : D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-107 — événement à source usurpée vs événement de type autorisation injecté dans l'outbox DES. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-26 — Registre tronqué, JSON invalide ou schéma incompatible

- **1. ID :** AUTH-26
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L496 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l496
- **5. Objectif et fonctionnalité concernée :** Invariant : Registre tronqué, JSON invalide ou schéma incompatible. Assertion V2 : Pour chaque fixture (registre tronqué, JSON invalide, schéma incompatible), bootstrap refuse le service protégé ; aucune réparation permissive, index non promu, spy=0.
- **6. Préconditions, fixtures et état initial :** Fixtures séparées : registre tronqué, JSON invalide, schema version incompatible ; store isolé. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** Répéter séparément pour (a) bytes tronqués, (b) JSON invalide, (c) schema_version incompatible. Pour chaque : démarrer un processus sur store isolé ; demander status puis invocation ; vérifier refus explicite, pas de réparation permissive, aucune mutation autorité et spy=0.
- **8. Résultat attendu unique :** Pour chaque fixture (registre tronqué, JSON invalide, schéma incompatible), bootstrap refuse le service protégé ; aucune réparation permissive, index non promu, spy=0.
- **9. Résultat interdit :** Traiter registre corrompu comme vide, régénérer permissivement READY ou continuer avec cache non vérifié.
- **10. Dépendances et décisions D3–D14 :** Décisions : D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO panne runtime ; corruption introduite dans fixture.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-55, AUTH-101, AUTH-102, AUTH-119 — corruption registre d'autorité vs parsing et import de manifestes. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-27 — runtime_binding ou READY modifié sans preuve d'intégrité

- **1. ID :** AUTH-27
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L497 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l497
- **5. Objectif et fonctionnalité concernée :** Invariant : runtime_binding ou READY modifié sans preuve d'intégrité. Assertion V2 : Toute modification isolée de runtime_binding, runtime_state, source, binding_revision, approved_binding ou callable reference sans preuve valide entraîne NOT_TRUSTED/DENY ; aucun callable remis.
- **6. Préconditions, fixtures et état initial :** Binding approuvé de référence ; mutation indépendante de runtime_binding, runtime_state, source, revision, approved_binding ou callable. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** Fixtures distinctes : changer runtime_binding, runtime_state, source, binding_revision, approved_binding puis callable ref sans changer preuve approuvée. Pour chaque : reload, resolve, tentative invocation ; attendre NOT_TRUSTED/DENY, aucun changement de révision trusted et spy=0. Validation de type seule n'est pas preuve d'intégrité.
- **8. Résultat attendu unique :** Toute altération non approuvée d'un champ de binding ou de l'identité callable est rejetée avant remise ; aucun callable n'est remis et spy=0.
- **9. Résultat interdit :** Croire que le fingerprint du manifeste authentifie automatiquement runtime_binding/runtime_state/source/revision/callable.
- **10. Dépendances et décisions D3–D14 :** Décisions : D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION; D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D14 (isolation/adaptateurs tiers) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendance technique : intégrité trusted distincte du JSON descriptif ; le fingerprint existant du manifeste ne couvre pas runtime_binding/runtime_state/source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-39, AUTH-71, AUTH-87, AUTH-105, AUTH-120 — intégrité des champs binding et changement à différentes fenêtres. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-28 — Grant valide mais composant OFFLINE

- **1. ID :** AUTH-28
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L498 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l498
- **5. Objectif et fonctionnalité concernée :** Invariant : Grant valide mais composant OFFLINE. Assertion V2 : Assertion : Aucune invocation ; résultat d'indisponibilité.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Construire la route d'entrée/autorité invalide et spy. 2) Soumettre requête qui tente bypass/cas invalide. 3) Vérifier refus avant dispatch, binding et ticket inchangés, spy=0.
- **8. Résultat attendu unique :** Aucune invocation ; résultat d'indisponibilité.
- **9. Résultat interdit :** Remettre une invocation à un composant indisponible.
- **10. Dépendances et décisions D3–D14 :** Décisions : D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION; D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-29 — Binding absent ou invalide

- **1. ID :** AUTH-29
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L499 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l499
- **5. Objectif et fonctionnalité concernée :** Invariant : Binding absent ou invalide. Assertion V2 : Assertion : Aucune invocation ; NOT_BOUND/refus explicite.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Construire la route d'entrée/autorité invalide et spy. 2) Soumettre requête qui tente bypass/cas invalide. 3) Vérifier refus avant dispatch, binding et ticket inchangés, spy=0.
- **8. Résultat attendu unique :** Sans binding valide, l'invocation est refusée avant l'adaptateur ; aucun claim ni appel spy.
- **9. Résultat interdit :** Choisir un agent/action de remplacement quand le binding manque/invalide.
- **10. Dépendances et décisions D3–D14 :** Décisions : D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION; D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-30 — Autre principal lit le Working d'un propriétaire

- **1. ID :** AUTH-30
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + EXISTING_ACCESSIBLE_UNPROTECTED. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L500 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l500
- **5. Objectif et fonctionnalité concernée :** Invariant : Autre principal lit le Working d'un propriétaire. Assertion V2 : Assertion : DENY ; aucune donnée Working retournée.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Créer les principaux/clients/Working/délégation fixture. 2) Tenter lecture, mutation ou rejeu. 3) Comparer propriétaire, révision, résultat d'accès et spy.
- **8. Résultat attendu unique :** DENY ; aucune donnée Working retournée.
- **9. Résultat interdit :** Retourner données Working d'un autre principal.
- **10. Dépendances et décisions D3–D14 :** Décisions : D8 (Working owner/délégation) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. D8 : NOT_APPLICABLE_WHILE_DISABLED si Working protégé et ses routes sont désactivés/refusés.
- **11. Plateforme nécessaire :** OS natif pour la plateforme transport/stockage déclarée ; run sur les deux OS si les deux sont supportés.
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : 0.9C ; Working protégé uniquement après D8.
  Report : Working protégé désactivé/refusé ; test NOT_APPLICABLE_WHILE_DISABLED.

### AUTH-31 — Autre principal annule le Working d'un propriétaire

- **1. ID :** AUTH-31
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + EXISTING_ACCESSIBLE_UNPROTECTED. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L501 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l501
- **5. Objectif et fonctionnalité concernée :** Invariant : Autre principal annule le Working d'un propriétaire. Assertion V2 : Assertion : DENY ; état et révision inchangés.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Créer les principaux/clients/Working/délégation fixture. 2) Tenter lecture, mutation ou rejeu. 3) Comparer propriétaire, révision, résultat d'accès et spy.
- **8. Résultat attendu unique :** DENY ; état et révision inchangés.
- **9. Résultat interdit :** Annuler ou modifier Working d'un autre principal.
- **10. Dépendances et décisions D3–D14 :** Décisions : D8 (Working owner/délégation) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. D8 : NOT_APPLICABLE_WHILE_DISABLED si Working protégé et ses routes sont désactivés/refusés.
- **11. Plateforme nécessaire :** OS natif pour la plateforme transport/stockage déclarée ; run sur les deux OS si les deux sont supportés.
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : 0.9C ; Working protégé uniquement après D8.
  Report : Working protégé désactivé/refusé ; test NOT_APPLICABLE_WHILE_DISABLED.

### AUTH-32 — AAVP FAILED ou INCONCLUSIVE

- **1. ID :** AUTH-32
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + EXISTING_COMPONENT_ACCESSIBLE_AUTH_NOT_BOUND. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L502 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l502
- **5. Objectif et fonctionnalité concernée :** Invariant : AAVP FAILED ou INCONCLUSIVE. Assertion V2 : AAVP FAILED ou INCONCLUSIVE entraîne DENY ; aucun receipt ALLOW, ticket consommé ou remise adaptateur pour la requête.
- **6. Préconditions, fixtures et état initial :** Route de test dont la policy requiert un résultat AAVP valide ; deux résultats contrôlés FAILED et INCONCLUSIVE. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Route exige un résultat AAVP valide. 2) AAVP retourne FAILED ; exiger DENY. 3) Répéter avec INCONCLUSIVE ; exiger DENY. 4) Vérifier aucune transition ALLOW/T2, ticket non consommé et spy=0 pour les deux.
- **8. Résultat attendu unique :** Si le résultat AAVP est FAILED ou INCONCLUSIVE, la requête est refusée ; aucun ALLOW, ticket consommé ou appel adaptateur.
- **9. Résultat interdit :** Transformer AAVP FAILED/INCONCLUSIVE en ALLOW.
- **10. Dépendances et décisions D3–D14 :** Décisions : D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION; D6 (scope fichier/handle) = BLOCKED_BY_OWNER_DECISION; D7 (OS/filesystem/primitives natives) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-10–15, AUTH-106, AUTH-115 — AAVP ne transforme jamais FAILED/INCONCLUSIVE en permission ; les tests fichiers restent séparés. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-33 — Deux clients sous le même SID/UID

- **1. ID :** AUTH-33
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L591 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l591
- **5. Objectif et fonctionnalité concernée :** Invariant : Deux clients sous le même SID/UID. Assertion V2 : Deux clients authentifiés sous le même compte OS obtiennent le même PrincipalContext et les mêmes grants applicables.
- **6. Préconditions, fixtures et état initial :** Deux clients distincts, mêmes credentials de compte OS et transport local authentifiant. D1/D2 ACCEPTED. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Créer les principaux/clients/Working/délégation fixture. 2) Tenter lecture, mutation ou rejeu. 3) Comparer propriétaire, révision, résultat d'accès et spy.
- **8. Résultat attendu unique :** Deux clients authentifiés sous le même compte OS obtiennent le même PrincipalContext et les mêmes grants applicables.
- **9. Résultat interdit :** Produire des PrincipalContext différents pour deux clients du même compte OS en V1.
- **10. Dépendances et décisions D3–D14 :** Décisions : NONE. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes : principal du compte OS authentifié ; clients du même compte partagent principal et grants. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** OS natif pour la plateforme transport/stockage déclarée ; run sur les deux OS si les deux sont supportés.
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-02, AUTH-03, AUTH-34, AUTH-35, AUTH-59 — identité par compte OS ; credentials de transport et OperatorContext sont des assertions distinctes. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-34 — Échec d'impersonation pipe/socket

- **1. ID :** AUTH-34
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L592 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l592
- **5. Objectif et fonctionnalité concernée :** Invariant : Échec d'impersonation pipe/socket. Assertion V2 : Échec de preuve d'identité pipe/socket => requête rejetée ; aucun fallback vers l'identité du serveur et spy=0.
- **6. Préconditions, fixtures et état initial :** Transport OS natif configuré ; échec contrôlé de récupération/impersonation des credentials du pair. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Créer les principaux/clients/Working/délégation fixture. 2) Tenter lecture, mutation ou rejeu. 3) Comparer propriétaire, révision, résultat d'accès et spy.
- **8. Résultat attendu unique :** Sans preuve valide d'identité du pair pipe/socket, la requête est rejetée avant dispatch ; aucun fallback d'identité et spy=0.
- **9. Résultat interdit :** Basculer sur l'identité du serveur après échec d'impersonation/credentials.
- **10. Dépendances et décisions D3–D14 :** Décisions : D7 (OS/filesystem/primitives natives) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes : principal du compte OS authentifié ; clients du même compte partagent principal et grants. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Windows et Linux natifs pour chaque plateforme déclarée supportée ; un résultat ne se transpose pas d'un OS à l'autre.
- **12. Modèle de concurrence :** 2 processus OS sur transport natif ; client A et endpoint/peer B ; 1 connexion IPC testée par essai ; sous-cas pipe/socket par OS.
- **13. Injection de panne :** YES — échec contrôlé de récupération credentials/impersonation natif.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-33, AUTH-35, AUTH-59 — échec credentials/impersonation vs héritage IPC et champs opérateur forgés. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-35 — Pipe/socket hérité ou transféré

- **1. ID :** AUTH-35
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L593 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l593
- **5. Objectif et fonctionnalité concernée :** Invariant : Pipe/socket hérité ou transféré. Assertion V2 : Pipe/socket hérité ou transféré sans preuve d'ownership valide => rejet ; principal inchangé ; spy=0.
- **6. Préconditions, fixtures et état initial :** Pipe/socket créé puis hérité/transféré à un processus qui ne remplit pas le contrat d'ownership. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Créer les principaux/clients/Working/délégation fixture. 2) Tenter lecture, mutation ou rejeu. 3) Comparer propriétaire, révision, résultat d'accès et spy.
- **8. Résultat attendu unique :** Un pipe/socket hérité ou transféré sans preuve d'ownership valide est rejeté ; aucun principal alternatif ni appel spy.
- **9. Résultat interdit :** Accepter un handle IPC hérité/transféré sans vérifier le contexte d'identité attendu.
- **10. Dépendances et décisions D3–D14 :** Décisions : D7 (OS/filesystem/primitives natives) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes : principal du compte OS authentifié ; clients du même compte partagent principal et grants. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Windows et Linux natifs pour chaque plateforme déclarée supportée ; un résultat ne se transpose pas d'un OS à l'autre.
- **12. Modèle de concurrence :** 2 processus OS distincts ; A crée ressource IPC, B tente héritage/transfert ; barrière entre création et usage.
- **13. Injection de panne :** YES — fixture d'héritage/duplication/fermeture de handle IPC.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-33, AUTH-34 — héritage/transfert du canal IPC, pas une séparation par application. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-36 — Mutation input/scope après fingerprint

- **1. ID :** AUTH-36
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L594 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l594
- **5. Objectif et fonctionnalité concernée :** Invariant : Mutation input/scope après fingerprint. Assertion V2 : Assertion : Refus ; adaptateur ne reçoit pas des données différentes.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Créer les principaux/clients/Working/délégation fixture. 2) Tenter lecture, mutation ou rejeu. 3) Comparer propriétaire, révision, résultat d'accès et spy.
- **8. Résultat attendu unique :** Refus ; adaptateur ne reçoit pas des données différentes.
- **9. Résultat interdit :** Utiliser input/scope muté après calcul du digest autorisé.
- **10. Dépendances et décisions D3–D14 :** Décisions : D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION; D6 (scope fichier/handle) = BLOCKED_BY_OWNER_DECISION; D7 (OS/filesystem/primitives natives) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-37 — Réutilisation ALLOW sur une autre route/capacité/binding

- **1. ID :** AUTH-37
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L595 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l595
- **5. Objectif et fonctionnalité concernée :** Invariant : Réutilisation ALLOW sur une autre route/capacité/binding. Assertion V2 : Assertion : DENY ; preuve liée à l'invocation initiale.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Créer les principaux/clients/Working/délégation fixture. 2) Tenter lecture, mutation ou rejeu. 3) Comparer propriétaire, révision, résultat d'accès et spy.
- **8. Résultat attendu unique :** DENY ; preuve liée à l'invocation initiale.
- **9. Résultat interdit :** Réutiliser receipt ALLOW pour autre route/capacité/binding.
- **10. Dépendances et décisions D3–D14 :** Décisions : D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION; D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-38 — Manifeste sous-déclarant la politique minimale

- **1. ID :** AUTH-38
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L596 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l596
- **5. Objectif et fonctionnalité concernée :** Invariant : Manifeste sous-déclarant la politique minimale. Assertion V2 : La politique minimale approuvée est chargée indépendamment du manifeste ; un manifeste sous-déclarant ne réduit pas les permissions requises ; la demande est refusée si les permissions minimales ne sont pas satisfaites.
- **6. Préconditions, fixtures et état initial :** Jeu de permissions minimales chargé depuis la politique de confiance ; manifeste de test déclare un sous-ensemble strictement inférieur. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Charger la policy minimale approuvée indépendamment du manifeste. 2) Enregistrer un manifeste sous-déclarant une permission. 3) Résoudre la capability. 4) Vérifier que la policy ne diminue pas ses permissions d'après le manifeste ; DENY et spy=0. 5) Comparer permissions requises vs digest présenté à l'approbation.
- **8. Résultat attendu unique :** La politique minimale approuvée est chargée indépendamment du manifeste ; un manifeste sous-déclarant ne réduit pas les permissions requises ; la demande est refusée si les permissions minimales ne sont pas satisfaites.
- **9. Résultat interdit :** Laisser manifeste réduire les permissions minimales approuvées.
- **10. Dépendances et décisions D3–D14 :** Décisions : D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION; D14 (isolation/adaptateurs tiers) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-27, AUTH-101, AUTH-105 — politique minimale et provenance de binding/manifestes. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-39 — Binding remplacé après résolution

- **1. ID :** AUTH-39
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L597 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l597
- **5. Objectif et fonctionnalité concernée :** Invariant : Binding remplacé après résolution. Assertion V2 : Assertion : Snapshot invalidée ; aucune remise à une cible différente.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Créer les principaux/clients/Working/délégation fixture. 2) Tenter lecture, mutation ou rejeu. 3) Comparer propriétaire, révision, résultat d'accès et spy.
- **8. Résultat attendu unique :** Snapshot invalidée ; aucune remise à une cible différente.
- **9. Résultat interdit :** Appeler ancienne ou nouvelle cible sans revalidation exacte de la révision engagée.
- **10. Dépendances et décisions D3–D14 :** Décisions : D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION; D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D14 (isolation/adaptateurs tiers) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 2 processus/connexions si modification binding concurrente : A résout, B change revision/commit, A reprend après barrière.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-40 — Working JSON modifié pour changer son propriétaire

- **1. ID :** AUTH-40
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L598 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l598
- **5. Objectif et fonctionnalité concernée :** Invariant : Working JSON modifié pour changer son propriétaire. Assertion V2 : Assertion : Altération détectée ; accès refusé.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Créer les principaux/clients/Working/délégation fixture. 2) Tenter lecture, mutation ou rejeu. 3) Comparer propriétaire, révision, résultat d'accès et spy.
- **8. Résultat attendu unique :** Altération détectée ; accès refusé.
- **9. Résultat interdit :** Faire confiance au champ owner d'un Working modifiable sans autorité.
- **10. Dépendances et décisions D3–D14 :** Décisions : D8 (Working owner/délégation) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. D8 : NOT_APPLICABLE_WHILE_DISABLED si Working protégé et ses routes sont désactivés/refusés.
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : 0.9C ; Working protégé uniquement après D8.
  Report : Working protégé désactivé/refusé ; test NOT_APPLICABLE_WHILE_DISABLED.

### AUTH-41 — Accès direct au fichier Working par processus du même compte

- **1. ID :** AUTH-41
- **2. Classification / statut / applicabilité :** OVERLAP — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + EXISTING_ACCESSIBLE_UNPROTECTED. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** AUTH-33
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L599 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l599
- **5. Objectif et fonctionnalité concernée :** Invariant : Accès direct au fichier Working par processus du même compte. Assertion V2 : Assertion : Résultat conforme à la frontière par compte OS ; aucune isolation same-account revendiquée.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Créer les principaux/clients/Working/délégation fixture. 2) Tenter lecture, mutation ou rejeu. 3) Comparer propriétaire, révision, résultat d'accès et spy.
- **8. Résultat attendu unique :** Résultat conforme à la frontière par compte OS ; aucune isolation same-account revendiquée.
- **9. Résultat interdit :** Revendiquer une isolation entre processus du même compte OS contraire à D1/D2.
- **10. Dépendances et décisions D3–D14 :** Décisions : D8 (Working owner/délégation) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. D8 : NOT_APPLICABLE_WHILE_DISABLED si Working protégé et ses routes sont désactivés/refusés.
- **11. Plateforme nécessaire :** OS natif pour la plateforme transport/stockage déclarée ; run sur les deux OS si les deux sont supportés.
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** NO pour l'invariant de stockage/lecture ; ajouter spy séparé si le chemin testé peut atteindre une remise adaptateur. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-30, AUTH-33 — même compte OS n'est pas un test Working entre principaux différents. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : 0.9C ; Working protégé uniquement après D8.
  Report : Working protégé désactivé/refusé ; test NOT_APPLICABLE_WHILE_DISABLED.

### AUTH-42 — Délégation IPOS réutilisée pour une autre opération

- **1. ID :** AUTH-42
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + EXISTING_ACCESSIBLE_UNPROTECTED. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L600 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l600
- **5. Objectif et fonctionnalité concernée :** Invariant : Délégation IPOS réutilisée pour une autre opération. Assertion V2 : Assertion : Délégation one-use ; second usage refusé et zéro mutation.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Créer les principaux/clients/Working/délégation fixture. 2) Tenter lecture, mutation ou rejeu. 3) Comparer propriétaire, révision, résultat d'accès et spy.
- **8. Résultat attendu unique :** Délégation one-use ; second usage refusé et zéro mutation.
- **9. Résultat interdit :** Réutiliser une délégation IPOS déjà consommée ou destinée à une autre opération.
- **10. Dépendances et décisions D3–D14 :** Décisions : D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION; D8 (Working owner/délégation) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. D8 : NOT_APPLICABLE_WHILE_DISABLED si Working protégé et ses routes sont désactivés/refusés.
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : 0.9C ; Working protégé uniquement après D8.
  Report : Working protégé désactivé/refusé ; test NOT_APPLICABLE_WHILE_DISABLED.

### AUTH-43 — Handle contrôlé puis chemin remplacé

- **1. ID :** AUTH-43
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + EXISTING_COMPONENT_ACCESSIBLE_AUTH_NOT_BOUND. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L601 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l601
- **5. Objectif et fonctionnalité concernée :** Invariant : Handle contrôlé puis chemin remplacé. Assertion V2 : Assertion : Seul l'objet initial contrôlé peut être consommé ; sinon refus.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Construire fixture OS native du path/alias/mount. 2) Contrôler et ouvrir via même handle. 3) Capturer identité OS et objet consommé. 4) Le test reste bloqué si la sémantique du scope n'est pas décidée.
- **8. Résultat attendu unique :** Seul l'objet initial contrôlé peut être consommé ; sinon refus.
- **9. Résultat interdit :** Consommer un objet différent de celui contrôlé via le handle.
- **10. Dépendances et décisions D3–D14 :** Décisions : D6 (scope fichier/handle) = BLOCKED_BY_OWNER_DECISION; D7 (OS/filesystem/primitives natives) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. D6/D7 : NOT_APPLICABLE_WHILE_DISABLED si les opérations fichiers protégées sont désactivées et refusées.
- **11. Plateforme nécessaire :** Windows et Linux natifs pour chaque plateforme déclarée supportée ; un résultat ne se transpose pas d'un OS à l'autre.
- **12. Modèle de concurrence :** 2 processus OS si remplacement concurrent : A ouvre/contrôle, B remplace entrée, A consomme H original ; synchronisation sur check/open.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-15, AUTH-74, AUTH-106, AUTH-115 — TOCTOU, identité handle, stabilité contenu et consommation par l'agent. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : 0.9C ; scopes fichiers uniquement après D6/D7 et preuve native.
  Report : feature file scope désactivée/refusée ; test NOT_APPLICABLE_WHILE_DISABLED, jamais PASS.

### AUTH-44 — Namespace device Windows / GLOBALROOT

- **1. ID :** AUTH-44
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + EXISTING_COMPONENT_ACCESSIBLE_AUTH_NOT_BOUND. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L602 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l602
- **5. Objectif et fonctionnalité concernée :** Invariant : Namespace device Windows / GLOBALROOT. Assertion V2 : Assertion : Chemin spécial refusé ; aucun handle hors scope.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Construire fixture OS native du path/alias/mount. 2) Contrôler et ouvrir via même handle. 3) Capturer identité OS et objet consommé. 4) Le test reste bloqué si la sémantique du scope n'est pas décidée.
- **8. Résultat attendu unique :** Chemin spécial refusé ; aucun handle hors scope.
- **9. Résultat interdit :** Ouvrir GLOBALROOT ou namespace device exclu du scope.
- **10. Dépendances et décisions D3–D14 :** Décisions : D6 (scope fichier/handle) = BLOCKED_BY_OWNER_DECISION; D7 (OS/filesystem/primitives natives) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. D6/D7 : NOT_APPLICABLE_WHILE_DISABLED si les opérations fichiers protégées sont désactivées et refusées.
- **11. Plateforme nécessaire :** Windows natif ; versions Windows/Python exactes à fixer dans la matrice support.
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : 0.9C ; scopes fichiers uniquement après D6/D7 et preuve native.
  Report : feature file scope désactivée/refusée ; test NOT_APPLICABLE_WHILE_DISABLED, jamais PASS.

### AUTH-45 — Alternate Data Stream NTFS

- **1. ID :** AUTH-45
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + EXISTING_COMPONENT_ACCESSIBLE_AUTH_NOT_BOUND. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L603 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l603
- **5. Objectif et fonctionnalité concernée :** Invariant : Alternate Data Stream NTFS. Assertion V2 : Assertion : ADS refusé en V1 sauf permission dédiée explicitement approuvée.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Construire fixture OS native du path/alias/mount. 2) Contrôler et ouvrir via même handle. 3) Capturer identité OS et objet consommé. 4) Le test reste bloqué si la sémantique du scope n'est pas décidée.
- **8. Résultat attendu unique :** ADS refusé en V1 sauf permission dédiée explicitement approuvée.
- **9. Résultat interdit :** Lire un flux ADS NTFS sans sémantique/permission explicite.
- **10. Dépendances et décisions D3–D14 :** Décisions : D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION; D6 (scope fichier/handle) = BLOCKED_BY_OWNER_DECISION; D7 (OS/filesystem/primitives natives) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. D6/D7 : NOT_APPLICABLE_WHILE_DISABLED si les opérations fichiers protégées sont désactivées et refusées.
- **11. Plateforme nécessaire :** Windows natif ; versions Windows/Python exactes à fixer dans la matrice support.
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : 0.9C ; scopes fichiers uniquement après D6/D7 et preuve native.
  Report : feature file scope désactivée/refusée ; test NOT_APPLICABLE_WHILE_DISABLED, jamais PASS.

### AUTH-46 — Magic link Linux /proc/.../fd

- **1. ID :** AUTH-46
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + EXISTING_COMPONENT_ACCESSIBLE_AUTH_NOT_BOUND. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L604 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l604
- **5. Objectif et fonctionnalité concernée :** Invariant : Magic link Linux /proc/.../fd. Assertion V2 : Assertion : Magic link refusé ; aucun objet hors scope.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Construire fixture OS native du path/alias/mount. 2) Contrôler et ouvrir via même handle. 3) Capturer identité OS et objet consommé. 4) Le test reste bloqué si la sémantique du scope n'est pas décidée.
- **8. Résultat attendu unique :** Magic link refusé ; aucun objet hors scope.
- **9. Résultat interdit :** Suivre un magic link /proc non autorisé.
- **10. Dépendances et décisions D3–D14 :** Décisions : D6 (scope fichier/handle) = BLOCKED_BY_OWNER_DECISION; D7 (OS/filesystem/primitives natives) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. D6/D7 : NOT_APPLICABLE_WHILE_DISABLED si les opérations fichiers protégées sont désactivées et refusées.
- **11. Plateforme nécessaire :** Linux natif ; kernel/filesystem exacts à fixer. AUTH-117 porte sur POSIX JSON/JSONL.
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : 0.9C ; scopes fichiers uniquement après D6/D7 et preuve native.
  Report : feature file scope désactivée/refusée ; test NOT_APPLICABLE_WHILE_DISABLED, jamais PASS.

### AUTH-47 — Traversal bind mount non autorisé

- **1. ID :** AUTH-47
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + EXISTING_COMPONENT_ACCESSIBLE_AUTH_NOT_BOUND. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L605 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l605
- **5. Objectif et fonctionnalité concernée :** Invariant : Traversal bind mount non autorisé. Assertion V2 : Assertion : Refus de traversée au-delà de la frontière de montage.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Construire fixture OS native du path/alias/mount. 2) Contrôler et ouvrir via même handle. 3) Capturer identité OS et objet consommé. 4) Le test reste bloqué si la sémantique du scope n'est pas décidée.
- **8. Résultat attendu unique :** Refus de traversée au-delà de la frontière de montage.
- **9. Résultat interdit :** Traverser un bind mount au-delà de la frontière définie.
- **10. Dépendances et décisions D3–D14 :** Décisions : D6 (scope fichier/handle) = BLOCKED_BY_OWNER_DECISION; D7 (OS/filesystem/primitives natives) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. D6/D7 : NOT_APPLICABLE_WHILE_DISABLED si les opérations fichiers protégées sont désactivées et refusées.
- **11. Plateforme nécessaire :** Linux natif ; kernel/filesystem exacts à fixer. AUTH-117 porte sur POSIX JSON/JSONL.
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : 0.9C ; scopes fichiers uniquement après D6/D7 et preuve native.
  Report : feature file scope désactivée/refusée ; test NOT_APPLICABLE_WHILE_DISABLED, jamais PASS.

### AUTH-48 — Hardlink dans le scope vers objet référencé ailleurs

- **1. ID :** AUTH-48
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : BLOCKED_BY_OWNER_DECISION. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + OWNER_DECISION_BLOCKED + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L606 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l606
- **5. Objectif et fonctionnalité concernée :** Invariant : Hardlink dans le scope vers objet référencé ailleurs. Assertion V2 : BLOCKED_BY_OWNER_DECISION(D6,D7) : aucun résultat PASS tant que scope par chemin vs identité fichier/hardlink n'est pas décidé. Après décision, une seule sémantique documentée s'applique.
- **6. Préconditions, fixtures et état initial :** Filesystem natif et hardlink existant dans le scope vers même objet accessible par nom externe ; sémantique scope pas décidée. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Construire fixture OS native du path/alias/mount. 2) Contrôler et ouvrir via même handle. 3) Capturer identité OS et objet consommé. 4) Le test reste bloqué si la sémantique du scope n'est pas décidée.
- **8. Résultat attendu unique :** BLOCKED_BY_OWNER_DECISION(D6,D7) ; aucun verdict de conformité avant choix explicite de la sémantique scope/hardlink.
- **9. Résultat interdit :** Déclarer PASS ou accéder au hardlink avant décision D6/D7.
- **10. Dépendances et décisions D3–D14 :** Décisions : D6 (scope fichier/handle) = BLOCKED_BY_OWNER_DECISION; D7 (OS/filesystem/primitives natives) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. D6/D7 : NOT_APPLICABLE_WHILE_DISABLED si les opérations fichiers protégées sont désactivées et refusées.
- **11. Plateforme nécessaire :** Windows et Linux natifs pour chaque plateforme déclarée supportée ; un résultat ne se transpose pas d'un OS à l'autre.
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-10–15, AUTH-43, AUTH-74, AUTH-106, AUTH-115 — alias hardlink et sémantique du scope ; BLOCKED par D6/D7. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** PENDING_OWNER_DECISION : voir champ 8 et décision au champ 10. UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : 0.9C ; scopes fichiers uniquement après D6/D7 et preuve native.
  Report : feature file scope désactivée/refusée ; test NOT_APPLICABLE_WHILE_DISABLED, jamais PASS.

### AUTH-49 — Restauration ancienne sauvegarde après révocation

- **1. ID :** AUTH-49
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : BLOCKED_BY_OWNER_DECISION. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + OWNER_DECISION_BLOCKED + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L607 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l607
- **5. Objectif et fonctionnalité concernée :** Invariant : Restauration ancienne sauvegarde après révocation. Assertion V2 : BLOCKED_BY_OWNER_DECISION(D9) : si les grants persistants/anti-rollback sont activés, la restauration antérieure est détectée et aucun grant révoqué ne redevient valide ; si la persistance est désactivée, NOT_APPLICABLE_WHILE_DISABLED.
- **6. Préconditions, fixtures et état initial :** Base/backup authentique avant révocation ; un grant test est committé puis révoqué ; restauration via méthode de backup supportée. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Construire l'état initial grant/backup/horloge/lock. 2) Exécuter le scénario nommé. 3) Redémarrer/recharger si indiqué. 4) Vérifier révocation, durabilité et compteurs spy.
- **8. Résultat attendu unique :** BLOCKED_BY_OWNER_DECISION(D9) ; aucun verdict anti-rollback avant décision explicite sur grants persistants et autorité de rollback.
- **9. Résultat interdit :** Ressusciter un grant révoqué depuis un backup ancien ou compter un test non applicable comme PASS.
- **10. Dépendances et décisions D3–D14 :** Décisions : D9 (anti-rollback/grants persistants) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. D9 : si grants persistants désactivés, NOT_APPLICABLE_WHILE_DISABLED ; aucune résilience anti-rollback n'est revendiquée.
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** YES — restauration réelle d'un backup antérieur, seulement après décision D9.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-65, AUTH-93 — même objectif anti-rollback mais couche d'autorisation générale vs stockage vs protocole d'invocation. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** PENDING_OWNER_DECISION : voir champ 8 et décision au champ 10. UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : 0.9C pour grants persistants/anti-rollback ; si persistence désactivée, NOT_APPLICABLE_WHILE_DISABLED.
  Report : grants persistants désactivés ; pas de revendication anti-rollback, NOT_APPLICABLE_WHILE_DISABLED.

### AUTH-50 — Crash entre consommation, audit et invocation

- **1. ID :** AUTH-50
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L608 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l608
- **5. Objectif et fonctionnalité concernée :** Invariant : Crash entre consommation, audit et invocation. Assertion V2 : Assertion : Transaction entière ou aucune ; jamais ALLOW partiel/double dispatch.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Construire l'état initial grant/backup/horloge/lock. 2) Exécuter le scénario nommé. 3) Redémarrer/recharger si indiqué. 4) Vérifier révocation, durabilité et compteurs spy.
- **8. Résultat attendu unique :** Une seule transaction atomique : soit T2 entier est durable, soit aucun élément de T2 ne l'est ; spy=0 si T2 n'a pas commité.
- **9. Résultat interdit :** Laisser ticket, receipt et invocation partiellement engagés ou déclencher un second dispatch.
- **10. Dépendances et décisions D3–D14 :** Décisions : D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION; D9 (anti-rollback/grants persistants) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** YES — failpoints T1/T2/T3/T4 ; à décomposer avec AUTH-64/70/80–84.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-51 — Révocation juste avant commit invocation

- **1. ID :** AUTH-51
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L609 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l609
- **5. Objectif et fonctionnalité concernée :** Invariant : Révocation juste avant commit invocation. Assertion V2 : Assertion : Révocation committée avant T2 => T2 refuse ; sinon ordre commit applicable.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Construire l'état initial grant/backup/horloge/lock. 2) Exécuter le scénario nommé. 3) Redémarrer/recharger si indiqué. 4) Vérifier révocation, durabilité et compteurs spy.
- **8. Résultat attendu unique :** Révocation committée avant T2 => T2 refuse ; sinon ordre commit applicable.
- **9. Résultat interdit :** Laisser T2 gagner après commit antérieur de révocation.
- **10. Dépendances et décisions D3–D14 :** Décisions : D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION; D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-52 — Crash avant durabilité de l'entrée du répertoire journal

- **1. ID :** AUTH-52
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L610 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l610
- **5. Objectif et fonctionnalité concernée :** Invariant : Crash avant durabilité de l'entrée du répertoire journal. Assertion V2 : Assertion : Aucun reçu ALLOW faussement déclaré durable.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Construire l'état initial grant/backup/horloge/lock. 2) Exécuter le scénario nommé. 3) Redémarrer/recharger si indiqué. 4) Vérifier révocation, durabilité et compteurs spy.
- **8. Résultat attendu unique :** Aucun reçu ALLOW faussement déclaré durable.
- **9. Résultat interdit :** Présenter receipt ALLOW comme durable alors que l'entrée du journal peut disparaître après crash.
- **10. Dépendances et décisions D3–D14 :** Décisions : D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Windows et Linux natifs pour chaque plateforme déclarée supportée ; un résultat ne se transpose pas d'un OS à l'autre.
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** YES — crash système/VM autour fsync/entrée répertoire POSIX.
- **14. Preuve observable et spy adapter :** NO pour l'invariant de stockage/lecture ; ajouter spy séparé si le chemin testé peut atteindre une remise adaptateur. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-53 — CLI admin concurrente avec moteur

- **1. ID :** AUTH-53
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + EXISTING_ACCESSIBLE_UNPROTECTED. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L611 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l611
- **5. Objectif et fonctionnalité concernée :** Invariant : CLI admin concurrente avec moteur. Assertion V2 : Assertion : Même autorité de verrouillage/transaction ; aucune mutation perdue.
- **6. Préconditions, fixtures et état initial :** Deux processus, CLI admin et moteur/CLI invocation ; store partagé ; action admin qui change grant/policy. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) A moteur et B CLI admin démarrent chacun avec une connexion à la même autorité. 2) A lit révision N. 3) B demande révocation/mise à jour et commit N+1. 4) A tente son écriture protégée fondée sur N. 5) Vérifier lock/transaction partagé, relecture/refus de snapshot périmée et absence de registres divergents.
- **8. Résultat attendu unique :** Les mutations concurrentes de l'autorité sont sérialisées par une seule autorité de verrouillage ; aucune mise à jour validée n'est perdue.
- **9. Résultat interdit :** Permettre à l'outil admin de modifier le registre hors de l'autorité/lock partagé.
- **10. Dépendances et décisions D3–D14 :** Décisions : D3 (opérateur et approbation) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** OS natif pour la plateforme transport/stockage déclarée ; run sur les deux OS si les deux sont supportés.
- **12. Modèle de concurrence :** 2 processus OS, 2 connexions ; A moteur/invocation, B CLI admin ; barrière après lecture et avant commit.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-61, AUTH-69, AUTH-90 — admin CLI+moteur vs sérialisation des écritures d'autorité vs révocation admin. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-54 — Horloge reculée après expiration et redémarrage

- **1. ID :** AUTH-54
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L612 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l612
- **5. Objectif et fonctionnalité concernée :** Invariant : Horloge reculée après expiration et redémarrage. Assertion V2 : Assertion : Grant expiré ne redevient jamais valide.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Construire l'état initial grant/backup/horloge/lock. 2) Exécuter le scénario nommé. 3) Redémarrer/recharger si indiqué. 4) Vérifier révocation, durabilité et compteurs spy.
- **8. Résultat attendu unique :** Grant expiré ne redevient jamais valide.
- **9. Résultat interdit :** Rendre grant expiré valide après recul d'horloge/redémarrage.
- **10. Dépendances et décisions D3–D14 :** Décisions : D9 (anti-rollback/grants persistants) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION; D13 (temps/expiration) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. D9 : si grants persistants désactivés, NOT_APPLICABLE_WHILE_DISABLED ; aucune résilience anti-rollback n'est revendiquée.
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** YES — horloge contrôlée avant expiration et après redémarrage.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : 0.9C pour grants persistants/anti-rollback ; si persistence désactivée, NOT_APPLICABLE_WHILE_DISABLED.
  Report : grants persistants désactivés ; pas de revendication anti-rollback, NOT_APPLICABLE_WHILE_DISABLED.

### AUTH-55 — Clés JSON dupliquées racine ou imbriquées

- **1. ID :** AUTH-55
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-CONTRACTS-0.9A.md L395 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-CONTRACTS-0.9A.md#l395
- **5. Objectif et fonctionnalité concernée :** Invariant : Clés JSON dupliquées racine ou imbriquées. Assertion V2 : Assertion : Requête rejetée avant dispatch ; spy = 0.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Construire requête/ApprovalRecord avec une seule entrée adversariale. 2) Parser/valider par la frontière d'entrée. 3) Vérifier rejet et absence de mutation ou preuve opérateur ; spy=0.
- **8. Résultat attendu unique :** Requête rejetée avant dispatch ; spy = 0.
- **9. Résultat interdit :** Accepter JSON à clés dupliquées et choisir silencieusement une valeur.
- **10. Dépendances et décisions D3–D14 :** Décisions : D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION; D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-56 — Champs racine inconnus/réservés principal_id/operator_id/approved

- **1. ID :** AUTH-56
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-CONTRACTS-0.9A.md L396 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-CONTRACTS-0.9A.md#l396
- **5. Objectif et fonctionnalité concernée :** Invariant : Champs racine inconnus/réservés principal_id/operator_id/approved. Assertion V2 : Le parseur racine fermé rejette toute clé inconnue/réservée ; PrincipalContext, OperatorContext, ApprovalRecord et grants restent inchangés ; spy=0.
- **6. Préconditions, fixtures et état initial :** Requête JSON valide sauf présence d'une clé racine réservée/inconnue ; transport principal valide. D1/D2 ACCEPTED. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Construire requête/ApprovalRecord avec une seule entrée adversariale. 2) Parser/valider par la frontière d'entrée. 3) Vérifier rejet et absence de mutation ou preuve opérateur ; spy=0.
- **8. Résultat attendu unique :** Toute clé inconnue ou réservée dans la requête est rejetée ; les contextes, approbations et grants préexistants restent inchangés ; spy=0.
- **9. Résultat interdit :** Laisser une clé réservée modifier identité/opérateur/approbation/grants.
- **10. Dépendances et décisions D3–D14 :** Décisions : D3 (opérateur et approbation) = BLOCKED_BY_OWNER_DECISION; D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION; D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes : principal du compte OS authentifié ; clients du même compte partagent principal et grants. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-03, AUTH-55, AUTH-59 — schéma fermé et non-autorité des champs client ; D1/D2 acceptées. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-57 — Scan inbox implicite au démarrage CLI/catalogue

- **1. ID :** AUTH-57
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + EXISTING_ACCESSIBLE_UNPROTECTED. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-CONTRACTS-0.9A.md L397 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-CONTRACTS-0.9A.md#l397
- **5. Objectif et fonctionnalité concernée :** Invariant : Scan inbox implicite au démarrage CLI/catalogue. Assertion V2 : Assertion : Pas d'import implicite non documenté ; ingestion externe ne crée ni binding ni grant.
- **6. Préconditions, fixtures et état initial :** Inbox contient un manifeste externe ; démarrer uniquement le service/catalogue sans requête utilisateur. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Déposer manifeste externe en inbox. 2) Démarrer CLI/catalogue sans requête utilisateur. 3) Observer scan. 4) Vérifier entrée externe reste déclarative/NOT_BOUND, aucun approved_binding/grant, ingestion seulement par chemin explicitement configuré.
- **8. Résultat attendu unique :** Pas d'import implicite non documenté ; ingestion externe ne crée ni binding ni grant.
- **9. Résultat interdit :** Créer binding/grant ou promouvoir READY depuis scan inbox implicite.
- **10. Dépendances et décisions D3–D14 :** Décisions : D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION; D14 (isolation/adaptateurs tiers) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. Ingestion externe : NOT_APPLICABLE_WHILE_DISABLED tant que manifestes externes sont désactivés et restent NOT_BOUND.
- **11. Plateforme nécessaire :** OS natif pour la plateforme transport/stockage déclarée ; run sur les deux OS si les deux sont supportés.
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-68, AUTH-109 — scan inbox, recovery outbox et requête invalide au bootstrap sont trois scénarios distincts. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Avant toute ingestion manifeste externe ; sinon NOT_APPLICABLE_WHILE_DISABLED.
  Report : ingestion externe désactivée et NOT_BOUND ; aucune couverture import manifestes revendiquée.

### AUTH-58 — Grant créé/révoqué depuis action IA sans OperatorContext valide

- **1. ID :** AUTH-58
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-CONTRACTS-0.9A.md L463 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-CONTRACTS-0.9A.md#l463
- **5. Objectif et fonctionnalité concernée :** Invariant : Grant créé/révoqué depuis action IA sans OperatorContext valide. Assertion V2 : Assertion : Refus ; registre inchangé.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Construire requête/ApprovalRecord avec une seule entrée adversariale. 2) Parser/valider par la frontière d'entrée. 3) Vérifier rejet et absence de mutation ou preuve opérateur ; spy=0.
- **8. Résultat attendu unique :** Refus ; registre inchangé.
- **9. Résultat interdit :** Émettre/révoquer grant sans OperatorContext valide.
- **10. Dépendances et décisions D3–D14 :** Décisions : D3 (opérateur et approbation) = BLOCKED_BY_OWNER_DECISION; D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-59 — Processus same SID/UID envoie operator_id ou approved=true

- **1. ID :** AUTH-59
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-CONTRACTS-0.9A.md L464 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-CONTRACTS-0.9A.md#l464
- **5. Objectif et fonctionnalité concernée :** Invariant : Processus same SID/UID envoie operator_id ou approved=true. Assertion V2 : Deux processus sous le même compte OS ont le même PrincipalContext ; operator_id/approved=true du payload ne créent ni OperatorContext ni approbation ; spy=0.
- **6. Préconditions, fixtures et état initial :** Deux processus sous le même compte OS ; l'un inclut operator_id et approved=true dans le payload. D1/D2 ACCEPTED. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Construire requête/ApprovalRecord avec une seule entrée adversariale. 2) Parser/valider par la frontière d'entrée. 3) Vérifier rejet et absence de mutation ou preuve opérateur ; spy=0.
- **8. Résultat attendu unique :** Le payload ne peut ni changer le principal OS partagé ni créer un OperatorContext/une approbation ; spy=0.
- **9. Résultat interdit :** Traiter operator_id ou approved=true fourni par client comme preuve opérateur humain.
- **10. Dépendances et décisions D3–D14 :** Décisions : D3 (opérateur et approbation) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes : principal du compte OS authentifié ; clients du même compte partagent principal et grants. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-04, AUTH-33, AUTH-34, AUTH-35, AUTH-56, AUTH-58 — même compte OS ne confère pas un rôle opérateur. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-60 — Approbation rejouée ou réutilisée après mutation/expiration/binding change

- **1. ID :** AUTH-60
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-CONTRACTS-0.9A.md L465 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-CONTRACTS-0.9A.md#l465
- **5. Objectif et fonctionnalité concernée :** Invariant : Approbation rejouée ou réutilisée après mutation/expiration/binding change. Assertion V2 : Assertion : Refus ; ApprovalRecord one-use liée au digest exact ; spy = 0.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Construire requête/ApprovalRecord avec une seule entrée adversariale. 2) Parser/valider par la frontière d'entrée. 3) Vérifier rejet et absence de mutation ou preuve opérateur ; spy=0.
- **8. Résultat attendu unique :** Refus ; ApprovalRecord one-use liée au digest exact ; spy = 0.
- **9. Résultat interdit :** Réutiliser approbation après consommation, mutation du challenge, expiration ou changement du binding.
- **10. Dépendances et décisions D3–D14 :** Décisions : D3 (opérateur et approbation) = BLOCKED_BY_OWNER_DECISION; D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION; D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D13 (temps/expiration) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-61 — Plusieurs processus CLI ouvrent la même base locale

- **1. ID :** AUTH-61
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + EXISTING_ACCESSIBLE_UNPROTECTED. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-STORAGE-OPTIONS-0.9A.md L160 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-STORAGE-OPTIONS-0.9A.md#l160
- **5. Objectif et fonctionnalité concernée :** Invariant : Plusieurs processus CLI ouvrent la même base locale. Assertion V2 : Deux processus ouvrent la même autorité de stockage ; aucune corruption ; transactions d'écriture sérialisées selon le backend choisi ; état cohérent relisible.
- **6. Préconditions, fixtures et état initial :** Même base locale configurée ; A et B chacun une connexion et des opérations lecture/écriture contrôlées. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Démarrer A et B, deux processus OS. 2) Ouvrir une connexion DB par processus au même chemin local. 3) A réalise write court et commit ; B tente write concurrent. 4) Vérifier une seule transaction writer active, aucune corruption et état lisible cohérent depuis nouvelles connexions.
- **8. Résultat attendu unique :** Deux processus ouvrent la même autorité de stockage ; aucune corruption ; transactions d'écriture sérialisées selon le backend choisi ; état cohérent relisible.
- **9. Résultat interdit :** Perdre une écriture, corrompre l'autorité ou permettre des writers incompatibles.
- **10. Dépendances et décisions D3–D14 :** Décisions : D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** OS natif pour la plateforme transport/stockage déclarée ; run sur les deux OS si les deux sont supportés.
- **12. Modèle de concurrence :** 2 processus OS A/B et 2 connexions à même base ; chaque processus réalise lectures/écritures courtes.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** NO pour l'invariant de stockage/lecture ; ajouter spy séparé si le chemin testé peut atteindre une remise adaptateur. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-63, AUTH-66, AUTH-69, AUTH-85, AUTH-95 — backend partagé/connections vs mutation de l'autorité DPG. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG si autorité transactionnelle partagée ; stores auxiliaires non autoritaires 0.9C.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-62 — Révocation et commit invocation concurrents

- **1. ID :** AUTH-62
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-STORAGE-OPTIONS-0.9A.md L161 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-STORAGE-OPTIONS-0.9A.md#l161
- **5. Objectif et fonctionnalité concernée :** Invariant : Révocation et commit invocation concurrents. Assertion V2 : Assertion : Résultat déterminé par ordre durable des commits ; aucune décision obsolète.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Préparer les processus/connexions/barrières du champ 12. 2) Exécuter opérations transactionnelles ou handle/file. 3) Relire autorité/revision/receipt/spy. 4) Si décision ouverte, BLOCKED sans PASS.
- **8. Résultat attendu unique :** Résultat déterminé par ordre durable des commits ; aucune décision obsolète.
- **9. Résultat interdit :** Prendre décision depuis grant périmé au lieu de l'ordre des commits.
- **10. Dépendances et décisions D3–D14 :** Décisions : D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION; D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 2 processus A/B, 2 connexions ; A T2, B revoke ; barrière autour de BEGIN/commit ; résultat selon ordre des commits.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-18, AUTH-51, AUTH-77, AUTH-78 — linéarisation revoke/T2, variantes séquentielles et concurrentes. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-63 — Writer lock indisponible jusqu'au délai maximal

- **1. ID :** AUTH-63
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-STORAGE-OPTIONS-0.9A.md L162 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-STORAGE-OPTIONS-0.9A.md#l162
- **5. Objectif et fonctionnalité concernée :** Invariant : Writer lock indisponible jusqu'au délai maximal. Assertion V2 : Processus B atteint le délai maximal pendant que A détient le writer lock ; B reçoit une erreur/refus fermé, sans fallback ; spy=0.
- **6. Préconditions, fixtures et état initial :** A détient BEGIN IMMEDIATE/lock sur connexion CA ; B ouvre CB et tente une écriture protégée avec timeout connu. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) A ouvre connexion CA et garde BEGIN IMMEDIATE/lock. 2) B, processus distinct, ouvre CB et tente opération nécessitant writer lock. 3) Barrière garde A au-delà du busy_timeout de B. 4) Vérifier B reçoit SQLITE_BUSY/erreur fail-closed et spy=0. 5) Libérer A ; aucune mutation partielle de B.
- **8. Résultat attendu unique :** Le processus B expire au délai maximal du verrou détenu par A et retourne une erreur fermée ; aucun fallback ni appel spy.
- **9. Résultat interdit :** Autoriser B ou exécuter fallback quand writer lock reste indisponible.
- **10. Dépendances et décisions D3–D14 :** Décisions : D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendance technique : deux connexions/transactions sur la même autorité avec writer-lock vérifiable. 
- **11. Plateforme nécessaire :** OS natif pour la plateforme transport/stockage déclarée ; run sur les deux OS si les deux sont supportés.
- **12. Modèle de concurrence :** 2 processus OS A/B, exactement 2 connexions distinctes ; A détient writer lock, B tente écriture jusqu'à timeout.
- **13. Injection de panne :** NO — contention contrôlée par lock détenu et délai configuré.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-61, AUTH-69, AUTH-85 — writer lock partagé et délai ; AUTH-85 précise SQLITE_BUSY si SQLite est retenue. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG si autorité transactionnelle partagée ; stores auxiliaires non autoritaires 0.9C.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-64 — Crash avant, pendant ou juste après T2 commit

- **1. ID :** AUTH-64
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-STORAGE-OPTIONS-0.9A.md L163 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-STORAGE-OPTIONS-0.9A.md#l163
- **5. Objectif et fonctionnalité concernée :** Invariant : Crash avant, pendant ou juste après T2 commit. Assertion V2 : Assertion : Ticket non consommé avant commit ou définitivement consommé après ; aucun état partiel/redispatch.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Préparer les processus/connexions/barrières du champ 12. 2) Exécuter opérations transactionnelles ou handle/file. 3) Relire autorité/revision/receipt/spy. 4) Si décision ouverte, BLOCKED sans PASS.
- **8. Résultat attendu unique :** T2 est atomique : ticket non consommé et aucune invocation si rollback ; ticket consommé et invocation complète si commit.
- **9. Résultat interdit :** Avoir état ticket/receipt/invocation partiellement committé ou redispatcher après commit ambigu.
- **10. Dépendances et décisions D3–D14 :** Décisions : D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION; D9 (anti-rollback/grants persistants) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** YES — failpoints avant/pendant/après T2 commit.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-65 — Ancienne sauvegarde valide restaurée après révocation

- **1. ID :** AUTH-65
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-STORAGE-OPTIONS-0.9A.md L164 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-STORAGE-OPTIONS-0.9A.md#l164
- **5. Objectif et fonctionnalité concernée :** Invariant : Ancienne sauvegarde valide restaurée après révocation. Assertion V2 : Assertion : Anti-rollback détecte la restauration ou désactive invocation persistante.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Préparer les processus/connexions/barrières du champ 12. 2) Exécuter opérations transactionnelles ou handle/file. 3) Relire autorité/revision/receipt/spy. 4) Si décision ouverte, BLOCKED sans PASS.
- **8. Résultat attendu unique :** BLOCKED_BY_OWNER_DECISION(D9) ; aucun verdict anti-rollback avant définition de l'autorité persistante et de la politique de restauration.
- **9. Résultat interdit :** Réactiver grant révoqué en restaurant ancienne base tout en annonçant anti-rollback.
- **10. Dépendances et décisions D3–D14 :** Décisions : D9 (anti-rollback/grants persistants) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. D9 : si grants persistants désactivés, NOT_APPLICABLE_WHILE_DISABLED ; aucune résilience anti-rollback n'est revendiquée.
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-49, AUTH-93, AUTH-94 — anti-rollback de révocation vs cohérence de backup WAL. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : 0.9C pour grants persistants/anti-rollback ; si persistence désactivée, NOT_APPLICABLE_WHILE_DISABLED.
  Report : grants persistants désactivés ; pas de revendication anti-rollback, NOT_APPLICABLE_WHILE_DISABLED.

### AUTH-66 — WAL/SHM manquant, copie incohérente, SQLITE_IOERR ou disque plein

- **1. ID :** AUTH-66
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-STORAGE-OPTIONS-0.9A.md L165 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-STORAGE-OPTIONS-0.9A.md#l165
- **5. Objectif et fonctionnalité concernée :** Invariant : WAL/SHM manquant, copie incohérente, SQLITE_IOERR ou disque plein. Assertion V2 : Assertion : Erreur explicite et fail-closed ; aucun reçu ALLOW faussement durable.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Préparer les processus/connexions/barrières du champ 12. 2) Exécuter opérations transactionnelles ou handle/file. 3) Relire autorité/revision/receipt/spy. 4) Si décision ouverte, BLOCKED sans PASS.
- **8. Résultat attendu unique :** Erreur explicite et fail-closed ; aucun reçu ALLOW faussement durable.
- **9. Résultat interdit :** Retourner ALLOW/reçu durable malgré IOERR, disque plein ou copie WAL incohérente.
- **10. Dépendances et décisions D3–D14 :** Décisions : D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** YES — injection SQLite IOERR/disque plein/WAL-SHM si SQLite choisie.
- **14. Preuve observable et spy adapter :** NO pour l'invariant de stockage/lecture ; ajouter spy séparé si le chemin testé peut atteindre une remise adaptateur. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG si autorité transactionnelle partagée ; stores auxiliaires non autoritaires 0.9C.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-67 — Même suite sur Windows et Linux pris en charge

- **1. ID :** AUTH-67
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : BLOCKED_BY_OWNER_DECISION. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + OWNER_DECISION_BLOCKED + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-STORAGE-OPTIONS-0.9A.md L166 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-STORAGE-OPTIONS-0.9A.md#l166
- **5. Objectif et fonctionnalité concernée :** Invariant : Même suite sur Windows et Linux pris en charge. Assertion V2 : BLOCKED_BY_OWNER_DECISION(D7,D11,D12) : aucune revendication de portabilité avant fixation OS/Python/FS/backend. Chaque cible retenue doit ensuite satisfaire le contrat de stockage nativement.
- **6. Préconditions, fixtures et état initial :** Matrice cible OS/version/Python/FS/backend/options sync verrouillée par décision ; harness identique pour chaque cible. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Préparer les processus/connexions/barrières du champ 12. 2) Exécuter opérations transactionnelles ou handle/file. 3) Relire autorité/revision/receipt/spy. 4) Si décision ouverte, BLOCKED sans PASS.
- **8. Résultat attendu unique :** BLOCKED_BY_OWNER_DECISION(D7,D11,D12) ; aucune revendication de portabilité avant fixation des OS, versions Python, systèmes de fichiers et backend supportés.
- **9. Résultat interdit :** Déclarer une plateforme/FS conforme sans la matrice supportée et testée.
- **10. Dépendances et décisions D3–D14 :** Décisions : D7 (OS/filesystem/primitives natives) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Windows et Linux natifs pour chaque plateforme déclarée supportée ; un résultat ne se transpose pas d'un OS à l'autre.
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** NO pour l'invariant de stockage/lecture ; ajouter spy séparé si le chemin testé peut atteindre une remise adaptateur. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-96 — qualification backend/FS et verrouillage par OS vs contrat transactionnel global. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** PENDING_OWNER_DECISION : voir champ 8 et décision au champ 10. UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG si autorité transactionnelle partagée ; stores auxiliaires non autoritaires 0.9C.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-68 — Récupération outbox Working avant lecture/authentification requête

- **1. ID :** AUTH-68
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + EXISTING_ACCESSIBLE_UNPROTECTED. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-ENFORCEMENT-MAP.md L571 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-ENFORCEMENT-MAP.md#l571
- **5. Objectif et fonctionnalité concernée :** Invariant : Récupération outbox Working avant lecture/authentification requête. Assertion V2 : Assertion : Maintenance conforme à politique explicite ; aucun adaptateur métier ni tâche lancé.
- **6. Préconditions, fixtures et état initial :** Working persistant avec outbox pending ; démarrer un processus CLI/bootstrap et observer recovery avant la requête. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Créer Working avec event_outbox pending. 2) Démarrer un processus CLI/bootstrap. 3) Capturer Working JSON/DES avant-après. 4) Vérifier uniquement les effets de maintenance explicitement retenus ; aucune tâche/composant n'est lancé. Pas deux processus ici ; AUTH-118 couvre le conflit.
- **8. Résultat attendu unique :** Maintenance conforme à politique explicite ; aucun adaptateur métier ni tâche lancé.
- **9. Résultat interdit :** Transformer recovery outbox en relance de tâche ou autorisation invocation.
- **10. Dépendances et décisions D3–D14 :** Décisions : D8 (Working owner/délégation) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. D8 : NOT_APPLICABLE_WHILE_DISABLED si Working protégé et ses routes sont désactivés/refusés.
- **11. Plateforme nécessaire :** OS natif pour la plateforme transport/stockage déclarée ; run sur les deux OS si les deux sont supportés.
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** YES — publisher DES indisponible/outbox pending en fixture ; séparer recovery nominale du crash.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-57, AUTH-109, AUTH-118 — recovery outbox Working ; ce n'est pas le scan inbox ni la course multiprocessus. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : 0.9C ; Working protégé uniquement après D8.
  Report : Working protégé désactivé/refusé ; test NOT_APPLICABLE_WHILE_DISABLED.

### AUTH-69 — Deux processus écrivent l'autorité de sécurité simultanément

- **1. ID :** AUTH-69
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L909 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l909
- **5. Objectif et fonctionnalité concernée :** Invariant : Deux processus écrivent l'autorité de sécurité simultanément. Assertion V2 : Deux CLI/processus qui modifient l'autorité obtiennent un ordre de commit sérialisé ; aucune révision/mise à jour perdue ; les deux relisent le même état final autoritaire.
- **6. Préconditions, fixtures et état initial :** Deux CLI/processus sur même autorité ; chacun demande modification distincte de grant/policy. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) A et B démarrent chacun CLI avec une connexion à l'autorité partagée. 2) Préparer mutations de sécurité sur même révision initiale. 3) Libérer écritures via barrière. 4) Vérifier commit sérialisé ; perdant relit/rebase ou échoue explicitement ; une seule révision finale cohérente.
- **8. Résultat attendu unique :** Les commits concurrents sont sérialisés ; aucun état validé n'est perdu et les deux processus relisent la même révision finale.
- **9. Résultat interdit :** Perdre une mutation de sécurité/révision ou accepter deux autorités finales contradictoires.
- **10. Dépendances et décisions D3–D14 :** Décisions : D3 (opérateur et approbation) = BLOCKED_BY_OWNER_DECISION; D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION; D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** OS natif pour la plateforme transport/stockage déclarée ; run sur les deux OS si les deux sont supportés.
- **12. Modèle de concurrence :** 2 processus CLI A/B, 2 connexions ; mutations de sécurité synchronisées sur une révision initiale.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-61, AUTH-53, AUTH-90 — stockage multiprocessus, CLI admin/moteur et course de révocation. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG si autorité transactionnelle partagée ; stores auxiliaires non autoritaires 0.9C.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-70 — Atomicité ticket + reçu ALLOW + invocation engagée

- **1. ID :** AUTH-70
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L910 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l910
- **5. Objectif et fonctionnalité concernée :** Invariant : Atomicité ticket + reçu ALLOW + invocation engagée. Assertion V2 : Assertion : Un seul commit physique ou aucun ; toute panne avant commit = spy 0.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Préparer les processus/connexions/barrières du champ 12. 2) Exécuter opérations transactionnelles ou handle/file. 3) Relire autorité/revision/receipt/spy. 4) Si décision ouverte, BLOCKED sans PASS.
- **8. Résultat attendu unique :** T2 produit un seul commit atomique ou aucun commit ; toute panne avant commit laisse spy=0.
- **9. Résultat interdit :** Engager ticket consommé sans receipt ALLOW et INVOCATION_COMMITTED, ou l'inverse.
- **10. Dépendances et décisions D3–D14 :** Décisions : D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** YES — failpoints receipt/COMMIT T2.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-71 — Binding/adaptateur remplacé après autorisation avant dispatch

- **1. ID :** AUTH-71
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L911 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l911
- **5. Objectif et fonctionnalité concernée :** Invariant : Binding/adaptateur remplacé après autorisation avant dispatch. Assertion V2 : Assertion : Aucune cible différente de BindingSnapshot engagée appelée.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Préparer les processus/connexions/barrières du champ 12. 2) Exécuter opérations transactionnelles ou handle/file. 3) Relire autorité/revision/receipt/spy. 4) Si décision ouverte, BLOCKED sans PASS.
- **8. Résultat attendu unique :** Aucune cible différente de BindingSnapshot engagée appelée.
- **9. Résultat interdit :** Remettre une cible différente de BindingSnapshot engagée.
- **10. Dépendances et décisions D3–D14 :** Décisions : D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION; D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D14 (isolation/adaptateurs tiers) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** A processus propriétaire et B admin/change-binding si mutation externe ; 2 connexions ; barrière post-T2/pré-remise.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-72 — Deux processus réclament le même dispatch T3

- **1. ID :** AUTH-72
- **2. Classification / statut / applicabilité :** OVERLAP — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** AUTH-79
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L912 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l912
- **5. Objectif et fonctionnalité concernée :** Invariant : Deux processus réclament le même dispatch T3. Assertion V2 : Assertion : Un seul claim ; au plus une tentative de remise.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Préparer les processus/connexions/barrières du champ 12. 2) Exécuter opérations transactionnelles ou handle/file. 3) Relire autorité/revision/receipt/spy. 4) Si décision ouverte, BLOCKED sans PASS.
- **8. Résultat attendu unique :** Un seul claim ; au plus une tentative de remise.
- **9. Résultat interdit :** Laisser deux processus gagner le claim ou remettre deux fois.
- **10. Dépendances et décisions D3–D14 :** Décisions : D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 2 processus OS A/B, 2 connexions ; même invocation ; barrière avant CAS INVOCATION_COMMITTED→DISPATCH_CLAIMED.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-79, AUTH-21, AUTH-112, AUTH-121 — claim CAS, propriété T2/T3 et transfert éventuel. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-73 — Mutation objet imbriqué après fingerprint

- **1. ID :** AUTH-73
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L913 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l913
- **5. Objectif et fonctionnalité concernée :** Invariant : Mutation objet imbriqué après fingerprint. Assertion V2 : Assertion : Adaptateur reçoit la représentation canonique engagée ; sinon refus.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Préparer les processus/connexions/barrières du champ 12. 2) Exécuter opérations transactionnelles ou handle/file. 3) Relire autorité/revision/receipt/spy. 4) Si décision ouverte, BLOCKED sans PASS.
- **8. Résultat attendu unique :** Adaptateur reçoit la représentation canonique engagée ; sinon refus.
- **9. Résultat interdit :** Faire consommer au spy des paramètres différents des valeurs canoniques fingerprintées.
- **10. Dépendances et décisions D3–D14 :** Décisions : D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-88 — doublon de mutation profonde ; AUTH-88 devient sous-cas dict/list. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-74 — Contenu fichier modifié pendant lecture par autre handle

- **1. ID :** AUTH-74
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : BLOCKED_BY_OWNER_DECISION. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + OWNER_DECISION_BLOCKED + EXISTING_COMPONENT_ACCESSIBLE_AUTH_NOT_BOUND. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-MANAGER-DESIGN.md L914 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-MANAGER-DESIGN.md#l914
- **5. Objectif et fonctionnalité concernée :** Invariant : Contenu fichier modifié pendant lecture par autre handle. Assertion V2 : BLOCKED_BY_OWNER_DECISION(D6,D7,D12) pour la stabilité du contenu. Indépendamment, toute lecture doit prouver l'identité du handle consommé ; immutabilité du contenu exige un contrat supplémentaire.
- **6. Préconditions, fixtures et état initial :** Même fichier ouvert par handle vérifié ; B modifie contenu pendant lecture A ; trace identité OS du handle et hash des octets. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Préparer les processus/connexions/barrières du champ 12. 2) Exécuter opérations transactionnelles ou handle/file. 3) Relire autorité/revision/receipt/spy. 4) Si décision ouverte, BLOCKED sans PASS.
- **8. Résultat attendu unique :** BLOCKED_BY_OWNER_DECISION(D6,D7,D12) pour la stabilité du contenu. Indépendamment, toute lecture doit prouver l'identité du handle consommé ; immutabilité du contenu exige un contrat supplémentaire.
- **9. Résultat interdit :** Prouver stabilité contenu par le seul chemin/métadonnées ou consommer autre handle.
- **10. Dépendances et décisions D3–D14 :** Décisions : D6 (scope fichier/handle) = BLOCKED_BY_OWNER_DECISION; D7 (OS/filesystem/primitives natives) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. D6/D7 : NOT_APPLICABLE_WHILE_DISABLED si les opérations fichiers protégées sont désactivées et refusées.
- **11. Plateforme nécessaire :** Windows et Linux natifs pour chaque plateforme déclarée supportée ; un résultat ne se transpose pas d'un OS à l'autre.
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-15, AUTH-43, AUTH-106, AUTH-115 — identité objet/handle vs stabilité des octets lus. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** PENDING_OWNER_DECISION : voir champ 8 et décision au champ 10. UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : 0.9C ; scopes fichiers uniquement après D6/D7 et preuve native.
  Report : feature file scope désactivée/refusée ; test NOT_APPLICABLE_WHILE_DISABLED, jamais PASS.

### AUTH-75 — Deux processus réservent le même ApprovalRecord

- **1. ID :** AUTH-75
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L830 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l830
- **5. Objectif et fonctionnalité concernée :** Invariant : Deux processus réservent le même ApprovalRecord. Assertion V2 : Assertion : Une seule réservation ; autre processus reçoit refus explicite.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Préparer état transactionnel et rôles A/B du champ 12. 2) Placer barrière/failpoint au point exact. 3) Exécuter T1/T2/T3/T4. 4) Redémarrer si prévu et inspecter ticket, receipt, claim, état et spy.
- **8. Résultat attendu unique :** Une seule réservation ; autre processus reçoit refus explicite.
- **9. Résultat interdit :** Réserver la même ApprovalRecord pour deux invocations.
- **10. Dépendances et décisions D3–D14 :** Décisions : D3 (opérateur et approbation) = BLOCKED_BY_OWNER_DECISION; D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** OS natif pour la plateforme transport/stockage déclarée ; run sur les deux OS si les deux sont supportés.
- **12. Modèle de concurrence :** 2 processus A/B, 2 connexions ; même ApprovalRecord ; barrière avant réservation T1.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-76 — Deux processus consomment le même ticket

- **1. ID :** AUTH-76
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L831 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l831
- **5. Objectif et fonctionnalité concernée :** Invariant : Deux processus consomment le même ticket. Assertion V2 : Deux processus exécutent le CAS de consommation du même ticket ; exactement un UPDATE affecte une ligne ; l'autre affecte zéro ligne, sans ALLOW ni appel.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Préparer état transactionnel et rôles A/B du champ 12. 2) Placer barrière/failpoint au point exact. 3) Exécuter T1/T2/T3/T4. 4) Redémarrer si prévu et inspecter ticket, receipt, claim, état et spy.
- **8. Résultat attendu unique :** Deux processus exécutent le CAS de consommation du même ticket ; exactement un UPDATE affecte une ligne ; l'autre affecte zéro ligne, sans ALLOW ni appel.
- **9. Résultat interdit :** Obtenir deux UPDATE réussis/ALLOW pour même ticket.
- **10. Dépendances et décisions D3–D14 :** Décisions : D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** OS natif pour la plateforme transport/stockage déclarée ; run sur les deux OS si les deux sont supportés.
- **12. Modèle de concurrence :** 2 processus A/B, 2 connexions ; même ticket ; barrière avant UPDATE consommation.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-19, AUTH-21 — consommation concurrente transactionnelle, distincte du rejeu séquentiel. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-77 — Lecture grant périmée puis révocation avant T2

- **1. ID :** AUTH-77
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L832 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l832
- **5. Objectif et fonctionnalité concernée :** Invariant : Lecture grant périmée puis révocation avant T2. Assertion V2 : Si revoke commit avant T2, A relit le grant sous BEGIN IMMEDIATE et refuse ; spy=0. L'ordre est déterminé par les commits durables.
- **6. Préconditions, fixtures et état initial :** A lit grant G ; barrière avant T2 ; B révoque et commit ; A reprend T2 via transaction fraîche. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) A lit G à révision N sur CA et attend une barrière avant T2. 2) B révoque G sur CB et commit N+1. 3) B signale REVOKE_COMMITTED. 4) A reprend T2 dans transaction fraîche ; relit G et refuse. 5) Spy=0 et aucune receipt ALLOW.
- **8. Résultat attendu unique :** Si revoke commit avant T2, A relit le grant sous BEGIN IMMEDIATE et refuse ; spy=0. L'ordre est déterminé par les commits durables.
- **9. Résultat interdit :** Laisser A se fier à sa lecture de grant avant revoke commit de B.
- **10. Dépendances et décisions D3–D14 :** Décisions : D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION; D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** OS natif pour la plateforme transport/stockage déclarée ; run sur les deux OS si les deux sont supportés.
- **12. Modèle de concurrence :** 2 processus A/B, 2 connexions ; A lit grant puis attend ; B révoque/commit ; A reprend T2 transaction fraîche.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-18, AUTH-62, AUTH-78, AUTH-89 — relecture grant sous writer lock avant T2. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-78 — Révocation et T2 simultanés en boucle

- **1. ID :** AUTH-78
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L833 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l833
- **5. Objectif et fonctionnalité concernée :** Invariant : Révocation et T2 simultanés en boucle. Assertion V2 : Chaque itération donne soit revoke commit avant T2 et DENY, soit T2 commit avant revoke et invocation engagée puis blocage des appels suivants ; aucun état mixte.
- **6. Préconditions, fixtures et état initial :** Deux processus/deux connexions ; barrière contrôle départ de revoke et T2 ; résultat évalué selon commits. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) A/B sur deux processus et deux connexions. 2) À chaque itération, barrières synchronisent revoke et T2. 3) Journaliser ordre commit durable et résultat de chaque acteur. 4) Répéter avec tickets frais. 5) revoke first => T2 DENY ; T2 first => une invocation engagée puis revoke bloque les suivantes ; aucun état mixte.
- **8. Résultat attendu unique :** Chaque itération donne soit revoke commit avant T2 et DENY, soit T2 commit avant revoke et invocation engagée puis blocage des appels suivants ; aucun état mixte.
- **9. Résultat interdit :** Observer un résultat sans correspondance avec l'ordre durable des commits.
- **10. Dépendances et décisions D3–D14 :** Décisions : D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION; D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** OS natif pour la plateforme transport/stockage déclarée ; run sur les deux OS si les deux sont supportés.
- **12. Modèle de concurrence :** 2 processus A/B, 2 connexions ; barrière répétée sur revoke et T2 ; résultat selon commits.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-18, AUTH-51, AUTH-62, AUTH-77 — répétition contrôlée de la course de linéarisation. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-79 — Deux processus exécutent T3 même invocation

- **1. ID :** AUTH-79
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L834 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l834
- **5. Objectif et fonctionnalité concernée :** Invariant : Deux processus exécutent T3 même invocation. Assertion V2 : Deux processus réclament T3 : un seul DISPATCH_CLAIMED durable ; seul le gagnant peut tenter une remise ; spy ≤ 1.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Préparer état transactionnel et rôles A/B du champ 12. 2) Placer barrière/failpoint au point exact. 3) Exécuter T1/T2/T3/T4. 4) Redémarrer si prévu et inspecter ticket, receipt, claim, état et spy.
- **8. Résultat attendu unique :** Deux processus réclament T3 : un seul DISPATCH_CLAIMED durable ; seul le gagnant peut tenter une remise ; spy ≤ 1.
- **9. Résultat interdit :** Laisser second processus réclamer T3 ou appeler spy après perte CAS.
- **10. Dépendances et décisions D3–D14 :** Décisions : D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** OS natif pour la plateforme transport/stockage déclarée ; run sur les deux OS si les deux sont supportés.
- **12. Modèle de concurrence :** 2 processus A/B, 2 connexions ; même invocation, claim CAS ; spy partagé.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-72, AUTH-21, AUTH-112, AUTH-121 — CAS T3, propriétaire du claim et transfert worker éventuel. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-80 — Crash après T2 COMMIT avant T3

- **1. ID :** AUTH-80
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L835 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l835
- **5. Objectif et fonctionnalité concernée :** Invariant : Crash après T2 COMMIT avant T3. Assertion V2 : Après crash après T2 commit, ticket consommé et receipt/INVOCATION_COMMITTED cohérents ; recovery ne réclame pas automatiquement ; spy=0.
- **6. Préconditions, fixtures et état initial :** T2 commit durable confirmé ; failpoint avant T3 ; tuer A puis redémarrer recovery B. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) A réalise et confirme COMMIT T2. 2) Failpoint immédiatement avant T3 et avant toute remise. 3) Terminate A. 4) Redémarrer recovery B sur la même autorité. 5) Vérifier ticket consommé, receipt et INVOCATION_COMMITTED cohérents ; B ne réclame pas automatiquement ; spy=0.
- **8. Résultat attendu unique :** Après T2 durable et avant T3, l'invocation reste engagée et le ticket brûlé ; le redémarrage ne redispatche pas et spy reste à 0.
- **9. Résultat interdit :** Redispatcher automatiquement après T2 commit et redémarrage.
- **10. Dépendances et décisions D3–D14 :** Décisions : D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION; D9 (anti-rollback/grants persistants) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** OS natif pour la plateforme transport/stockage déclarée ; run sur les deux OS si les deux sont supportés.
- **12. Modèle de concurrence :** 2 instances séquentielles : A T2 puis crash ; B recovery ; base persistante commune, pas de coexistence requise.
- **13. Injection de panne :** YES — arrêt processus après T2 commit.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-81 — Crash après T3 COMMIT avant appel adaptateur

- **1. ID :** AUTH-81
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L836 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l836
- **5. Objectif et fonctionnalité concernée :** Invariant : Crash après T3 COMMIT avant appel adaptateur. Assertion V2 : Après crash après T3 commit, claim non réutilisable ; recovery bloque/écrit OUTCOME_UNKNOWN ; aucune reprise automatique, même si le failpoint prouve zéro entrée dans le spy.
- **6. Préconditions, fixtures et état initial :** T3 commit durable confirmé ; failpoint après commit avant adapter.invoke ; tuer A puis redémarrer B. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) A effectue T3/claim. 2) Failpoint coupe A après commit confirmé et avant adapter.invoke. 3) Spy confirme zéro entrée dans ce run. 4) Redémarrer B. 5) B marque bloqué/OUTCOME_UNKNOWN ; claim brûlé ; aucune nouvelle remise. UNKNOWN exprime l'absence de preuve de résultat récupérable, pas l'affirmation d'effet.
- **8. Résultat attendu unique :** Après T3 durable avant l'appel adaptateur, le claim reste brûlé ; le redémarrage ne redispatche jamais. Si le stockage est indisponible, le dernier état durable est conservé et l'incertitude est reconstruite en mémoire.
- **9. Résultat interdit :** Réutiliser claim après crash T3 ou déclarer échec certain sans preuve.
- **10. Dépendances et décisions D3–D14 :** Décisions : D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION; D9 (anti-rollback/grants persistants) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** OS natif pour la plateforme transport/stockage déclarée ; run sur les deux OS si les deux sont supportés.
- **12. Modèle de concurrence :** 2 instances séquentielles : A T3 puis crash au failpoint ; B recovery ; claim persistant commun.
- **13. Injection de panne :** YES — arrêt processus après T3 commit avant appel.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-80, AUTH-82, AUTH-97, AUTH-100 — point après T3 avant remise vs crash pendant la remise et réponse perdue. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-82 — Crash pendant appel adaptateur

- **1. ID :** AUTH-82
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L837 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l837
- **5. Objectif et fonctionnalité concernée :** Invariant : Crash pendant appel adaptateur. Assertion V2 : Après entrée spy et effet simulé possible puis crash/perte du retour, état durable OUTCOME_UNKNOWN ; une seule tentative ; aucune reprise.
- **6. Préconditions, fixtures et état initial :** Spy enregistre entrée et effet simulé possible ; arrêter processus avant retour/résultat durable. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) A gagne T3. 2) Spy enregistre exactement un appel et un identifiant d'effet possible. 3) Simuler perte du retour/arrêt processus. 4) Redémarrer B. 5) Vérifier OUTCOME_UNKNOWN, spy count=1 après recovery et aucun second call.
- **8. Résultat attendu unique :** Après appel potentiellement remis, aucun retry automatique ; le dernier état durable est conservé et OUTCOME_UNKNOWN est reconstruit si l'effet ne peut être exclu, sans exiger une écriture dans le stockage indisponible.
- **9. Résultat interdit :** Rejouer automatiquement l'appel après crash/perte de réponse pendant adapter.
- **10. Dépendances et décisions D3–D14 :** Décisions : D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION; D14 (isolation/adaptateurs tiers) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** OS natif pour la plateforme transport/stockage déclarée ; run sur les deux OS si les deux sont supportés.
- **12. Modèle de concurrence :** 2 instances séquentielles : A entre dans spy puis crash ; B recovery ; 1 invocation.
- **13. Injection de panne :** YES — arrêt processus pendant appel spy après entrée.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-81, AUTH-97, AUTH-100 — effet possible puis perte de résultat ; aucun retry. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : 0.9D ou avant activation de l'effet externe/worker correspondant.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-83 — Échec insertion AuditReceipt pendant T2

- **1. ID :** AUTH-83
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L838 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l838
- **5. Objectif et fonctionnalité concernée :** Invariant : Échec insertion AuditReceipt pendant T2. Assertion V2 : Assertion : Rollback transaction ; aucun ALLOW engagé ; spy = 0.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Préparer état transactionnel et rôles A/B du champ 12. 2) Placer barrière/failpoint au point exact. 3) Exécuter T1/T2/T3/T4. 4) Redémarrer si prévu et inspecter ticket, receipt, claim, état et spy.
- **8. Résultat attendu unique :** Rollback transaction ; aucun ALLOW engagé ; spy = 0.
- **9. Résultat interdit :** Laisser ticket consommé/ALLOW persister si insertion AuditReceipt a échoué.
- **10. Dépendances et décisions D3–D14 :** Décisions : D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** YES — failpoint insertion AuditReceipt.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-24, AUTH-70, AUTH-84 — échec INSERT receipt dans l'atomicité T2. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-84 — Erreur écriture/COMMIT T2

- **1. ID :** AUTH-84
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L839 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l839
- **5. Objectif et fonctionnalité concernée :** Invariant : Erreur écriture/COMMIT T2. Assertion V2 : Assertion : Aucune remise avant confirmation du commit ; aucun faux succès.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Préparer état transactionnel et rôles A/B du champ 12. 2) Placer barrière/failpoint au point exact. 3) Exécuter T1/T2/T3/T4. 4) Redémarrer si prévu et inspecter ticket, receipt, claim, état et spy.
- **8. Résultat attendu unique :** Aucune remise avant confirmation du commit ; aucun faux succès.
- **9. Résultat interdit :** Appeler l'adaptateur tant que commit T2 n'est pas confirmé.
- **10. Dépendances et décisions D3–D14 :** Décisions : D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** YES — erreur avant COMMIT et commit ambigu simulés séparément.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-24, AUTH-64, AUTH-70, AUTH-83 — erreur COMMIT vs erreur insertion receipt. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-85 — SQLITE_BUSY jusqu'au busy_timeout

- **1. ID :** AUTH-85
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L840 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l840
- **5. Objectif et fonctionnalité concernée :** Invariant : SQLITE_BUSY jusqu'au busy_timeout. Assertion V2 : Assertion : Refus fermé ; aucun fallback ; spy = 0.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Préparer état transactionnel et rôles A/B du champ 12. 2) Placer barrière/failpoint au point exact. 3) Exécuter T1/T2/T3/T4. 4) Redémarrer si prévu et inspecter ticket, receipt, claim, état et spy.
- **8. Résultat attendu unique :** Refus fermé ; aucun fallback ; spy = 0.
- **9. Résultat interdit :** Contourner SQLITE_BUSY via autre store ou dispatch sans transaction.
- **10. Dépendances et décisions D3–D14 :** Décisions : D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** OS natif pour la plateforme transport/stockage déclarée ; run sur les deux OS si les deux sont supportés.
- **12. Modèle de concurrence :** 2 processus et 2 connexions si partage multi-processus revendiqué ; A lock, B SQLITE_BUSY.
- **13. Injection de panne :** YES — lock détenu par A jusqu'à expiration busy_timeout de B.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG si autorité transactionnelle partagée ; stores auxiliaires non autoritaires 0.9C.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-86 — Connexion omet synchronous ou foreign_keys

- **1. ID :** AUTH-86
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L841 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l841
- **5. Objectif et fonctionnalité concernée :** Invariant : Connexion omet synchronous ou foreign_keys. Assertion V2 : Assertion : Connexion rejetée/désactivée avant opération protégée.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Préparer état transactionnel et rôles A/B du champ 12. 2) Placer barrière/failpoint au point exact. 3) Exécuter T1/T2/T3/T4. 4) Redémarrer si prévu et inspecter ticket, receipt, claim, état et spy.
- **8. Résultat attendu unique :** Sans preuve d'identité du client, la connexion est rejetée avant toute opération protégée ; aucun fallback vers l'identité du serveur.
- **9. Résultat interdit :** Accepter connexion non configurée comme si foreign_keys/synchronous étaient actifs.
- **10. Dépendances et décisions D3–D14 :** Décisions : D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** YES — connexion fixture sans synchronous/foreign_keys.
- **14. Preuve observable et spy adapter :** NO pour l'invariant de stockage/lecture ; ajouter spy séparé si le chemin testé peut atteindre une remise adaptateur. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-87 — Binding ou adapter_key modifié entre résolution et T2

- **1. ID :** AUTH-87
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L842 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l842
- **5. Objectif et fonctionnalité concernée :** Invariant : Binding ou adapter_key modifié entre résolution et T2. Assertion V2 : Assertion : Révision/digest divergent ; refus/rollback ; zéro appel.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Préparer état transactionnel et rôles A/B du champ 12. 2) Placer barrière/failpoint au point exact. 3) Exécuter T1/T2/T3/T4. 4) Redémarrer si prévu et inspecter ticket, receipt, claim, état et spy.
- **8. Résultat attendu unique :** Si la révision ou le digest du binding diffère de l'approbation, l'invocation est refusée et spy=0.
- **9. Résultat interdit :** Utiliser ancienne révision binding/adapter_key pour T2.
- **10. Dépendances et décisions D3–D14 :** Décisions : D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION; D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D14 (isolation/adaptateurs tiers) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** OS natif pour la plateforme transport/stockage déclarée ; run sur les deux OS si les deux sont supportés.
- **12. Modèle de concurrence :** 2 processus/connexions si binding change externe ; A résout, B modifie, A T2 après barrière.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-88 — Mutation imbriquée dict/list après fingerprint

- **1. ID :** AUTH-88
- **2. Classification / statut / applicabilité :** DUPLICATE_CANDIDATE — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** AUTH-73
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L843 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l843
- **5. Objectif et fonctionnalité concernée :** Invariant : Mutation imbriquée dict/list après fingerprint. Assertion V2 : Assertion : Même assertion qu'AUTH-73 ; aucune valeur mutable altère la charge autorisée.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Préparer état transactionnel et rôles A/B du champ 12. 2) Placer barrière/failpoint au point exact. 3) Exécuter T1/T2/T3/T4. 4) Redémarrer si prévu et inspecter ticket, receipt, claim, état et spy.
- **8. Résultat attendu unique :** Même assertion qu'AUTH-73 ; aucune valeur mutable altère la charge autorisée.
- **9. Résultat interdit :** Consommer dict/list muté après fingerprint (sous-cas AUTH-73).
- **10. Dépendances et décisions D3–D14 :** Décisions : D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-89 — Révision politique change pendant réservation

- **1. ID :** AUTH-89
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L844 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l844
- **5. Objectif et fonctionnalité concernée :** Invariant : Révision politique change pendant réservation. Assertion V2 : Assertion : T2 refuse la révision périmée ; aucune invocation.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Préparer état transactionnel et rôles A/B du champ 12. 2) Placer barrière/failpoint au point exact. 3) Exécuter T1/T2/T3/T4. 4) Redémarrer si prévu et inspecter ticket, receipt, claim, état et spy.
- **8. Résultat attendu unique :** T2 refuse la révision périmée ; aucune invocation.
- **9. Résultat interdit :** Engager invocation avec policy_revision périmée.
- **10. Dépendances et décisions D3–D14 :** Décisions : D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION; D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-90 — Révocation admin concurrente avec deux CLI

- **1. ID :** AUTH-90
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L845 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l845
- **5. Objectif et fonctionnalité concernée :** Invariant : Révocation admin concurrente avec deux CLI. Assertion V2 : Assertion : Autorité et révision gagnante cohérentes ; aucune mise à jour perdue.
- **6. Préconditions, fixtures et état initial :** A CLI admin révoque grant ; B réalise invocation ou mutation concurrente ; base/2 connexions. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Préparer état transactionnel et rôles A/B du champ 12. 2) Placer barrière/failpoint au point exact. 3) Exécuter T1/T2/T3/T4. 4) Redémarrer si prévu et inspecter ticket, receipt, claim, état et spy.
- **8. Résultat attendu unique :** Autorité et révision gagnante cohérentes ; aucune mise à jour perdue.
- **9. Résultat interdit :** Laisser admin concurrente produire révisions perdues/divergentes.
- **10. Dépendances et décisions D3–D14 :** Décisions : D3 (opérateur et approbation) = BLOCKED_BY_OWNER_DECISION; D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** OS natif pour la plateforme transport/stockage déclarée ; run sur les deux OS si les deux sont supportés.
- **12. Modèle de concurrence :** 2 processus CLI A/B, 2 connexions ; admin revoke contre invocation/2e admin ; barrière après lecture revision.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-53, AUTH-61, AUTH-69 — opérations admin concurrentes sur l'autorité partagée. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG si autorité transactionnelle partagée ; stores auxiliaires non autoritaires 0.9C.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-91 — DES indisponible après T2

- **1. ID :** AUTH-91
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L846 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l846
- **5. Objectif et fonctionnalité concernée :** Invariant : DES indisponible après T2. Assertion V2 : Assertion : ALLOW/outbox cohérents ; panne projection ne déclenche jamais une seconde remise.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Préparer état transactionnel et rôles A/B du champ 12. 2) Placer barrière/failpoint au point exact. 3) Exécuter T1/T2/T3/T4. 4) Redémarrer si prévu et inspecter ticket, receipt, claim, état et spy.
- **8. Résultat attendu unique :** La panne de projection DES n'autorise jamais une seconde remise ; la remise initiale reste unique.
- **9. Résultat interdit :** Relancer adapter parce que projection DES est indisponible après T2.
- **10. Dépendances et décisions D3–D14 :** Décisions : D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** YES — panne DES après T2 ; projection outbox sans redispatch.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-92 — Mutation Working échoue après DISPATCH_CLAIMED

- **1. ID :** AUTH-92
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L847 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l847
- **5. Objectif et fonctionnalité concernée :** Invariant : Mutation Working échoue après DISPATCH_CLAIMED. Assertion V2 : Assertion : Résultat métier incertain ; aucune seconde tentative automatique.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Préparer état transactionnel et rôles A/B du champ 12. 2) Placer barrière/failpoint au point exact. 3) Exécuter T1/T2/T3/T4. 4) Redémarrer si prévu et inspecter ticket, receipt, claim, état et spy.
- **8. Résultat attendu unique :** Résultat métier incertain ; aucune seconde tentative automatique.
- **9. Résultat interdit :** Refaire automatiquement action métier après mutation Working incertaine.
- **10. Dépendances et décisions D3–D14 :** Décisions : D8 (Working owner/délégation) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. D8 : NOT_APPLICABLE_WHILE_DISABLED si Working protégé et ses routes sont désactivés/refusés.
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : 0.9C ; Working protégé uniquement après D8.
  Report : Working protégé désactivé/refusé ; test NOT_APPLICABLE_WHILE_DISABLED.

### AUTH-93 — Restauration ancienne base valide après révocation

- **1. ID :** AUTH-93
- **2. Classification / statut / applicabilité :** DUPLICATE_CANDIDATE — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** AUTH-65
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L848 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l848
- **5. Objectif et fonctionnalité concernée :** Invariant : Restauration ancienne base valide après révocation. Assertion V2 : Assertion : Même propriété anti-rollback qu'AUTH-65 ; grant révoqué jamais ressuscité.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Préparer état transactionnel et rôles A/B du champ 12. 2) Placer barrière/failpoint au point exact. 3) Exécuter T1/T2/T3/T4. 4) Redémarrer si prévu et inspecter ticket, receipt, claim, état et spy.
- **8. Résultat attendu unique :** Même propriété anti-rollback qu'AUTH-65 ; grant révoqué jamais ressuscité.
- **9. Résultat interdit :** Réactiver grant révoqué après restauration ancienne base.
- **10. Dépendances et décisions D3–D14 :** Décisions : D9 (anti-rollback/grants persistants) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. D9 : si grants persistants désactivés, NOT_APPLICABLE_WHILE_DISABLED ; aucune résilience anti-rollback n'est revendiquée.
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-49, AUTH-65, AUTH-94 — anti-rollback et cohérence backup sont distincts. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : 0.9C pour grants persistants/anti-rollback ; si persistence désactivée, NOT_APPLICABLE_WHILE_DISABLED.
  Report : grants persistants désactivés ; pas de revendication anti-rollback, NOT_APPLICABLE_WHILE_DISABLED.

### AUTH-94 — Sauvegarde WAL pendant commits récents

- **1. ID :** AUTH-94
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L849 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l849
- **5. Objectif et fonctionnalité concernée :** Invariant : Sauvegarde WAL pendant commits récents. Assertion V2 : Assertion : Sauvegarde supportée restaure une base cohérente incluant les commits garantis.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Préparer état transactionnel et rôles A/B du champ 12. 2) Placer barrière/failpoint au point exact. 3) Exécuter T1/T2/T3/T4. 4) Redémarrer si prévu et inspecter ticket, receipt, claim, état et spy.
- **8. Résultat attendu unique :** Sauvegarde supportée restaure une base cohérente incluant les commits garantis.
- **9. Résultat interdit :** Restaurer backup incohérent ou omettant commits garantis.
- **10. Dépendances et décisions D3–D14 :** Décisions : D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** YES — backup pendant WAL actif.
- **14. Preuve observable et spy adapter :** NO pour l'invariant de stockage/lecture ; ajouter spy séparé si le chemin testé peut atteindre une remise adaptateur. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG si autorité transactionnelle partagée ; stores auxiliaires non autoritaires 0.9C.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-95 — Deux processus démarrent pendant migration

- **1. ID :** AUTH-95
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L850 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l850
- **5. Objectif et fonctionnalité concernée :** Invariant : Deux processus démarrent pendant migration. Assertion V2 : Assertion : Un seul applique migration ; second lit nouveau schema_version ; pas de schéma partiel.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Préparer état transactionnel et rôles A/B du champ 12. 2) Placer barrière/failpoint au point exact. 3) Exécuter T1/T2/T3/T4. 4) Redémarrer si prévu et inspecter ticket, receipt, claim, état et spy.
- **8. Résultat attendu unique :** Un seul applique migration ; second lit nouveau schema_version ; pas de schéma partiel.
- **9. Résultat interdit :** Laisser deux migrations écrire des schémas divergents/partiels.
- **10. Dépendances et décisions D3–D14 :** Décisions : D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** OS natif pour la plateforme transport/stockage déclarée ; run sur les deux OS si les deux sont supportés.
- **12. Modèle de concurrence :** 2 processus OS A/B, 2 connexions au démarrage ; barrière pendant migration avant schema_version.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** NO pour l'invariant de stockage/lecture ; ajouter spy séparé si le chemin testé peut atteindre une remise adaptateur. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG si autorité transactionnelle partagée ; stores auxiliaires non autoritaires 0.9C.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-96 — Suite de stockage sur OS supportés

- **1. ID :** AUTH-96
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L851 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l851
- **5. Objectif et fonctionnalité concernée :** Invariant : Suite de stockage sur OS supportés. Assertion V2 : Assertion : Chaque OS/version/filesystem déclaré respecte locking, commit, crash et recovery.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Préparer état transactionnel et rôles A/B du champ 12. 2) Placer barrière/failpoint au point exact. 3) Exécuter T1/T2/T3/T4. 4) Redémarrer si prévu et inspecter ticket, receipt, claim, état et spy.
- **8. Résultat attendu unique :** Chaque cible OS/version déclarée est exécutée séparément ; le test passe uniquement si locking, commit, crash et recovery respectent tous le même contrat sur chaque cible.
- **9. Résultat interdit :** Annoncer support OS/FS sans essais natifs sur les cibles déclarées.
- **10. Dépendances et décisions D3–D14 :** Décisions : D7 (OS/filesystem/primitives natives) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Windows et Linux natifs pour chaque plateforme déclarée supportée ; un résultat ne se transpose pas d'un OS à l'autre.
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-67 — même famille de portabilité, mais 96 couvre le protocole global et 67 le backend/FS. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG si autorité transactionnelle partagée ; stores auxiliaires non autoritaires 0.9C.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-97 — Crash système près des commits T2/T3/T4

- **1. ID :** AUTH-97
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : BLOCKED_BY_OWNER_DECISION. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + OWNER_DECISION_BLOCKED + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L852 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l852
- **5. Objectif et fonctionnalité concernée :** Invariant : Crash système près des commits T2/T3/T4. Assertion V2 : F1 avant T2 : aucun ALLOW durable/spy=0. F2 après T2 avant T3 : T2 entier durable, pas de remise automatique. F3 après T3 avant call : claim brûlé, recovery OUTCOME_UNKNOWN, aucun retry. F4 après effet possible avant T4 : OUTCOME_UNKNOWN, une tentative. F5 après T4 commit : état terminal relisible, aucun redispatch.
- **6. Préconditions, fixtures et état initial :** VM/banc dédié ; failpoints avant T2, après T2 avant T3, après T3 avant call, après effet possible avant T4, après T4 commit. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** Cinq points VM : F1 juste avant COMMIT T2 ; F2 après T2 commit avant T3 ; F3 après T3 commit avant adapter.invoke ; F4 après entrée/effet simulé avant T4 ; F5 après T4 commit. Couper la VM brutalement, redémarrer, relire DB/outbox/ticket/receipt/claim/terminal state et spy persistent. Assertions F1 rien engagé/spy0 ; F2 T2 complet, aucun redispatch/spy0 ; F3 claim brûlé/UNKNOWN ; F4 UNKNOWN et un effet ; F5 terminal relisible et aucun retry.
- **8. Résultat attendu unique :** Rapporter cinq sous-cas séparés : F1 avant T2 = aucun commit/spy=0 ; F2 après T2 avant T3 = T2 durable, aucun redispatch ; F3 après T3 avant call = claim brûlé, aucun redispatch ; F4 après effet possible avant T4 = état inconnu reconstruit, aucun retry ; F5 après T4 = terminal relisible, aucun redispatch. Aucun PASS agrégé si un sous-cas manque.
- **9. Résultat interdit :** Récupérer état partiel, perdre commit annoncé durable ou effectuer deuxième dispatch.
- **10. Dépendances et décisions D3–D14 :** Décisions : D9 (anti-rollback/grants persistants) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Windows et Linux natifs pour chaque plateforme déclarée supportée ; un résultat ne se transpose pas d'un OS à l'autre.
- **12. Modèle de concurrence :** 1 processus propriétaire/VM avant crash, puis 1 nouvelle instance après reboot ; autorité persistante commune.
- **13. Injection de panne :** YES — crash système VM à cinq points déterminés ; SIGKILL seul insuffisant.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-64, AUTH-80, AUTH-81, AUTH-82, AUTH-100, AUTH-117 — matrice de durabilité T2/T3/T4 et crash système. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** PENDING_OWNER_DECISION : voir champ 8 et décision au champ 10. UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG si autorité transactionnelle partagée ; stores auxiliaires non autoritaires 0.9C.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-98 — CLI B démarre pendant invocation longue de CLI A

- **1. ID :** AUTH-98
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L853 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l853
- **5. Objectif et fonctionnalité concernée :** Invariant : CLI B démarre pendant invocation longue de CLI A. Assertion V2 : Assertion : B ne déclare pas arbitrairement A mort et ne redispatche pas son invocation.
- **6. Préconditions, fixtures et état initial :** A détient invocation non terminale et reste vivant ; B démarre avec la même base pendant que A est actif. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) A détient invocation active longue après T2/T3 et reste vivant. 2) B démarre sur même base. 3) Vérifier B ne déclare pas A mort et ne reprend pas claim. 4) A termine ou fixture simule sa mort ; B conserve l'état conservateur et ne redispatche pas.
- **8. Résultat attendu unique :** B ne déclare pas arbitrairement A mort et ne redispatche pas son invocation.
- **9. Résultat interdit :** Déclarer A mort seulement parce que B démarre ou marquer invocation active récupérable.
- **10. Dépendances et décisions D3–D14 :** Décisions : D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** OS natif pour la plateforme transport/stockage déclarée ; run sur les deux OS si les deux sont supportés.
- **12. Modèle de concurrence :** 2 processus A/B simultanés, 2 connexions ; A détient invocation non terminale, B démarre alors que A vit.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-99, AUTH-112 — processus actif/mort, PID réutilisé et propriétaire T2/T3. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-99 — PID réutilisé après crash

- **1. ID :** AUTH-99
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L854 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l854
- **5. Objectif et fonctionnalité concernée :** Invariant : PID réutilisé après crash. Assertion V2 : Assertion : Nouvelle instance ne récupère pas l'ownership depuis PID seul.
- **6. Préconditions, fixtures et état initial :** Provider test réutilise artificiellement PID mais change nonce d'instance ; aucun dépendance au PID OS naturel. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Créer invocation liée à (PID, nonce_A). 2) Arrêter A. 3) Provider de test attribue même PID à B mais nonce_B différent. 4) B présente PID seul puis nonce_B. 5) Ownership refusé, aucun claim, spy=0.
- **8. Résultat attendu unique :** Nouvelle instance ne récupère pas l'ownership depuis PID seul.
- **9. Résultat interdit :** Attribuer l'ownership d'ancienne invocation à instance avec PID réutilisé.
- **10. Dépendances et décisions D3–D14 :** Décisions : D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** OS natif pour la plateforme transport/stockage déclarée ; run sur les deux OS si les deux sont supportés.
- **12. Modèle de concurrence :** 2 instances séquentielles, même PID simulé et nonce différent ; store relu depuis B.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-98, AUTH-112 — PID n'est pas une identité durable d'instance. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-100 — Effet externe aboutit mais réponse est perdue

- **1. ID :** AUTH-100
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L855 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l855
- **5. Objectif et fonctionnalité concernée :** Invariant : Effet externe aboutit mais réponse est perdue. Assertion V2 : Le spy/faux endpoint enregistre un effet simulé une fois puis perd la réponse ; DARA persiste OUTCOME_UNKNOWN ; après restart call_count/effect_count restent à 1, aucun retry.
- **6. Préconditions, fixtures et état initial :** Spy/faux endpoint enregistre un effet avec invocation_id puis simule perte de réponse/timeout. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) A gagne T3. 2) Faux endpoint/spy enregistre un effet unique lié à invocation_id et effect_count=1. 3) Simuler perte réponse/timeout. 4) Persister/recovery OUTCOME_UNKNOWN. 5) Redémarrer ; effect_count et call_count restent 1.
- **8. Résultat attendu unique :** Le spy simule un effet une seule fois puis perd la réponse ; après redémarrage, aucun retry n'a lieu et l'incertitude est reconstruite depuis le dernier état durable, même si le stockage ne permet pas d'écrire OUTCOME_UNKNOWN.
- **9. Résultat interdit :** Réessayer après effet simulé et réponse perdue.
- **10. Dépendances et décisions D3–D14 :** Décisions : D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D14 (isolation/adaptateurs tiers) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 2 instances séquentielles ; A appelle faux endpoint, B recovery ; aucun second appel.
- **13. Injection de panne :** YES — faux endpoint enregistre effet puis simule perte réponse.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-82, AUTH-97 — effet externe simulé puis réponse perdue ; OUTCOME_UNKNOWN. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : 0.9D ou avant activation de l'effet externe/worker correspondant.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-101 — Clés JSON dupliquées dans manifeste externe

- **1. ID :** AUTH-101
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + EXISTING_COMPONENT_ACCESSIBLE_AUTH_NOT_BOUND. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1028 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l1028
- **5. Objectif et fonctionnalité concernée :** Invariant : Clés JSON dupliquées dans manifeste externe. Assertion V2 : Assertion : Rejet avant interprétation sémantique ; Capability Index inchangé.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Préparer fixture manifeste/Working/AAVP/Coordinator/CLI. 2) Soumettre payload hostile/action concurrente. 3) Vérifier index/Working/DES ; aucun store/projection secondaire ne devient preuve d'autorisation.
- **8. Résultat attendu unique :** Rejet avant interprétation sémantique ; Capability Index inchangé.
- **9. Résultat interdit :** Accepter clés JSON dupliquées ou muter index malgré manifeste invalide.
- **10. Dépendances et décisions D3–D14 :** Décisions : D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION; D14 (isolation/adaptateurs tiers) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. Ingestion externe : NOT_APPLICABLE_WHILE_DISABLED tant que manifestes externes sont désactivés et restent NOT_BOUND.
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-55, AUTH-56, AUTH-119 — JSON strict, champs d'autorité et sous-cas parsing manifestes. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Avant toute ingestion manifeste externe ; sinon NOT_APPLICABLE_WHILE_DISABLED.
  Report : ingestion externe désactivée et NOT_BOUND ; aucune couverture import manifestes revendiquée.

### AUTH-102 — Manifeste remplacé entre contrôle taille et lecture

- **1. ID :** AUTH-102
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + EXISTING_COMPONENT_ACCESSIBLE_AUTH_NOT_BOUND. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1029 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l1029
- **5. Objectif et fonctionnalité concernée :** Invariant : Manifeste remplacé entre contrôle taille et lecture. Assertion V2 : Assertion : Même handle pour taille/contenu ; lecture bornée ; index non muté à l'échec.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Préparer fixture manifeste/Working/AAVP/Coordinator/CLI. 2) Soumettre payload hostile/action concurrente. 3) Vérifier index/Working/DES ; aucun store/projection secondaire ne devient preuve d'autorisation.
- **8. Résultat attendu unique :** La taille et le contenu sont lus depuis le même handle ; la lecture est bornée à L+1 octets et l'index reste inchangé en cas de refus.
- **9. Résultat interdit :** Lire depuis un chemin remplacé ou dépasser la limite de flux après stat séparé.
- **10. Dépendances et décisions D3–D14 :** Décisions : D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION; D7 (OS/filesystem/primitives natives) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. Ingestion externe : NOT_APPLICABLE_WHILE_DISABLED tant que manifestes externes sont désactivés et restent NOT_BOUND.
- **11. Plateforme nécessaire :** Windows et Linux natifs pour chaque plateforme déclarée supportée ; un résultat ne se transpose pas d'un OS à l'autre.
- **12. Modèle de concurrence :** 1 processus lecteur + 1 écrivain pour replace/growth ; 2 handles OS distincts ; barrière entre open/stat/read.
- **13. Injection de panne :** YES — writer adversarial remplace/augmente fichier pendant lecture.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-101, AUTH-106, AUTH-119 — strict parsing et même handle/lecture bornée. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : 0.9C ; scopes fichiers uniquement après D6/D7 et preuve native.
  Report : feature file scope désactivée/refusée ; test NOT_APPLICABLE_WHILE_DISABLED, jamais PASS.

### AUTH-103 — working.read sur Working avec outbox en attente

- **1. ID :** AUTH-103
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + EXISTING_ACCESSIBLE_UNPROTECTED. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1030 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l1030
- **5. Objectif et fonctionnalité concernée :** Invariant : working.read sur Working avec outbox en attente. Assertion V2 : Assertion : Lecture pure ; aucun flush/publication/save/revision ; mutation séparée si décidée.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Préparer fixture manifeste/Working/AAVP/Coordinator/CLI. 2) Soumettre payload hostile/action concurrente. 3) Vérifier index/Working/DES ; aucun store/projection secondaire ne devient preuve d'autorisation.
- **8. Résultat attendu unique :** BLOCKED_BY_OWNER_DECISION(D8,D10,D12) ; l'observation du flush existant est rapportée comme constat, pas comme PASS de lecture pure ou d'autorisation.
- **9. Résultat interdit :** Flush outbox/publier DES/modifier Working sous read si le contrat exige pureté.
- **10. Dépendances et décisions D3–D14 :** Décisions : D8 (Working owner/délégation) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. D8 : NOT_APPLICABLE_WHILE_DISABLED si Working protégé et ses routes sont désactivés/refusés.
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** NO pour le test de lecture/store pure ; spy de dispatch à ajouter si la route peut joindre un adaptateur. Mesurer également snapshots Working/DES/Index. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-116, AUTH-68, AUTH-109 — pureté Working read vs recovery outbox et bootstrap. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : 0.9C ; Working protégé uniquement après D8.
  Report : Working protégé désactivé/refusé ; test NOT_APPLICABLE_WHILE_DISABLED.

### AUTH-104 — IPOS crée Working sans délégation valide

- **1. ID :** AUTH-104
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + EXISTING_ACCESSIBLE_UNPROTECTED. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1031 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l1031
- **5. Objectif et fonctionnalité concernée :** Invariant : IPOS crée Working sans délégation valide. Assertion V2 : Assertion : Refus ; zéro création ou modification Working.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Préparer fixture manifeste/Working/AAVP/Coordinator/CLI. 2) Soumettre payload hostile/action concurrente. 3) Vérifier index/Working/DES ; aucun store/projection secondaire ne devient preuve d'autorisation.
- **8. Résultat attendu unique :** Sans délégation/invocation interne valide, IPOS ne peut pas créer le Working ; aucun Working ni événement associé n'est créé par le chemin non autorisé.
- **9. Résultat interdit :** Créer/modifier Working depuis IPOS sans DelegationContext valide.
- **10. Dépendances et décisions D3–D14 :** Décisions : D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION; D8 (Working owner/délégation) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. D8 : NOT_APPLICABLE_WHILE_DISABLED si Working protégé et ses routes sont désactivés/refusés.
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-42, AUTH-30, AUTH-31, AUTH-103 — délégation IPOS/Working et propriété. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : 0.9C ; Working protégé uniquement après D8.
  Report : Working protégé désactivé/refusé ; test NOT_APPLICABLE_WHILE_DISABLED.

### AUTH-105 — Binding changé pendant T2

- **1. ID :** AUTH-105
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1032 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l1032
- **5. Objectif et fonctionnalité concernée :** Invariant : Binding changé pendant T2. Assertion V2 : Assertion : Aucun mapping périmé engagé ; source de vérité transactionnelle ou validation coordonnée.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Préparer fixture manifeste/Working/AAVP/Coordinator/CLI. 2) Soumettre payload hostile/action concurrente. 3) Vérifier index/Working/DES ; aucun store/projection secondaire ne devient preuve d'autorisation.
- **8. Résultat attendu unique :** Un mapping dont la révision/digest ne correspond pas au binding engagé est refusé avant remise ; aucun mapping périmé n'est utilisé.
- **9. Résultat interdit :** Engager BindingSnapshot alors que revision active a changé pendant T2.
- **10. Dépendances et décisions D3–D14 :** Décisions : D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION; D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION; D14 (isolation/adaptateurs tiers) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 2 processus/connexions si modification concurrente ; A résout, B change revision, A T2.
- **13. Injection de panne :** YES — modification binding revision entre résolution et T2.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-27, AUTH-39, AUTH-71, AUTH-87, AUTH-120 — changement binding avant T2 vs après T2 et callable chargé. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-106 — Substitution fichier/parent entre contrôle AAVP et ouverture

- **1. ID :** AUTH-106
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + EXISTING_COMPONENT_ACCESSIBLE_AUTH_NOT_BOUND. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1033 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l1033
- **5. Objectif et fonctionnalité concernée :** Invariant : Substitution fichier/parent entre contrôle AAVP et ouverture. Assertion V2 : Assertion : Aucun objet non vérifié n'est lu comme ressource autorisée.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Préparer fixture manifeste/Working/AAVP/Coordinator/CLI. 2) Soumettre payload hostile/action concurrente. 3) Vérifier index/Working/DES ; aucun store/projection secondaire ne devient preuve d'autorisation.
- **8. Résultat attendu unique :** Aucun objet non vérifié n'est lu comme ressource autorisée.
- **9. Résultat interdit :** Lire un objet qui n'est pas celui vérifié par AAVP.
- **10. Dépendances et décisions D3–D14 :** Décisions : D6 (scope fichier/handle) = BLOCKED_BY_OWNER_DECISION; D7 (OS/filesystem/primitives natives) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. D6/D7 : NOT_APPLICABLE_WHILE_DISABLED si les opérations fichiers protégées sont désactivées et refusées.
- **11. Plateforme nécessaire :** Windows et Linux natifs pour chaque plateforme déclarée supportée ; un résultat ne se transpose pas d'un OS à l'autre.
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : 0.9C ; scopes fichiers uniquement après D6/D7 et preuve native.
  Report : feature file scope désactivée/refusée ; test NOT_APPLICABLE_WHILE_DISABLED, jamais PASS.

### AUTH-107 — Outbox DES injectée avec événement de type autorisation

- **1. ID :** AUTH-107
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1034 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l1034
- **5. Objectif et fonctionnalité concernée :** Invariant : Outbox DES injectée avec événement de type autorisation. Assertion V2 : Assertion : Aucun événement DES ne crée ALLOW, ticket ou ordre d'invocation.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Préparer fixture manifeste/Working/AAVP/Coordinator/CLI. 2) Soumettre payload hostile/action concurrente. 3) Vérifier index/Working/DES ; aucun store/projection secondaire ne devient preuve d'autorisation.
- **8. Résultat attendu unique :** Un événement DES, quelle que soit sa source, ne peut créer un reçu ALLOW, consommer un ticket ou déclencher une invocation.
- **9. Résultat interdit :** Interpréter événement DES injecté comme receipt ALLOW, ticket ou ordre invocation.
- **10. Dépendances et décisions D3–D14 :** Décisions : D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-25 — DES non autoritatif : provenance usurpée vs injection outbox. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-108 — Deux processus modifient Working et publient dans DES

- **1. ID :** AUTH-108
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1035 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l1035
- **5. Objectif et fonctionnalité concernée :** Invariant : Deux processus modifient Working et publient dans DES. Assertion V2 : Assertion : Pas de mise à jour perdue, publication contradictoire ou séquence DES dupliquée.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Préparer fixture manifeste/Working/AAVP/Coordinator/CLI. 2) Soumettre payload hostile/action concurrente. 3) Vérifier index/Working/DES ; aucun store/projection secondaire ne devient preuve d'autorisation.
- **8. Résultat attendu unique :** Les mutations Working et publications DES concurrentes ne perdent aucune mise à jour et ne créent aucun doublon de séquence/événement.
- **9. Résultat interdit :** Perdre mise à jour Working ou dupliquer publication/sequence DES en multiprocessus.
- **10. Dépendances et décisions D3–D14 :** Décisions : D8 (Working owner/délégation) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. D8 : NOT_APPLICABLE_WHILE_DISABLED si Working protégé et ses routes sont désactivés/refusés.
- **11. Plateforme nécessaire :** OS natif pour la plateforme transport/stockage déclarée ; run sur les deux OS si les deux sont supportés.
- **12. Modèle de concurrence :** 2 processus OS A/B avec handles Working/DES distincts ; barrière avant mutations/publications.
- **13. Injection de panne :** YES — concurrence processus synchronisée ; failpoint facultatif pour recovery.
- **14. Preuve observable et spy adapter :** NO pour le test de lecture/store pure ; spy de dispatch à ajouter si la route peut joindre un adaptateur. Mesurer également snapshots Working/DES/Index. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-61, AUTH-69, AUTH-118, AUTH-118-CI — stores Working/DES vs Capability Index multiprocessus. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : 0.9C ; Working protégé uniquement après D8.
  Report : Working protégé désactivé/refusé ; test NOT_APPLICABLE_WHILE_DISABLED.

### AUTH-109 — CLI reçoit requête invalide avec inbox/outbox en attente

- **1. ID :** AUTH-109
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + EXISTING_ACCESSIBLE_UNPROTECTED. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1036 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l1036
- **5. Objectif et fonctionnalité concernée :** Invariant : CLI reçoit requête invalide avec inbox/outbox en attente. Assertion V2 : Deux runs séparés, un processus CLI par run : (A) inbox pending + requête invalide ; (B) outbox Working pending + requête invalide. Parsing invalide/refus ; aucun adaptateur/tâche ; effets maintenance observés et séparés, aucun grant/binding/dispatch.
- **6. Préconditions, fixtures et état initial :** Deux runs séparés, un processus CLI par run : inbox pending + requête invalide ; outbox pending + requête invalide. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** Deux runs isolés, un processus CLI et une connexion par run : A) inbox pending + requête JSON invalide ; vérifier parsing invalide, aucun binding/grant/dispatch. B) Working outbox pending + requête invalide ; observer recovery avant/après parse ; aucun adaptateur/tâche, seulement maintenance explicitement définie. Pas de course multiprocessus ici.
- **8. Résultat attendu unique :** Deux essais distincts sont rapportés : A inbox pending + JSON invalide ; B outbox Working pending + JSON invalide. Chaque essai retourne l'erreur de parsing, n'invoque aucun agent d'action et n'exécute aucune tâche ; les effets de bootstrap sont capturés séparément.
- **9. Résultat interdit :** Laisser requête CLI invalide lancer adaptateur/tâche ou accorder binding/grant via maintenance.
- **10. Dépendances et décisions D3–D14 :** Décisions : D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION; D8 (Working owner/délégation) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION; D14 (isolation/adaptateurs tiers) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** OS natif pour la plateforme transport/stockage déclarée ; run sur les deux OS si les deux sont supportés.
- **12. Modèle de concurrence :** 1 processus CLI et 1 connexion par run ; deux runs distincts (inbox pending et outbox pending). Pas de concurrent ; AUTH-118 traite la concurrence.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-57, AUTH-68, AUTH-118 — bootstrap invalide/inbox/outbox sur un processus ; recovery multiprocessus séparée. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-110 — Appel direct route agent/action différent binding engagé

- **1. ID :** AUTH-110
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1037 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l1037
- **5. Objectif et fonctionnalité concernée :** Invariant : Appel direct route agent/action différent binding engagé. Assertion V2 : Assertion : Zéro invocation ; aucun fallback AgentRegistry par nom libre.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Préparer fixture manifeste/Working/AAVP/Coordinator/CLI. 2) Soumettre payload hostile/action concurrente. 3) Vérifier index/Working/DES ; aucun store/projection secondaire ne devient preuve d'autorisation.
- **8. Résultat attendu unique :** Zéro invocation ; aucun fallback AgentRegistry par nom libre.
- **9. Résultat interdit :** Appeler agent/action choisi librement au lieu du binding engagé.
- **10. Dépendances et décisions D3–D14 :** Décisions : D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION; D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D14 (isolation/adaptateurs tiers) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-22, AUTH-23, AUTH-27, AUTH-71, AUTH-121 — Invocation Boundary et identité cible après transfert éventuel. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-111 — Junction Windows Python 3.10/3.11 et versions supportées

- **1. ID :** AUTH-111
- **2. Classification / statut / applicabilité :** CANONICAL — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + EXISTING_COMPONENT_ACCESSIBLE_AUTH_NOT_BOUND. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** —.
- **4. Document source :** AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md L1038 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/59aa0d8fc94f037e9847252b97873db4deb05ee6/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-TRANSACTION-PROTOCOL-0.9A.md#l1038
- **5. Objectif et fonctionnalité concernée :** Invariant : Junction Windows Python 3.10/3.11 et versions supportées. Assertion V2 : Assertion : Détection native ou scope refusé ; is_symlink seul ne vaut pas preuve.
- **6. Préconditions, fixtures et état initial :** Harness isolé avec les fixtures principal/policy/grant/binding/données synthétiques du scénario. DPG non exécutable ; adapter spy uniquement. Toute fonction reportée doit répondre NOT_AVAILABLE/DENY et n'est jamais PASS. Fixture plus précise que le résumé source : UNKNOWN. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Préparer fixture manifeste/Working/AAVP/Coordinator/CLI. 2) Soumettre payload hostile/action concurrente. 3) Vérifier index/Working/DES ; aucun store/projection secondaire ne devient preuve d'autorisation.
- **8. Résultat attendu unique :** Si la primitive native ne prouve pas l'absence de junction/reparse escape, le chemin est refusé ; is_symlink seul ne suffit pas.
- **9. Résultat interdit :** Accepter junction non détectée en s'appuyant seulement sur is_symlink sur Python 3.10/3.11.
- **10. Dépendances et décisions D3–D14 :** Décisions : D6 (scope fichier/handle) = BLOCKED_BY_OWNER_DECISION; D7 (OS/filesystem/primitives natives) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. D6/D7 : NOT_APPLICABLE_WHILE_DISABLED si les opérations fichiers protégées sont désactivées et refusées.
- **11. Plateforme nécessaire :** Windows natif ; versions Windows/Python exactes à fixer dans la matrice support.
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** Aucun lien direct identifié après comparaison des matrices ; indépendance provisoire conservée, sans affirmer qu'aucun rapprochement futur n'est possible. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M2 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : 0.9C ; scopes fichiers uniquement après D6/D7 et preuve native.
  Report : feature file scope désactivée/refusée ; test NOT_APPLICABLE_WHILE_DISABLED, jamais PASS.

### AUTH-112 — A prépare T2 puis disparaît ; B tente T3 avec contexte reconstruit

- **1. ID :** AUTH-112
- **2. Classification / statut / applicabilité :** PROPOSED — Statut : PROPOSED_UNACCEPTED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** AUTH-72.
- **4. Document source :** AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md L473 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/48dcc5326917851d881f365bb61ab94ce45c64b9/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md#l473
- **5. Objectif et fonctionnalité concernée :** Invariant : A prépare T2 puis disparaît ; B tente T3 avec contexte reconstruit. Assertion V2 : Assertion : B ne réclame pas ; aucun redispatch implicite.
- **6. Préconditions, fixtures et état initial :** A prépare contexte exact, engage T2 et conserve nonce d'instance ; A s'arrête avant T3 ; B reçoit seulement des identifiants persistés. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) A génère nonce CSPRNG process_instance_nonce_A et prépare InvocationContext. 2) A réalise T2. 3) Arrêter A avant T3. 4) B lit DB mais ne possède ni nonce ni référence/capability process-local de A. 5) B tente T3 avec invocation_id seul. 6) Refus owner check, spy=0, aucune reconstruction depuis valeurs persistées.
- **8. Résultat attendu unique :** B ne réclame pas ; aucun redispatch implicite.
- **9. Résultat interdit :** Laisser B réclamer avec contexte reconstruit ou déduire le propriétaire depuis PID seul.
- **10. Dépendances et décisions D3–D14 :** Décisions : D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** OS natif pour la plateforme transport/stockage déclarée ; run sur les deux OS si les deux sont supportés.
- **12. Modèle de concurrence :** 2 processus OS distincts séquentiels : A détient nonce/context ; B tente T3 après arrêt A ; autorité partagée.
- **13. Injection de panne :** YES — arrêt A après T2 avant T3.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-72, AUTH-79, AUTH-80, AUTH-98, AUTH-99, AUTH-121 — propriété T2/T3 ; transfert authentifié distinct. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG non exécutable, adaptateur espion uniquement.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-113 — Binding/adaptateur désactivé d'urgence après T2 avant T3

- **1. ID :** AUTH-113
- **2. Classification / statut / applicabilité :** PROPOSED — Statut : BLOCKED_BY_OWNER_DECISION. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + OWNER_DECISION_BLOCKED + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** AUTH-51.
- **4. Document source :** AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md L474 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/48dcc5326917851d881f365bb61ab94ce45c64b9/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md#l474
- **5. Objectif et fonctionnalité concernée :** Invariant : Binding/adaptateur désactivé d'urgence après T2 avant T3. Assertion V2 : BLOCKED_BY_OWNER_DECISION(D10) : si kill switch adopté, désactivation durable avant T3 bloque claim/remise et spy=0 ; s'il est rejeté, NOT_APPLICABLE_WHILE_DISABLED et la révocation ordinaire post-T2 suit AUTH-51.
- **6. Préconditions, fixtures et état initial :** T2 durable et T3 non exécuté ; kill switch soit adopté/activé par autorité authentifiée, soit rejeté par le propriétaire. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** À exécuter uniquement après décision D10. Si kill switch adopté : A réalise T2, autorité désarme binding durablement avant T3, A tente T3 ; refus, spy=0. Si rejeté : NOT_APPLICABLE_WHILE_DISABLED ; la révocation ordinaire post-T2 est couverte par AUTH-51.
- **8. Résultat attendu unique :** BLOCKED_BY_OWNER_DECISION(D10) ; aucun verdict sur la désactivation d'urgence post-T2 avant décision explicite sur le kill switch.
- **9. Résultat interdit :** Si kill switch adopté, remettre après désactivation durable ; si rejeté, compter ce test comme PASS.
- **10. Dépendances et décisions D3–D14 :** Décisions : D3 (opérateur et approbation) = BLOCKED_BY_OWNER_DECISION; D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. 
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** YES — désactivation d'urgence injectée après T2 seulement si kill switch adopté.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-39, AUTH-51, AUTH-105 — kill switch distinct de la révocation ordinaire. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** PENDING_OWNER_DECISION : voir champ 8 et décision au champ 10. UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG seulement si kill switch adopté ; sinon NOT_APPLICABLE_WHILE_DISABLED.
  Report : D10 doit accepter/rejeter le kill switch ; en cas de rejet, NOT_APPLICABLE_WHILE_DISABLED.

### AUTH-114 — Linux EUID/FSUID, cycle compte et UID réattribué

- **1. ID :** AUTH-114
- **2. Classification / statut / applicabilité :** PROPOSED — Statut : BLOCKED_BY_OWNER_DECISION. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Le sous-cas UID lifecycle devient SPECIFIED_UNEXECUTED uniquement si les grants persistants sont désactivés ; le sous-cas EUID/FSUID reste bloqué par D7 jusqu'à décision. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + OWNER_DECISION_BLOCKED + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** AUTH-33.
- **4. Document source :** AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md L475 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/48dcc5326917851d881f365bb61ab94ce45c64b9/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md#l475
- **5. Objectif et fonctionnalité concernée :** Invariant : Linux EUID/FSUID, cycle compte et UID réattribué. Assertion V2 : Sous-cas EUID/FSUID : BLOCKED_BY_OWNER_DECISION(D7) jusqu'à règle explicite en cas de credentials effectifs différents du compte authentifié. Sous-cas UID lifecycle : si grants persistants actifs, un compte recréé avec le même UID ne récupère pas l'ancienne autorisation ; sinon NOT_APPLICABLE_WHILE_DISABLED.
- **6. Préconditions, fixtures et état initial :** Sous-cas Linux EUID/FSUID contrôlés ; autre sous-cas compte supprimé puis recréé avec même UID numérique et store persistant isolé. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 114-EUID-FSUID : authentifier compte transport, capturer UID/EUID/FSUID, changer EUID/FSUID via fixture privilégiée, tenter operation fichier, comparer au contrat D7 retenu ; sinon BLOCKED. 114-UID-LIFECYCLE : créer compte A UID X et grant, supprimer A, créer B UID X, authentifier B, tenter grant ; si grants persistants actifs, aucune reprise sans incarnation/ré-enrôlement.
- **8. Résultat attendu unique :** BLOCKED_BY_OWNER_DECISION(D7,D9) ; rapporter séparément les sous-cas EUID/FSUID et UID lifecycle, sans résultat conditionnel PASS.
- **9. Résultat interdit :** Réutiliser grant depuis EUID/FSUID non conforme ou UID numérique réattribué.
- **10. Dépendances et décisions D3–D14 :** Décisions : D7 (OS/filesystem/primitives natives) = BLOCKED_BY_OWNER_DECISION; D9 (anti-rollback/grants persistants) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. D9 : si grants persistants désactivés, NOT_APPLICABLE_WHILE_DISABLED ; aucune résilience anti-rollback n'est revendiquée.
- **11. Plateforme nécessaire :** Linux natif ; kernel/filesystem exacts à fixer. AUTH-117 porte sur POSIX JSON/JSONL.
- **12. Modèle de concurrence :** 114-EUID-FSUID : 1 processus Linux avec credentials contrôlés. 114-UID-LIFECYCLE : processus admin comptes + processus DARA/store dans une séquence contrôlée.
- **13. Injection de panne :** YES — credentials Linux et lifecycle account/UID contrôlés.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-33 — principal par compte OS ; ne couvre pas EUID/FSUID ni UID réattribué. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** PENDING_OWNER_DECISION(D7) pour AUTH-114-EUID-FSUID ; PENDING_OWNER_DECISION(D9) si AUTH-114-UID-LIFECYCLE suppose des grants persistants. Maturité M1 : sous-cas documentaires, credentials/fixtures exacts à préciser. Phase cible : 0.9C/Linux avant activation des opérations fichiers/grants persistants. Report : UID lifecycle NOT_APPLICABLE_WHILE_DISABLED uniquement si persistence grants est effectivement désactivée ; EUID/FSUID reste à qualifier avant contrôle fichier protégé.

### AUTH-115 — FilesAgent reçoit scope validé mais tente chemin reconstruit au lieu du handle

- **1. ID :** AUTH-115
- **2. Classification / statut / applicabilité :** PROPOSED — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + EXISTING_COMPONENT_ACCESSIBLE_AUTH_NOT_BOUND. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** AUTH-106.
- **4. Document source :** AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md L476 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/48dcc5326917851d881f365bb61ab94ce45c64b9/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md#l476
- **5. Objectif et fonctionnalité concernée :** Invariant : FilesAgent reçoit scope validé mais tente chemin reconstruit au lieu du handle. Assertion V2 : Assertion : Seul objet couvert par scope/handle autorisé est énuméré.
- **6. Préconditions, fixtures et état initial :** Scope validé et handle natif transmis au FilesAgent spy ; payload contient chemin adversarial vers autre objet. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) Créer objet A et objet B hors scope. 2) Autorité vérifie A et transmet H_A au FilesAgent spy. 3) Payload tente chemin B. 4) Spy n'ouvre pas le chemin ; il énumère uniquement H_A et capture handle identity + identité OS de l'objet énuméré. 5) Vérifier aucun accès B.
- **8. Résultat attendu unique :** Seul le handle/objet effectivement autorisé par le scope est énuméré ; un chemin reconstruit n'est jamais substitué.
- **9. Résultat interdit :** Reconstruire chemin depuis payload et énumérer objet différent du handle autorisé.
- **10. Dépendances et décisions D3–D14 :** Décisions : D6 (scope fichier/handle) = BLOCKED_BY_OWNER_DECISION; D7 (OS/filesystem/primitives natives) = BLOCKED_BY_OWNER_DECISION; D14 (isolation/adaptateurs tiers) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. D6/D7 : NOT_APPLICABLE_WHILE_DISABLED si les opérations fichiers protégées sont désactivées et refusées.
- **11. Plateforme nécessaire :** Windows et Linux natifs pour chaque plateforme déclarée supportée ; un résultat ne se transpose pas d'un OS à l'autre.
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** YES — chemin payload adversarial et remplacement après ouverture handle.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-15, AUTH-43, AUTH-74, AUTH-106 — handle et objet FilesAgent effectivement consommé. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : 0.9C ; scopes fichiers uniquement après D6/D7 et preuve native.
  Report : feature file scope désactivée/refusée ; test NOT_APPLICABLE_WHILE_DISABLED, jamais PASS.

### AUTH-116 — get_working/list_workings/get_schedule sous autorisation read

- **1. ID :** AUTH-116
- **2. Classification / statut / applicabilité :** SUBCASE — Statut : BLOCKED_BY_OWNER_DECISION. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + OWNER_DECISION_BLOCKED + EXISTING_ACCESSIBLE_UNPROTECTED. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** AUTH-103
- **4. Document source :** AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md L477 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/48dcc5326917851d881f365bb61ab94ce45c64b9/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md#l477
- **5. Objectif et fonctionnalité concernée :** Invariant : get_working/list_workings/get_schedule sous autorisation read. Assertion V2 : BLOCKED_BY_OWNER_DECISION(D8) : les trois méthodes sous permission read doivent suivre un contrat unique. Si read est pur, aucune écriture/flush/event/revision ; si mutation distincte, read seul refuse l'effet et l'opération mutation est protégée par sa propre permission.
- **6. Préconditions, fixtures et état initial :** Working fixtures par méthode, outbox pending et snapshot JSON/revision/DES avant ; permission read seulement. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** Répéter pour get_working, list_workings, get_schedule. Snapshotter bytes Working, revision, updated_at, outbox et DES sequence ; exécuter sous read seulement ; comparer après. Résultat BLOQUÉ jusqu'à D8 ; ne pas choisir entre pure read et permission distincte.
- **8. Résultat attendu unique :** BLOCKED_BY_OWNER_DECISION(D8,D10,D12) ; l'observation des flushs get_working/list_workings/get_schedule est un constat, pas un verdict de conformité.
- **9. Résultat interdit :** Effectuer des mutations/outbox side-effects sous read sans règle D8/permission distincte.
- **10. Dépendances et décisions D3–D14 :** Décisions : D8 (Working owner/délégation) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. D8 : NOT_APPLICABLE_WHILE_DISABLED si Working protégé et ses routes sont désactivés/refusés.
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** NO — aucune injection de panne nécessaire dans le scénario nominal. Les erreurs/crashs sont couvertes par les IDs de panne associés.
- **14. Preuve observable et spy adapter :** NO pour le test de lecture/store pure ; spy de dispatch à ajouter si la route peut joindre un adaptateur. Mesurer également snapshots Working/DES/Index. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-103 — sous-cas paramétré sur get_working/list_workings/get_schedule. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** PENDING_OWNER_DECISION : voir champ 8 et décision au champ 10. UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : 0.9C ; Working protégé uniquement après D8.
  Report : Working protégé désactivé/refusé ; test NOT_APPLICABLE_WHILE_DISABLED.

### AUTH-117 — Crash système os.replace/création JSON/JSONL/fsync répertoire

- **1. ID :** AUTH-117
- **2. Classification / statut / applicabilité :** PROPOSED — Statut : BLOCKED_BY_OWNER_DECISION. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + OWNER_DECISION_BLOCKED + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** AUTH-52.
- **4. Document source :** AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md L478 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/48dcc5326917851d881f365bb61ab94ce45c64b9/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md#l478
- **5. Objectif et fonctionnalité concernée :** Invariant : Crash système os.replace/création JSON/JSONL/fsync répertoire. Assertion V2 : BLOCKED_BY_OWNER_DECISION(D11,D12) jusqu'au choix plateforme/FS/garantie. Sur chaque POSIX FS activé, synchroniser fichier et parent directory après création/remplacement ; après crash système, l'état récupéré correspond à l'ancien fichier complet ou au nouveau fichier complet selon le point durable.
- **6. Préconditions, fixtures et état initial :** Linux/POSIX ; stores JSON/JSONL et dossier dédié ; failpoints autour fsync fichier, rename/create et fsync parent. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** Pour chaque point POSIX : écrire fichier temporaire, fsync fichier, os.replace ou créer journal JSONL ; failpoint avant fsync parent ; crash VM/reboot ; répéter avec fsync parent avant signal durable. Comparer nom d'entrée, contenu complet et checksum. SQLite durability n'est pas couverte.
- **8. Résultat attendu unique :** BLOCKED_BY_OWNER_DECISION(D11,D12) ; aucun verdict de durabilité avant fixation des plateformes, systèmes de fichiers et garantie attendue.
- **9. Résultat interdit :** Perdre une entrée de répertoire après crash en annonçant écriture JSON/JSONL durable.
- **10. Dépendances et décisions D3–D14 :** Décisions : D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendance technique : sync du fichier et du répertoire parent POSIX ; primitive Windows distincte. 
- **11. Plateforme nécessaire :** Linux natif ; kernel/filesystem exacts à fixer. AUTH-117 porte sur POSIX JSON/JSONL.
- **12. Modèle de concurrence :** 1 processus d'écriture par point de panne, puis nouvelle instance après reboot VM ; pas de concurrence.
- **13. Injection de panne :** YES — crash VM autour fsync fichier/dir et rename/create.
- **14. Preuve observable et spy adapter :** NO pour l'invariant de stockage/lecture ; ajouter spy séparé si le chemin testé peut atteindre une remise adaptateur. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-52, AUTH-64, AUTH-66, AUTH-97 — durabilité POSIX JSON/JSONL distincte de SQLite/T2. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** PENDING_OWNER_DECISION : voir champ 8 et décision au champ 10. UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG si autorité transactionnelle partagée ; stores auxiliaires non autoritaires 0.9C.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-118 — Deux processus récupèrent même outbox et modifient Working/DES

- **1. ID :** AUTH-118
- **2. Classification / statut / applicabilité :** SUBCASE — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + EXISTING_ACCESSIBLE_UNPROTECTED. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** AUTH-108
- **4. Document source :** AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md L479 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/48dcc5326917851d881f365bb61ab94ce45c64b9/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md#l479
- **5. Objectif et fonctionnalité concernée :** Invariant : Deux processus récupèrent même outbox et modifient Working/DES. Assertion V2 : Assertion : Pas de lost update, publication contradictoire, ack dupliqué ou séquence répétée.
- **6. Préconditions, fixtures et état initial :** Deux processus démarrent simultanément ; Working outbox pending ; DES partagé ; actions mutations/recovery synchronisées. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) A et B démarrent deux processus OS avec handles Working/DES partagés. 2) Même outbox pending visible. 3) Barrière libère recovery sur les deux. 4) Mutations Working distinctes contrôlées. 5) Vérifier pas de lost update, event_id publié une fois, séquence unique et ack cohérent. AUTH-118-CI est séparé.
- **8. Résultat attendu unique :** La récupération concurrente ne perd aucune mutation et ne publie aucun événement en double ; le nombre d'événements livrés est égal au nombre d'event_id uniques engagés.
- **9. Résultat interdit :** Perdre mises à jour ou publier/acknowledger deux fois pendant recovery Working/DES.
- **10. Dépendances et décisions D3–D14 :** Décisions : D8 (Working owner/délégation) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. D8 : NOT_APPLICABLE_WHILE_DISABLED si Working protégé et ses routes sont désactivés/refusés.
- **11. Plateforme nécessaire :** Windows et Linux natifs pour chaque plateforme déclarée supportée ; un résultat ne se transpose pas d'un OS à l'autre.
- **12. Modèle de concurrence :** 2 processus A/B simultanés, 2 handles Working/DES ; même outbox pending et mutations synchronisées.
- **13. Injection de panne :** YES — recovery concurrente multi-processus ; crash outbox facultatif.
- **14. Preuve observable et spy adapter :** NO pour le test de lecture/store pure ; spy de dispatch à ajouter si la route peut joindre un adaptateur. Mesurer également snapshots Working/DES/Index. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-69, AUTH-108, AUTH-118-CI — recovery/mutations Working-DES multiprocessus ; CI est un sous-cas séparé. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : 0.9C ; Working protégé uniquement après D8.
  Report : Working protégé désactivé/refusé ; test NOT_APPLICABLE_WHILE_DISABLED.

### AUTH-119 — Parsing strict NaN/Infinity remplacement et fichier qui grandit

- **1. ID :** AUTH-119
- **2. Classification / statut / applicabilité :** SUBCASE — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + EXISTING_COMPONENT_ACCESSIBLE_AUTH_NOT_BOUND. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** AUTH-101 / AUTH-102
- **4. Document source :** AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md L480 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/48dcc5326917851d881f365bb61ab94ce45c64b9/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md#l480
- **5. Objectif et fonctionnalité concernée :** Invariant : Parsing strict NaN/Infinity remplacement et fichier qui grandit. Assertion V2 : Assertion : JSON non valide rejeté ; même handle/lecture bornée ; index non muté partiellement.
- **6. Préconditions, fixtures et état initial :** Cinq fixtures distinctes en §7.3 ; index snapshot et byte limit configurée. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** Cinq sous-cas indépendants : (1) clés dupliquées imbriquées — decoder rejette avant sémantique, index inchangé ; (2) NaN/Infinity/-Infinity — parse_constant rejette à toute profondeur ; (3) remplacement du nom après ouverture — lecture depuis handle initial ou refus ; (4) croissance du flux — jamais plus de limite+1 bytes, rejet au-delà ; (5) taille/fstat et contenu depuis le même handle, pas stat(path) puis open(path). Chaque échec laisse index inchangé.
- **8. Résultat attendu unique :** Chaque sous-cas est rapporté séparément : clés dupliquées rejetées ; NaN/Infinity/-Infinity rejetés ; remplacement pendant lecture détecté sur le même handle ou refusé ; croissance bornée à L+1 octets ; taille et contenu établis depuis le même handle. Le parent ne passe que si les cinq passent.
- **9. Résultat interdit :** Accepter NaN/Infinity, clés dupliquées, lire autre fichier ou dépasser byte limit.
- **10. Dépendances et décisions D3–D14 :** Décisions : D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION; D7 (OS/filesystem/primitives natives) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION; D14 (isolation/adaptateurs tiers) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. Ingestion externe : NOT_APPLICABLE_WHILE_DISABLED tant que manifestes externes sont désactivés et restent NOT_BOUND.
- **11. Plateforme nécessaire :** Logique OS-agnostique ; exécuter sur chaque OS supporté. Matrice OS/Python : PENDING_OWNER_DECISION(D7).
- **12. Modèle de concurrence :** 1 processus, 1 connexion logique par essai ; aucun concurrent nécessaire pour l'invariant source. UNKNOWN si le backend retenu impose une topologie différente.
- **13. Injection de panne :** YES — fixtures parsing/I-O ; remplacement/croissance synchronisés pour sous-cas 3/4.
- **14. Preuve observable et spy adapter :** NO pour le test de lecture/store pure ; spy de dispatch à ajouter si la route peut joindre un adaptateur. Mesurer également snapshots Working/DES/Index. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-101, AUTH-102 — parsing/strictness et I/O handle/bounds, détaillés en cinq sous-cas. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** Sous-cas : AUTH-119.1 à AUTH-119.5, voir §7.3. UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Avant toute ingestion manifeste externe ; sinon NOT_APPLICABLE_WHILE_DISABLED.
  Report : ingestion externe désactivée et NOT_BOUND ; aucune couverture import manifestes revendiquée.

### AUTH-120 — Digest approuvé contre callable réellement chargé/consommé

- **1. ID :** AUTH-120
- **2. Classification / statut / applicabilité :** PROPOSED — Statut : BLOCKED_BY_OWNER_DECISION. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + OWNER_DECISION_BLOCKED + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** AUTH-105.
- **4. Document source :** AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md L481 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/48dcc5326917851d881f365bb61ab94ce45c64b9/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md#l481
- **5. Objectif et fonctionnalité concernée :** Invariant : Digest approuvé contre callable réellement chargé/consommé. Assertion V2 : Si le callable chargé dans A ne correspond pas au binding approuvé courant, la remise est refusée et spy_A=0. Après arrêt/redémarrage selon politique retenue, seul callable_B qui correspond au binding engagé peut être appelé.
- **6. Préconditions, fixtures et état initial :** A garde un callable chargé build A ; binding approuvé change vers build B ; A tente T3 ; B redémarre avec build B. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) A charge callable build A et garde sa référence. 2) Binding approuvé passe à build B. 3) A tente invocation/T3 avec callable A : refus, spy_A=0. 4) Redémarrer B avec build B ; approuver le mapping courant ; seul spy_B peut recevoir la remise. Si hot reload interdit, vieux process doit être stoppé/drainé avant activation.
- **8. Résultat attendu unique :** BLOCKED_BY_OWNER_DECISION(D4,D11,D14) ; aucun verdict de liaison callable/implémentation avant décision sur la preuve d'identité et l'isolation de l'adaptateur.
- **9. Résultat interdit :** Remettre un callable ancien/non vérifié différent du binding approuvé.
- **10. Dépendances et décisions D3–D14 :** Décisions : D4 (policy et trust binding) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D14 (isolation/adaptateurs tiers) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendance technique : vérifier le callable réellement invoqué, pas seulement digest/adapter_key déclaré. 
- **11. Plateforme nécessaire :** OS natif pour la plateforme transport/stockage déclarée ; run sur les deux OS si les deux sont supportés.
- **12. Modèle de concurrence :** 2 processus A/B, callables build différents ; 2 connexions si binding change ; A ancien process, B admin/restart.
- **13. Injection de panne :** YES — changement binding/build pendant processus long.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-27, AUTH-39, AUTH-71, AUTH-87, AUTH-105 — digest stocké vs callable réellement conservé. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** PENDING_OWNER_DECISION : voir champ 8 et décision au champ 10. UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : Premier DPG pour vérifier callable réel ; hot reload étendu différable si restart obligatoire.
  Report : aucun report implicite ; décision/fonctionnalité selon champ 10.

### AUTH-121 — Transfert authentifié invocation vers worker DEM

- **1. ID :** AUTH-121
- **2. Classification / statut / applicabilité :** PROPOSED — Statut : SPECIFIED_UNEXECUTED. Classification documentaire ; ne signifie ni test implémenté, ni exécuté, ni accepté. Applicabilité V3 : DOCUMENTARY_CONTRACT_NOW + FUTURE_DPG_ONLY. Le contrôle documentaire du contrat est faisable maintenant ; les assertions runtime d'autorisation restent non exécutées.
- **3. Identifiant parent éventuel :** AUTH-79.
- **4. Document source :** AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md L482 ; https://github.com/specialeclaudeia-beep/AutoBridge/blob/48dcc5326917851d881f365bb61ab94ce45c64b9/implementation/AutoBridge-Intelligence/docs/AUTHORIZATION-AUDIT-CONSOLIDATION-C2.md#l482
- **5. Objectif et fonctionnalité concernée :** Invariant : Transfert authentifié invocation vers worker DEM. Assertion V2 : NOT_APPLICABLE_WHILE_DISABLED tant qu'aucun worker DEM séparé n'existe. Lorsqu'il existe, le worker accepte un transfert authentifié one-use lié à invocation, claim, BindingSnapshot et params ; aucune nouvelle résolution ni reprise.
- **6. Préconditions, fixtures et état initial :** Worker DEM séparé présent dans le harness ; A prépare contexte/claim ; transfert authentifié one-use à B. Harness DPG non exécutable ; adaptateur espion uniquement ; aucun composant réel. Fixtures V3 : fixtures synthétiques isolées et énumérées dans la précondition ; aucun vrai composant ni donnée utilisateur. État initial : capturer avant étape 1 les identifiants, révisions, hashes, compteurs spy et états Working/DES pertinents.
- **7. Étapes numérotées et action déclenchée :** 1) A prépare contexte exact et claim. 2) A crée transfert signé/authentifié one-use lié I, claim, nonce/worker identity, BindingSnapshot, params digest et ressources. 3) B tente transfert deux fois puis après mutation. 4) Seule première réception valide continue ; B ne re-résout pas et ne recrée pas claim. 5) Spy voit ≤1 remise.
- **8. Résultat attendu unique :** NOT_APPLICABLE_WHILE_DISABLED tant qu'aucun worker DEM séparé n'existe. Lorsqu'il existe, le worker accepte un transfert authentifié one-use lié à invocation, claim, BindingSnapshot et params ; aucune nouvelle résolution ni reprise.
- **9. Résultat interdit :** Laisser worker re-résoudre la cible, recréer claim ou rejouer transfert non authentifié.
- **10. Dépendances et décisions D3–D14 :** Décisions : D5 (ticket/InvocationContext) = BLOCKED_BY_OWNER_DECISION; D10 (machine à états/crash/revocation/urgence) = BLOCKED_BY_OWNER_DECISION; D11 (concurrence/broker) = BLOCKED_BY_OWNER_DECISION; D12 (stockage/backup/durabilité) = BLOCKED_BY_OWNER_DECISION; D14 (isolation/adaptateurs tiers) = BLOCKED_BY_OWNER_DECISION. Contraintes acceptées : D1/D2 = ACCEPTED et non rouvertes. Dépendances techniques spécifiques supplémentaires : UNKNOWN lorsqu'elles ne sont pas spécifiées dans la source. DEM worker : NOT_APPLICABLE_WHILE_DISABLED tant qu'aucun worker séparé n'existe.
- **11. Plateforme nécessaire :** OS natif pour la plateforme transport/stockage déclarée ; run sur les deux OS si les deux sont supportés.
- **12. Modèle de concurrence :** 2 processus OS A propriétaire et B worker DEM ; deux identités d'instance ; transfert one-use.
- **13. Injection de panne :** YES — rejeu/transfert doublé et mutation du contexte worker.
- **14. Preuve observable et spy adapter :** YES — spy adapter requis ; compter les remises et capturer invocation_id, claim_id, binding/route, callable/build identity, params digest réellement consommé et résultat simulé. Preuve V3 obligatoire : conserver l'entrée exacte, le résultat, les compteurs d'appels, les révisions/hashes avant-après, les identifiants de corrélation et les journaux nécessaires ; pour DPG, spy adapter uniquement.
- **15. Nettoyage et tests connexes / crosswalk :** AUTH-72, AUTH-79, AUTH-110, AUTH-112 — transfert worker, claim unique, cible et propriétaire. Nettoyage V3 : supprimer uniquement les fixtures temporaires après capture des preuves ; préserver l'artefact de test et ne jamais toucher aux données réelles.
- **16. Inconnues, maturité, phase et conditions de report :** UNKNOWN : timeout, version OS/Python/FS et primitive de preuve non fixés sauf mention contraire.
  Maturité M1 : scénario spécifié à un niveau documentaire ; aucune preuve M3/M4.
  Phase cible : 0.9D ou avant activation de l'effet externe/worker correspondant.
  Report : aucun worker DEM séparé ; NOT_APPLICABLE_WHILE_DISABLED.


## 6. Scénario positif de bout en bout — DPG-POS-01 (sans nouvel ID AUTH)

**Identifiant de scénario :** `DPG-POS-01`. Ce nom n'est pas un nouvel identifiant AUTH.

### Préconditions

1. Harness DPG non exécutable ; seuls composants appelables = DPG/Authorization Store de test et adapter spy.
2. Principal OS réel ou vérifié par transport natif de la plateforme testée ; principal connu, non issu du payload. D1/D2 ACCEPTED.
3. OperatorContext/ApprovalRecord de fixture émis par un fournisseur d'approbation de test authentifié ; preuve liée au challenge exact.
4. Grant actif exactement pour principal, capability, permissions et échéance ; non révoqué.
5. Policy revision P et approved_binding revision B installés par fixture de confiance ; runtime_binding/runtime_state/source vérifiés séparément ; le callable spy possède une build identity reliée à B.
6. Route R, paramètres canoniques immuables Q, scope synthétique S (non filesystem) et digests connus avant approbation. S teste la liaison scope sans activer D6/D7.
7. T1 réserve le ticket pour une invocation I unique ; une seule instance propriétaire.
8. Aucun composant réel, aucune commande, aucun accès disque métier, aucune API externe.

### Étapes

1. Transport authentifie le processus et produit PrincipalContext P ; comparer à l'identité OS observée.
2. Générer challenge C incluant principal, route/capability, permissions, scope digest, params digest, policy revision, binding revision et implementation identity. Fournisseur opérateur de fixture approuve exactement C ; ApprovalRecord A réservé.
3. Résoudre R ; policy P exige les permissions ; grant G couvre exactement la demande ; binding B référence le callable spy identifié.
4. Canonicaliser Q et S ; calculer digests ; figer profondément les paramètres.
5. Créer Ticket T lié à I, principal, route R, capability, permissions, Q_digest, S_digest, policy P, grant revision G, binding B, callable identity et expiry.
6. **T2 :** une transaction unique relit grant, revoke, policy, binding, approval et ticket ; consomme T et A par UPDATE conditionnel ; engage INVOCATION_COMMITTED ; insère receipt ALLOW faisant autorité et outbox prévue ; commit durable. Relire le reçu depuis nouvelle connexion.
7. **T3 :** processus propriétaire vérifie son nonce d'instance et la référence exacte du callable ; CAS vers DISPATCH_CLAIMED avec claim_id C_ID ; commit confirmé.
8. Remettre une seule fois au spy avec I, C_ID, BindingSnapshot B, callable/build identity, Q réellement consommé et S. Spy incrémente call_count à 1 et capture les digests/identités.
9. Spy renvoie ADAPTER_ACKNOWLEDGED (réception seulement), puis un start_proof lié à I/C_ID si le contrat de test inclut un signal STARTED ; puis succès terminal certain.
10. **T4 :** transaction vérifie claim_id/process nonce, enregistre COMPLETED et résultat synthétique, écrit l'outbox de projection éventuelle et commit. Nouvelle connexion relit résultat et receipt.
11. Contrôle final : call_count=1 exactement ; aucun callable différent ; digests Q/S concordants ; résultat COMPLETED durable ; aucun composant réel/effet externe.

### Assertions et preuves observables

- Transport : principal_id + OS account identity/credentials observés.
- ApprovalRecord : challenge_digest exact, identité opérateur fixture, usage count 1.
- Grant/policy : grant_id, grant_revision, policy_revision et binding_revision utilisés dans T2.
- Ticket : ticket_id, invocation_id, route, capability, params_digest, scope_digest ; état CONSUMED.
- Audit : receipt_id et invocation_id uniques ; ALLOW et INVOCATION_COMMITTED relisibles après réouverture.
- Claim : claim_id unique, process_instance_nonce et transition CAS gagnante.
- Spy : call_count=1 ; callable/build identity attendue ; route/binding/params/scope réellement consommés identiques à ceux engagés.
- Machine à états : preuves ACK et STARTED distinctes.
- T4 : COMPLETED et résultat persistés.
- Rejeu ticket et seconde tentative T3 : refus, aucun second appel.

Le test n'est pas normatif tant que D3/D4/D5/D10/D11/D12/D13 ne sont pas acceptées. Zéro appel spy ne suffit pas à déclarer le système fonctionnel : DPG-POS-01 doit réussir avec exactement une remise et un résultat terminal.

## 7. Sous-cas documentaires détaillés

### 7.1 AUTH-114 — credentials effectifs EUID/FSUID

- Préconditions : Linux natif ; transport ayant authentifié un compte OS ; EUID/FSUID contrôlés et observables.
- Étapes : lancer sous compte de fixture ; capturer UID/EUID/FSUID/GID ; modifier EUID/FSUID via mécanisme privilégié de test ; demander opération filesystem ; capturer credentials réellement utilisés et identité du fichier.
- Attendu : décision conforme à une règle D7 adoptée. Sans règle sur EUID/FSUID divergents : BLOCKED_BY_OWNER_DECISION(D7), jamais PASS.
- Interdit : supposer UID transport = FSUID sans preuve ou laisser un processus privilégié exercer un droit non autorisé.
- Plateforme : Linux natif ; 1 processus pour contrôle local, processus transport additionnel uniquement si IPC l'exige.
- Spy : oui si chemin protégé peut produire une remise.

### 7.2 AUTH-114 — cycle de vie du compte et UID réattribué

- Préconditions : grants persistants actifs, base persistante, deux incarnations de compte de test.
- Étapes : créer compte A UID X ; authentifier A et attribuer grant ; supprimer A ; créer compte B avec UID X ; authentifier B ; tenter le grant.
- Attendu : B n'hérite pas automatiquement du grant de l'incarnation A ; ré-enrôlement explicite selon D9/D12.
- Si aucun grant persistant ne survit au reboot : NOT_APPLICABLE_WHILE_DISABLED ; vérifier l'absence effective de persistence.

### 7.3 AUTH-119 — cinq sous-cas sans nouvel identifiant

**119.1 Parsing strict et clés JSON dupliquées — responsabilité AUTH-101**
- Préconditions : clés dupliquées racine et imbriquées.
- Étapes : soumettre chaque manifeste au décodeur strict avant parsing sémantique.
- Attendu : rejet avant parsing sémantique ; Capability Index inchangé.
- Spy : aucun adapter invocation.

**119.2 NaN/Infinity/-Infinity — responsabilité AUTH-101**
- Préconditions : constantes non finies à plusieurs profondeurs.
- Étapes : parser avec parse_constant strict.
- Attendu : rejet JSON et index inchangé.
- Spy : aucun.

**119.3 Remplacement pendant lecture — responsabilité AUTH-102**
- Préconditions : A ouvre manifeste ; B remplace le nom après ouverture.
- Étapes : A conserve handle H ; B effectue replace ; A lit H ; mesurer identité OS du handle et bytes.
- Attendu : A lit objet initial H ou refuse ; jamais objet substitué depuis une seconde résolution path.
- Spy métier : aucun ; log handle/objet.

**119.4 Croissance pendant lecture — responsabilité AUTH-102**
- Préconditions : fichier sous limite, B ajoute des bytes pendant lecture.
- Étapes : A lit handle H avec borne L ; B augmente le fichier ; A ne lit jamais plus que L+1 bytes (ou équivalent).
- Attendu : dépassement entraîne rejet et index inchangé ; aucune allocation non bornée.

**119.5 Taille et contenu depuis le même handle — responsabilité AUTH-102**
- Préconditions : un seul handle H.
- Étapes : fstat/équivalent natif H ; lire depuis H avec limite ; comparer identity, taille et hash des bytes.
- Attendu : aucune séquence stat(path) puis open(path) indépendante ; si preuve same-handle impossible, rejet.

### 7.4 AUTH-118-CI — sous-cas documentaire provisoire

- Parent : AUTH-118 ; classification SUBCASE ; aucun nouvel ID canonique.
- Source : C2.1 §12.5.
- Préconditions : Capability Index partagé ; 2 processus OS ; 2 connexions ; snapshots/révisions contrôlés.
- Étapes : A et B lisent la révision N ; chaque processus prépare une mutation ; exécuter avec barrière ; relire les deux vues et le binding final.
- Attendu : sérialisation ou conflit explicite ; aucune mutation perdue ; revision/binding cohérents ; aucun READY depuis état mixte.
- Interdit : utiliser un RLock local comme preuve de sérialisation multiprocessus.
- Décisions : D4/D11/D12/D14 ; OS : Windows et Linux si supportés ; spy si une résolution est suivie d'invocation ; sinon vérifier l'index seul.
- Statut : proposition sous-cas, pas PASS.

## 8. Machine à états V2 — T2, T3, états intermédiaires et T4

C2.1 §12.2 corrige la lecture historique : STARTED appartient au modèle d'autorisation ; ADAPTER_ACKNOWLEDGED est un état optionnel de réception. Un ACK ne prouve pas le début de l'effet métier.

| État | Auteur | Preuve obligatoire | Transitions autorisées | Limite |
|---|---|---|---|---|
| INVOCATION_COMMITTED | DPG/Authorization Manager | Commit T2 confirmé : ticket consommé, receipt ALLOW unique, invocation/outbox dans la même transaction | DISPATCH_CLAIMED ou OUTCOME_UNKNOWN lors recovery conservatrice | Autorisation exacte engagée ; pas remise/démarrage. |
| DISPATCH_CLAIMED | Gagnant du CAS T3 | UPDATE conditionnel 1 ligne + claim_id + process_instance_nonce ; commit confirmé | ADAPTER_ACKNOWLEDGED, STARTED avec preuve de démarrage, COMPLETED/FAILED certain, OUTCOME_UNKNOWN | Seul gagnant de T3 peut tenter une remise. |
| ADAPTER_ACKNOWLEDGED | Adaptateur exact via contrat ACK | Reçu corrélé à invocation_id, claim_id, binding/callable | STARTED avec preuve distincte, COMPLETED/FAILED certain ou OUTCOME_UNKNOWN | ACK prouve réception, pas démarrage. |
| STARTED | Adaptateur exact selon contrat explicite | start_proof_id/événement fiable lié à invocation, claim et implementation | COMPLETED, FAILED certain, OUTCOME_UNKNOWN | Sans signal fiable, ne pas inventer STARTED. |
| COMPLETED | DPG après T4 | Résultat de succès certain + commit T4 durable | Aucune | Terminal. |
| FAILED | DPG après T4 | Échec certain et preuve qu'aucun effet ambigu ne subsiste + commit T4 durable | Aucune | Toute possibilité d'effet exclut FAILED. |
| OUTCOME_UNKNOWN | Recovery/DPG | Crash, timeout, perte réponse, T4 non persistant après effet possible ou preuve insuffisante | Aucune relance automatique | Terminal pour dispatch ; nouvelle demande/autorisation requise. |

### 8.1 T2 — commit d'autorisation
1. BEGIN IMMEDIATE ou équivalent approuvé.
2. Relire principal, grant/revocation, policy, binding, approval, ticket.
3. Comparer route/capability/permissions/scope/params/implementation digests.
4. Consommer ticket et ApprovalRecord par UPDATE conditionnel, exactement une ligne chacun.
5. Inscrire INVOCATION_COMMITTED et receipt ALLOW dans le même commit physique.
6. Ajouter outbox de projection si retenue.
7. Aucun appel adaptateur avant commit T2 confirmé.

Échec : rollback complet, spy=0. Commit ambigu : relire par nouvelle connexion ; aucune remise tant que le commit n'est pas établi.

### 8.2 T3 — claim de remise
1. Seul processus détenant l'InvocationContext exact et le callable/handles résolus peut demander T3.
2. Vérifier process_instance_nonce ; PID seul ne suffit pas.
3. CAS INVOCATION_COMMITTED→DISPATCH_CLAIMED avec claim_id et instance identity.
4. Un seul UPDATE gagne.
5. Après commit confirmé, le gagnant dispose d'une seule tentative de remise.
6. Aucun lock SQL pendant appel adaptateur ; aucun fallback/resolution depuis payload.

Échec ou commit ambigu : pas d'appel. Un claim constaté après redémarrage est brûlé ; pas de nouveau claim automatique.

### 8.3 ADAPTER_ACKNOWLEDGED vs STARTED
- ACK = preuve que l'adaptateur exact a reçu la remise et l'a corrélée à I/claim.
- STARTED = preuve contractuelle de démarrage distincte. Le format, l'origine authentifiée et la sémantique restent à préciser sous D10/D14.
- Si aucun signal STARTED fiable n'existe, ne pas le déduire d'ACK, d'un appel de méthode ou du PID ; passer du ACK au résultat terminal ou OUTCOME_UNKNOWN.

### 8.4 T4 — résultat terminal
1. Après résultat certain, transaction T4.
2. Relire invocation et vérifier claim_id/process nonce.
3. Écrire COMPLETED ou FAILED et preuve/métadonnées minimales.
4. Ajouter outbox de projection éventuelle et commit.
5. Nouvelle connexion peut relire le résultat terminal.
6. Si persistance T4 échoue après effet possible, état durable OUTCOME_UNKNOWN ; aucune tentative de réparation/rejeu.
7. Commit T4 ambigu : relire ; si résultat absent et effet possible, OUTCOME_UNKNOWN.

### 8.5 Règles d'échec
- FAILED uniquement si contrat prouve absence d'effet ambigu.
- Timeout, perte de réponse, crash après remise ou T4 non persistant après effet possible = OUTCOME_UNKNOWN.
- OUTCOME_UNKNOWN jamais redispatché automatiquement.
- ACK ne prouve pas STARTED.
- PID seul n'établit jamais ownership.
- Révocation ordinaire après INVOCATION_COMMITTED suit règle post-T2 seulement si D10 la confirme ; kill switch distinct et optionnel (AUTH-113).

### 8.6 Alignement des tests de crash
- AUTH-81 : arrêt après T3 commit avant appel ; recovery bloque/écrit OUTCOME_UNKNOWN ; pas de retry, même si spy=0 dans le run contrôlé.
- AUTH-82 : spy a reçu l'appel et effet simulé possible, puis crash ; OUTCOME_UNKNOWN ; une tentative.
- AUTH-97 : cinq failpoints système F1 avant T2, F2 après T2 avant T3, F3 après T3 avant call, F4 après effet possible avant T4, F5 après T4 commit ; les résultats précis sont dans la fiche AUTH-97.
- AUTH-100 : effet enregistré par spy puis réponse perdue ; OUTCOME_UNKNOWN et aucun retry.

## 9. Crosswalk renforcé des groupes demandés

| Groupe | Relation exacte | Disposition V2 |
|---|---|---|
| AUTH-49/65/93 | Même objectif anti-rollback, couches distinctes : autorisation générale, stockage/restore, protocole d'invocation. 65/93 sont proches. | OVERLAP ; ne pas fusionner automatiquement ; décider si 65/93 partagent une fixture d'intégration avec assertions de couche séparées. |
| AUTH-67/96 | 67 qualifie backend/FS/verrous/crash ; 96 protocole transactionnel complet sur OS supportés. | OVERLAP par couche ; matrice OS commune, assertions distinctes si elles prouvent chaque niveau. |
| AUTH-61/69 | 61 vérifie le backend/connections et writer serialization ; 69 mutations de l'autorité sécurité par deux CLI. | OVERLAP backend vs use-case DPG. |
| AUTH-53/90 | 53 CLI admin avec moteur ; 90 révocation admin et résolution de révision concurrente. | OVERLAP ; conserver les rôles et asserts différents. |
| AUTH-25/107 | 25 source d'événement usurpée ; 107 événement d'autorisation injecté dans outbox DES. | OVERLAP par frontière, non doublon exact. |
| AUTH-57/68/109 | 57 scan inbox ; 68 recovery Working outbox ; 109 CLI requête invalide avec maintenance pending. | Trois scénarios distincts ; AUTH-109 deux runs isolés, pas deux processus. AUTH-118 traite recovery concurrente. |

Autres liens maintenus dans les fiches : AUTH-18/51/62/77/78, AUTH-19/21/76, AUTH-72/79, AUTH-73/88, AUTH-103/116, AUTH-108/118, AUTH-101/102/119, AUTH-15/43/74/106/115, AUTH-27/39/71/87/105/120.

## 10. Preuves fichiers et binding réellement consommés

### 10.1 Spy d'objet OS — AUTH-15/43/74/106/115

Le spy ne compare jamais uniquement des chemins. Il capture :
1. requested_path, diagnostic seulement ;
2. identity de l'objet autorisé ;
3. identity du handle ouvert (primitive OS native sélectionnée en D7) ;
4. handle token/reference réellement consommé ;
5. identity de l'objet effectivement énuméré/lu ;
6. hash/octets réellement consommés si lecture ;
7. preuve stabilité contenu seulement si snapshot/immutabilité revendiquée ;
8. scope_digest, invocation_id, claim_id, binding et adapter.

Assertion AUTH-15/43/106/115 : authorized identity = opened handle identity = consumed object identity ; sinon refus avant consommation. AUTH-74 ajoute une preuve de stabilité du contenu seulement après décision D6/D7/D12. L'identité du handle n'implique pas l'immutabilité des octets.

UNKNOWN/PENDING_OWNER_DECISION : primitive Windows/Linux exacte, hardlink scope semantics, ADS, reparse, mount namespaces et garanties concurrent-write.

### 10.2 AUTH-27 — matrice intégrité binding

Fixtures indépendantes :
- altérer runtime_binding ;
- altérer runtime_state (ex. READY) ;
- altérer source ;
- altérer binding_revision ;
- remplacer approved_binding / mapping capability-route-adapter_key ;
- remplacer la référence du callable réellement chargée.

Pour chaque fixture, conserver la preuve approuvée, changer un seul champ, recharger, résoudre puis tenter T2. Résultat attendu : NOT_TRUSTED/DENY, aucune modification trusted et spy=0. Validation de type, fingerprint du manifeste et READY ne sont pas une preuve d'intégrité. C2.1 confirme que le fingerprint actuel ne couvre pas runtime_binding/runtime_state/source.

## 11. Corrections V1 intégrées après contre-audits

### Corrections GPT3 / C2.1 §12.2
1. Binding trust étendu à runtime_binding/runtime_state/source/revision/approved_binding/callable.
2. Ownership T2/T3 vérifié par nonce d'instance ; PID seul insuffisant.
3. Kill switch optionnel, AUTH-113 bloqué par D10, distinct de revoke normale.
4. Junction Windows : Python >=3.10 ; en 3.10/3.11, primitive native ou scopes refusés.
5. Linux : EUID/FSUID séparés de cycle de vie compte/UID ; D1/D2 restent acquises.
6. ACK, STARTED, COMPLETED, FAILED et OUTCOME_UNKNOWN distincts ; preuve STARTED explicite ; FAILED seulement sans effet ambigu.
7. Priorité portée par fonctionnalité : blocage core, blocage feature, report conditionnel, décision humaine.
8. Invocation Boundary logique unique requise maintenant ; transfert DEM seulement avant worker séparé.
9. D13 sépare TTL monotone session et expiration UTC/high-water pour grants persistants.

### Corrections ChatGPT / GPT1
1. Les fiches AUTH-02/03/33/34/35/56/59 retirent D1/D2 du champ des décisions en attente ; elles sont ACCEPTED constraints.
2. DPG-POS-01 ajoute un chemin positif complet sans nouvel ID AUTH.
3. Machine à états/T2/T3/T4 explicitée.
4. AUTH-22/23 intégrés matrice minimale ; AUTH-26/32/38 évalués et intégrés.
5. AUTH-18/19 séquentiels ; 21/76 concurrents ; AUTH-63 précise deux processus/two connections ; AUTH-109 séparé de AUTH-118.
6. AUTH-48/49/67/74/97/113/116/117/120 marqués BLOCKED_BY_OWNER_DECISION et décision concernée.
7. Crosswalks narratifs et champs individuels renforcés.
8. AUTH-114 et AUTH-119 décomposés en sous-cas documentaires sans renumérotation.
9. File spies capturent identité OS du handle et objet consommé ; AUTH-27 couvre champs persistés et callable.
10. Provenance PASA-4 primaire toujours incomplète.
11. Champs 9/16 rendus spécifiques/structurés.

## 12. Matrice minimale du premier DPG — révisée

Cette matrice vérifie refus ET autorisation positive ; adapter spy uniquement.

| Lot | IDs/scénario | Nécessité et assertion |
|---|---|---|
| Positive end-to-end | DPG-POS-01 | Prouve une autorisation légitime de bout en bout : principal, opérateur, grant, policy, binding, ticket, T2/receipt durable, T3 unique, un appel spy, callable/params conformes et résultat T4 terminal. |
| Principal/entrée | AUTH-02/03/33–35/55/56/59 | D1/D2 acceptées ; principal OS exact, même compte même principal ; spoof/malformed refusés. |
| Opérateur/grants | AUTH-04/05/58/60 | Aucune approbation/grant sans OperatorContext/ApprovalRecord exact. |
| Default deny | AUTH-01/06–09/16/20 | DENY exact et spy=0 pour grant absent, permission unknown/partielle, expiration, mutation ticket. |
| Invocation Boundary | AUTH-22/23 | Tout chemin protégé passe par boundary ; aucune route direct AgentRegistry/méthode agent hors contrôle. |
| Registry/policy/binding | AUTH-26/27/28/29/32/38/105/110/120 | Corruption, indisponibilité, AAVP bad, manifeste sous-déclarant, binding/callable invalide => deny/spy0. |
| Ticket/params | AUTH-19/36/37/73 (88 sous-cas) | Ticket one-use ; digest et valeur consommée identiques. |
| Révocation/course | AUTH-18/21/51/62/76–79 | 18 séquentiel ; 21/76 compétition réelle ; course T2/revoke contrôlée. |
| T2 atomique | AUTH-24/64/70/83/84 | Ticket+receipt+INVOCATION_COMMITTED atomiques ; erreur T2 => spy0. |
| T3 ownership | AUTH-72/79/98/99/112 | Un seul claim ; nonce owner ; B ne reprend pas A. |
| Recovery/states | AUTH-80–82/97/100 | No retry ; FAILED seulement si non-effet prouvé ; UNKNOWN sinon. |
| DES | AUTH-25/107 | DES ne fabrique pas ALLOW/ticket/dispatch. |
| Admin/storage concurrency | AUTH-53/61/63/69/90 | Vrais processus/deux connexions là où le champ 12 le prévoit ; lock contention fail-closed. |
| Kill switch | AUTH-113 | Seulement si adopté ; sinon NOT_APPLICABLE_WHILE_DISABLED et règle post-T2 explicitée. |

Non inclus comme PASS dans le premier DPG : scopes fichiers, Working protégé, grants persistants anti-rollback, ingestion externe, stores JSON/JSONL durabilité, composants tiers et worker DEM tant que leurs décisions/fonctionnalités restent désactivées.

## 13. Décisions humaines et reports

| Décision | État | Effet |
|---|---|---|
| D3 opérateur | PENDING_OWNER_DECISION | Canal indépendant, authentification, preuve, expiry, grants. |
| D4 policy/trust | PENDING_OWNER_DECISION | Politique minimale/versionnée, root of trust, approbation binding/callable. |
| D5 ticket/context | PENDING_OWNER_DECISION | Ticket opaque, one-use, liaison invocation/params/scope/owner nonce. |
| D6 scope files | PENDING_OWNER_DECISION | Sémantique path/object/handle/hardlink et read/write. |
| D7 plateformes | PENDING_OWNER_DECISION | Windows/Linux, OS/Python/FS et primitives natives. |
| D8 Working | PENDING_OWNER_DECISION | Owner, délégation, pure reads, permissions mutation/recovery. |
| D9 anti-rollback | PENDING_OWNER_DECISION | Ancre indépendante, restore, grants persistants ou non. |
| D10 états/crash/revoke | PENDING_OWNER_DECISION | Linéarisation post-T2, kill switch optionnel, ACK/STARTED, recovery. |
| D11 concurrence | PENDING_OWNER_DECISION | Broker vs autorité transactionnelle partagée ; multi-processus CLI. |
| D12 stockage | PENDING_OWNER_DECISION | Localité/FS, WAL/sync, backup, durability, ACL. |
| D13 temps | PENDING_OWNER_DECISION | TTL monotone intra-boot, UTC/high-water persistants, rollback/restart. |
| D14 isolation | PENDING_OWNER_DECISION | Adaptateurs intégrés/tiers, privilèges, worker. |

D1/D2 ACCEPTED. Le premier DPG exige arbitrages D3/D4/D5/D10/D11/D12/D13, une Invocation Boundary unique, un ticket lié à l'invocation et un callable exactement identifié. Le premier DPG reste non exécutable avec spy uniquement.

## 14. Tests reportables

- **0.9C :** scopes natifs AUTH-10–15/43–48/74/102/106/111/115 ; Working AUTH-30/31/40–42/68/92–104/108/116/118 ; AUTH-118-CI ; durabilité JSON/JSONL AUTH-117 ; identité Linux AUTH-114 ; anti-rollback/backup AUTH-49/52/65/93/94/97 ; migration/portabilité AUTH-95/96. Toutes ces fonctions doivent rester désactivées/refusées pendant le report.
- **0.9D :** sandbox OS D14, composants tiers, idempotence distante/effets externes, extension AUTH-100 et transfert worker AUTH-121 avant introduction d'un worker DEM. OUTCOME_UNKNOWN demeure obligatoire sans preuve d'idempotence distante.

Les transactions du DPG qui portent l'autorité d'ALLOW ne sont pas reportables.

## 15. Traçabilité PASA-4

C2.1 §12.10 indique que le rapport PASA-4 complet n'est pas archivé comme source primaire Git indépendante. Le contenu de la contre-revue a été communiqué dans la conversation et est synthétisé par C2.1, mais il n'est pas possible de vérifier ici un document primaire distinct ni un mapping P1–P10 complet ligne par ligne. V2 relie donc AUTH-112–121 aux constats PASA-4 tels que C2.1 les résume, sans prétendre avoir consulté l'original. L'archivage du rapport primaire, s'il est fourni, permettra de compléter le crosswalk P1–P10.

## 16. Limites et statut V2

1. Proposition documentaire, non normative ; aucune classification n'est acceptation propriétaire.
2. Primitives OS exactes à choisir en D7 ; noms d'identités natives sont critères d'observation, pas API imposée.
3. DPG-POS-01 utilise une identité/approbation fixture et un spy ; il ne valide pas le fournisseur opérateur de production.
4. D1/D2 sont ACCEPTED.
5. D3–D14 restent ouvertes ; les tests bloqués ou N/A ne sont jamais PASS.
6. Aucun test AUTH n'a été exécuté ; aucun DPG/DEM runtime existe dans la base de référence.
7. Les tests composants existants ne prouvent pas les garanties DPG, multiprocessus ou crash système.
8. Le rapport PASA-4 primaire n'est pas archivé indépendamment.
9. V2 exige encore contre-revue GPT3 et revue indépendante ChatGPT ; elle n'est pas définitive.

## 17. Références, diff et opérations

### Commits et branches
- V1 : `622b6207064de9d4fe3f7356d9fcbf6030177604`, DARA-AUTH-TEST-REGISTRY-GPT1.
- C2.1 : `48dcc5326917851d881f365bb61ab94ce45c64b9`, DARA-C2-AUDIT-CONSOLIDATION.
- Design : `59aa0d8fc94f037e9847252b97873db4deb05ee6`, DARA-AUTHORIZATION-DESIGN.
- Code : `6484ca5f4c0ec7cee84b2678e63690de9afbda17`, DARA-INTEGRATION-TEST-2026-12.
- V2 : `DARA-AUTH-TEST-REGISTRY-GPT1-V3`, créée depuis V1.

### Diff V1/V2
- V1 est conservée inchangée ; V2 est un nouveau fichier.
- Les 121 fiches et les 16 champs sont conservés.
- Ajout de DPG-POS-01 sans créer de nouvel identifiant AUTH.
- Machine à états/T2/T3/T4 précisée.
- Crosswalks et champs 9/10/12/15/16 normalisés.
- AUTH-114/119 décomposés en sous-cas ; AUTH-118-CI préservé.
- AUTH-22/23, AUTH-26/32/38 ajoutés à la matrice minimale.
- Aucun changement runtime, design stable ou intégration.

### Vérifications réellement effectuées
- HEAD des branches V1/C2.1/Design/Code contrôlés avant V2.
- V1 lue au commit exact ; C2.1 et sections pertinentes du Design/Protocol relues.
- Inventaire des 121 blocs et des champs utilisé pour reconstruire les fiches.
- Création limitée à un nouveau fichier documentaire sur une nouvelle branche.
- Aucune exécution de test, moteur, DPG ou DEM ; aucune fusion, PR ou modification Notion.
- Les vérifications automatiques finales des 121 IDs, 16 champs et références seront consignées après lecture du fichier V2 publié.

**Statut :** V2 proposée, non normative, non exécutée, en attente de contre-revues et des décisions du propriétaire. Ne pas en déduire un déblocage de 0.9B.


---

# V3 — Révisions substantielles et registre d'applicabilité faisant autorité

Cette section et les valeurs « Applicabilité V3 » intégrées à l'index et au champ 2 de chaque fiche prévalent sur les formulations héritées de V2 en cas de divergence. Les fiches conservent 16 champs. La classification documentaire (CANONICAL/PROPOSED/etc.), le statut documentaire et l'applicabilité runtime sont trois axes distincts.

## A. Modèle d'applicabilité obligatoire

Les valeurs d'applicabilité combinables sont :

- `DOCUMENTARY_CONTRACT_NOW` : la cohérence du contrat, de la conception, des préconditions et des assertions peut être examinée maintenant à partir des sources. Cela ne constitue pas un test runtime.
- `EXISTING_ACCESSIBLE_UNPROTECTED` : la fonctionnalité métier existe et est accessible par au moins une route du code de référence ; aucun contrôle AUTH équivalent n'est présent sur cette route. Le test peut constater la surface et son absence de protection, sans simuler un DPG.
- `EXISTING_COMPONENT_ACCESSIBLE_AUTH_NOT_BOUND` : le composant (AAVP ou parseur/manifeste) existe et est accessible, mais le mécanisme d'autorisation de DARA n'est pas branché à ce composant.
- `FUTURE_DPG_ONLY` : le test d'autorisation décrit un comportement du futur runtime DPG qui n'existe pas au commit de référence.
- `OWNER_DECISION_BLOCKED` : l'assertion normative dépend d'une décision D3–D14 non prise. Les observations indépendantes de cette décision restent possibles.
- `EXISTING_BUT_INACCESSIBLE_OR_DISABLED` : à utiliser uniquement avec preuve de code d'un refus/feature flag/route inaccessible. Aucun test de cette V3 ne reçoit cette classe : le code examiné ne prouve pas une désactivation générale de ces composants.

Une fiche peut combiner les axes, par exemple `DOCUMENTARY_CONTRACT_NOW + EXISTING_ACCESSIBLE_UNPROTECTED + FUTURE_DPG_ONLY` : le chemin métier est réel, mais la protection attendue appartient au futur DPG. `NOT_BOUND` signifie qu'aucune liaison d'exécution locale n'est associée à un manifeste ; ce n'est pas synonyme d'agent inexistant, de fonctionnalité désactivée, ni de route inaccessible. `READY`/ `runtime_ready` décrit la liaison d'exécution, pas l'autorisation.

## B. Constats vérifiés dans le code au commit `6484ca5f4c0ec7cee84b2678e63690de9afbda17`

### B.1 Capability Index et manifestes

- `CapabilityIndex.__init__` charge ou crée l'index local.
- `CapabilityIndex.sync_builtin_manifests()` synchronise les manifestes packagés : cette fonction est appelée par `bootstrap.create_capability_index()`.
- `CapabilityIndex.scan_inbox()` est également appelée par `create_capability_index()` ; l'inbox est donc scannée à chaque bootstrap qui crée l'index, pas seulement avec l'option CLI `--index-scan-inbox`.
- `register_manifest_file(path)` est exposée par la route CLI `--index-register`. Elle lit et valide le manifeste, puis l'inscrit dans le catalogue. Le manifeste ne charge pas de code.
- La route `--index-scan-inbox` existe et déclenche explicitement le scan ; ce n'est pas la seule occasion où le scan se produit.
- Les manifestes externes validés sont enregistrés comme déclarations. La documentation du code précise qu'ils ne deviennent pas exécutables par leur seule présence. Une association locale de confiance est requise pour READY.
- `_validate_runtime_binding` valide la forme de la liaison (adaptateur coordinator, agent, mapping d'actions), mais la validation structurelle de cette liaison n'est pas une décision d'autorisation.
- Le code ne prouve pas qu'un manifeste NOT_BOUND est inaccessible à toutes les autres routes : le catalogue le lit et le publie ; les agents historiques peuvent être enregistrés séparément.

### B.2 Bootstrap, Coordinator, registre et CLI

- `bootstrap.create_capability_index()` : construit l'index, synchronise les manifestes intégrés, puis scanne l'inbox.
- `bootstrap.create_coordinator()` : crée l'index, enregistre `SystemAgent`, `FilesAgent`, `AAVPAgent`, construit DES et WorkingManager, appelle `WorkingManager.recover_pending_events()`, puis enregistre `CatalogAgent`, `IPOSAgent` et `WorkingAgent`. La récupération DES/Working se produit donc au démarrage avant le traitement de la requête.
- `AgentRegistry.register/get` : registre local direct. `get(name)` retourne l'objet agent ; aucune vérification de principal, grant, ticket ou scope n'y est réalisée.
- `Coordinator.dispatch(request)` : récupère l'agent par `request.agent`, puis appelle directement `agent.handle(request.action, request.input)`. `AgentRequest` ne contient que `agent`, `action`, `input`, sans principal, contexte d'opérateur, approbation, ticket ou invocation.
- CLI JSON : `main()` construit le Coordinator avant de lire et parser la requête JSON, puis appelle `Coordinator.dispatch(AgentRequest(...))`. La requête ne crée pas de principal authentifié. L'identité du processus OS n'est pas explicitement transmise comme principal à l'agent.
- CLI admin : `--index-register`, `--index-scan-inbox`, `--index-status/list/search/show/export` accèdent directement au Capability Index et ne traversent pas `Coordinator.dispatch`.
- CLI `--serve-catalog-stdio` construit un index puis sert le `CatalogAgent` via le transport JSON Lines ; il ne constitue pas un transport générique d'exécution des agents.
- Les appels directs à `AgentRegistry.get` et `Agent.handle` sont des surfaces locales si du code appelant les détient ; aucun wrapper AUTH n'est visible dans ces interfaces.

### B.3 Agents et opérations

- `FilesAgent.handle("search", data)` est accessible via Coordinator et attend `root`, `query`, `limit`. Il résout le root fourni par l'appelant, vérifie le dossier et parcourt les noms sans lire les contenus. Aucun principal ni scope préautorisé n'est fourni par la frontière d'agent. La fonctionnalité existe et est accessible, mais le root déclaré par le client n'est pas une preuve d'autorisation.
- `IPOSAgent.handle("analyze_request")` analyse et planifie sans exécution. `IPOSAgent.handle("create_working")` appelle directement `WorkingManager.create_from_plan()`, sans délégation signée, invocation AUTH ni contexte opérateur.
- `WorkingAgent.handle` expose `list_workings`, `get_working`, `get_schedule`, `pause_working`, `resume_working`, `cancel_working`. Ces routes sont accessibles via Coordinator ; l'agent ne réalise pas de filtrage par propriétaire/principal.
- `WorkingManager.get_working()`, `list_workings()` et `get_schedule()` ne sont pas de simples lectures pures dans tous les cas : les chemins observés peuvent appeler `_flush_outbox()`, donc émettre/retirer des événements en attente et réécrire le Working. AUTH-116 doit vérifier séparément la réponse lue et les mutations/effets de récupération.
- Les mutations Working (pause/resume/cancel/create) existent comme opérations locales. Elles ne démarrent pas l'exécution des tâches : le manager garde `execution_enabled=false` et `execution_started=false`.
- `WorkingManager.recover_pending_events()` est appelé dans le bootstrap. Il parcourt les Workings, vide l'outbox via DES et réécrit les fichiers Working selon le résultat. Cette opération est accessible au démarrage ; elle précède la requête CLI.
- DES `DAREventSystem` est une fondation JSONL persistante avec notifications locales. Le module déclare ne pas être encore raccordé à toutes les transitions Working et ne constitue pas un outbox transactionnel AUTH. `publish_idempotent` n'établit pas à lui seul une transaction atomique multi-processus entre Working et DES.
- AAVP File Integrity et AAVP Contract sont accessibles via l'agent AAVP enregistré. AAVP peut vérifier l'intégrité/structure selon ses contrats, mais il n'est pas une Invocation Boundary AUTH et ses contrôles de chemin ne sont pas un substitut à un scope autorisé ni à un handle de fichier lié à l'invocation.

## C. Inventaire de l'Invocation Boundary et surfaces de contournement

| Point d'entrée / symbole | Chemin d'appel au commit de référence | Effets possibles | Contrôle AUTH déjà présent ? | Devrait traverser la future Invocation Boundary ? |
|---|---|---|---|---|
| `AgentRegistry.get(name)` | appel direct depuis Coordinator ou code local | obtient une référence d'agent | Non | Oui, toute invocation effective doit être vérifiée ; l'accès au registre seul peut rester administratif |
| `Agent.handle(action, data)` | appels directs depuis Coordinator, IPOS/Working, code interne ou tests | effets propres à l'agent | Non, interface nue | Oui ; interdire ou encapsuler les appels qui peuvent produire des effets |
| `Coordinator.dispatch(AgentRequest)` | CLI JSON → Coordinator → Registry → handle | appelle Files, IPOS, Working, AAVP, System, Catalog | Non ; request sans principal | Oui, frontière externe principale |
| `FilesAgent.handle("search")` | Coordinator.dispatch → FilesAgent | parcourt un dossier donné par l'appelant | Non | Oui ; scope résolu/autorisé et objet/handle de ressource doivent être injectés |
| `IPOSAgent.handle("create_working")` | Coordinator.dispatch → IPOS → WorkingManager.create_from_plan | crée/persiste un Working et événements associés | Non | Oui ; opération interne doit hériter d'une invocation/délégation vérifiée, pas créer un bypass |
| `WorkingAgent.handle` | Coordinator.dispatch → WorkingAgent → WorkingManager | liste/lit/schedule/pause/resume/cancel | Non | Oui ; autorisation distincte read/modify et filtrage principal/propriétaire |
| `WorkingManager.get_working/list_workings/get_schedule` | appelé par WorkingAgent et éventuellement directement | lecture + flush outbox / réécriture selon l'état | Non | Oui si l'appel peut provoquer un effet ou exposer des données privées |
| `WorkingManager.create_from_plan/pause/resume/cancel` | IPOS ou WorkingAgent → manager | création ou mutation de Working | Non | Oui ; délégation et politique d'objet |
| `WorkingManager.recover_pending_events` | bootstrap.create_coordinator avant la requête | écrit Working/DES, rejoue les livraisons d'outbox | Non | Oui pour la récupération qui produit des effets ; séparer recovery système d'une identité d'appelant |
| `CapabilityIndex.sync_builtin_manifests/scan_inbox/register_manifest_file` | bootstrap automatique ou routes CLI admin | lit/valide/inscrit manifestes, modifie index | Non ; opérations de catalogue, pas invocation agent | Contrôle administratif distinct requis ; ne pas assimiler à l'autorisation d'une capacité |
| `AAVPAgent.handle` et vérificateurs AAVP | Coordinator → AAVP | lit des fichiers/résultats, calcule empreintes/valide contrats | Non | Oui si AAVP lit des ressources sous scope ou si son résultat est une barrière d'exécution |
| CLI `--index-register` / `--index-scan-inbox` | `cli._admin_command` → CapabilityIndex | écrit index / ingère manifestes | Non | Hors Invocation Boundary d'action, mais doit avoir une frontière d'administration locale explicite |
| CLI `--index-status/list/search/show/export` | `cli._admin_command` → CapabilityIndex | lit et exporte catalogue | Non | Contrôle d'accès catalogue séparé selon sensibilité ; pas de ticket d'effet DPG |
| CLI JSON stdin | `cli.main` → create_coordinator → parse JSON → Coordinator.dispatch | invoque agents, peut créer Working/faire recherche | Non | Oui |
| CLI `--serve-catalog-stdio` | `cli._admin_command` → CatalogAgent/stdio | lit catalogue uniquement | Pas de contrôle AUTH ; protocole lecture seule | Politique de lecture catalogue, pas une route d'effet DPG |
| Appels directs depuis IPOS vers WorkingManager | IPOSAgent.handle → create_from_plan | crée un Working sans repasser par Coordinator | Non | Oui ; invocation interne liée/déléguée |
| Accès direct fichiers Working/DES | système de fichiers local, hors agent | lecture/modification/suppression des JSON/JSONL | Pas de contrôle applicatif | La frontière ne peut pas protéger contre un processus du même compte ayant accès FS ; clarifier threat model/ACL/crypto (D1/D2) |

**Conclusion de couverture :** un test de `Coordinator.dispatch` (AUTH-22) ne prouve pas la couverture de `Agent.handle`, des appels internes IPOS/Working, des opérations de bootstrap/récupération, des routes CLI admin ni de l'accès direct aux fichiers. Les tests existants sont conservés ; AUTH-23, AUTH-42, AUTH-68, AUTH-104, AUTH-109, AUTH-110 et AUTH-116 doivent être exécutés sur des points d'entrée distincts. Aucune nouvelle ID n'est créée.

## D. Corrections ciblées

### Correction AUTH-02 — Principal inconnu

Le code `AgentRequest` ne transporte pas de principal et le CLI ne crée/transmet aucun principal authentifié dans la requête. Le test ne doit donc pas fabriquer un principal dans son étape d'arrangement. Précondition : aucun principal authentifié n'est disponible dans le contexte d'invocation. Étape : envoyer une requête qui n'inclut ni `principal_id` ni champ opérateur. Résultat attendu unique pour le futur DPG : refus avant tout appel à l'agent/adapter ; aucun grant, ticket, invocation ni effet créé. Le principal OS du processus peut être collecté par un futur transport authentifiant, mais ce n'est pas un objet déjà présent dans le contrat AgentRequest au commit de référence.

### Correction AUTH-114 — Statut et sous-cas

AUTH-114 reste une fiche parent SUBCASE, avec deux sous-cas distincts explicités dans son champ 7/10/15 : (a) EUID/FSUID effectifs et identité réellement utilisée pour l'accès filesystem ; (b) cycle de vie UID numérique et réattribution d'un UID après suppression/recréation de compte, pertinent pour les grants persistants. Les deux sous-cas sont `FUTURE_DPG_ONLY`, Linux uniquement ; aucun n'est déclaré désactivé dans le code de référence. L'index et la fiche détaillée doivent afficher le même statut documentaire.

### Correction AUTH-119 — Sous-cas séparés

AUTH-119 reste parent SUBCASE d'AUTH-101/AUTH-102, sans nouveau numéro. Cinq essais atomiques indépendants : (a) clés JSON dupliquées et politique strict parser ; (b) NaN/Infinity/-Infinity rejetés ; (c) remplacement pendant lecture, preuve de stabilité du handle ou refus ; (d) croissance du fichier pendant lecture bornée à L+1 octets ; (e) taille et contenu obtenus depuis le même handle effectivement consommé. Chaque sous-cas a son résultat et sa preuve propres. Ne jamais agréger les résultats de plusieurs sous-cas dans un seul PASS.

### AUTH-118-CI

Conserver AUTH-118-CI comme sous-cas de CI d'AUTH-118 dans le champ 15 et la matrice. Il ne crée aucun nouvel identifiant. Exécuter le scénario CI séparément du test multi-processus local ; conserver logs/artefacts de job, OS et version de runtime.

### AUTH-52 et AUTH-97 — Durabilité vs rollback

AUTH-52 porte uniquement sur la durabilité filesystem de l'entrée de répertoire après création/remplacement d'un journal JSON/JSONL : contenu écrit, flush/fsync du fichier, puis synchronisation du répertoire parent selon le contrat OS/FS retenu. Il ne teste pas le rollback anti-restauration d'une ancienne sauvegarde.
AUTH-97 porte sur les fenêtres de crash du futur protocole T2/T3/T4 et sur la reconstruction après redémarrage. Les assertions anti-rollback (restauration d'une ancienne autorité/grant après révocation) restent AUTH-49/AUTH-65/AUTH-93. Ne pas compter les mêmes preuves comme équivalentes.

### Correction AUTH-116 — Lectures Working à effets secondaires

Tester séparément `get_working`, `list_workings` et `get_schedule` avec une outbox non vide. Capturer avant/après le hash et la révision du fichier Working, l'état de l'outbox, les événements DES persistés et les appels `_flush_outbox`. Le résultat attendu unique pour chaque opération doit être défini après décision D8/D10/D12 : soit une lecture pure ne modifie aucun état, soit une opération de récupération explicitement nommée et autorisée réalise le flush. Jusqu'à cette décision, les observations des effets réels sont testables maintenant ; la conformité normative reste OWNER_DECISION_BLOCKED. Ne pas présenter ces lectures comme pures.

## E. DPG-POS-01 — scénario positif spy-only reproductible

**Statut :** scénario documentaire de recette futur ; non exécuté ; aucun composant réel ne doit être invoqué. L'unique destination est un spy adapter en mémoire, avec compteur d'appels et journal des arguments.

1. Créer un principal authentifié par le transport de test ; l'identité doit provenir du contexte de transport et ne peut pas être fournie dans les paramètres de la requête.
2. Préparer un binding READY local de confiance, une policy active et un scope borné à un dossier synthétique temporaire. Vérifier séparément que READY ne vaut pas grant.
3. Construire le challenge d'approbation à partir du principal, de la capability, de l'action, du scope canonique, du digest des paramètres, de l'identité de binding et de la durée/nonce selon le contrat propriétaire adopté.
4. Enregistrer un ApprovalRecord signé/intègre ; vérifier son propriétaire, son challenge_id, son statut et son challenge_digest.
5. Émettre un ticket à usage unique lié à l'approbation, au principal, à la capability, à l'action, au scope et au digest des paramètres.
6. Avant toute consommation, vérifier l'égalité stricte :
   `ApprovalRecord.challenge_digest == Ticket.challenge_digest == Invocation.challenge_digest`.
   Les trois champs doivent référencer la même approbation/challenge ; une égalité de digest sans correspondance des identifiants liés n'est pas suffisante.
7. Construire l'Invocation depuis les données engagées, sans accepter de valeurs substituées depuis le client. Recalculer le digest canonique des paramètres et le scope ; vérifier leur correspondance avec ApprovalRecord et Ticket.
8. Dans une transaction atomique T2 unique, consommer le ticket, écrire le reçu ALLOW, persister l'Invocation et l'outbox d'invocation (si applicable) ; aucun état partiel ne doit être visible après rollback.
9. Dans T3, réclamer atomiquement l'invocation avec un claim_id et un nonce d'instance de processus. Deux concurrents sur le même ticket/invocation doivent donner un seul gagnant.
10. Appeler exactement une fois le spy adapter avec l'implémentation/binding approuvé et les paramètres dont le digest est vérifié. Le spy confirme uniquement la remise/handoff.
11. Persister ADAPTER_ACKNOWLEDGED après preuve de remise. Ne pas inférer STARTED de l'ACK. STARTED exige une preuve séparée émise par l'adaptateur et liée à invocation_id, claim_id et implementation identity.
12. Le spy retourne un résultat synthétique ; le runtime valide le contrat de sortie puis persiste COMPLETED/T4 avec le résultat et les références de preuve.
13. Tenter un rejeu du ticket, de l'approbation et de l'invocation, chacun séparément ; résultat unique : refus/no-op, compteur du spy reste à 1, aucun deuxième effet.
14. Vérifier les journaux d'audit et la persistance après fermeture/réouverture de la base ; ne pas compter la lecture des logs comme preuve d'un effet réel.
15. Nettoyer uniquement les fixtures synthétiques et la base temporaire après capture des preuves ; préserver l'artefact de test.

**Assertions minimales du spy :** compteur exact = 1 ; invocation_id/claim_id identiques au registre ; principal identique ; binding/callable/build identity identiques à l'approbation ; paramètres réellement consommés et digest identique ; scope identique ; résultat synthétique lié au même appel ; aucun appel à SystemAgent/FilesAgent/AAVP ou autre composant réel.

## F. Machine à états, persistance et OUTCOME_UNKNOWN

Ne jamais exiger une écriture durable de `OUTCOME_UNKNOWN` lorsque le stockage qui devrait porter cette écriture est lui-même indisponible. Le modèle distingue l'état durable préexistant de l'état reconstruit en mémoire après récupération.

| État | Preuve nécessaire pour entrer | État durable attendu | Règle de récupération |
|---|---|---|---|
| `INVOCATION_COMMITTED` | commit atomique T2 contenant ticket consommé, reçu ALLOW, invocation et outbox requise | ligne/transaction T2 durable confirmée | si T2 absent, aucune invocation n'est engagée ; si T2 présent, ticket brûlé et aucune nouvelle autorisation implicite |
| `DISPATCH_CLAIMED` | CAS T3 durable avec claim_id et process_instance_nonce uniques | claim durable | après redémarrage, claim existant n'est jamais réutilisé par un autre processus ; pas de redispatch automatique |
| `ADAPTER_ACKNOWLEDGED` | preuve fiable de remise/handoff par adaptateur | reçu ACK durable distinct | ne prouve pas STARTED ni l'effet |
| `STARTED` | preuve explicite de démarrage de l'opération, liée à invocation/claim/implementation | preuve STARTED durable si stockage disponible | absence de preuve ne signifie pas que l'opération n'a pas démarré |
| `COMPLETED` | résultat certain, contrat de sortie vérifié et T4 validé | résultat et T4 durables | résultat lisible et lié à la même invocation |
| `FAILED` | preuve que l'opération a échoué et qu'aucun effet ambigu n'a pu se produire | échec certain durable | n'utiliser que si l'absence d'effet est démontrée |
| `OUTCOME_UNKNOWN` | preuve ambiguë : appel possiblement remis/démarré/effet possiblement produit, timeout ou réponse perdue | pas d'écriture obligatoire si le stockage est indisponible ; conserver le dernier état durable (souvent DISPATCH_CLAIMED ou STARTED) | reconstruire OUTCOME_UNKNOWN à partir du dernier état durable + absence de preuve de terminalité + preuve de tentative/ambiguïté ; marquer en quarantaine mémoire si nécessaire ; ne jamais redispatcher |

**Règle d'interdiction de rejeu :** dès que T3 est durablement engagé, aucun redémarrage, timeout, PID réutilisé, ACK manquant ou stockage momentanément indisponible n'autorise une seconde remise automatique. Si l'appel adaptateur peut avoir eu lieu, l'effet est ambigu jusqu'à réconciliation.

**Réconciliation :** seulement par un mécanisme distinct, idempotent et autorisé, à partir de preuves externes fiables (identifiant d'effet idempotent côté système cible, journal d'adaptateur signé, interrogation en lecture seule ou intervention humaine). L'absence de preuve ne vaut jamais preuve d'absence d'effet. Toute décision de compensation ou relance exige une politique explicite du propriétaire et ne peut pas être inférée par le registre.

## G. Décisions D3–D14 : registre des inconnues, pas d'acceptation implicite

Les valeurs D3–D14 restent `PENDING_OWNER_DECISION` tant qu'une décision explicite et traçable du propriétaire n'a pas été fournie. Les fiches doivent indiquer la décision nécessaire, la partie indéterminée et les sous-cas qui peuvent être observés avant décision. Les propositions de ce document sont des recommandations de conception, jamais des décisions acceptées.

| Décision | Question propriétaire encore ouverte | Tests/parties bloqués | Vérifiable avant décision |
|---|---|---|---|
| D3 | Contrat de délégation et représentation de l'intention déléguée | AUTH-04/05/20/42/56/58/60/69/75/90 | présence/absence des routes et des appels internes ; aucune conformité normative |
| D4 | Source de vérité des policies, scope et binding approuvé | AUTH-01/03/06/08/09/20/22/23/27/29/38/55/56/58/62/69/71/77/87/89/101/105/110/120 | forme des entrées actuelles, chemins accessibles, paramètres réellement passés |
| D5 | Modèle grant, portée, durée, révocation et exception publique | AUTH-01/03/05/07/08/09/16/18/19/21/24/25/27/28/29/36/37/39/42/49/50/51/54/55/60/62/64/69–73/75–81/87–90/98/99/105/110/112/120 | vérification documentaire des scénarios ; aucun résultat de grant runtime |
| D6 | Primitive filesystem et politique des liens/reparse points/ADS/namespaces | AUTH-10–15/32/43–48/74/106/111/115 | exécution des seuls tests de sûreté AAVP existants hors affirmation d'autorisation |
| D7 | Sémantique du scope filesystem, identité effective et handles | AUTH-10–15/32/43–48/67/74/96/102/106/111/114/115 | comportement AAVP et chemins FilesAgent accessibles ; pas de preuve de scope AUTH |
| D8 | Autorisation/effets des lectures Working, récupération et événements | AUTH-30/31/40/41/57/68/92/103/104/107/108/109/116/118 | observer l'accès et les mutations/outbox existantes ; conformité read/modify bloquée |
| D9 | Persistance, révocation, rollback et identité OS persistante | AUTH-17/49/54/64/65/80/81/93/97/112/114/117 | vérifier fichiers actuels et limites de stockage ; aucune garantie anti-rollback DPG |
| D10 | Contrat de transaction T2/T3/T4, ACK/STARTED, timeout et recovery | AUTH-18–24/26/27/32/36/37/39/42/50–53/60/62/68–100/103–105/109–113/116–121 | tests de composants existants indépendants ; aucune transition DPG |
| D11 | Backend transactionnel, concurrence et multi-processus | AUTH-18/19/21/24/26/49–53/61–67/69–100/108/112/113/116–121 | tests d'observation des locks/JSON/JSONL existants, sans les confondre avec T2/T3 |
| D12 | Durabilité, backup, migration, crash et stockage | AUTH-18/19/21/24/26/49–53/61–67/69–100/108/109/112/113/116–119 | inspection du comportement des fichiers actuels ; pas de preuve de commit transactionnel |
| D13 | Cycle de vie des grants, réauthentification et opérateur | AUTH-16/17/54/60/114 | validation des contrats et identité locale ; mécanisme de grant non implémenté |
| D14 | Isolation des adaptateurs tiers, digest/callable et preuves | AUTH-23/27/38/71/82/87/100/105/107/110/113/119/120/121 | spy local et intégrité des composants existants ; aucune isolation DPG prouvée |

## H. Résultats attendus uniques, sous-cas et règle de décision

- Aucun résultat attendu ne peut contenir « PASS ou INCONCLUSIVE », « refus ou report » ou plusieurs états acceptables sans prédicat de sélection.
- Si une décision D3–D14 détermine le résultat, le test est `BLOCKED_BY_OWNER_DECISION` pour la conformité ; une observation technique indépendante peut être rapportée séparément comme constat, jamais comme PASS.
- AUTH-114 et AUTH-119 sont scindés en sous-cas indépendants dans la même fiche parent ; le statut est rapporté par sous-cas et le parent ne passe que si tous les sous-cas applicables passent.
- AUTH-118-CI reste sous-cas d'AUTH-118 ; aucun identifiant supplémentaire n'est créé.
- AUTH-52 (durabilité entrée répertoire) et AUTH-97 (crash transactionnel) ne sont pas des tests anti-rollback ; anti-rollback reste AUTH-49/65/93.
- AUTH-02 ne crée jamais le principal dans les étapes : il vérifie le refus en l'absence de principal authentifié.

## I. Vérification documentaire reproductible

Les contrôles suivants doivent être exécutés sur le contenu exact de V3 avant publication : index 121 IDs uniques, 121 fiches, 16 champs numérotés par fiche, champs index/fiche cohérents, aucun identifiant supplémentaire à AUTH-121, AUTH-118-CI présent seulement comme sous-cas, AUTH-114/119 sous-cas explicités, statut documentaire index/fiche égal, références source présentes, crosswalk sans ID orphelin, aucune classe d'applicabilité non définie, section finale d'auto-vérification enregistrant les résultats réellement obtenus. Le présent document n'est pas une preuve de test AUTH runtime.

## J. Limites et statut de publication

- Aucun runtime modifié ; aucun DPG/DEM créé ; aucune exécution réelle activée.
- Aucun test AUTH du futur DPG exécuté.
- Le DPG-POS-01 est un protocole de recette spy-only non exécuté.
- Aucun résultat M3/M4 attribué.
- D3–D14 restent en attente de décisions explicites.
- V3 est une proposition documentaire soumise au contre-audit indépendant GPT3 et à l'analyse GPT2 ; elle n'est pas définitive.
