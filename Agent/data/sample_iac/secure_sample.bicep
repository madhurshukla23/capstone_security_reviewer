// Secure Azure Bicep template following best practices

param location string = 'eastus'
param storageAccountName string = 'securestorage${uniqueString(resourceGroup().id)}'

// Secure Storage Account
resource storageAccount 'Microsoft.Storage/storageAccounts@2023-01-01' = {
  name: storageAccountName
  location: location
  kind: 'StorageV2'
  sku: {
    name: 'Standard_GRS'
  }
  properties: {
    supportsHttpsTrafficOnly: true // ✅ HTTPS only
    minimumTlsVersion: 'TLS1_2' // ✅ Modern TLS
    publicNetworkAccess: 'Disabled' // ✅ Private access only
    allowBlobPublicAccess: false // ✅ No public blob access
    encryption: {
      services: {
        blob: {
          enabled: true // ✅ Blob encryption enabled
        }
        file: {
          enabled: true
        }
      }
    }
  }
}

// Secure Network Security Group
resource nsg 'Microsoft.Network/networkSecurityGroups@2023-05-01' = {
  name: 'secure-nsg'
  location: location
  properties: {
    securityRules: [
      {
        name: 'AllowSpecificIPRDP'
        properties: {
          priority: 100
          direction: 'Inbound'
          access: 'Allow'
          protocol: 'Tcp'
          sourceAddressPrefix: '10.0.0.0/24' // ✅ Specific IP range
          sourcePortRange: '*'
          destinationAddressPrefix: '*'
          destinationPortRange: '3389'
        }
      }
    ]
  }
}

// Secure Key Vault
resource keyVault 'Microsoft.KeyVault/vaults@2023-02-01' = {
  name: 'secure-kv-${uniqueString(resourceGroup().id)}'
  location: location
  properties: {
    sku: {
      family: 'A'
      name: 'standard'
    }
    tenantId: subscription().tenantId
    enableSoftDelete: true // ✅ Soft delete enabled
    enablePurgeProtection: true // ✅ Purge protection enabled
    softDeleteRetentionInDays: 90
  }
}

// Secure Virtual Machine with encryption
resource vm 'Microsoft.Compute/virtualMachines@2023-03-01' = {
  name: 'secure-vm'
  location: location
  identity: {
    type: 'SystemAssigned' // ✅ Managed identity
  }
  properties: {
    hardwareProfile: {
      vmSize: 'Standard_B2s'
    }
    storageProfile: {
      osDisk: {
        createOption: 'FromImage'
        managedDisk: {
          storageAccountType: 'Premium_LRS'
        }
        encryptionSettings: {
          enabled: true // ✅ Disk encryption enabled
        }
      }
    }
  }
}
