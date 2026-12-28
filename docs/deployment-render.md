# Render deployment guide

## Architecture

Render builds the repository's root `Dockerfile` and runs a single FastAPI web service. The same service serves the dashboard at `/`, API documentation at `/docs`, health checks at `/health`, and Prometheus metrics at `/metrics`.

The Blueprint selects the Singapore region, the free web-service plan, and deploys from `main` only after linked checks pass.

## Create the service

1. Create or sign in to a Render account at https://render.com/.
2. Connect the GitHub account that owns `amitkrjha1996/cloudops-automation-platform`.
3. Open https://dashboard.render.com/blueprints and create a new Blueprint instance.
4. Select this repository and the `main` branch.
5. Review the resources. The Blueprint defines exactly one free web service and no database, disk, worker, or paid add-on.
6. Apply the Blueprint and wait for the image build and health check.
7. Open the generated Render URL and verify the paths below.

## Smoke-test checklist

- `/` returns the CloudOps dashboard.
- `/health` returns HTTP 200 and a healthy status.
- `/ready` returns HTTP 200.
- `/docs` displays the FastAPI OpenAPI interface.
- `/api/v1/platform` returns the module inventory.
- `/api/v1/spn/expiring?within_days=30` returns synthetic expiry metadata.
- `/api/v1/spn/expiring.csv?within_days=60` returns a CSV download.
- `/metrics` returns Prometheus metrics.

## Free-plan considerations

Render free web services spin down after 15 minutes without inbound traffic and may take around a minute to wake. Free instances may restart at any time. This is appropriate for a public portfolio demonstration, not an uptime guarantee or production workload.

The app currently uses synthetic SPN metadata and does not require persistent storage. Do not add real credentials, tokens, customer data, or production identity integrations to this public demo.

## Deployment updates

The Blueprint uses `autoDeployTrigger: checksPass`, so new commits to `main` are deployed after the linked CI checks pass. Render must be connected to GitHub and authorized by the repository owner for this to work.
