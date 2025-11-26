import pytest
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_list_opportunities():
    response = client.get("/api/opportunities/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_get_opportunity():
    response = client.get("/api/opportunities/opp500")
    assert response.status_code == 200
    data = response.json()
    assert data["opportunityId"] == "opp500"
