"""Application event model definitions."""

from dataclasses import dataclass


@dataclass(slots=True)
class AppEvent:
    """Represents an application event emitted by a system component."""

    ts: str
    level: str
    component: str
    message: str
    symbol: str | None
