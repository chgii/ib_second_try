"""Application state management service definitions."""

from app.models.symbol_state import SymbolState


class AppStateService:
    """Manage the in-memory application state for tracked symbols."""

    def __init__(self) -> None:
        """Initialize the application state service."""

    def get_symbol_state(self, symbol: str) -> SymbolState | None:
        """Return the tracked state for a symbol if present."""
        raise NotImplementedError()

    def set_symbol_state(self, state: SymbolState) -> None:
        """Persist the in-memory state for a symbol."""
        raise NotImplementedError()

    def list_symbol_states(self) -> list[SymbolState]:
        """Return all tracked symbol states."""
        raise NotImplementedError()
