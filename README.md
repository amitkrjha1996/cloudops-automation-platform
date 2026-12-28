# CloudOps Automation Platform

[![CI](https://github.com/amitkrjha1996/cloudops-automation-platform/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/amitkrjha1996/cloudops-automation-platform/actions/workflows/ci.yml)
[![Security](https://github.com/amitkrjha1996/cloudops-automation-platform/actions/workflows/security.yml/badge.svg?branch=main)](https://github.com/amitkrjha1996/cloudops-automation-platform/actions/workflows/security.yml)

A portfolio-grade, local-first platform that brings together infrastructure as code, container engineering, CI/CD, service-principal governance, security checks, and observability.

## What is included

- FastAPI operations API with health, readiness, platform inventory, and SPN expiry JSON/CSV reports.
- Synthetic identity metadata only. No real credentials or secrets are stored.
- Terraform starter configuration for optional Azure work.
- Docker image using a non-root runtime user.
- GitHub Actions workflows for linting, tests, container builds, and dependency/security checks.
- Prometheus-compatible metrics endpoint and local monitoring stack.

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

Open the API documentation at http://127.0.0.1:8000/docs.

Useful endpoints:
- `/health` and `/ready`
- `/api/v1/platform`
- `/api/v1/spn/expiring?within_days=60`
- `/api/v1/spn/expiring.csv?within_days=60`
- `/metrics`

Run quality checks:

```bash
ruff check .
pytest
```

## Run with Docker

```bash
docker build -t cloudops-platform:local .
docker run --rm -p 8000:8000 cloudops-platform:local
```

Start the API, Prometheus, and Grafana together with `docker compose up --build`.

## Repository layout

```text
.github/workflows/       CI and security workflows
applications/api/        FastAPI operations service
automation/spn/          SPN lifecycle design and safe reporting
infrastructure/terraform Azure IaC starter
monitoring/prometheus/   Prometheus scrape configuration
tests/                   Automated tests
docs/                    Architecture documentation
```

## Security model

- Sample SPN records are synthetic and contain metadata only.
- This project does not rotate, revoke, or delete real credentials.
- Never commit tenant secrets, client secrets, certificates, tokens, kubeconfigs, or Terraform state.
- Terraform validation and CI do not require an Azure subscription. Cloud deployment remains optional and must use reviewed plans and least-privilege identity.
- Local demo credentials and Grafana settings must be changed before any shared deployment.

## Roadmap

- [x] API, synthetic SPN expiry reports, tests, Docker, CI foundation
- [x] Terraform and Prometheus starter configuration
- [ ] Dashboard UI
- [ ] Expanded Terraform modules and policy checks
- [ ] Golden image build matrix, SBOM, and image scanning
- [ ] Approval-gated Azure OIDC deployment
- [ ] Grafana dashboards and richer metrics
- [ ] SPN rotation simulator with approval, audit, and rollback

## License

MIT. See [LICENSE](LICENSE).
