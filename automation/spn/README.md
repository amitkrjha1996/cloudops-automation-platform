# SPN lifecycle automation

This module currently implements **synthetic credential metadata reporting only** through the API at `/api/v1/spn/expiring` and CSV export at `/api/v1/spn/expiring.csv`.

## Safety boundaries

- All included records are synthetic examples.
- No client secrets, certificates, access tokens, or passwords are created or stored.
- This starter does not call Microsoft Graph, Azure Key Vault, or Microsoft Entra ID.
- It does not rotate, revoke, or delete credentials.

Future live integrations must be opt-in, use workload identity federation or managed identity, request least-privilege permissions, use protected environments and human approval, write redacted audit events, and support rollback.
