"""Chart point model definitions."""

from dataclasses import dataclass


@dataclass(slots=True)
class ChartPoint:
    """Represents a single chart point for a stock symbol."""

    symbol: str
    ts: str
    close: float
    source: str
