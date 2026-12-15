# P3 — Interface DARA–AAVP · Du résultat exact à la remise — PROPOSAL — NOT APPROVED

PROPOSAL — NOT APPROVED · GPT2 · 15 décembre 2026

Règle proposée au propriétaire. Pour présenter un résultat comme vérifié, l’orchestration doit établir que l’objet reçu par le destinataire est celui qu’AAVP a lu et que le rapport couvre précisément l’affirmation annoncée. Si une transformation change la cible, conserver le lien avec l’original et contrôler la nouvelle cible avant de lui attribuer cette qualité.

Portée. Proposition locale d’intégration pour les deux pilotes AAAP. Les noms courts des exemples désignent des objets fictifs. Aucun rapport réel, transfert observé ou essai logiciel. Les cardinalités ci-dessous sont soumises à arbitrage. Elles n’ajoutent ni propriété universelle de transfert au Common Core, ni champ à Manifest 1.0, ni second rapport à AAVP.

## 1 · Qui répond de chaque passage

Une demande métier, une demande de vérification et une remise sont trois opérations distinctes. Dans le parcours proposé, IPOS décrit la dépendance de l’étape de vérification envers une sortie. L’orchestration déclenche le contrôle lorsque cette sortie précise est disponible. La liaison d’une étape de plan ne suffit pas à identifier le contenu produit plus tard.

| Passage | Responsable et objet à conserver | Contrôle à la frontière |
| --- | --- | --- |
| Demande vers plan | La frontière d’entrée conserve la demande et son destinataire. IPOS désigne, pour la révision retenue, l’étape productrice T01, la sortie attendue et l’étape de vérification V01. | Distinguer une sortie partielle d’une sortie finale. Si plusieurs objets satisfont le sélecteur, ne pas choisir le dernier arrivé. |
| Production vers conservation | L’AAAP qualifie son résultat. Le dépôt fixe une référence stable pour chaque objet. Working conserve ces références, leur filiation et la révision du dossier. | Une tentative sans sortie reste possible. Conserver séparément les objets successifs et leur qualification par le producteur. |
| Liaison vers AAVP | L’orchestration associe V01 à une sortie précise, au profil de vérification, au contrat et aux pièces nécessaires. La fonction de résolution identifie les contenus attendus. | Comparer ce qui était demandé avec ce qui est résolu. Écarter une cible ambiguë, une référence flottante ou un profil fourni librement par la cible. |
| Lecture et contrôle | AAVP accède en lecture seule à la cible et aux éléments autorisés. Il relève l’identité du contenu effectivement lu et la compare à la référence attendue. | Si l’objet a changé entre résolution et lecture, signaler la divergence. Ne créditer la cible attendue d’aucun contrôle portant sur l’autre objet. |
| Retour du rapport | AAVP valide son propre rapport avant émission. Le consommateur vérifie à réception son origine, sa forme, sa qualification et ses liens. Working conserve la référence reçue et le sort de cette réception. | Rapprocher demande de contrôle, lecture et rapport. Une réception suivie d’un rejet se distingue d’une absence de réponse. |
| Remise du résultat | L’orchestration compare la cible du rapport accepté à l’objet réellement préparé pour le destinataire. Celui-ci vérifie à son tour la cible reçue ou fournit l’observation prévue par l’interface. | Séparer préparation, émission, réception et acceptation. Sans observation du côté destinataire, borner l’affirmation au dernier passage démontré. |
| Réponse externe | Le protocole de réponse relie la demande initiale, le destinataire, la sortie remise, les conclusions utilisables et les limites conservées. | Une panne de réponse laisse la remise externe non établie. Elle ne modifie ni le résultat d’origine ni les contrôles déjà établis. |

T01 et V01 sont ici des repères d’étapes. Un identifiant de vérification distingue chaque demande d’évaluation sur un objet concret. Un identifiant de contrôle distingue chaque critère au sein de cette vérification. Le contexte de corrélation reste extérieur aux entrées métier, y compris l’objet vide de P1 et la requête de recherche de P2.

## 2 · Cardinalités candidates pour les pilotes

Lecture du tableau de gauche à droite. « 0 à n » admet l’absence et la pluralité. Le nombre maximal, les durées de conservation et les limites de transport relèvent du profil propriétaire. La règle de travail privilégie une cible par demande de vérification pour qu’aucune conclusion ne passe tacitement d’une sortie à une autre.

| Relation | Nombre proposé | Règle de rattachement |
| --- | --- | --- |
| Demande métier → révisions de plan | 0 à n | Une demande peut être refusée avant le plan. Pour chaque branche de travail revendiquée, garder le plan et la révision exacts, distincts du dossier Working et de sa révision. |
| Révision de plan → tâches | 0 à n | Chaque référence de tâche du parcours désigne un seul nœud dans cette révision. Un même nom dans deux révisions ne suffit pas à les confondre. |
| Tâche productrice → invocations → tentatives | 0 à n à chaque lien | Dans ce profil, une invocation relève d’une tâche située et une tentative d’une seule invocation. Une nouvelle tentative reçoit une identité distincte. |
| Tentative → exécution désignée | 0 ou 1 pour le pilote | Une tentative peut ne jamais démarrer. Si plusieurs exécutions sont signalées, garder toutes les traces et instruire l’écart. Une identité d’exécution seule ne démontre aucun démarrage. |
| Tentative → sorties natives | 0 à n | Chaque sortie native de ce parcours a une tentative d’origine précise. Un objet partiel et un objet final possèdent deux références. La voie statique sans lignage est décrite ci-dessous. |
| Sortie → demandes de vérification | 0 à n | Une demande admise vise exactement une cible et une version de profil. Plusieurs profils ou une nouvelle évaluation donnent des vérifications distinctes. Une collection n’est une cible unique que si sa composition est elle-même fixée. |
| Vérification → essais de contrôle | 0 à n | Chaque essai garde sa propre identité sous celle de la vérification. Il ne devient pas une tentative métier. Le profil énumère avant examen les contrôles obligatoires et facultatifs. |
| Vérification → rapport de référence | 0 ou 1 retenu dans ce profil | Une panne peut empêcher toute production valide. Un rapport admis désigne une seule vérification et sa cible. Une nouvelle évaluation reçoit sa propre référence. Deux contenus incompatibles sous le même identifiant restent un conflit à instruire. |
| Rapport → constats et preuves | 0 à n constats, 0 à n pièces par constat | Rendre visibles tous les contrôles requis, y compris ceux non réalisés. Une absence de pièce ne vaut pas justification. Un profil sans contrôle obligatoire établi ne soutient aucune réussite globale. |
| Remise logique → objet, destinataire et rapports invoqués | 1 objet, 1 destinataire, 0 à n rapports | Une remise présentée comme vérifiée requiert au moins un rapport admissible et la couverture de chaque affirmation. Relier chacun à la cible et au profil concernés. Deux destinataires donnent deux remises distinctes. |
| Remise logique → observations de livraison | 0 à n | Distinguer la référence du message de chacune de ses livraisons. Une seconde livraison du même rapport ne vaut ni nouvelle vérification ni nouvelle exécution. |

Voie statique. Un objet documentaire immuable peut faire l’objet d’un contrôle de forme sans plan, tentative ou exécution réels. Identifier le producteur contractuel revendiqué, la cible, le contrat, le schéma et le profil. Ne jamais fabriquer les identités absentes. Une affirmation de filiation ou d’exécution rend nécessaires les références et preuves correspondantes. À défaut, restreindre le contrôle à ce qui reste vérifiable.

Plusieurs sources. Une transformation produit une nouvelle cible à partir d’une ou plusieurs sources identifiées. Une opération produisant plusieurs vues attribue une référence à chacune. La conservation de toutes les relations entrantes permet de retrouver les sources d’un assemblage, sans attribuer à un rapport sur une partie une portée sur l’ensemble.

## 3 · Ce que l’interface doit permettre de comparer

Une seule identité de résultat. Garder result_ref comme référence DARA. Si AAVP emploie target_ref, exiger une correspondance univoque, vérifiable dans les deux sens pour la même sortie, sa version et son périmètre. Une référence d’artefact suffit si elle distingue déjà une sortie exacte et stable. Sinon, compléter l’identité par la référence de sortie nécessaire. Un alias tel que latest, un chemin mutable, la seule tâche ou la seule tentative ne suffisent pas.

| Objet | Information minimale pour l’affirmation | Limite si une pièce manque |
| --- | --- | --- |
| Producteur et interprétation | Couple composant–capacité, version du composant, contrat de capacité avec type, autorité, identifiant et version, schéma de sortie et définitions nécessaires. Distinguer les versions de famille et de manifeste. | La révision du registre ou un identifiant de capacité isolé ne fixe pas à lui seul ces contenus. Aucune substitution par une version voisine. |
| Sortie attendue et sortie lue | Référence qualifiée, révision ou immutabilité garantie, type de contenu et périmètre. En cas d’empreinte, garder la valeur attendue et celle effectivement vérifiée avec le profil de calcul, sa version, l’algorithme, l’encodage et les inclusions ou exclusions. | Un même libellé de fichier ne prouve pas l’identité. Une égalité après normalisation ne suffit pas à affirmer une égalité des octets transmis. |
| Contrôle demandé | Identité de vérification, profil exact résolu indépendamment, dialecte et contraintes effectivement pris en charge, liste préalable des obligations, oracles, preuves et fenêtre d’observation. | Distinguer une définition de schéma non prise en charge d’une instance qui viole une contrainte vérifiable. |
| Rapport natif AAVP | Référence exacte du rapport et du vérificateur, vérification, cible réellement lue, empreinte et profil réellement vérifiés quand applicables, contrats, contrôles, preuves utilisées, couverture, limites et règle d’agrégation qualifiée. | Un rapport qui répète seulement la cible demandée ne démontre pas ce qui a été lu. Refuser son utilisation pour une affirmation qui exige cette preuve. |
| Remise effective | Identité de remise, demande initiale, destinataire, objet envoyé et objet reçu, rapports invoqués, correspondance avec l’entrée aval et preuve de réception si revendiquée. | Comparer l’objet au dernier point possible avant consommation. Une résolution tardive vers un autre contenu rompt le lien, même après un contrôle correct en amont. |

Deux comparaisons indépendantes. D’abord, comparer l’identité annoncée, la lecture attestée, la cible du rapport et celle reçue. Ensuite, vérifier que les propriétés invoquées sont dans le périmètre réellement couvert. Des octets identiques ne rendent pas deux contextes métier équivalents. Une même réponse Files peut être correcte sur V1 et erronée sur V2.

Provenance. Le producteur répond du résultat. DPG répond de sa décision, DEM des faits d’exécution, les collecteurs de la fenêtre observée, DES de l’enregistrement et Working des références conservées. AAVP consulte ces preuves sans les réémettre. Une empreinte seule ne démontre ni l’auteur, ni l’approbation, ni le chargement effectif. La révision source, le paquet construit et les octets chargés restent trois sujets distincts.

