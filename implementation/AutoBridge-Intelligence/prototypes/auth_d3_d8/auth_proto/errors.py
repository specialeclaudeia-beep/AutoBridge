class Deny(Exception):
    """Refus fermé : le code est stable, le message ne recopie aucune donnée."""

    def __init__(self, code: str) -> None:
        super().__init__(code)
        self.code = code
