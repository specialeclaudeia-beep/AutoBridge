# Code source — AutoBridge Intelligence

Le dossier `AutoBridge-Intelligence/` rassemble le code source, les tests et la documentation technique du projet indépendant DARA.

- Socle de package déclaré : **0.8.0**
- Fondation DES ajoutée : **0.1.0 (expérimentale)**
- Python : 3.10+
- Dépendances d'exécution : bibliothèque standard uniquement
- Tests exécutés dans l'environnement de préparation : **98 tests réussis** (Python 3.13).
- Le propriétaire du projet avait précédemment confirmé **90 tests réussis sous Windows** pour le socle 0.8.0. La nouvelle suite DES n'a pas encore été testée sur Windows.

Les chemins de profil Windows personnels présents dans quelques exemples ont été remplacés par `C:\\Users\\Example` avant publication.

Le DES est volontairement non raccordé aux transitions du Working Manager : il persiste et distribue des événements, mais ne déclenche aucune tâche et ne modifie aucun Working.
