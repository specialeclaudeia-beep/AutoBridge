import platform
import sys


class SystemAgent:
    name = "system"

    def handle(self, action: str, data: dict) -> dict:
        if action == "info":
            return {
                "platform": platform.platform(),
                "system": platform.system(),
                "python": sys.version.split()[0],
                "architecture": platform.machine(),
            }
        if action == "list_agents":
            return {"available_actions": ["info", "list_agents"]}
        raise ValueError(f"Action non autorisée pour system : {action}")
