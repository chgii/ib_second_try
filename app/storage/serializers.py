"""Serialization helpers for application models."""

from app.models.app_event import AppEvent
from app.models.quote import QuoteSnapshot
from app.models.symbol_state import SymbolState


class SerializerRegistry:
    """Convert application models to and from storage-friendly payloads."""

    def __init__(self) -> None:
        """Initialize the serializer registry."""

    def serialize_quote(self, quote: QuoteSnapshot) -> dict[str, object]:
        """Serialize a quote snapshot into a JSON-friendly payload."""
        raise NotImplementedError()

    def serialize_symbol_state(self, state: SymbolState) -> dict[str, object]:
        """Serialize a symbol state into a JSON-friendly payload."""
        raise NotImplementedError()

    def serialize_event(self, event: AppEvent) -> dict[str, object]:
        """Serialize an application event into a JSON-friendly payload."""
        raise NotImplementedError()
