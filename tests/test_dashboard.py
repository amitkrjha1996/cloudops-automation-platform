from cloudops.main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_dashboard_page_is_served():
    response = client.get("/")
    assert response.status_code == 200
    assert "CloudOps Control Center" in response.text


def test_dashboard_assets_are_served():
    response = client.get("/assets/dashboard.js")
    assert response.status_code == 200
    assert "refreshDashboard" in response.text


def test_spn_rotation_requires_approval_and_never_touches_secrets():
    pending = client.post(
        "/api/v1/spn/rotation/simulate",
        json={"credential_id": "synthetic-cred-001", "approved": False},
    )
    assert pending.status_code == 200
    assert pending.json()["status"] == "approval_pending"
    assert pending.json()["credential_material_accessed"] is False

    completed = client.post(
        "/api/v1/spn/rotation/simulate",
        json={
            "credential_id": "synthetic-cred-001",
            "approved": True,
            "validation_passed": True,
        },
    )
    assert completed.status_code == 200
    assert completed.json()["status"] == "ready_for_controlled_cutover"
    assert completed.json()["old_credential_retired"] is False


def test_spn_rotation_simulation_rolls_back_on_validation_failure():
    response = client.post(
        "/api/v1/spn/rotation/simulate",
        json={
            "credential_id": "synthetic-cred-001",
            "approved": True,
            "validation_passed": False,
        },
    )
    assert response.json()["status"] == "rolled_back"
