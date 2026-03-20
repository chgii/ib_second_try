"""Snapshot service definitions."""

from app.models.quote import QuoteSnapshot


class SnapshotService:
    """Create point-in-time snapshots for symbols and application state."""

    def __init__(self) -> None:
        """Initialize the snapshot service."""

    def build_quote_snapshot(self, symbol: str) -> QuoteSnapshot:
        """Build a quote snapshot for a tracked symbol."""
        raise NotImplementedError()

    def export_snapshot(self, symbol: str) -> dict[str, object]:
        """Export a serializable snapshot payload for a symbol."""
        raise NotImplementedError()
