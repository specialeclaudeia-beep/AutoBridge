# Pilotes AAAP et interface AAVP

**PROPOSAL — NOT APPROVED** · 15 décembre 2026 · Revue documentaire · NON_EXECUTED

| Profil | Point à vérifier avant réalisation |
| --- | --- |
| [System, P1 §1](SYSTEM.md) | Distinguer action locale et capacité publique. Associer chaque valeur à un témoin indépendant. |
| [Files, P2 §1](FILES.md) | Décider du rang avant la limite et différencier le nombre retourné de la couverture du parcours. |
| [Remise AAVP, P3 §§1–3](AAVP.md) | Relier la sortie produite à la cible lue, au rapport et à la réception. |

Les extraits conservent les repères des documents de conception. Les identifiants de scénario et de contrôle ne prouvent aucun essai. Les sections d’exemples et de comparaison des lots sont exclues.

## Arbitrages des pilotes

Extrait du §10 de la proposition de structure AAAP de GPT5.


| ID | Décision | Blocage levé | Portée minimale |
| --- | --- | --- | --- |
| D-01 | Statut, identifiant et version du contrat AAAP commun | AAAP-CORE v0.2 n’est pas adopté. | Confirmer ou remplacer le texte candidat ; publication immuable. |
| D-02 | Référence du contrat de capacité et emplacement documentaire | Manifest 1.0 est fermé, mais chaque profil a besoin d’une référence exacte. | Désigner le support contractuel prévu ou approuver une évolution formelle. |
| D-03 | Dialecte/profil de schéma réellement supporté | Un lecteur ne peut valider une contrainte qu’il ne comprend pas. | Version, mots-clés supportés et comportement sur contrainte obligatoire inconnue. |
| D-04 | Référence ERROR-CORE | Option B choisie, mais publication et adoption non acquises. | Autorité, ID, version initiale, contenu, schéma et profils d’usage. |
| D-05 | Sens de system.list\_actions | Sortie historique = actions internes locales. | Garder strictement ou créer un catalogue public versionné et migrable. |
| D-06 | Ordre de Files avant limite | Rang N non démontrable sans ordre. | Casse, Unicode, chemin, séparateur, stabilité et méthode de sélection. |
| D-07 | Restitution de complétude Files | count ne suffit pas. | Définir trois dimensions et les affirmations autorisées. |
| D-08 | Racine, liens, accès et interruption Files | Les cas d’accès ne sont pas équivalents. | Règles avant/après résolution, racines symboliques, liens rencontrés, entrée illisible et itérateur. |
| D-09 | Budgets Files | La limite de résultats ne borne pas le travail. | Budgets et enforcement ou absence explicite de garantie chiffrée. |
| D-10 | Effets et autorisation | Manifest ne prouve pas le scope et l’enforcement. | Contrats/propriétaires et preuves DPG/OS nécessaires. |
| D-11 | Compatibilité et migration | Versions et sens peuvent évoluer indépendamment. | Relations par direction, coexistence historique et conservation des résultats. |
| D-12 | Critères de passage F0/F1/F2 | Les profils et tests non exécutés ne produisent pas de verdict. | Responsables, oracles, preuve d’indépendance, prérequis et conditions de lancement. |

**Ordre de traitement proposé** D-01 à D-04 pour le socle documentaire et normatif ; D-05 pour System ; D-06 à D-09 pour Files ; D-10 à D-12 avant de revendiquer des garanties d’autorisation, d’exécution ou d’assurance.


## Portée de cette copie

Base de lecture [DARA-GAAP au 15 décembre 2026](https://github.com/specialeclaudeia-beep/AutoBridge/commit/feff468189c1f18b093544e2b1650bb01a0d0eb9). Les références internes servent à la traçabilité. Les textes de coordination et les réponses de campagne restent hors de cette copie. Aucune adoption de contrat, modification du moteur ou autorisation d’exécution.
