"""Market data service definitions."""

from __future__ import annotations

from app.ib.ib_market_client import IBMarketClient
from app.models.bar import BarData
from app.models.chart_point import ChartPoint
from app.models.quote import QuoteSnapshot
from app.models.subscription import SubscriptionInfo
from app.models.symbol_state import SymbolState
from app.services.app_state_service import AppStateService
from app.services.chart_service import ChartService
from app.services.file_persistence_service import FilePersistenceService


class MarketDataService:
    """Process market data updates and coordinate downstream state changes."""

    def __init__(
        self,
        app_state_service: AppStateService,
        chart_service: ChartService,
        file_persistence_service: FilePersistenceService,
        ib_market_client: IBMarketClient,
    ) -> None:
        """Initialize the market data service."""
        self._app_state_service = app_state_service
        self._chart_service = chart_service
        self._file_persistence_service = file_persistence_service
        self._ib_market_client = ib_market_client

    def handle_quote_update(self, symbol: str, quote: QuoteSnapshot) -> None:
        """Handle an incoming quote update for a symbol."""
        state = self._app_state_service.get_symbol_state(symbol) or SymbolState(symbol=symbol)
        state.latest_quote = quote
        state.last_update_ts = quote.ts
        self._app_state_service.set_symbol_state(symbol, state)

    def handle_historical_seed(self, symbol: str, bars: list[BarData]) -> None:
        """Handle a historical backfill seed for a symbol."""
        points = self._chart_service.build_points_from_bars(symbol, bars)
        self._chart_service.replace_chart(symbol, points)
        state = self._app_state_service.get_symbol_state(symbol) or SymbolState(symbol=symbol)
        state.chart_points = self._chart_service.get_chart(symbol)
        state.last_update_ts = bars[-1].ts if bars else state.last_update_ts
        self._app_state_service.set_symbol_state(symbol, state)

    def subscribe_symbol(self, symbol: str) -> None:
        """Start market data collection for a symbol."""
        req_id = self._ib_market_client.subscribe_quotes(symbol)
        subscription = SubscriptionInfo(
            symbol=symbol,
            req_id=req_id,
            active=True,
            subscribed_at="",
            cancelled_at=None,
        )
        self._app_state_service.set_subscription(symbol, subscription)
        state = self._app_state_service.get_symbol_state(symbol) or SymbolState(symbol=symbol)
        state.is_subscribed = True
        self._app_state_service.set_symbol_state(symbol, state)

    def unsubscribe_symbol(self, symbol: str) -> None:
        """Stop market data collection for a symbol."""
        subscription = self._app_state_service.get_subscription(symbol)
        if subscription is None:
            return
        self._ib_market_client.unsubscribe_quotes(subscription.req_id)
        self._app_state_service.remove_subscription(symbol)
        state = self._app_state_service.get_symbol_state(symbol)
        if state is not None:
            state.is_subscribed = False
            self._app_state_service.set_symbol_state(symbol, state)

    def get_latest_quote(self, symbol: str) -> QuoteSnapshot | None:
        """Return the latest known quote for a symbol."""
        state = self._app_state_service.get_symbol_state(symbol)
        return state.latest_quote if state is not None else None
