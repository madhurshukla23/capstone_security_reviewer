# Sample Terraform file with security issues

terraform {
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

# Storage Account with issues
resource "azurerm_storage_account" "example" {
  name                     = "mystorageacct"
  resource_group_name      = "my-rg"
  location                 = "eastus"
  account_tier             = "Standard"
  account_replication_type = "LRS"

  # ❌ ISSUE: HTTP traffic allowed
  enable_https_traffic_only = false

  # ❌ ISSUE: Old TLS version
  min_tls_version = "TLS1_0"

  # ⚠️ WARNING: Public network access
  public_network_access_enabled = true
}

# Network Security Group with open ports
resource "azurerm_network_security_group" "example" {
  name                = "my-nsg"
  location            = "eastus"
  resource_group_name = "my-rg"

  # ❌ CRITICAL: RDP open to internet
  security_rule {
    name                       = "AllowRDP"
    priority                   = 100
    direction                  = "Inbound"
    access                     = "Allow"
    protocol                   = "Tcp"
    source_port_range          = "*"
    destination_port_range     = "3389"
    source_address_prefix      = "*"
    destination_address_prefix = "*"
  }

  # ❌ CRITICAL: SSH open to internet
  security_rule {
    name                       = "AllowSSH"
    priority                   = 101
    direction                  = "Inbound"
    access                     = "Allow"
    protocol                   = "Tcp"
    source_port_range          = "*"
    destination_port_range     = "22"
    source_address_prefix      = "*"
    destination_address_prefix = "*"
  }
}

# Key Vault without protections
resource "azurerm_key_vault" "example" {
  name                = "mykeyvault"
  location            = "eastus"
  resource_group_name = "my-rg"
  tenant_id           = "00000000-0000-0000-0000-000000000000"
  sku_name            = "standard"

  # ❌ ISSUE: Soft delete disabled
  soft_delete_retention_days = 7
  purge_protection_enabled   = false
}

# SQL Server without auditing
resource "azurerm_sql_server" "example" {
  name                         = "mysqlserver"
  resource_group_name          = "my-rg"
  location                     = "eastus"
  version                      = "12.0"
  administrator_login          = "sqladmin"
  administrator_login_password = "P@ssw0rd123!" # ❌ Hardcoded password!
}
