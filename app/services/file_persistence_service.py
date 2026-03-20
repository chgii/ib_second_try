"""File persistence service definitions."""

from app.models.app_event import AppEvent
from app.models.symbol_state import SymbolState


class FilePersistenceService:
    """Persist snapshots, chart data, and events to the file system."""

    def __init__(self) -> None:
        """Initialize the file persistence service."""

    def persist_symbol_state(self, state: SymbolState) -> None:
        """Persist a symbol state snapshot to storage."""
        raise NotImplementedError()

    def persist_event(self, event: AppEvent) -> None:
        """Persist an application event to storage."""
        raise NotImplementedError()

    def load_symbol_state(self, symbol: str) -> SymbolState | None:
        """Load a persisted symbol state snapshot from storage."""
        raise NotImplementedError()
