terraform {
  required_version = ">= 1.9"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
    }
  }
  # State is kept locally (git-ignored). The demo has no other infrastructure to share it with.
}

provider "aws" {
  region = var.region
  default_tags {
    tags = {
      project    = "ops-assistant"
      managed_by = "terraform"
    }
  }
}
