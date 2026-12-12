from ab_intelligence.core.registry import AgentRegistry
from ab_intelligence.core.coordinator import Coordinator
from ab_intelligence.core.capability_index import CapabilityIndex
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
    index.sync_builtin_manifests()
    index.scan_inbox()
    return index


def create_coordinator(*, working_directory: str | Path | None = None) -> Coordinator:
    index = create_capability_index()
    registry = AgentRegistry()
    registry.register(SystemAgent())
    registry.register(FilesAgent())
    registry.register(AAVPAgent(index))
    working_manager = WorkingManager(index, storage_directory=working_directory)
    registry.register(CatalogAgent(index))
    registry.register(IPOSAgent(index, working_manager))
    registry.register(WorkingAgent(working_manager))
    return Coordinator(registry)
