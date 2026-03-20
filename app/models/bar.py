"""Bar data model definitions."""

from dataclasses import dataclass


@dataclass(slots=True)
class BarData:
    """Represents an OHLCV market data bar for a stock symbol."""

    symbol: str
    ts: str
    open: float
    high: float
    low: float
    close: float
    volume: float | None
    source: str
