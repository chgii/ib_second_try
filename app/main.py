"""Application entry point for the stock dashboard system."""

from __future__ import annotations

from dataclasses import dataclass

from app.config import AppConfig
from app.ib.ib_connection_manager import IBConnectionManager
from app.ib.ib_contract_factory import IBContractFactory
from app.ib.ib_event_handler import IBEventHandler
from app.ib.ib_market_client import IBMarketClient
from app.services.app_state_service import AppStateService
from app.services.chart_service import ChartService
from app.services.file_persistence_service import FilePersistenceService
from app.services.flush_scheduler_service import FlushSchedulerService
from app.services.market_data_service import MarketDataService
from app.services.snapshot_service import SnapshotService
from app.services.symbol_registry_service import SymbolRegistryService
from app.storage.file_paths import FilePaths
from app.storage.json_store import JsonStore
from app.storage.serializers import SerializerRegistry


@dataclass(slots=True)
class ApplicationContainer:
    """Hold the application's top-level dependencies and services."""

    config: AppConfig
    file_paths: FilePaths
    json_store: JsonStore
    serializer_registry: SerializerRegistry
    app_state_service: AppStateService
    chart_service: ChartService
    file_persistence_service: FilePersistenceService
    symbol_registry_service: SymbolRegistryService
    market_data_service: MarketDataService
    snapshot_service: SnapshotService
    flush_scheduler_service: FlushSchedulerService
    ib_connection_manager: IBConnectionManager
    ib_market_client: IBMarketClient
    ib_event_handler: IBEventHandler


def create_application(config: AppConfig | None = None) -> ApplicationContainer:
    """Create and wire the application components."""
    resolved_config = config or AppConfig()
    file_paths = FilePaths(resolved_config.storage.data_dir)
    json_store = JsonStore(file_paths.data_dir)
    serializer_registry = SerializerRegistry()
    app_state_service = AppStateService()
    chart_service = ChartService()
    file_persistence_service = FilePersistenceService(file_paths, json_store, serializer_registry)
    symbol_registry_service = SymbolRegistryService(file_persistence_service)
    ib_connection_manager = IBConnectionManager(resolved_config.ibkr)
    ib_contract_factory = IBContractFactory()
    ib_market_client = IBMarketClient(ib_connection_manager, ib_contract_factory)
    market_data_service = MarketDataService(
        app_state_service=app_state_service,
        chart_service=chart_service,
        file_persistence_service=file_persistence_service,
        ib_market_client=ib_market_client,
    )
    ib_event_handler = IBEventHandler(market_data_service)
    ib_market_client.set_event_handler(ib_event_handler)
    snapshot_service = SnapshotService(app_state_service)
    flush_scheduler_service = FlushSchedulerService(
        file_persistence_service=file_persistence_service,
        app_state_service=app_state_service,
        interval_seconds=resolved_config.flush_interval_seconds,
    )
    return ApplicationContainer(
        config=resolved_config,
        file_paths=file_paths,
        json_store=json_store,
        serializer_registry=serializer_registry,
        app_state_service=app_state_service,
        chart_service=chart_service,
        file_persistence_service=file_persistence_service,
        symbol_registry_service=symbol_registry_service,
        market_data_service=market_data_service,
        snapshot_service=snapshot_service,
        flush_scheduler_service=flush_scheduler_service,
        ib_connection_manager=ib_connection_manager,
        ib_market_client=ib_market_client,
        ib_event_handler=ib_event_handler,
    )


def main() -> None:
    """Run the stock dashboard application."""
    create_application()
