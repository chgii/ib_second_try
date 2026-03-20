"""Connection management abstractions for Interactive Brokers."""

from app.config import IBKRConfig


class IBConnectionManager:
    """Manage the lifecycle of the Interactive Brokers connection."""

    def __init__(self, config: IBKRConfig) -> None:
        """Initialize the connection manager with IBKR configuration."""
        self._config = config

    def connect(self) -> None:
        """Establish a connection to Interactive Brokers."""
        raise NotImplementedError()

    def disconnect(self) -> None:
        """Close the connection to Interactive Brokers."""
        raise NotImplementedError()

    def is_connected(self) -> bool:
        """Return whether the connection is currently active."""
        raise NotImplementedError()
