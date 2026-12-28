# CloudOps Automation Platform

[![CI](https://github.com/amitkrjha1996/cloudops-automation-platform/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/amitkrjha1996/cloudops-automation-platform/actions/workflows/ci.yml)
[![Security](https://github.com/amitkrjha1996/cloudops-automation-platform/actions/workflows/security.yml/badge.svg?branch=main)](https://github.com/amitkrjha1996/cloudops-automation-platform/actions/workflows/security.yml)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Terraform](https://img.shields.io/badge/Terraform-IaC-7B42BC?logo=terraform)
![Docker](https://img.shields.io/badge/Docker-Containers-2496ED?logo=docker)
![License](https://img.shields.io/badge/License-MIT-green.svg)

A portfolio-grade CloudOps engineering platform that brings infrastructure-as-code, container engineering, CI/CD, security, service-principal governance, and observability into one demonstrable project.

**Design goal:** a useful local-first lab that can be built and tested without an Azure subscription. Azure integrations are opt-in and use explicit identity and approval boundaries.

## Current capabilities

- FastAPI operations API with health, readiness, platform inventory, and SPN-expiry reporting endpoints.
- Synthetic SPN inventory examples. No real credentials or secrets are stored.
- Expiry classification and CSV/JSON reporting primitives.
- Unit tests and a container image build.
- GitHub Actions CI with linting, tests, and Docker build validation.
- Security workflow for dependency auditing and static configuration checks.
- Terraform starter structure with safe, opt-in Azure configuration.
- Prometheus scrape configuration and local Docker Compose stack.

## Architecture

```mermaid
flowchart TD
  Dev[Engineer / Recruiter] --> API[FastAPI Operations API]
  API --> Health[Health and readiness]
  API --> Inventory[Platform inventory]
  API --> SPN[SPN expiry report]
  GH[GitHub] --> CI[GitHub Actions CI]
  CI --> Tests[Lint and pytest]
  CI --> Image[Docker build]
  CI --> Audit[Dependency and IaC checks]
  TF[Terraform modules] -. optional apply .-> Azure[Azure resources]
  Prom[Prometheus] --> API
  Grafana[Grafana] --> Prom
```

## Quick start

Requires Python 3.12+.

```bash
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows PowerShell
# .venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
uvicorn cloudops.main:app --reload
```

Open:
- API docs: http://127.0.0.1:8000/docs
- Health: http://127.0.0.1:8000/health
- Readiness: http://127.0.0.1:8000/ready
- SPN expiry report: http://127.0.0.1:8000/api/v1/spn/expiring?within_days=60

Run checks:

```bash
ruff check .
pytest
```

## Run with Docker

```bash
docker build -t cloudops-platform:local .
docker run --rm -p 8000:8000 cloudops-platform:local
```

Or start the local observability stack:

```bash
docker compose up --build
```

The API is exposed on port 8000 and Prometheus on port 9090. Grafana is included on port 3000; change the local default password before using this stack beyond a disposable development environment.

## Repository map

```text
cloudops-automation-platform/
├── .github/workflows/       # CI and security automation
├── applications/api/        # FastAPI operations service
├── automation/spn/          # SPN inventory and expiry logic
├── containers/              # API container build
├── infrastructure/terraform/# Azure IaC starter
├── monitoring/               # Prometheus configuration
├── tests/                    # Automated tests
├── docs/                     # Architecture and operations guides
├── docker-compose.yml
├── pyproject.toml
└── README.md
```

## Security and safety model

- Only synthetic sample identities are included. Never commit tenant IDs, client IDs, passwords, client secrets, certificates, tokens, kubeconfigs, state files, or production inventory.
- The initial SPN module reports metadata only; it does not rotate, revoke, or delete credentials.
- Terraform validation is designed to run without Azure credentials. Applying infrastructure requires a separately configured Azure subscription, least-privilege permissions, remote state, and a reviewed plan.
- CI does not deploy to Azure or publish images by default.
- Treat GitHub Actions logs and artifacts as potentially sensitive.

## Roadmap

- [x] Repository foundation, API, tests, Docker, CI, security workflow
- [x] Synthetic SPN expiry reporting
- [ ] Dashboard UI and API integration
- [ ] Complete Terraform modules and policy tests
- [ ] Golden image build matrix and SBOM generation
- [ ] Container scanning and image signing
- [ ] Approval-gated Azure OIDC deployment
- [ ] Prometheus metrics and Grafana dashboards
- [ ] SPN rotation simulator with rollback and audit trail
- [ ] End-to-end integration and architecture documentation

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). All contributions should include tests and must not introduce real credentials.

## License

MIT. See [LICENSE](LICENSE).
