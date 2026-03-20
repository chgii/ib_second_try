"""Application state management service definitions."""

from __future__ import annotations

from app.models.subscription import SubscriptionInfo
from app.models.symbol_state import SymbolState


class AppStateService:
    """Manage the in-memory application state for tracked symbols."""

    def __init__(self) -> None:
        """Initialize the application state service."""
        self._symbol_states: dict[str, SymbolState] = {}
        self._subscriptions: dict[str, SubscriptionInfo] = {}
        self._connected = False

    def get_symbol_state(self, symbol: str) -> SymbolState | None:
        """Return the tracked state for a symbol if present."""
        return self._symbol_states.get(symbol)

    def set_symbol_state(self, symbol: str, state: SymbolState) -> None:
        """Persist the in-memory state for a symbol."""
        self._symbol_states[symbol] = state

    def list_symbol_states(self) -> dict[str, SymbolState]:
        """Return all tracked symbol states."""
        return dict(self._symbol_states)

    def set_subscription(self, symbol: str, subscription: SubscriptionInfo) -> None:
        """Store the subscription metadata for a symbol."""
        self._subscriptions[symbol] = subscription

    def remove_subscription(self, symbol: str) -> None:
        """Remove subscription metadata for a symbol."""
        self._subscriptions.pop(symbol, None)

    def get_subscription(self, symbol: str) -> SubscriptionInfo | None:
        """Return the subscription metadata for a symbol if present."""
        return self._subscriptions.get(symbol)

    def set_connected(self, value: bool) -> None:
        """Set the current Interactive Brokers connection state."""
        self._connected = value

    def is_connected(self) -> bool:
        """Return whether the application considers the IB connection active."""
        return self._connected
