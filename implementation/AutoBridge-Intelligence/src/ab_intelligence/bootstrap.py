import sys

from ab_intelligence.core.registry import AgentRegistry
from ab_intelligence.core.coordinator import Coordinator
from ab_intelligence.core.capability_index import CapabilityIndex, CapabilityIndexError, default_data_directory
from ab_intelligence.core.event_system import DAREventSystem
from ab_intelligence.agents.system_agent import SystemAgent
from ab_intelligence.agents.files_agent import FilesAgent
from ab_intelligence.agents.catalog_agent import CatalogAgent
from ab_intelligence.ipos.agent import IPOSAgent
from ab_intelligence.agents.aavp_agent import AAVPAgent
from ab_intelligence.agents.working_agent import WorkingAgent
from ab_intelligence.core.working_manager import WorkingManager
from pathlib import Path


def create_capability_index() -> CapabilityIndex:
    index = CapabilityIndex()
    try:
        synced = index.sync_builtin_manifests()
    except CapabilityIndexError as exc:
        print(f"[catalogue] inventaire refusé : {exc}", file=sys.stderr)
        raise
    for item in synced["displaced"]:
        print(f"[catalogue] conflit externe écarté pour {item['by']} : "
              f"{', '.join(item['conflicts'])}", file=sys.stderr)
    for cid in synced["withdrawn"]:
        print(f"[catalogue] intégré retiré : {cid}", file=sys.stderr)
    for item in index.scan_inbox()["results"]:
        if item["result"] == "error":
            # Ne jamais reproduire les chemins, le JSON ou les messages système.
            reason = item.get("reason", "INVALID_INBOX_ENTRY")
            print(f"[catalogue] entrée refusée : {reason}", file=sys.stderr)
    return index


def create_coordinator(*, working_directory: str | Path | None = None) -> Coordinator:
    index = create_capability_index()
    registry = AgentRegistry()
    registry.register(SystemAgent())
    registry.register(FilesAgent())
    if working_directory is None:
        event_directory = default_data_directory() / "events"
    else:
        event_directory = Path(working_directory).parent / "events"
    event_system = DAREventSystem(event_directory)
    working_manager = WorkingManager(
        index,
        storage_directory=working_directory,
        event_system=event_system,
    )
    working_manager.recover_pending_events()
    registry.register(AAVPAgent(index, working_manager=working_manager))
    registry.register(CatalogAgent(index))
    registry.register(IPOSAgent(index, working_manager))
    registry.register(WorkingAgent(working_manager))
    return Coordinator(registry)
