from app.main import create_application
from app.config import AppConfig

def test_create_application():
    config = AppConfig()
    app = create_application(config)

    assert app is not None
