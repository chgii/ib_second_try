"""File persistence service definitions."""

from __future__ import annotations

from app.models.app_event import AppEvent
from app.models.chart_point import ChartPoint
from app.models.quote import QuoteSnapshot
from app.models.subscription import SubscriptionInfo
from app.storage.file_paths import FilePaths
from app.storage.json_store import JsonStore
from app.storage.serializers import SerializerRegistry


class FilePersistenceService:
    """Persist snapshots, chart data, and events to the file system."""

    def __init__(self, file_paths: FilePaths, json_store: JsonStore, serializer_registry: SerializerRegistry) -> None:
        """Initialize the file persistence service."""
        self._file_paths = file_paths
        self._json_store = json_store
        self._serializer_registry = serializer_registry

    def load_symbols(self) -> list[str]:
        """Load tracked symbols from storage."""
        raise NotImplementedError()

    def save_symbols(self, symbols: list[str]) -> None:
        """Persist the tracked symbol list to storage."""
        raise NotImplementedError()

    def load_latest_quotes(self) -> dict[str, QuoteSnapshot]:
        """Load latest quotes from storage."""
        raise NotImplementedError()

    def save_latest_quotes(self, quotes: dict[str, QuoteSnapshot]) -> None:
        """Persist latest quotes to storage."""
        raise NotImplementedError()

    def load_chart(self, symbol: str) -> list[ChartPoint]:
        """Load persisted chart points for a symbol."""
        raise NotImplementedError()

    def save_chart(self, symbol: str, points: list[ChartPoint]) -> None:
        """Persist chart points for a symbol."""
        raise NotImplementedError()

    def append_event(self, event: AppEvent) -> None:
        """Append an application event to storage."""
        raise NotImplementedError()

    def save_runtime_state(self, subscriptions: dict[str, SubscriptionInfo], connected: bool) -> None:
        """Persist runtime subscription and connectivity metadata."""
        raise NotImplementedError()
