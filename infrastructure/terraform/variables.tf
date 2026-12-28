variable "location" {
  description = "Azure region used when the optional infrastructure deployment is enabled."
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
