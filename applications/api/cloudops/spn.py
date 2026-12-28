"""Safe SPN credential metadata reporting using synthetic sample data only."""

from __future__ import annotations

import csv
import io
from datetime import UTC, datetime
from typing import Any

SAMPLE_CREDENTIALS = [
    {
        "application": "sample-payments-api",
        "credential_id": "synthetic-cred-001",
        "owner_team": "AppOps",
        "expires_at": "2027-01-15T00:00:00Z",
    },
    {
        "application": "sample-reporting-job",
        "credential_id": "synthetic-cred-002",
        "owner_team": "DataOps",
        "expires_at": "2027-03-20T00:00:00Z",
    },
    {
        "application": "sample-monitoring-agent",
        "credential_id": "synthetic-cred-003",
        "owner_team": "PlatformOps",
        "expires_at": "2026-12-20T00:00:00Z",
    },
]


def _parse_timestamp(value: str) -> datetime:
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise ValueError("expires_at must include a timezone")
    return parsed.astimezone(UTC)


def build_expiry_report(
    credentials: list[dict[str, str]], within_days: int, as_of: datetime
) -> dict[str, Any]:
    """Classify credentials by expiry window without exposing any secret values."""
    if not 1 <= within_days <= 730:
        raise ValueError("within_days must be between 1 and 730")
    if as_of.tzinfo is None:
        raise ValueError("as_of must include a timezone")
    now = as_of.astimezone(UTC)
    items: list[dict[str, Any]] = []
    for credential in credentials:
        expiry = _parse_timestamp(credential["expires_at"])
        days_remaining = (expiry.date() - now.date()).days
        if days_remaining < 0:
            status = "expired"
        elif days_remaining == 0:
            status = "expires_today"
        elif days_remaining <= within_days:
            status = "expiring_soon"
        else:
            status = "healthy"
        items.append(
            {
                "application": credential["application"],
                "credential_id": credential["credential_id"],
                "owner_team": credential["owner_team"],
                "expires_at": expiry.isoformat().replace("+00:00", "Z"),
                "days_remaining": days_remaining,
                "status": status,
            }
        )
    items.sort(key=lambda item: item["days_remaining"])
    return {
        "as_of": now.isoformat().replace("+00:00", "Z"),
        "within_days": within_days,
        "total": len(items),
        "summary": {
            status: sum(item["status"] == status for item in items)
            for status in ("expired", "expires_today", "expiring_soon", "healthy")
        },
        "items": items,
    }


def report_to_csv(items: list[dict[str, Any]]) -> str:
    """Render report rows as CSV."""
    output = io.StringIO()
    fields = [
        "application",
        "credential_id",
        "owner_team",
        "expires_at",
        "days_remaining",
        "status",
    ]
    writer = csv.DictWriter(output, fieldnames=fields, extrasaction="ignore")
    writer.writeheader()
    writer.writerows(items)
    return output.getvalue()


def simulate_rotation(
    credential_id: str,
    approved: bool,
    validation_passed: bool = True,
) -> dict[str, Any]:
    """Simulate a guarded rotation using metadata only; never creates or changes credentials."""
    known_ids = {item["credential_id"] for item in SAMPLE_CREDENTIALS}
    if credential_id not in known_ids:
        raise ValueError("credential_id is not present in the synthetic sample inventory")
    audit = [{"event": "rotation_requested", "credential_id": credential_id}]
    if not approved:
        audit.append({"event": "approval_pending", "credential_id": credential_id})
        return {
            "simulation_only": True,
            "credential_id": credential_id,
            "status": "approval_pending",
            "credential_material_accessed": False,
            "audit": audit,
        }
    audit.extend(
        [
            {"event": "approval_granted", "credential_id": credential_id},
            {"event": "replacement_creation_simulated", "credential_id": credential_id},
        ]
    )
    if validation_passed:
        audit.append(
            {"event": "replacement_validation_passed", "credential_id": credential_id}
        )
        status = "ready_for_controlled_cutover"
    else:
        audit.append(
            {
                "event": "validation_failed_rollback_simulated",
                "credential_id": credential_id,
            }
        )
        status = "rolled_back"
    return {
        "simulation_only": True,
        "credential_id": credential_id,
        "status": status,
        "credential_material_accessed": False,
        "old_credential_retired": False,
        "audit": audit,
    }
