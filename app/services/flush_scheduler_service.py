"""Flush scheduler service definitions."""


class FlushSchedulerService:
    """Schedule periodic flushes of in-memory state to file storage."""

    def __init__(self, interval_seconds: int) -> None:
        """Initialize the flush scheduler service."""
        self._interval_seconds = interval_seconds

    def start(self) -> None:
        """Start the periodic flush scheduler."""
        raise NotImplementedError()

    def stop(self) -> None:
        """Stop the periodic flush scheduler."""
        raise NotImplementedError()

    def run_once(self) -> None:
        """Trigger a single flush cycle immediately."""
        raise NotImplementedError()
