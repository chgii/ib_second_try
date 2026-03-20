"""JSON store abstractions for file-based persistence."""

from pathlib import Path


class JsonStore:
    """Read and write JSON payloads to the local file system."""

    def __init__(self, base_dir: Path) -> None:
        """Initialize the JSON store with a base directory."""
        self._base_dir = base_dir

    def read(self, path: Path) -> dict[str, object] | list[object] | None:
        """Read a JSON payload from the specified path."""
        raise NotImplementedError()

    def write(self, path: Path, payload: dict[str, object] | list[object]) -> None:
        """Write a JSON payload to the specified path."""
        raise NotImplementedError()
