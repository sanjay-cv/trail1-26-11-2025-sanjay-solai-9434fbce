import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_proposal_export_requires_approval():
    # Register and login manager
    client.post("/api/users/register", json={"name": "Mgr", "email": "mgr@example.com", "password": "testpass", "role": "manager"})
    resp = client.post("/api/users/login", json={"email": "mgr@example.com", "password": "testpass"})
    token = resp.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    # Create proposal
    proposal_req = {
        "opportunityId": "opp500",
        "products": [{"productId": "sku-xyz", "quantity": 2, "unitPrice": 50000}],
        "templateId": "tpl1",
        "agent": "ag2"
    }
    resp = client.post("/api/proposals", json=proposal_req, headers=headers)
    assert resp.status_code == 200
    proposalId = resp.json()["proposalId"]
    # Try export before approval
    resp = client.post(f"/api/proposals/{proposalId}/export", json={"format": "pdf"}, headers=headers)
    assert resp.status_code == 400
    # Approve and export
    client.post(f"/api/proposals/{proposalId}/approve", json={}, headers=headers)
    resp = client.post(f"/api/proposals/{proposalId}/export", json={"format": "pdf"}, headers=headers)
    assert resp.status_code == 200
    assert "downloadLink" in resp.json()
