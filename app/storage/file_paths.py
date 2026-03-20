"""File path helper definitions for persistent storage."""

from pathlib import Path


class FilePaths:
    """Build and manage file paths used by the file-based storage layer."""

    def __init__(self, base_dir: Path) -> None:
        """Initialize file path helpers with a base data directory."""
        self.data_dir = Path(base_dir)
        # self.data_dir = base_dir
        self.charts_dir = self.data_dir / "charts"
        self.events_dir = self.data_dir / "events"
        self.runtime_dir = self.data_dir / "runtime"
        self.snapshots_dir = self.data_dir / "snapshots"
        self.symbols_file = self.runtime_dir / "symbols.json"
        self.latest_quotes_file = self.snapshots_dir / "latest_quotes.json"
        self.subscriptions_file = self.runtime_dir / "subscriptions.json"
        self.system_state_file = self.runtime_dir / "system_state.json"
        self.events_file = self.events_dir / "events.jsonl"

    def chart_file(self, symbol: str) -> Path:
        """Return the path for a symbol chart file."""
        normalized_symbol = symbol.strip().upper()
        return self.charts_dir / f"{normalized_symbol}.json"
