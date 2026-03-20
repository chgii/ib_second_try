"""Chart service definitions."""

from __future__ import annotations

from app.models.bar import BarData
from app.models.chart_point import ChartPoint


class ChartService:
    """Manage chart-oriented transformations and retrieval of time series data."""

    def __init__(self, max_points_per_symbol: int = 500) -> None:
        """Initialize the chart service."""
        self._max_points_per_symbol = max_points_per_symbol
        self._charts: dict[str, list[ChartPoint]] = {}

    def append_chart_point(self, symbol: str, point: ChartPoint) -> None:
        """Append a chart point to the tracked series for a symbol."""
        chart = self._charts.setdefault(symbol, [])
        chart.append(point)
        self.trim_chart(symbol)

    def replace_chart(self, symbol: str, points: list[ChartPoint]) -> None:
        """Replace the entire chart series for a symbol."""
        self._charts[symbol] = list(points)
        self.trim_chart(symbol)

    def get_chart(self, symbol: str) -> list[ChartPoint]:
        """Return chart points for a tracked symbol."""
        return list(self._charts.get(symbol, []))

    def trim_chart(self, symbol: str) -> None:
        """Trim chart history to the configured retention limit."""
        chart = self._charts.get(symbol, [])
        if len(chart) > self._max_points_per_symbol:
            self._charts[symbol] = chart[-self._max_points_per_symbol :]

    def build_points_from_bars(self, symbol: str, bars: list[BarData]) -> list[ChartPoint]:
        """Transform historical bars into chart points."""
        return [
            ChartPoint(symbol=symbol, ts=bar.ts, close=bar.close, source=bar.source)
            for bar in bars
        ]
