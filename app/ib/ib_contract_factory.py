"""Contract factory abstractions for Interactive Brokers."""


class IBContractFactory:
    """Create Interactive Brokers contract objects for stock symbols."""

    def __init__(self) -> None:
        """Initialize the contract factory."""

    def create_stock_contract(self, symbol: str, exchange: str = "SMART", currency: str = "USD") -> object:
        """Build a stock contract definition for a symbol."""
        raise NotImplementedError()
