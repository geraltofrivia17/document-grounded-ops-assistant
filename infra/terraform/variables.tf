variable "region" {
  description = "AWS region for the demo"
  type        = string
  default     = "eu-north-1"
}

variable "package" {
  description = "Zip built by scripts/build_lambda.py"
  type        = string
  default     = "../../build/lambda.zip"
}

variable "web_adapter_layer_version" {
  description = "Version of AWS's public Lambda Web Adapter layer (x86_64)"
  type        = number
  default     = 28
}

variable "memory_mb" {
  description = "Lambda memory; CPU share grows with it"
  type        = number
  default     = 1024
}

variable "log_retention_days" {
  description = "How long the demo's logs are kept"
  type        = number
  default     = 14
}
