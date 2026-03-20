"""Event handling abstractions for Interactive Brokers callbacks."""

from __future__ import annotations

from app.models.bar import BarData
from app.models.quote import QuoteSnapshot
from app.services.market_data_service import MarketDataService


class IBEventHandler:
    """Translate Interactive Brokers events into application-facing events."""

    def __init__(self, market_data_service: MarketDataService) -> None:
        """Initialize the event handler."""
        self._market_data_service = market_data_service

    def on_connection_opened(self) -> None:
        """Handle a callback indicating that the IB connection was opened."""
        raise NotImplementedError()

    def on_connection_closed(self) -> None:
        """Handle a callback indicating that the IB connection was closed."""
        raise NotImplementedError()

    def on_quote_update(self, symbol: str, quote: QuoteSnapshot) -> None:
        """Handle a thin quote callback from the IB client layer."""
        raise NotImplementedError()

    def on_historical_bars(self, symbol: str, bars: list[BarData]) -> None:
        """Handle a thin historical bars callback from the IB client layer."""
        raise NotImplementedError()

    def on_error(self, req_id: int, code: int, message: str) -> None:
        """Handle an error callback received from Interactive Brokers."""
        raise NotImplementedError()
