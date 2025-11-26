import pytest
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_get_proposal():
    response = client.get("/api/proposals/p1001")
    assert response.status_code == 200
    data = response.json()
    assert data["proposalId"] == "p1001"

def test_export_proposal_unapproved():
    response = client.post("/api/proposals/p1001/export", json={"format": "pdf"})
    assert response.status_code == 400

def test_approve_and_export_proposal():
    # Approve first
    client.post("/api/users/token", json={"email": "bob@acme.com", "password": "password"})
    client.post("/api/proposals/p1001/approve")
    response = client.post("/api/proposals/p1001/export", json={"format": "pdf"})
    assert response.status_code == 200
    assert "downloadUrl" in response.json()
