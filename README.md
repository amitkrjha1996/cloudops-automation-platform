---
title: CloudOps Automation Platform
emoji: ☁️
colorFrom: blue
colorTo: indigo
sdk: docker
app_port: 7860
pinned: false
---

# CloudOps Automation Platform

[![CI](https://github.com/amitkrjha1996/cloudops-automation-platform/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/amitkrjha1996/cloudops-automation-platform/actions/workflows/ci.yml)
[![Security](https://github.com/amitkrjha1996/cloudops-automation-platform/actions/workflows/security.yml/badge.svg?branch=main)](https://github.com/amitkrjha1996/cloudops-automation-platform/actions/workflows/security.yml)

A local-first CloudOps platform bringing together a responsive operations dashboard, FastAPI, Terraform, container engineering, CI/CD, SPN expiry governance, and observability.

## Current capabilities

- Responsive dashboard connected to the FastAPI service.
- Health/readiness endpoints, platform inventory, and Prometheus metrics.
- Synthetic service-principal expiry report with JSON and CSV export.
- Docker runtime image running as a non-root user.
- Golden image templates for .NET 10, Node.js 22, and React static applications.
- Optional Terraform resource-group module. Azure resource creation is disabled by default.
- GitHub Actions for Python lint/tests, Docker build, Terraform validation, and dependency/security checks.

## Dashboard preview

Start the API and open http://127.0.0.1:8000. The dashboard includes API status, SPN expiry counts, the metadata table, CSV export, and module status. API documentation is at http://127.0.0.1:8000/docs.

## Quick start

Requires Python 3.12 or newer.

```bash
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
uvicorn cloudops.main:app --reload --app-dir applications/api
```

Run quality checks:

```bash
ruff check .
pytest
```

## Public deployment on Render (free)

The repository includes a Render Blueprint at `render.yaml`. To deploy:

1. Sign in to [Render](https://render.com/) and connect your GitHub account.
2. Open [Render Blueprints](https://dashboard.render.com/blueprints) and choose **New Blueprint Instance**.
3. Select `amitkrjha1996/cloudops-automation-platform` and the `main` branch.
4. Review the Blueprint. It creates one free Docker web service in Singapore and uses `/health` for health checks.
5. Apply the Blueprint and wait for the first build and deploy to finish.
6. Open the generated `onrender.com` URL. The dashboard is at the root path and API docs are at `/docs`.

The service automatically deploys on commits to `main`. Render's free web services spin down after 15 minutes without traffic and can take about a minute to wake. Free services are suitable for a portfolio demo, not a production availability commitment. See [Render free instance limitations](https://render.com/docs/free).

No Azure subscription, cloud credentials, database, or persistent disk is required for this synthetic-data demo. The application does not store user accounts or persistent business data.

See [Render deployment notes](docs/deployment-render.md) for the deployment configuration and verification checklist.

## Docker Compose

```bash
docker compose up --build
```

- Dashboard/API: http://localhost:8000
- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000

Set a strong local `GRAFANA_ADMIN_PASSWORD` before using the monitoring stack beyond a private local machine. Do not expose the default Grafana credentials to a network.

## Repository layout

```text
.github/workflows/       CI and security workflows
applications/api/        FastAPI operations service
applications/dashboard/  Responsive web dashboard
automation/spn/          Safe SPN expiry reporting design
containers/              .NET, Node.js, and React image templates
infrastructure/terraform Azure IaC starter and resource-group module
monitoring/prometheus/   Prometheus scrape configuration
tests/                   Automated API and dashboard tests
docs/                    Architecture documentation
```

## Terraform without Azure

Terraform formatting, initialization, and validation run in GitHub Actions without cloud credentials. The default configuration provisions no Azure resources. The optional resource-group module requires an explicit `enable_resource_group=true` plan after an Azure subscription, least-privilege identity, and approval are configured.

## Security model

- SPN data is synthetic metadata only. No secret values are included.
- No live rotation, revocation, or deletion is implemented.
- Never commit tenant secrets, client secrets, certificates, tokens, kubeconfigs, or Terraform state.
- Cloud deployment is optional and must use reviewed plans, protected environments, and OIDC/managed identity.
- Container templates are starting points. Scan built images, generate SBOMs, and pin base images by digest before production use.

## Roadmap

- [x] API, synthetic SPN expiry reports, tests, Docker, and CI foundation
- [x] Responsive dashboard connected to API
- [x] Terraform resource-group module behind explicit opt-in
- [x] .NET, Node.js, and React container templates
- [x] Trivy image scanning and SBOM generation in CI; image signing remains future work
- [ ] Approval-gated Azure OIDC deployment
- [x] Grafana dashboard starter and Prometheus scrape configuration
- [x] SPN rotation simulator with approval, audit, and rollback

## License

MIT. See [LICENSE](LICENSE).
