import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_lead_qualification():
    # Register and login user
    client.post("/api/users/register", json={"name": "Test User", "email": "test1@example.com", "password": "testpass", "role": "sales_rep"})
    resp = client.post("/api/users/login", json={"email": "test1@example.com", "password": "testpass"})
    token = resp.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    # Simulate lead qualification
    # (Assume a lead with leadId 'lead123' exists in DB)
    resp = client.post("/api/leads/lead123/qualify", json={"agent": "ag1", "confidenceThreshold": 0.8}, headers=headers)
    assert resp.status_code == 200
    assert resp.json()["status"] in ["Qualified", "PendingHumanReview"]
