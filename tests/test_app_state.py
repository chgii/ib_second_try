from app.services.app_state_service import AppStateService
from app.models.symbol_state import SymbolState

def test_app_state_set_and_get():
    state = AppStateService()

    symbol_state = SymbolState(symbol="AAPL")
    state.set_symbol_state("AAPL", symbol_state)

    result = state.get_symbol_state("AAPL")

    assert result is not None
    assert result.symbol == "AAPL"


def test_connection_state():
    state = AppStateService()

    state.set_connected(True)
    assert state.is_connected() is True

    state.set_connected(False)
    assert state.is_connected() is False
