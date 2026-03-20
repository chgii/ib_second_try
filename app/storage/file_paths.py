"""File path helper definitions for persistent storage."""

from pathlib import Path


class FilePaths:
    """Build and manage file paths used by the file-based storage layer."""

    def __init__(self, base_dir: Path) -> None:
        """Initialize file path helpers with a base data directory."""
        self._base_dir = base_dir

    def snapshot_path(self, symbol: str) -> Path:
        """Return the path for a symbol snapshot file."""
        raise NotImplementedError()

    def chart_path(self, symbol: str) -> Path:
        """Return the path for a symbol chart file."""
        raise NotImplementedError()

    def events_path(self) -> Path:
        """Return the path for the application events file."""
        raise NotImplementedError()
