# Architecture and design decisions

## Current implementation

The platform is a local-first FastAPI service. Health and readiness do not depend on Azure. The initial identity-governance feature consumes synthetic expiry metadata and returns a redacted report. Prometheus scrapes a starter metrics endpoint. GitHub Actions runs lint, tests, and a container build without cloud credentials.

## Trust boundaries

1. Source control: no credentials, Terraform state, or production data.
2. CI: read-only repository permission by default; no deployment permissions.
3. Local API: synthetic data only by default.
4. Azure: optional future boundary, accessed with OIDC/managed identity and explicit approvals.

## Evolution path

- Add persistent storage only after defining a data classification and retention policy.
- Add a dashboard as a separate frontend consuming versioned API endpoints.
- Add real Microsoft Graph metadata reads only behind opt-in configuration and least-privilege application permissions.
- Add credential rotation only after replacement validation, secure storage, overlap, approval, retirement, rollback, and auditable state transitions are implemented and tested.
- Add Azure resources using reusable Terraform modules and private-by-default networking.
