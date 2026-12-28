# Resource creation is disabled by default. Set enable_resource_group=true only
# after configuring an Azure subscription, RBAC, and an approved deployment plan.
module "resource_group" {
  count  = var.enable_resource_group ? 1 : 0
  source = "./modules/resource-group"

  name     = var.resource_group_name
  location = var.location
  tags = {
    environment = var.environment
    managed_by  = "terraform"
    project     = "cloudops-automation-platform"
  }
}

output "deployment_mode" {
  description = "Whether the optional resource group module is enabled."
  value       = var.enable_resource_group ? "resource-group-enabled" : "scaffold-only"
}

output "resource_group_id" {
  description = "Created resource group ID, or null when resource creation is disabled."
  value       = var.enable_resource_group ? module.resource_group[0].id : null
}
