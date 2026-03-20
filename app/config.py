"""Configuration models for the stock dashboard system."""

from dataclasses import dataclass, field
from pathlib import Path


@dataclass(slots=True)
class IBKRConfig:
    """Configuration required to connect to Interactive Brokers."""

    host: str = "127.0.0.1"
    port: int = 7497
    client_id: int = 1
    account_id: str | None = None


@dataclass(slots=True)
class StorageConfig:
    """Configuration that defines file-based persistence locations."""

    data_dir: Path = Path("data")
    snapshots_dir: Path = Path("data/snapshots")
    events_dir: Path = Path("data/events")
    charts_dir: Path = Path("data/charts")


@dataclass(slots=True)
class AppConfig:
    """Top-level application configuration container."""

    environment: str = "development"
    ibkr: IBKRConfig = field(default_factory=IBKRConfig)
    storage: StorageConfig = field(default_factory=StorageConfig)
    flush_interval_seconds: int = 30
