# Security Assessment Report

**Generated:** 2025-12-19 14:38:27

## Summary

- **Total Findings:** 8
- **Critical:** 0
- **High:** 5
- **Medium:** 3
- **Low:** 0
- **Info:** 0

## HIGH Severity Findings

### Secure Transfer Required

**Finding ID:** F-0001  
**Control ID:** STORAGE-001  
**Resource:** this (Microsoft.Storage/storageAccounts)  
**File:** [C:\Users\mashuk\OneDrive - Microsoft\Mirror\1-Work\Project\Repo\madhurshukla\Github\capstone_security_reviewer\AVM Modules\terraform-azurerm-avm-res-storage-storageaccount-main\main.tf](C:\Users\mashuk\OneDrive - Microsoft\Mirror\1-Work\Project\Repo\madhurshukla\Github\capstone_security_reviewer\AVM Modules\terraform-azurerm-avm-res-storage-storageaccount-main\main.tf#L0)  

**Description:**  
Property 'properties.supportsHttpsTrafficOnly' is not configured.

**Current Value:** `Not configured`  
**Expected Value:** `True`

**Remediation:**  
Set 'supportsHttpsTrafficOnly' to true in storage account properties.

**References:**
- [https://learn.microsoft.com/azure/storage/common/storage-require-secure-transfer](https://learn.microsoft.com/azure/storage/common/storage-require-secure-transfer)

---

### Public Network Access

**Finding ID:** F-0003  
**Control ID:** STORAGE-003  
**Resource:** this (Microsoft.Storage/storageAccounts)  
**File:** [C:\Users\mashuk\OneDrive - Microsoft\Mirror\1-Work\Project\Repo\madhurshukla\Github\capstone_security_reviewer\AVM Modules\terraform-azurerm-avm-res-storage-storageaccount-main\main.tf](C:\Users\mashuk\OneDrive - Microsoft\Mirror\1-Work\Project\Repo\madhurshukla\Github\capstone_security_reviewer\AVM Modules\terraform-azurerm-avm-res-storage-storageaccount-main\main.tf#L0)  

**Description:**  
Property 'properties.publicNetworkAccess' is not configured.

**Current Value:** `Not configured`  
**Expected Value:** `Disabled`

**Remediation:**  
Set 'publicNetworkAccess' to 'Disabled' and use private endpoints.

**References:**
- [https://learn.microsoft.com/azure/storage/common/storage-network-security](https://learn.microsoft.com/azure/storage/common/storage-network-security)

---

### Blob Encryption at Rest

**Finding ID:** F-0004  
**Control ID:** STORAGE-004  
**Resource:** this (Microsoft.Storage/storageAccounts)  
**File:** [C:\Users\mashuk\OneDrive - Microsoft\Mirror\1-Work\Project\Repo\madhurshukla\Github\capstone_security_reviewer\AVM Modules\terraform-azurerm-avm-res-storage-storageaccount-main\main.tf](C:\Users\mashuk\OneDrive - Microsoft\Mirror\1-Work\Project\Repo\madhurshukla\Github\capstone_security_reviewer\AVM Modules\terraform-azurerm-avm-res-storage-storageaccount-main\main.tf#L0)  

**Description:**  
Property 'properties.encryption.services.blob.enabled' is not configured.

**Current Value:** `Not configured`  
**Expected Value:** `True`

**Remediation:**  
Enable blob encryption in storage account encryption settings.

**References:**
- [https://learn.microsoft.com/azure/storage/common/storage-service-encryption](https://learn.microsoft.com/azure/storage/common/storage-service-encryption)

---

### Soft Delete Enabled

**Finding ID:** F-0005  
**Control ID:** KV-001  
**Resource:** avm_res_keyvault_vault (Microsoft.KeyVault/vaults)  
**File:** [C:\Users\mashuk\OneDrive - Microsoft\Mirror\1-Work\Project\Repo\madhurshukla\Github\capstone_security_reviewer\AVM Modules\terraform-azurerm-avm-res-storage-storageaccount-main\examples\customer-managed-key\main.tf](C:\Users\mashuk\OneDrive - Microsoft\Mirror\1-Work\Project\Repo\madhurshukla\Github\capstone_security_reviewer\AVM Modules\terraform-azurerm-avm-res-storage-storageaccount-main\examples\customer-managed-key\main.tf#L0)  

**Description:**  
Property 'properties.enableSoftDelete' is not configured.

**Current Value:** `Not configured`  
**Expected Value:** `True`

**Remediation:**  
Enable soft delete on the Key Vault.

**References:**
- [https://learn.microsoft.com/azure/key-vault/general/soft-delete-overview](https://learn.microsoft.com/azure/key-vault/general/soft-delete-overview)

---

### Soft Delete Enabled

**Finding ID:** F-0007  
**Control ID:** KV-001  
**Resource:** avm_res_keyvault_vault (Microsoft.KeyVault/vaults)  
**File:** [C:\Users\mashuk\OneDrive - Microsoft\Mirror\1-Work\Project\Repo\madhurshukla\Github\capstone_security_reviewer\AVM Modules\terraform-azurerm-avm-res-storage-storageaccount-main\examples\local_user\main.tf](C:\Users\mashuk\OneDrive - Microsoft\Mirror\1-Work\Project\Repo\madhurshukla\Github\capstone_security_reviewer\AVM Modules\terraform-azurerm-avm-res-storage-storageaccount-main\examples\local_user\main.tf#L0)  

**Description:**  
Property 'properties.enableSoftDelete' is not configured.

**Current Value:** `Not configured`  
**Expected Value:** `True`

**Remediation:**  
Enable soft delete on the Key Vault.

**References:**
- [https://learn.microsoft.com/azure/key-vault/general/soft-delete-overview](https://learn.microsoft.com/azure/key-vault/general/soft-delete-overview)

---

## MEDIUM Severity Findings

### Minimum TLS Version

**Finding ID:** F-0002  
**Control ID:** STORAGE-002  
**Resource:** this (Microsoft.Storage/storageAccounts)  
**File:** [C:\Users\mashuk\OneDrive - Microsoft\Mirror\1-Work\Project\Repo\madhurshukla\Github\capstone_security_reviewer\AVM Modules\terraform-azurerm-avm-res-storage-storageaccount-main\main.tf](C:\Users\mashuk\OneDrive - Microsoft\Mirror\1-Work\Project\Repo\madhurshukla\Github\capstone_security_reviewer\AVM Modules\terraform-azurerm-avm-res-storage-storageaccount-main\main.tf#L0)  

**Description:**  
Property 'properties.minimumTlsVersion' is not configured.

**Current Value:** `Not configured`  
**Expected Value:** `TLS1_2`

**Remediation:**  
Set 'minimumTlsVersion' to 'TLS1_2' or higher.

**References:**
- [https://learn.microsoft.com/azure/storage/common/transport-layer-security-configure-minimum-version](https://learn.microsoft.com/azure/storage/common/transport-layer-security-configure-minimum-version)

---

### Purge Protection

**Finding ID:** F-0006  
**Control ID:** KV-002  
**Resource:** avm_res_keyvault_vault (Microsoft.KeyVault/vaults)  
**File:** [C:\Users\mashuk\OneDrive - Microsoft\Mirror\1-Work\Project\Repo\madhurshukla\Github\capstone_security_reviewer\AVM Modules\terraform-azurerm-avm-res-storage-storageaccount-main\examples\customer-managed-key\main.tf](C:\Users\mashuk\OneDrive - Microsoft\Mirror\1-Work\Project\Repo\madhurshukla\Github\capstone_security_reviewer\AVM Modules\terraform-azurerm-avm-res-storage-storageaccount-main\examples\customer-managed-key\main.tf#L0)  

**Description:**  
Property 'properties.enablePurgeProtection' is not configured.

**Current Value:** `Not configured`  
**Expected Value:** `True`

**Remediation:**  
Enable purge protection on the Key Vault.

**References:**
- [https://learn.microsoft.com/azure/key-vault/general/soft-delete-overview](https://learn.microsoft.com/azure/key-vault/general/soft-delete-overview)

---

### Purge Protection

**Finding ID:** F-0008  
**Control ID:** KV-002  
**Resource:** avm_res_keyvault_vault (Microsoft.KeyVault/vaults)  
**File:** [C:\Users\mashuk\OneDrive - Microsoft\Mirror\1-Work\Project\Repo\madhurshukla\Github\capstone_security_reviewer\AVM Modules\terraform-azurerm-avm-res-storage-storageaccount-main\examples\local_user\main.tf](C:\Users\mashuk\OneDrive - Microsoft\Mirror\1-Work\Project\Repo\madhurshukla\Github\capstone_security_reviewer\AVM Modules\terraform-azurerm-avm-res-storage-storageaccount-main\examples\local_user\main.tf#L0)  

**Description:**  
Property 'properties.enablePurgeProtection' is not configured.

**Current Value:** `Not configured`  
**Expected Value:** `True`

**Remediation:**  
Enable purge protection on the Key Vault.

**References:**
- [https://learn.microsoft.com/azure/key-vault/general/soft-delete-overview](https://learn.microsoft.com/azure/key-vault/general/soft-delete-overview)

---

