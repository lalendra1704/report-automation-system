from fastapi.testclient import TestClient

from research_and_analyst.api.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")

    assert response.status_code == 200


def test_invalid_login_input():
    response = client.post(
        "/api/v1/auth/login",
        json={}
    )

    assert response.status_code == 422


def test_unauthorized_research():
    response = client.post(
        "/api/v1/research",
        json={
            "topic": "Agentic AI",
            "mode": "standard"
        }
    )

    assert response.status_code == 401


def test_invalid_endpoint():
    response = client.get("/invalid-route")

    assert response.status_code == 404


def test_metrics_endpoint():
    response = client.get("/metrics")

    assert response.status_code == 200
    assert "python_info" in response.text