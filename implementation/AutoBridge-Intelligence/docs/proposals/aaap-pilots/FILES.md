# P2 — aaap.files · Profil d’interface, sélection et complétude — PROPOSAL — NOT APPROVED

PROPOSAL — NOT APPROVED · GPT2 · 15 décembre 2026

Arbitrage recommandé. Pour files.search, promettre les N premiers chemins correspondants selon un ordre publié. Appliquer la limite après avoir déterminé leur rang. Indiquer séparément si d’autres candidats existent et si le parcours a laissé des zones inconnues.

Avec une limite de deux, le même tableau de deux éléments peut être exact, incomplet ou impossible à départager. Les cas du §4 montrent quelle preuve fait la différence.

F0 documentaire · Exemples entièrement synthétiques. Les cas F01 à F13 restent NON_EXECUTED ici. Aucun résultat de logiciel, verdict AAVP ou constat d’état actuel du dépôt. X09 reste inactif et F2 bloqué.

## 1 · Profil proposé pour la recherche par nom

Identité. Le plan du 13 décembre 2026 et la fiche AAAP, repères G2, G3 et G5, décrivent le couple (aaap.files, files.search), l’alias search_files et la liaison locale vers l’agent files, action search. L’alias permet de retrouver la capacité. La table de liaison ne prouve aucune invocation. Le repère historique feff468189c1f18b093544e2b1650bb01a0d0eb9 n’a pas été revérifié. Manifest 1.0, composant 1.0.0 et AAAP-CORE v0.2 ont chacun leur portée. La version du contrat de capacité reste à fixer.

Périmètre. Rechercher récursivement les descendants d’une racine explicite dans un périmètre défini avant le parcours. Comparer la requête au seul nom final de chaque fichier ordinaire ou dossier. La racine elle-même ne compte pas. Exclure les liens symboliques rencontrés, sans les suivre. Une exclusion prévue est distincte d’une entrée du périmètre dont les métadonnées n’ont pas pu être lues.

| Sens et champ | Forme à contrôler | Valeur ou relation à vérifier |
| --- | --- | --- |
| Entrée métier | Un objet fermé. Deux champs requis et un facultatif. | Refuser un objet vide, toute clé étrangère et toute action inconnue avant le parcours. Le sélecteur d’action et les identités de contrôle restent hors de l’objet. |
| Entrée · root | Chaîne requise, non blanche. | Dossier existant et accessible. Conserver la racine fournie et la racine résolue dans le contexte protégé. Vérifier la nature de la racine initiale avant de perdre cette information. |
| Entrée · query | Chaîne requise, non blanche. | Sous-chaîne après application de casefold au nom et à la requête. Conserver les espaces de bord. Ni contenu, ni répertoire parent, ni interprétation de motif. |
| Entrée · limit | Entier facultatif. La représentation compte pour le pilote. | De 1 à 100 inclus. Seule l’omission donne 20. Aucune conversion de chaîne, flottant, booléen ou valeur nulle. |
| Sortie · matches | Tableau requis. Le schéma historique décrit par G2 ne contraint pas ses éléments par items. | Dans le profil candidat, de zéro à N éléments, un par chemin distinct, sélectionnés et ordonnés selon le §2. |
| Sortie · chaque élément | Profil candidat fermé avec exactement trois chaînes requises name, path, type. Aucune valeur nulle. | name reproduit le nom final, path désigne un descendant réel de la racine résolue, type vaut uniquement file ou directory et correspond à l’inventaire. |
| Sortie · count | Entier requis. | Longueur exacte de matches, entre 0 et N. Ce compteur ne donne ni la population totale ni la couverture du parcours. |

La table isole les champs de sortie documentés utiles à la sélection. Elle ne prétend pas reconstituer tous les champs d’une enveloppe historique. Dans les exemples, les chemins rendus sont absolus sous la racine virtuelle résolue. L’appartenance se vérifie par composants de chemin. Le chemin /R2/report.txt n’appartient pas à /R.

Écart de schéma. Le plan décrit une construction locale d’objets que le tableau déclaré ne suffit pas à garantir. Ajouter une définition de chaque élément dans un profil de sortie distinct et versionné. Maintenir à part les contrôles du domaine de type, de l’existence, du rang et du compteur. Selon G6, le mot-clé enum est hors du profil étudié. Si un tel schéma parvenait à ce lecteur, la fiche prévoit INCONCLUSIVE avec SCHEMA_UNSUPPORTED. Cela limiterait le contrôle sans établir que l’objet examiné est faux.

AAAP §§3.1, 3.3, 4–6, 11, 13 · CC §§4–7, 10–12, 15.3 · Plan M01–M07, M19 · Registre CC §3, contrôles 1, 2, 7 et 9. N1 décrit les déclarations, N2 le comportement attendu, N3 les décisions ou garanties supplémentaires. Ces niveaux sont distincts de F0, F1 et F2.
