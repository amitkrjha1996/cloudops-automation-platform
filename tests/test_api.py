from cloudops.main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_platform_inventory_is_local_first():
    response = client.get("/api/v1/platform")
    assert response.status_code == 200
    assert response.json()["execution_mode"] == "local"


def test_spn_expiry_report_contains_metadata_only():
    response = client.get("/api/v1/spn/expiring")
    assert response.status_code == 200
    payload = response.json()
    assert payload["total"] == 3
    assert all("secret" not in str(item).lower() for item in payload["items"])


def test_spn_expiry_csv_download():
    response = client.get("/api/v1/spn/expiring.csv")
    assert response.status_code == 200
    assert "text/csv" in response.headers["content-type"]
    assert "credential_id" in response.text


def test_invalid_expiry_window_is_rejected():
    response = client.get("/api/v1/spn/expiring?within_days=0")
    assert response.status_code == 422


def test_metrics_endpoint():
    response = client.get("/metrics")
    assert response.status_code == 200
    assert "cloudops_api_up 1" in response.text
