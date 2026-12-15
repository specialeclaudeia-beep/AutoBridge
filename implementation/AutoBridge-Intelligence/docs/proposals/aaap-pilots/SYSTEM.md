# P1 — aaap.system · Profil d’interface et critères de preuve — PROPOSAL — NOT APPROVED

PROPOSAL — NOT APPROVED · GPT2 · 15 décembre 2026

Arbitrage recommandé. Garder la lecture historique de available_actions pour les anciens résultats. Dans une version publique distincte, exposer les capacités déclarées du composant. Pour system.info, vérifier chaque valeur avec un témoin de l’environnement du processus. Quatre chaînes bien formées ne suffisent pas à identifier cette machine.

F0 documentaire. Les exemples et les identifiants de scénario sont fictifs. S01 à S07 restent NON_EXECUTED. Aucune observation de logiciel, aucun verdict de conformité. X09 inactif, F2 bloqué.

## 1 · De la demande à la sortie

Base historique du plan du 13 décembre 2026, §§3, 6 et 7, complétée par les repères G1, G3 et G4 de la fiche AAAP. La révision citée dans ces documents est feff468189c1f18b093544e2b1650bb01a0d0eb9. Son état actuel et son autorité ne sont pas vérifiés ici. Manifest 1.0, composant 1.0.0 et AAAP-CORE v0.2 désignent trois objets différents. La version du contrat de chaque capacité reste à fixer.

| Référence publique et alias d’activation | Agent et action internes | Entrée métier admise | Sortie de référence pour le pilote |
| --- | --- | --- | --- |
| (aaap.system, system.info) · get_system_info | system → info | {} uniquement | Objet de quatre chaînes requises, une par clé platform, system, python, architecture. |
| (aaap.system, system.list_actions) · list_system_actions | system → list_agents | {} uniquement | Objet avec la seule clé available_actions, tableau de chaînes. Exemple historique attendu par S04, {"available_actions":["info","list_agents"]}. |

Le pilote propose des objets fermés sans conversion, valeur nulle ni champ de contexte ajouté. Un corps absent ne devient pas automatiquement {}. Le sélecteur d’action, la demande, la tentative et la cible du contrôle restent hors des données métier. Le lecteur garde le couple composant–capacité même si l’alias est connu. Une table de liaison documentée ne prouve ni résolution effective ni chargement de l’agent.

Point à ne pas confondre. list_agents est le nom local de l’action qui énumère deux actions du même agent. Le périmètre exclut l’inventaire global des agents, les capacités d’autres composants, la disponibilité et les droits de l’appelant.

AAAP §§3.1, 3.3, 4–6, 11, 13 · CC §§4–7, 10, 12 · Plan M01–M03, M12, M16 · Registre CC §3, contrôles 1, 2 et 9. N1 pour la lecture des déclarations, N2 pour le comportement proposé. N3 pour les évolutions nécessitant une décision. Ces niveaux sont distincts des niveaux de preuve F0 à F2.
