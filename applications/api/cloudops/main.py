"""HTTP API for the CloudOps Automation Platform."""

from __future__ import annotations

import os
from datetime import UTC, datetime
from typing import Any

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import PlainTextResponse

from cloudops.spn import SAMPLE_CREDENTIALS, build_expiry_report

APP_VERSION = "0.1.0"
app = FastAPI(
    title="CloudOps Automation Platform",
    description="Local-first operations, governance, and automation API.",
    version=APP_VERSION,
)


@app.get("/health", tags=["operations"])
def health() -> dict[str, str]:
    """Liveness probe. Does not depend on cloud services."""
    return {"status": "healthy", "service": "cloudops-api", "version": APP_VERSION}


@app.get("/ready", tags=["operations"])
def readiness() -> dict[str, str]:
    """Readiness probe for the stateless starter service."""
    return {"status": "ready"}


@app.get("/metrics", response_class=PlainTextResponse, tags=["observability"])
def metrics() -> str:
    """Minimal Prometheus text exposition; production metrics should be instrumented."""
    return (
        "# HELP cloudops_api_up Whether the CloudOps API is responding.\n"
        "# TYPE cloudops_api_up gauge\n"
        "cloudops_api_up 1\n"
    )


@app.get("/api/v1/platform", tags=["platform"])
def platform_inventory() -> dict[str, Any]:
    """Describe implemented platform modules and their execution modes."""
    return {
        "name": "CloudOps Automation Platform",
        "version": APP_VERSION,
        "execution_mode": os.getenv("CLOUDOPS_MODE", "local"),
        "modules": [
            {"name": "operations-api", "status": "available"},
            {"name": "spn-expiry-reporting", "status": "available", "mode": "synthetic"},
            {"name": "terraform-azure", "status": "scaffolded", "mode": "opt-in"},
            {"name": "container-security", "status": "planned"},
            {"name": "observability", "status": "starter"},
        ],
    }


@app.get("/api/v1/spn/expiring", tags=["identity-governance"])
def spn_expiry_report(
    within_days: int = Query(default=60, ge=1, le=730),
    as_of: datetime | None = Query(
        default=None, description="Optional ISO-8601 reference time"
    ),  # noqa: B008
) -> dict[str, Any]:
    """Return synthetic credential expiry metadata. Never returns credential material."""
    reference = as_of or datetime.now(UTC)
    try:
        return build_expiry_report(SAMPLE_CREDENTIALS, within_days=within_days, as_of=reference)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.get("/api/v1/spn/expiring.csv", response_class=PlainTextResponse, tags=["identity-governance"])
def spn_expiry_csv(
    within_days: int = Query(default=60, ge=1, le=730),
    as_of: datetime | None = Query(default=None),  # noqa: B008
) -> PlainTextResponse:
    """Download a CSV expiry report using synthetic sample metadata."""
    from cloudops.spn import report_to_csv

    report = build_expiry_report(SAMPLE_CREDENTIALS, within_days, as_of or datetime.now(UTC))
    return PlainTextResponse(
        report_to_csv(report["items"]),
        media_type="text/csv",
        headers={"Content-Disposition": 'attachment; filename="spn-expiry-report.csv"'},
    )
