"""Market data client abstractions for Interactive Brokers."""

from app.models.bar import BarData


class IBMarketClient:
    """Coordinate market data requests sent to Interactive Brokers."""

    def __init__(self, connection_manager: object) -> None:
        """Initialize the market client with a connection manager dependency."""
        self._connection_manager = connection_manager

    def subscribe_quotes(self, symbol: str) -> int:
        """Start a live quote subscription for a stock symbol."""
        raise NotImplementedError()

    def unsubscribe_quotes(self, req_id: int) -> None:
        """Cancel an existing live quote subscription."""
        raise NotImplementedError()

    def request_historical_bars(self, symbol: str, interval: str) -> list[BarData]:
        """Request historical bars for a stock symbol."""
        raise NotImplementedError()
