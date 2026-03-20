from app.storage.file_paths import FilePaths

def test_chart_file_path():
    paths = FilePaths(base_dir="data")

    p = paths.chart_file("AAPL")

    assert "AAPL" in str(p)


def test_paths_exist_attributes():
    paths = FilePaths(base_dir="data")

    assert paths.symbols_file is not None
    assert paths.latest_quotes_file is not None
    assert paths.events_file is not None
