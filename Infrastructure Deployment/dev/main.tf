# Development Environment Infrastructure
# This file demonstrates calling AVM modules with intentional security issues for testing

terraform {
  required_version = ">= 1.0"
  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "~> 3.0"
    }
  }
}

provider "azurerm" {
  features {}
}

# Storage Account with security issues (for testing)
module "dev_storage" {
  source = "../../AVM Modules/terraform-azurerm-avm-res-storage-storageaccount-main"

  name                = "devstorageaccount001"
  resource_group_name = "dev-rg"
  location            = "eastus"

  # SECURITY ISSUES - Agent should flag these:
  enable_https_traffic_only = false     # ❌ HTTP allowed
  min_tls_version           = "TLS1_0"  # ❌ Outdated TLS
  public_network_access     = "Enabled" # ❌ Public access

  tags = {
    Environment = "Development"
    ManagedBy   = "Terraform"
  }
}

# Key Vault with security issues
module "dev_keyvault" {
  source = "../../AVM Modules/terraform-azurerm-avm-res-keyvault-vault-main"

  name                = "devkeyvault001"
  resource_group_name = "dev-rg"
  location            = "eastus"

  # SECURITY ISSUES:
  enable_soft_delete      = false     # ❌ No soft delete
  enable_purge_protection = false     # ❌ No purge protection
  public_network_access   = "Enabled" # ❌ Public access

  tags = {
    Environment = "Development"
    ManagedBy   = "Terraform"
  }
}

# Virtual Machine with security issues
module "dev_vm" {
  source = "../../AVM Modules/terraform-azurerm-avm-res-compute-virtualmachine"

  name                = "dev-vm-001"
  resource_group_name = "dev-rg"
  location            = "eastus"

  os_type = "Linux"
  size    = "Standard_B2s"

  # SECURITY ISSUES:
  admin_username                  = "admin" # ❌ Default username
  disable_password_authentication = false   # ❌ Password auth enabled

  # No disk encryption specified  # ❌ Missing encryption

  tags = {
    Environment = "Development"
    ManagedBy   = "Terraform"
  }
}

# Output values
output "storage_account_name" {
  value = module.dev_storage.name
}

output "key_vault_name" {
  value = module.dev_keyvault.name
}
