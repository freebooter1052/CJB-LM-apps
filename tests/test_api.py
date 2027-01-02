import pytest
from fastapi.testclient import TestClient

from core.api import create_app


@pytest.fixture
def client() -> TestClient:
    return TestClient(create_app("secret"))


def test_health_with_token(client: TestClient) -> None:
    reply = client.get("/api/health", headers={"Authorization": "Bearer secret"})
    assert reply.status_code == 200
    assert reply.json() == {"backend": "ok"}


@pytest.mark.parametrize("header", [None, "", "secret", "Bearer wrong", "Bearer é".encode()])
def test_health_rejects_missing_or_wrong_token(
    client: TestClient, header: str | bytes | None
) -> None:
    headers = {} if header is None else {"Authorization": header}
    assert client.get("/api/health", headers=headers).status_code == 401


@pytest.mark.parametrize("path", ["/docs", "/redoc", "/openapi.json"])
def test_no_page_skips_the_token(client: TestClient, path: str) -> None:
    assert client.get(path).status_code == 404


def test_environment_cannot_turn_telemetry_on(
    monkeypatch: pytest.MonkeyPatch, caplog: pytest.LogCaptureFixture
) -> None:
    monkeypatch.setenv("FASTAPI_OTEL_AUTO_CONFIGURE", "true")
    monkeypatch.setenv("OTEL_EXPORTER_OTLP_ENDPOINT", "http://127.0.0.1:9")
    with TestClient(create_app("secret")):
        pass
    # If FastAPI obeyed these, it would warn that no exporter is installed.
    assert "telemetry" not in caplog.text
