"""Flush scheduler service definitions."""

from __future__ import annotations

from app.services.app_state_service import AppStateService
from app.services.file_persistence_service import FilePersistenceService


class FlushSchedulerService:
    """Schedule periodic flushes of in-memory state to file storage."""

    def __init__(
        self,
        file_persistence_service: FilePersistenceService,
        app_state_service: AppStateService,
        interval_seconds: int,
    ) -> None:
        """Initialize the flush scheduler service."""
        self._file_persistence_service = file_persistence_service
        self._app_state_service = app_state_service
        self._interval_seconds = interval_seconds
        self._running = False

    def start(self) -> None:
        """Start the periodic flush scheduler."""
        raise NotImplementedError()

    def stop(self) -> None:
        """Stop the periodic flush scheduler."""
        raise NotImplementedError()

    def flush_once(self) -> None:
        """Trigger a single flush cycle immediately."""
        raise NotImplementedError()
