from fastapi.testclient import TestClient

from ai_core.api.main import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_capabilities_endpoint():
    response = client.get("/v1/capabilities")
    assert response.status_code == 200
    assert "reasoning_workflow_plans" in response.json()["available"]


def test_reasoning_plan_endpoint():
    response = client.post(
        "/v1/reasoning/plan",
        json={"task": "Explain gravity"},
    )
    assert response.status_code == 200
    payload = response.json()
    assert payload["task"] == "Explain gravity"
    assert payload["steps"]
    assert payload["verification_checks"]


def test_reasoning_plan_rejects_blank_task():
    response = client.post(
        "/v1/reasoning/plan",
        json={"task": "   "},
    )
    assert response.status_code == 422
