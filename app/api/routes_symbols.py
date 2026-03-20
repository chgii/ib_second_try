"""Symbol route placeholders."""


def list_symbols() -> dict[str, object]:
    """Return the registered symbols payload."""
    raise NotImplementedError()


def create_symbol(symbol: str) -> dict[str, object]:
    """Register a symbol and return the resulting payload."""
    raise NotImplementedError()
