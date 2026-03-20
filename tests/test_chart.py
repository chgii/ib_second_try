from app.services.chart_service import ChartService
from app.models.chart_point import ChartPoint

def test_chart_append_and_get():
    service = ChartService(max_points_per_symbol=10)

    point = ChartPoint(symbol="AAPL", ts="t1", close=100.0, source="test")

    service.append_chart_point("AAPL", point)

    chart = service.get_chart("AAPL")

    assert len(chart) == 1
    assert chart[0].close == 100.0


def test_chart_trim():
    service = ChartService(max_points_per_symbol=2)

    service.append_chart_point("AAPL", ChartPoint("AAPL", "t1", 1, "test"))
    service.append_chart_point("AAPL", ChartPoint("AAPL", "t2", 2, "test"))
    service.append_chart_point("AAPL", ChartPoint("AAPL", "t3", 3, "test"))

    chart = service.get_chart("AAPL")

    assert len(chart) <= 2
