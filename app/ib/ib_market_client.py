"""Market data client abstractions for Interactive Brokers."""

from __future__ import annotations

from app.ib.ib_connection_manager import IBConnectionManager
from app.ib.ib_contract_factory import IBContractFactory
from app.models.bar import BarData


class IBMarketClient:
    """Coordinate market data requests sent to Interactive Brokers."""

    def __init__(
        self,
        connection_manager: IBConnectionManager,
        contract_factory: IBContractFactory,
        event_handler: object | None = None,
    ) -> None:
        """Initialize the market client with its core integration dependencies."""
        self._connection_manager = connection_manager
        self._contract_factory = contract_factory
        self._event_handler = event_handler

    def subscribe_quotes(self, symbol: str) -> int:
        """Start a live quote subscription for a stock symbol."""
        raise NotImplementedError()

    def unsubscribe_quotes(self, req_id: int) -> None:
        """Cancel an existing live quote subscription."""
        raise NotImplementedError()

    def set_event_handler(self, event_handler: object) -> None:
        """Attach the callback target that will receive IB events."""
        self._event_handler = event_handler

    def request_historical_bars(self, symbol: str, interval: str) -> list[BarData]:
        """Request historical bars for a stock symbol."""
        raise NotImplementedError()
