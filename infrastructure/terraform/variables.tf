variable "location" {
  description = "Azure region used when optional infrastructure deployment is enabled."
  type        = string
  default     = "centralindia"
}

variable "environment" {
  description = "Environment name used for resource naming and tagging."
  type        = string
  default     = "dev"

  validation {
    condition     = contains(["dev", "test", "prod"], var.environment)
    error_message = "environment must be dev, test, or prod."
  }
}

variable "enable_resource_group" {
  description = "Explicit opt-in switch for creating an Azure resource group."
  type        = bool
  default     = false
}

variable "resource_group_name" {
  description = "Name of the resource group created when enable_resource_group is true."
  type        = string
  default     = "rg-cloudops-dev"
}
