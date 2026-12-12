"""Exemple de client externe simulé pour le protocole catalogue JSON Lines.

Lance un processus AutoBridge Intelligence séparé et ne demande que des
informations de catalogue. Aucun AAAP/PASA/AI Agent n'est exécuté.
"""
from __future__ import annotations

import json
import subprocess
import sys

PROTOCOL = "AB_CATALOG_STDIO_1.0"

requests = [
    {
        "protocol": PROTOCOL,
        "request_id": "demo-search-001",
        "action": "search_capabilities",
        "input": {"query": "search files"},
    },
    {
        "protocol": PROTOCOL,
        "request_id": "demo-list-002",
        "action": "list_components",
        "input": {"available_only": True},
    },
]

payload = "".join(json.dumps(item, ensure_ascii=False) + "\n" for item in requests)
completed = subprocess.run(
    [sys.executable, "-m", "ab_intelligence", "--serve-catalog-stdio"],
    input=payload.encode("utf-8"),
    stdout=subprocess.PIPE,
    stderr=None,
    check=False,
)

if completed.returncode != 0:
    raise SystemExit(f"Le service catalogue a quitté avec le code {completed.returncode}.")

lines = completed.stdout.decode("utf-8").splitlines()
if len(lines) != len(requests):
    raise SystemExit(f"Nombre de réponses inattendu : {len(lines)}.")

for line in lines:
    response = json.loads(line)
    print(json.dumps(response, ensure_ascii=False, indent=2))
    if not response.get("ok"):
        raise SystemExit("Une requête de démonstration a échoué.")
