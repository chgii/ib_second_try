"""Symbol registry service definitions."""

from __future__ import annotations

from app.services.file_persistence_service import FilePersistenceService


class SymbolRegistryService:
    """Track registered stock symbols and their subscription metadata."""

    def __init__(self, file_persistence_service: FilePersistenceService) -> None:
        """Initialize the symbol registry service."""
        self._file_persistence_service = file_persistence_service
        self._symbols: list[str] = []

    def load_symbols(self) -> list[str]:
        """Load symbols from persistence into the registry."""
        self._symbols = self._file_persistence_service.load_symbols()
        return list(self._symbols)

    def add_symbol(self, symbol: str) -> None:
        """Register a stock symbol for application tracking."""
        normalized_symbol = symbol.strip().upper()
        if normalized_symbol in self._symbols:
            return
        self._symbols.append(normalized_symbol)
        self._file_persistence_service.save_symbols(self._symbols)

    def remove_symbol(self, symbol: str) -> None:
        """Remove a stock symbol from application tracking."""
        normalized_symbol = symbol.strip().upper()
        self._symbols = [existing for existing in self._symbols if existing != normalized_symbol]
        self._file_persistence_service.save_symbols(self._symbols)

    def list_symbols(self) -> list[str]:
        """Return all registered symbols."""
        return list(self._symbols)
