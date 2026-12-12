# AAVP File Integrity Verifier — 0.6

## Rôle

`aavp.file_integrity` est le premier AAVP exécutable d'AutoBridge Intelligence. Il contrôle un fichier explicitement désigné, en lecture seule, dans un répertoire `root` explicitement autorisé.

Il ne supprime, ne déplace, ne renomme et ne modifie aucun fichier. Il ne lance aucun programme et n'installe rien.

## Entrées

- `root` (obligatoire) : répertoire racine autorisé.
- `file_path` (obligatoire) : chemin absolu ou relatif du fichier ; le fichier doit rester dans `root`.
- `expected_sha256` (facultatif) : empreinte de référence de 64 caractères hexadécimaux, obtenue indépendamment.
- `expected_size_bytes` (facultatif) : taille de référence en octets.
- `max_file_size_bytes` (facultatif) : plafond de lecture ; 512 Mio par défaut, 1 Gio maximum.

Les liens symboliques et les chemins sortant de `root` sont refusés.

## Résultats

- `PASSED` : le fichier a été lu sans changement et correspond à l'empreinte SHA-256 de référence.
- `FAILED` : un contrôle déterminant échoue (fichier absent, chemin hors racine, lien symbolique, taille ou empreinte différente, etc.).
- `INCONCLUSIVE` : les contrôles ne permettent pas de conclure (empreinte de référence absente, fichier trop volumineux, lecture impossible ou fichier modifié pendant la lecture).

Sans empreinte de référence, l'AAVP calcule une empreinte et contrôle le fichier, mais retourne `INCONCLUSIVE`. Une empreinte calculée seule n'est pas une preuve d'intégrité. Une comparaison SHA-256 prouve seulement l'égalité avec l'empreinte fournie ; elle ne prouve pas l'origine fiable de cette empreinte.

## Appel local de test

```powershell
@'
{
  "agent": "aavp",
  "action": "verify_file",
  "input": {
    "root": "C:\\Users\\Example\\Documents\\AutoBridge-Intelligence",
    "file_path": "C:\\Users\\Example\\Documents\\AutoBridge-Intelligence\\example.zip",
    "expected_sha256": "REMPLACER_PAR_64_CARACTERES_HEXADECIMAUX"
  }
}
'@ | python -m ab_intelligence
```

Ne pas utiliser l'empreinte de l'exemple ci-dessus : le champ doit être remplacé par une vraie valeur de référence obtenue depuis une source indépendante et fiable.

## Limites de la version 0.6

- Le contrôle porte sur un seul fichier à la fois.
- La racine autorisée est fournie à chaque appel ; le gestionnaire central de permissions n'est pas encore implémenté.
- L'AAVP ne certifie pas l'authenticité d'un éditeur ou d'un installateur.
- Il ne compare pas le fichier à une signature numérique, une attestation d'éditeur ou une source de confiance ; cela pourra constituer un AAVP ultérieur.
