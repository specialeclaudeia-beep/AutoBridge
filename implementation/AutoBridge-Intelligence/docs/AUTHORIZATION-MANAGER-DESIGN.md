## 22. Arbitrage V1 — identité du principal au niveau du compte système

**Décision de conception acceptée pour la V1 :** le principal authentifié par le transport local est le compte système qui exécute AutoBridge (SID Windows ou identité utilisateur équivalente sur les plateformes prises en charge). La V1 ne cherche pas à distinguer cryptographiquement chaque application IA exécutée sous ce même compte.

Conséquences assumées :
- plusieurs clients IA lancés sous le même compte système partagent le même principal et, par conséquent, le même ensemble de grants ;
- l'identité ne doit jamais être déduite d'un champ fourni dans le payload IA, d'un nom de client déclaré, d'un PID seul ou d'une chaîne libre ;
- le transport local doit authentifier le pair à partir des mécanismes du système (par exemple ACL/identité du pair sur un canal local), et le DPG doit refuser tout principal non authentifié ;
- cette décision ne protège pas contre un processus hostile déjà exécuté avec le même compte et les mêmes droits. Elle constitue une frontière d'autorisation par compte, pas une isolation entre applications.

La séparation par application est reportée à une version ultérieure. Elle nécessitera un mécanisme d'enrôlement et d'authentification inter-processus qui résiste à l'usurpation, associé à une séparation réelle des privilèges ou des processus ; ajouter simplement un nom d'application ou un PID au principal ne suffira pas.

**Portée :** cet arbitrage fixe uniquement le modèle d'identité initial. Il ne valide pas les mécanismes de stockage, de révocation, de transaction, d'enforcement ou d'exécution, qui restent soumis aux autres décisions et preuves de la section 0.9A. Le refus par défaut demeure obligatoire.

