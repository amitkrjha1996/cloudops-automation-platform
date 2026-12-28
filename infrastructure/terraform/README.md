# Terraform infrastructure

This directory is reserved for reusable, secure Azure infrastructure modules. Current CI is deliberately cloud-credential-free. Terraform plan/apply and resource creation are not enabled in the starter workflow.

Recommended next modules: resource groups and tagging, hub/spoke networking, NSGs, private DNS, Key Vault with public access disabled, Log Analytics, and remote state bootstrap.

Before any apply: configure a dedicated subscription, least-privilege RBAC, remote state with locking/versioning, OIDC federation, an explicit environment approval, and a reviewed plan. Never commit state files or credentials.
