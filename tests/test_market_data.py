from app.services.market_data_service import MarketDataService
from app.services.app_state_service import AppStateService
from app.services.chart_service import ChartService

class DummyIB:
    def req_market_data(self, symbol): pass
    def cancel_market_data(self, symbol): pass

class DummyPersistence:
    pass

def test_market_data_updates_state():
    app_state = AppStateService()
    chart = ChartService(max_points_per_symbol=100)

    persistence = DummyPersistence()
    ib = DummyIB()

    service = MarketDataService(app_state, chart, persistence, ib)

    from app.models.quote import QuoteSnapshot

    quote = QuoteSnapshot(
        symbol="AAPL",
        ts="t",
        last=100,
        bid=None,
        ask=None,
        close=None,
        volume=None,
        source="test"
    )

    service.handle_quote_update("AAPL", quote)

    state = app_state.get_symbol_state("AAPL")

    assert state is not None
    assert state.latest_quote.last == 100
