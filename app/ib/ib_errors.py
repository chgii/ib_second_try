"""Custom exceptions for the Interactive Brokers layer."""


class IBIntegrationError(Exception):
    """Base exception for IB integration related failures."""


class IBConnectionError(IBIntegrationError):
    """Raised when a connection operation with IB fails."""


class IBRequestError(IBIntegrationError):
    """Raised when a market data request to IB fails."""
