import pytest
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_get_roi_model():
    response = client.get("/api/roi-models/roi1")
    assert response.status_code == 200
    data = response.json()
    assert data["roiModelId"] == "roi1"
