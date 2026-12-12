from pathlib import Path


class FilesAgent:
    """Recherche de noms de fichiers, limitée à un dossier explicitement fourni."""

    name = "files"

    def handle(self, action: str, data: dict) -> dict:
        if action != "search":
            raise ValueError("Seule l'action 'search' est disponible.")
        if not isinstance(data, dict):
            raise ValueError("Les paramètres de recherche doivent être un objet.")

        allowed_fields = {"root", "query", "limit"}
        unknown_fields = sorted(set(data) - allowed_fields)
        if unknown_fields:
            raise ValueError(f"Paramètres inconnus pour files.search : {unknown_fields}.")

        root_value = data.get("root")
        query = data.get("query")
        limit = data.get("limit", 20)

        if not isinstance(root_value, str) or not root_value.strip():
            raise ValueError("Le champ 'root' doit désigner un dossier explicite.")
        if not isinstance(query, str) or not query.strip():
            raise ValueError("Le champ 'query' doit contenir un texte.")
        if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= 100:
            raise ValueError("'limit' doit être un entier entre 1 et 100.")

        root = Path(root_value).expanduser().resolve()
        if not root.exists() or not root.is_dir():
            raise ValueError("Le dossier demandé n'existe pas ou n'est pas un dossier.")

        matches = []
        needle = query.casefold()
        # Recherche bornée : on ne suit pas les liens symboliques et on ne lit aucun contenu.
        for path in root.rglob("*"):
            try:
                if path.is_symlink():
                    continue
                if needle in path.name.casefold():
                    matches.append({
                        "name": path.name,
                        "path": str(path),
                        "type": "directory" if path.is_dir() else "file",
                    })
                    if len(matches) >= limit:
                        break
            except (PermissionError, OSError):
                continue

        return {"root": str(root), "query": query, "matches": matches, "count": len(matches)}
