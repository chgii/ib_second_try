"""Subscription model definitions."""

from dataclasses import dataclass


@dataclass(slots=True)
class SubscriptionInfo:
    """Represents subscription state for a market data request."""

    symbol: str
    req_id: int
    active: bool
    subscribed_at: str
    cancelled_at: str | None
