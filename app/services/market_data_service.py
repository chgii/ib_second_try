"""Market data service definitions."""

from app.models.quote import QuoteSnapshot


class MarketDataService:
    """Process market data updates and coordinate downstream state changes."""

    def __init__(self) -> None:
        """Initialize the market data service."""

    def handle_quote_update(self, quote: QuoteSnapshot) -> None:
        """Handle an incoming quote update for a symbol."""
        raise NotImplementedError()

    def start_subscription(self, symbol: str) -> None:
        """Start market data collection for a symbol."""
        raise NotImplementedError()

    def stop_subscription(self, symbol: str) -> None:
        """Stop market data collection for a symbol."""
        raise NotImplementedError()
