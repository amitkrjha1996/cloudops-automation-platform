# Deploying to Hugging Face Spaces

## Create the Space

1. Sign in at https://huggingface.co/.
2. Select **New Space**.
3. Name it `cloudops-automation-platform`.
4. Choose **Docker** as the SDK.
5. Choose **Public** visibility for a portfolio demo.
6. Create the Space.

## Add the application

The Space repository must contain the application repository's files at its root, especially:

- `Dockerfile`
- `README.md` with the Hugging Face YAML metadata
- `pyproject.toml`
- `applications/api/cloudops/`
- `applications/dashboard/`

You can upload the files through the Space's **Files** tab, or push the project to the Space's Git repository. If you use Git, follow the Git instructions shown by Hugging Face for your Space.

The Docker image listens on port `7860`, which is declared in the Space metadata.

## Verify

When the Space build is complete, open its URL and check:

- `/` dashboard
- `/health` health endpoint
- `/ready` readiness endpoint
- `/docs` API documentation
- `/api/v1/platform` platform inventory
- `/api/v1/spn/expiring?within_days=30` synthetic expiry report
- `/metrics` Prometheus metrics

## Free-tier and security notes

Free Spaces can sleep when inactive and have limited CPU/RAM. This is suitable for a portfolio demonstration, not a production uptime guarantee. The project uses synthetic SPN records only. Do not add real credentials, tokens, certificates, or secrets to the Space or repository. No live credential rotation is performed.
