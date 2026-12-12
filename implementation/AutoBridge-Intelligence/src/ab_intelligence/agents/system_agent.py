import platform
import sys


class SystemAgent:
    name = "system"

    def handle(self, action: str, data: dict) -> dict:
        if action not in {"info", "list_agents"}:
            raise ValueError(f"Action non autorisée pour system : {action}")
        if not isinstance(data, dict):
            raise ValueError("Les paramètres de system doivent être un objet.")

        unknown_fields = sorted(set(data))
        if unknown_fields:
            raise ValueError(f"Aucun paramètre n'est accepté pour system.{action} : {unknown_fields}.")

        if action == "info":
            return {
                "platform": platform.platform(),
                "system": platform.system(),
                "python": sys.version.split()[0],
                "architecture": platform.machine(),
            }
        return {"available_actions": ["info", "list_agents"]}
