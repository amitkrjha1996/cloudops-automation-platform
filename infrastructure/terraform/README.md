# Terraform infrastructure

The root configuration does not create Azure resources by default. The reusable resource-group module is available behind the explicit `enable_resource_group` switch, which defaults to false.

## Validate without an Azure subscription

```bash
terraform -chdir=infrastructure/terraform fmt -check -recursive
terraform -chdir=infrastructure/terraform init -backend=false
terraform -chdir=infrastructure/terraform validate
terraform -chdir=infrastructure/terraform plan
```

The default plan is non-provisioning. No Azure subscription is needed for formatting, initialization, validation, or reviewing the default plan.

## Optional Azure resource group

Only after configuring the correct subscription, least-privilege RBAC, and approved identity, explicitly opt in:

```bash
terraform -chdir=infrastructure/terraform plan -var="enable_resource_group=true" -var="resource_group_name=rg-cloudops-dev"
```

Review the plan before any apply. Use OIDC federation or managed identity, remote state with locking and versioning, environment approvals, and cost controls. Never commit state files or credentials.
