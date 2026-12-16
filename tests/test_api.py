from unittest.mock import patch

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_home_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
    assert "CareConnect" in response.text


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_frontend_static_assets():
    response = client.get("/static/app.js")
    assert response.status_code == 200
    assert "fetch(API_URL" in response.text


def test_chat_endpoint():
    with patch("app.agents.graph.generate_answer") as mock_answer:
        mock_answer.return_value = {
            "answer": "General OPD is open Monday to Saturday, 9 AM to 6 PM.",
            "source": ["hospital_info.txt"],
            "latency_ms": 25
        }
        response = client.post(
            "/chat",
            json={
                "session_id": "test001",
                "message": "What are the hospital OPD timings?"
            }
        )

    assert response.status_code == 200
    data = response.json()
    assert data["session_id"] == "test001"
    assert data["response"]
    assert data["category"] == "hospital_information"
    assert data["priority"] == "normal"
