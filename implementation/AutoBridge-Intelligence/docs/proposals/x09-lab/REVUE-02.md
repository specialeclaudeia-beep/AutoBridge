# X09 · Corrections proposées dans la rédaction 02

**PROPOSAL — NOT APPROVED** · 15 décembre 2026 · Revue documentaire · NON_EXECUTED

Extrait de la matrice de suivi de Codex, §12. Les corrections ci-dessous décrivent la rédaction proposée. Aucun constat n’est clos par cette publication.


Les preuves indiquées dans cette matrice sont des vérifications futures proposées. Aucune n’a été exécutée.

| Finding | Correction rédactionnelle | Preuve future à fournir | Limite restante |
|---|---|---|---|
| **X09-R01** | Reconstruction de la correspondance entre demandes et tentatives, contrôle des positions, contenus, refus et états successifs | Vérifier indépendamment la détection d’une demande absente du journal, d’une tentative surnuméraire, d’une permutation et d’une variation du compteur | Le canal déclaratif ne prouve pas l’absence de toute action extérieure |
| **X09-R02** | Nouveau décodage mécanique indépendant, comparaison des corps conservés, reconstruction des divergences et des états de vérifiabilité | Vérifier les cas de reformatage, changement de valeur, changement de provenance, corps illisible, divergence intermédiaire suivie d’une restauration et synthèse falsifiée | La comparaison JSON ne prouve ni l’authenticité de la provenance ni une transmission réelle |
| **X09-R03** | Distinction entre déclaration explicite, défaut prescrit et hypothèse locale, avec propagation de la limite | Vérifier que chaque origine est correctement attribuée et qu’une hypothèse ne devient pas une conclusion contextuelle inconditionnelle | Certaines règles documentaires demandent encore une décision interprétative explicite |
| **X09-R04** | Suivi séparé de l’examen en mémoire, de l’interruption, des octets acceptés, de la synchronisation et de la fermeture des sorties | Vérifier les interruptions avant examen, pendant une variante, avant écriture, pendant écriture, après synchronisation et entre les deux sorties du comparateur | Aucune garantie de diagnostic après arrêt brutal non interceptable, aucune atomicité globale des deux sorties |
| **X09-R05** | Reconstruction depuis le journal des clauses, axes, premières limites, violations, décision et synthèses de ligne | Vérifier qu’une altération isolée de chaque synthèse est détectée, y compris lorsque plusieurs synthèses erronées concordent entre elles | Un journal lui-même erroné peut rester mécaniquement cohérent |
| **Transversal temporel** | Horodatages entiers en nanosecondes, incertitudes explicites, contrôle conservateur de l’ordre collecte–gel–comparaison | Vérifier les instants très proches, l’égalité nominale, les intervalles qui se chevauchent, les inversions et les anciens formats temporels | Comparabilité et exactitude des horloges dépendantes du dispositif extérieur |

