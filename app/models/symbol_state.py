"""Symbol state model definitions."""

from dataclasses import dataclass, field

from app.models.chart_point import ChartPoint
from app.models.quote import QuoteSnapshot


@dataclass(slots=True)
class SymbolState:
    """Represents the in-memory state tracked for a stock symbol."""

    symbol: str
    latest_quote: QuoteSnapshot | None = None
    chart_points: list[ChartPoint] = field(default_factory=list)
    is_subscribed: bool = False
    last_update_ts: str | None = None
