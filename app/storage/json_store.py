"""JSON store abstractions for file-based persistence."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


class JsonStore:
    """Read and write JSON payloads to the local file system."""

    def __init__(self, base_dir: Path) -> None:
        """Initialize the JSON store with a base directory."""
        self._base_dir = base_dir

    def read_json(self, path: Path, default: object | None = None) -> object:
        """Read a JSON payload from the specified path."""
        if not path.exists():
            return default
        with path.open("r", encoding="utf-8") as handle:
            return json.load(handle)

    def write_json(self, path: Path, payload: object) -> None:
        """Write a JSON payload to the specified path."""
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8") as handle:
            json.dump(payload, handle, indent=2, sort_keys=True)

    def write_json_atomic(self, path: Path, payload: object) -> None:
        """Write a JSON payload using a replace-based atomic strategy."""
        path.parent.mkdir(parents=True, exist_ok=True)
        temporary_path = path.with_suffix(f"{path.suffix}.tmp")
        with temporary_path.open("w", encoding="utf-8") as handle:
            json.dump(payload, handle, indent=2, sort_keys=True)
        temporary_path.replace(path)
