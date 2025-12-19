// Sample Azure Bicep file with intentional security issues for testing

// Storage Account with security issues
resource storageAccount 'Microsoft.Storage/storageAccounts@2023-01-01' = {
  name: 'mystorage${uniqueString(resourceGroup().id)}'
  location: 'eastus'
  kind: 'StorageV2'
  sku: {
    name: 'Standard_LRS'
  }
  properties: {
    supportsHttpsTrafficOnly: false // ❌ ISSUE: HTTP traffic allowed
    minimumTlsVersion: 'TLS1_0' // ❌ ISSUE: Outdated TLS version
    publicNetworkAccess: 'Enabled' // ⚠️  WARNING: Public access enabled
    allowBlobPublicAccess: true
  }
}

// Network Security Group with open RDP/SSH
resource nsg 'Microsoft.Network/networkSecurityGroups@2023-05-01' = {
  name: 'myNsg'
  location: 'eastus'
  properties: {
    securityRules: [
      {
        name: 'AllowRDP'
        properties: {
          priority: 100
          direction: 'Inbound'
          access: 'Allow'
          protocol: 'Tcp'
          sourceAddressPrefix: '*' // ❌ CRITICAL: Open to internet
          sourcePortRange: '*'
          destinationAddressPrefix: '*'
          destinationPortRange: '3389'
        }
      }
      {
        name: 'AllowSSH'
        properties: {
          priority: 101
          direction: 'Inbound'
          access: 'Allow'
          protocol: 'Tcp'
          sourceAddressPrefix: '*' // ❌ CRITICAL: Open to internet
          sourcePortRange: '*'
          destinationAddressPrefix: '*'
          destinationPortRange: '22'
        }
      }
    ]
  }
}

// Key Vault without soft delete
resource keyVault 'Microsoft.KeyVault/vaults@2023-02-01' = {
  name: 'myKeyVault${uniqueString(resourceGroup().id)}'
  location: 'eastus'
  properties: {
    sku: {
      family: 'A'
      name: 'standard'
    }
    tenantId: subscription().tenantId
    enableSoftDelete: false // ❌ ISSUE: Soft delete disabled
    enablePurgeProtection: false // ⚠️  WARNING: No purge protection
  }
}

// Virtual Machine without disk encryption
resource vm 'Microsoft.Compute/virtualMachines@2023-03-01' = {
  name: 'myVM'
  location: 'eastus'
  properties: {
    hardwareProfile: {
      vmSize: 'Standard_B2s'
    }
    storageProfile: {
      osDisk: {
        createOption: 'FromImage'
        managedDisk: {
          storageAccountType: 'Standard_LRS'
        }
        // ❌ CRITICAL: No encryption settings configured
      }
    }
  }
  // ⚠️  WARNING: No managed identity configured
}
