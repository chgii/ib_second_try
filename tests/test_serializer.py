from app.storage.serializers import SerializerRegistry
from app.models.quote import QuoteSnapshot

def test_quote_serialization_roundtrip():
    s = SerializerRegistry()

    quote = QuoteSnapshot(
        symbol="AAPL",
        ts="now",
        last=100,
        bid=99,
        ask=101,
        close=98,
        volume=1000,
        source="test"
    )

    data = s.serialize_quote(quote)
    restored = s.deserialize_quote(data)

    assert restored.symbol == "AAPL"
    assert restored.last == 100
    assert restored.bid == 99
