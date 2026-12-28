from fastapi.testclient import TestClient

from cloudops.main import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_readiness_endpoint():
    assert client.get("/ready").json() == {"status": "ready"}


def test_platform_inventory_is_local_first():
    payload = client.get("/api/v1/platform").json()
    assert payload["execution_mode"] == "local"
    assert any(module["name"] == "spn-expiry-reporting" for module in payload["modules"])


def test_spn_report_contains_metadata_only():
    payload = client.get("/api/v1/spn/expiring?within_days=60&as_of=2026-12-28T00:00:00Z").json()
    assert payload["total"] == 3
    assert payload["summary"]["expired"] == 1
    assert all("secret" not in key.lower() for item in payload["items"] for key in item)


def test_spn_report_rejects_out_of_range_window():
    response = client.get("/api/v1/spn/expiring?within_days=0")
    assert response.status_code == 422


def test_csv_export():
    response = client.get("/api/v1/spn/expiring.csv?as_of=2026-12-28T00:00:00Z")
    assert response.status_code == 200
    assert response.headers["content-type"].startswith("text/csv")
    assert "application,credential_id" in response.text
