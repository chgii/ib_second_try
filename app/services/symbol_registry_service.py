"""Symbol registry service definitions."""

from app.models.subscription import SubscriptionInfo


class SymbolRegistryService:
    """Track registered stock symbols and their subscription metadata."""

    def __init__(self) -> None:
        """Initialize the symbol registry service."""

    def register_symbol(self, symbol: str) -> None:
        """Register a stock symbol for application tracking."""
        raise NotImplementedError()

    def unregister_symbol(self, symbol: str) -> None:
        """Remove a stock symbol from application tracking."""
        raise NotImplementedError()

    def get_subscription(self, symbol: str) -> SubscriptionInfo | None:
        """Return the current subscription info for a symbol."""
        raise NotImplementedError()
