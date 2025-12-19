# Production Environment Infrastructure
# This demonstrates secure configuration using AVM modules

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

# Storage Account with secure configuration
module "prod_storage" {
  source = "../../AVM Modules/terraform-azurerm-avm-res-storage-storageaccount-main"

  name                = "prodstorageaccount001"
  resource_group_name = "prod-rg"
  location            = "eastus"

  # SECURE CONFIGURATION ✅
  enable_https_traffic_only = true
  min_tls_version           = "TLS1_2"
  public_network_access     = "Disabled"

  # Additional security
  infrastructure_encryption_enabled = true

  tags = {
    Environment = "Production"
    ManagedBy   = "Terraform"
    Compliance  = "SOC2"
  }
}

# Key Vault with secure configuration
module "prod_keyvault" {
  source = "../../AVM Modules/terraform-azurerm-avm-res-keyvault-vault-main"

  name                = "prodkeyvault001"
  resource_group_name = "prod-rg"
  location            = "eastus"

  # SECURE CONFIGURATION ✅
  enable_soft_delete      = true
  enable_purge_protection = true
  public_network_access   = "Disabled"

  # Additional security
  enabled_for_disk_encryption = true

  tags = {
    Environment = "Production"
    ManagedBy   = "Terraform"
    Compliance  = "SOC2"
  }
}

# SQL Server with secure configuration
module "prod_sql" {
  source = "../../AVM Modules/terraform-azurerm-avm-res-sql-server-main"

  name                = "prodsqlserver001"
  resource_group_name = "prod-rg"
  location            = "eastus"

  # SECURE CONFIGURATION ✅
  version                       = "12.0"
  minimum_tls_version           = "1.2"
  public_network_access_enabled = false

  tags = {
    Environment = "Production"
    ManagedBy   = "Terraform"
    Compliance  = "SOC2"
  }
}

# Output values
output "storage_account_id" {
  value = module.prod_storage.id
}

output "key_vault_uri" {
  value = module.prod_keyvault.vault_uri
}

output "sql_server_fqdn" {
  value = module.prod_sql.fully_qualified_domain_name
}
