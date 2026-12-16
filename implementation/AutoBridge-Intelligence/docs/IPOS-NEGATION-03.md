# IPOS-NEGATION-03 — PROPOSAL — NOT APPROVED

Correctif cumulatif depuis f7a1890ccab780f0cc06305418d78dcedf978e38 (INVOCATION et CATALOG intégrés). Ne pas appliquer NEG02 séparément. Travail dérivé de la V2 de Claude et de la livraison locale NEG02. Aucun changement de la barrière d’invocation.

Les indices de négation FR/EN sont cherchés hors citations avant le verbe, immédiatement après ou dans un contre-ordre explicite. Les paramètres restent contrôlés et les demandes multiples conservent leur clarification. Une négation reconnue sur une action unique produit request_polarity et un plan vide. Les formules affirmatives courantes, les noms cités et certains chemins Windows sont distingués des interdictions.

## Essais Windows en stockage temporaire
Le même corpus de Claude a été utilisé pour la reproduction puis la mise au point. Base 28/62 (34 plans indésirables), NEG02 sur cette base 42/62 (12 plans indésirables et 8 clarifications inutiles), NEG03 62/62. Ces chiffres mesurent uniquement ce corpus. Ancienne sonde 18/18. Tests 306 de référence et 13 IPOS, tous réussis. Aucun lancement de tâche réelle.

## Reproduction
Depuis une copie propre, appliquer uniquement IPOS-NEGATION-03.patch à la racine. Depuis implementation/AutoBridge-Intelligence exécuter python -I -B -S -X utf8 suivi du chemin absolu de verifier.py et de l’argument tests. Sans cet argument, seuls les 62 cas sont évalués. Pour les 18 phrases initiales, utiliser verifier18.py avec l’argument probe.

## Limites
Ces règles ne couvrent pas toutes les négations, les citations rapportées ou les intentions complexes. Les exemples nouveaux doivent rester séparés des cas de développement. Les cas affirmatifs du corpus vérifient la présence de tâches, pas la justesse de tous leurs paramètres. Une intention reconnue ne confère aucun droit.
