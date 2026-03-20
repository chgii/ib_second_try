"""Snapshot service definitions."""

from __future__ import annotations

from app.services.app_state_service import AppStateService


class SnapshotService:
    """Create point-in-time snapshots for symbols and application state."""

    def __init__(self, app_state_service: AppStateService) -> None:
        """Initialize the snapshot service."""
        self._app_state_service = app_state_service

    def get_dashboard_snapshot(self) -> dict[str, object]:
        """Build a dashboard snapshot for all tracked symbols."""
        raise NotImplementedError()

    def get_symbol_snapshot(self, symbol: str) -> dict[str, object]:
        """Build a snapshot payload for a single symbol."""
        raise NotImplementedError()

    def get_chart_snapshot(self, symbol: str) -> dict[str, object]:
        """Build a chart snapshot payload for a single symbol."""
        raise NotImplementedError()
