# Intentionally no billable resources are provisioned by the starter.
# Add reviewed modules here as the architecture is implemented.

output "deployment_mode" {
  description = "Confirms this Terraform starter does not provision Azure resources."
  value       = "scaffold-only"
}
