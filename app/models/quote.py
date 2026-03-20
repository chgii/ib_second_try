"""Quote model definitions."""

from dataclasses import dataclass


@dataclass(slots=True)
class QuoteSnapshot:
    """Represents the latest quote snapshot for a stock symbol."""

    symbol: str
    ts: str
    last: float | None
    bid: float | None
    ask: float | None
    close: float | None
    volume: float | None
    source: str
