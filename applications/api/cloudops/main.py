"""HTTP API and static dashboard for the CloudOps Automation Platform."""

from __future__ import annotations

import os
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse, PlainTextResponse
from pydantic import BaseModel
from fastapi.staticfiles import StaticFiles

from cloudops.spn import SAMPLE_CREDENTIALS, build_expiry_report, simulate_rotation

APP_VERSION = "0.2.0"
ROOT = Path(__file__).resolve().parents[3]
DASHBOARD = Path(os.getenv("CLOUDOPS_DASHBOARD_DIR", str(ROOT / "applications" / "dashboard")))
app = FastAPI(
    title="CloudOps Automation Platform",
    description="Local-first operations, governance, and automation API.",
    version=APP_VERSION,
)
app.mount("/assets", StaticFiles(directory=DASHBOARD / "assets"), name="assets")


@app.get("/", include_in_schema=False)
def dashboard() -> FileResponse:
    return FileResponse(DASHBOARD / "index.html")


@app.get("/health", tags=["operations"])
def health() -> dict[str, str]:
    return {"status": "healthy", "service": "cloudops-api", "version": APP_VERSION}


@app.get("/ready", tags=["operations"])
def readiness() -> dict[str, str]:
    return {"status": "ready"}


@app.get("/metrics", response_class=PlainTextResponse, tags=["observability"])
def metrics() -> str:
    return (\n        "# HELP cloudops_api_up API health state.\\n"\n        "# TYPE cloudops_api_up gauge\\n"\n        "cloudops_api_up 1\\n"\n    )


@app.get("/api/v1/platform", tags=["platform"])
def platform_inventory() -> dict[str, Any]:
    return {
        "name": "CloudOps Automation Platform",
        "version": APP_VERSION,
        "execution_mode": os.getenv("CLOUDOPS_MODE", "local"),
        "modules": [
            {"name": "operations-api", "status": "available"},
            {"name": "dashboard", "status": "available"},
            {"name": "spn-expiry-reporting", "status": "available", "mode": "synthetic"},
            {"name": "terraform-azure", "status": "scaffolded", "mode": "opt-in"},
            {"name": "container-security", "status": "planned"},
            {"name": "observability", "status": "starter"},
        ],
    }


@app.get("/api/v1/spn/expiring", tags=["identity-governance"])
def spn_expiry_report(
    within_days: int = Query(default=60, ge=1, le=730),
    as_of: datetime | None = Query(default=None),  # noqa: B008
) -> dict[str, Any]:
    reference = as_of or datetime.now(UTC)
    try:
        return build_expiry_report(SAMPLE_CREDENTIALS, within_days, reference)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.get("/api/v1/spn/expiring.csv", response_class=PlainTextResponse, tags=["identity-governance"])
def spn_expiry_csv(
    within_days: int = Query(default=60, ge=1, le=730),
    as_of: datetime | None = Query(default=None),  # noqa: B008
) -> PlainTextResponse:
    from cloudops.spn import report_to_csv

    report = build_expiry_report(SAMPLE_CREDENTIALS, within_days, as_of or datetime.now(UTC))
    return PlainTextResponse(
        report_to_csv(report["items"]),
        media_type="text/csv",
        headers={"Content-Disposition": 'attachment; filename="spn-expiry-report.csv"'},
    )


class RotationSimulationRequest(BaseModel):
    credential_id: str
    approved: bool = False
    validation_passed: bool = True


@app.post("/api/v1/spn/rotation/simulate", tags=["identity-governance"])
def spn_rotation_simulation(request: RotationSimulationRequest) -> dict[str, Any]:
    """Run a metadata-only rotation simulation. No live identity provider is contacted."""
    try:
        return simulate_rotation(
            request.credential_id, request.approved, request.validation_passed
        )
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
