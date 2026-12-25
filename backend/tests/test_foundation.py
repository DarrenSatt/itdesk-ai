import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError

from app.core.config import Settings
from app.main import create_app


@pytest.fixture
def client():
    with TestClient(create_app(Settings(app_environment="test", database_url=None))) as value:
        yield value


def test_health(client):
    assert client.get("/api/v1/health").json() == {
        "status": "ok",
        "service": "itdesk-ai-backend",
        "version": "0.1.0",
    }


def test_readiness_without_db(client):
    response = client.get("/api/v1/ready")
    assert response.status_code == 503
    assert response.json()["database"] == "not_configured"


def test_cors(client):
    good = client.get("/api/v1/health", headers={"Origin": "http://localhost:5173"})
    assert good.headers["access-control-allow-origin"] == "http://localhost:5173"
    bad = client.get("/api/v1/health", headers={"Origin": "https://untrusted.example"})
    assert "access-control-allow-origin" not in bad.headers


def test_openapi(client):
    assert "/api/v1/health" in client.get("/openapi.json").json()["paths"]


def test_invalid_settings():
    with pytest.raises(ValidationError):
        Settings(frontend_origins=["*"])
    with pytest.raises(ValidationError):
        Settings(database_url="sqlite:///wrong")
