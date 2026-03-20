"""Chart service definitions."""

from app.models.bar import BarData
from app.models.chart_point import ChartPoint


class ChartService:
    """Manage chart-oriented transformations and retrieval of time series data."""

    def __init__(self) -> None:
        """Initialize the chart service."""

    def append_chart_point(self, point: ChartPoint) -> None:
        """Append a chart point to the tracked series for a symbol."""
        raise NotImplementedError()

    def build_points_from_bars(self, bars: list[BarData]) -> list[ChartPoint]:
        """Transform historical bars into chart points."""
        raise NotImplementedError()

    def get_chart(self, symbol: str) -> list[ChartPoint]:
        """Return chart points for a tracked symbol."""
        raise NotImplementedError()
