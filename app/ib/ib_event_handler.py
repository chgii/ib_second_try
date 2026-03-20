"""Event handling abstractions for Interactive Brokers callbacks."""

from app.models.app_event import AppEvent


class IBEventHandler:
    """Translate Interactive Brokers events into application-facing events."""

    def __init__(self) -> None:
        """Initialize the event handler."""

    def handle_connection_event(self, event: AppEvent) -> None:
        """Handle an event related to the IB connection lifecycle."""
        raise NotImplementedError()

    def handle_market_data_event(self, payload: object) -> None:
        """Handle an event carrying market data updates."""
        raise NotImplementedError()

    def handle_error_event(self, code: int, message: str) -> None:
        """Handle an error callback received from Interactive Brokers."""
        raise NotImplementedError()
