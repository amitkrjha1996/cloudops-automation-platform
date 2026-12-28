from fastapi.testclient import TestClient

from cloudops.main import app

client = TestClient(app)


def test_dashboard_page_is_served():
    response = client.get("/")
    assert response.status_code == 200
    assert "CloudOps Control Center" in response.text


def test_dashboard_assets_are_served():
    response = client.get("/assets/dashboard.js")
    assert response.status_code == 200
    assert "refreshDashboard" in response.text
