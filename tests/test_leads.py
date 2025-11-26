import pytest
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_list_leads():
    response = client.get("/api/leads/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_qualify_lead():
    response = client.post("/api/leads/lead123/qualify", json={"agentId": "ag1", "confidenceThreshold": 0.8})
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "Qualified"
    assert "score" in data

def test_escalate_lead():
    response = client.post("/api/leads/lead123/escalate", json={"reason": "Manual review"})
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "PendingHumanReview"
    assert "escalationId" in data
