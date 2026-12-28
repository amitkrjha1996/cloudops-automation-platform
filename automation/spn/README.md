# SPN lifecycle automation

## Current capability

The API currently produces JSON and CSV expiry reports from synthetic credential metadata. Endpoints:

- `GET /api/v1/spn/expiring?within_days=60`
- `GET /api/v1/spn/expiring.csv?within_days=60`

The dashboard shows a 30-day summary and the full sample inventory.

## Safety boundaries

- Sample records are synthetic identifiers and dates only.
- No client secrets, certificates, access tokens, or passwords are created or stored.
- No calls are made to Microsoft Graph, Microsoft Entra ID, or Azure Key Vault.
- The current implementation does not rotate, revoke, or delete credentials.

## Production implementation sequence

1. Add a read-only Microsoft Graph adapter using managed identity or workload identity federation.
2. Request only the metadata permissions needed to list application credential expiry dates.
3. Normalize results and redact all credential material before persistence or display.
4. Add an approval record, change reference, and immutable audit event before any mutation.
5. Implement a staged rotation state machine: create replacement, validate dependent workload, distribute securely, confirm adoption, then retire the old credential after a defined overlap.
6. Add rollback, retry/idempotency, alerting, and break-glass procedures.
7. Keep deletion/revocation disabled unless an operator explicitly approves the exact credential and rollback window.

Never put a real secret in GitHub, an issue, a log, a dashboard, or a test fixture.
