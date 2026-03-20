"""Serialization helpers for application models."""

from __future__ import annotations

from app.models.app_event import AppEvent
from app.models.bar import BarData
from app.models.chart_point import ChartPoint
from app.models.quote import QuoteSnapshot
from app.models.subscription import SubscriptionInfo
from app.models.symbol_state import SymbolState


class SerializerRegistry:
    """Convert application models to and from storage-friendly payloads."""

    def __init__(self) -> None:
        """Initialize the serializer registry."""

    def serialize_quote(self, quote: QuoteSnapshot) -> dict[str, object]:
        """Serialize a quote snapshot into a JSON-friendly payload."""
        return {
            "symbol": quote.symbol,
            "ts": quote.ts,
            "last": quote.last,
            "bid": quote.bid,
            "ask": quote.ask,
            "close": quote.close,
            "volume": quote.volume,
            "source": quote.source,
        }

    def deserialize_quote(self, data: dict[str, object]) -> QuoteSnapshot:
        """Deserialize a quote snapshot from a JSON-friendly payload."""
        return QuoteSnapshot(
            symbol=str(data["symbol"]),
            ts=str(data["ts"]),
            last=self._optional_float(data.get("last")),
            bid=self._optional_float(data.get("bid")),
            ask=self._optional_float(data.get("ask")),
            close=self._optional_float(data.get("close")),
            volume=self._optional_float(data.get("volume")),
            source=str(data["source"]),
        )

    def serialize_chart_point(self, point: ChartPoint) -> dict[str, object]:
        """Serialize a chart point into a JSON-friendly payload."""
        return {
            "symbol": point.symbol,
            "ts": point.ts,
            "close": point.close,
            "source": point.source,
        }

    def deserialize_chart_point(self, data: dict[str, object]) -> ChartPoint:
        """Deserialize a chart point from a JSON-friendly payload."""
        return ChartPoint(
            symbol=str(data["symbol"]),
            ts=str(data["ts"]),
            close=float(data["close"]),
            source=str(data["source"]),
        )

    def serialize_bar(self, bar: BarData) -> dict[str, object]:
        """Serialize historical bar data into a JSON-friendly payload."""
        return {
            "symbol": bar.symbol,
            "ts": bar.ts,
            "open": bar.open,
            "high": bar.high,
            "low": bar.low,
            "close": bar.close,
            "volume": bar.volume,
            "source": bar.source,
        }

    def deserialize_bar(self, data: dict[str, object]) -> BarData:
        """Deserialize historical bar data from a JSON-friendly payload."""
        return BarData(
            symbol=str(data["symbol"]),
            ts=str(data["ts"]),
            open=float(data["open"]),
            high=float(data["high"]),
            low=float(data["low"]),
            close=float(data["close"]),
            volume=self._optional_float(data.get("volume")),
            source=str(data["source"]),
        )

    def serialize_symbol_state(self, state: SymbolState) -> dict[str, object]:
        """Serialize a symbol state into a JSON-friendly payload."""
        return {
            "symbol": state.symbol,
            "latest_quote": self.serialize_quote(state.latest_quote) if state.latest_quote else None,
            "chart_points": [self.serialize_chart_point(point) for point in state.chart_points],
            "is_subscribed": state.is_subscribed,
            "last_update_ts": state.last_update_ts,
        }

    def deserialize_symbol_state(self, data: dict[str, object]) -> SymbolState:
        """Deserialize a symbol state from a JSON-friendly payload."""
        latest_quote_data = data.get("latest_quote")
        chart_points_data = data.get("chart_points", [])
        return SymbolState(
            symbol=str(data["symbol"]),
            latest_quote=self.deserialize_quote(latest_quote_data) if isinstance(latest_quote_data, dict) else None,
            chart_points=[self.deserialize_chart_point(item) for item in chart_points_data if isinstance(item, dict)],
            is_subscribed=bool(data.get("is_subscribed", False)),
            last_update_ts=str(data["last_update_ts"]) if data.get("last_update_ts") is not None else None,
        )

    def serialize_subscription(self, subscription: SubscriptionInfo) -> dict[str, object]:
        """Serialize subscription metadata into a JSON-friendly payload."""
        return {
            "symbol": subscription.symbol,
            "req_id": subscription.req_id,
            "active": subscription.active,
            "subscribed_at": subscription.subscribed_at,
            "cancelled_at": subscription.cancelled_at,
        }

    def deserialize_subscription(self, data: dict[str, object]) -> SubscriptionInfo:
        """Deserialize subscription metadata from a JSON-friendly payload."""
        return SubscriptionInfo(
            symbol=str(data["symbol"]),
            req_id=int(data["req_id"]),
            active=bool(data["active"]),
            subscribed_at=str(data["subscribed_at"]),
            cancelled_at=str(data["cancelled_at"]) if data.get("cancelled_at") is not None else None,
        )

    def serialize_event(self, event: AppEvent) -> dict[str, object]:
        """Serialize an application event into a JSON-friendly payload."""
        return {
            "ts": event.ts,
            "level": event.level,
            "component": event.component,
            "message": event.message,
            "symbol": event.symbol,
        }

    def deserialize_event(self, data: dict[str, object]) -> AppEvent:
        """Deserialize an application event from a JSON-friendly payload."""
        return AppEvent(
            ts=str(data["ts"]),
            level=str(data["level"]),
            component=str(data["component"]),
            message=str(data["message"]),
            symbol=str(data["symbol"]) if data.get("symbol") is not None else None,
        )

    @staticmethod
    def _optional_float(value: object | None) -> float | None:
        """Convert a possibly-null numeric JSON value into a float."""
        return float(value) if value is not None else None
