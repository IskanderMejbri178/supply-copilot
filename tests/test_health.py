import pytest
from fastapi.testclient import TestClient

from supply_copilot.api import app, database_is_up

client = TestClient(app)


@pytest.fixture(autouse=True)
def reset_overrides():
    yield
    app.dependency_overrides.clear()


def test_health_ok_quand_la_base_repond():
    app.dependency_overrides[database_is_up] = lambda: True

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "up"}


def test_health_503_quand_la_base_est_down():
    app.dependency_overrides[database_is_up] = lambda: False

    response = client.get("/health")

    assert response.status_code == 503
    assert response.json()["database"] == "down"


@pytest.mark.integration
def test_health_avec_la_vraie_base():
    response = client.get("/health")

    assert response.status_code == 200
