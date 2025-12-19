"""Security baseline definitions based on Microsoft Cloud Security Benchmarks."""

from typing import Dict, List, Any
from dataclasses import dataclass, field
from enum import Enum


class Severity(Enum):
    """Security finding severity levels."""
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    INFO = "info"


@dataclass
class SecurityControl:
    """Represents a security control/baseline requirement."""
    
    control_id: str
    title: str
    description: str
    resource_types: List[str]
    severity: Severity
    property_checks: List[Dict[str, Any]]
    remediation: str
    references: List[str] = field(default_factory=list)
    tags: List[str] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "control_id": self.control_id,
            "title": self.title,
            "description": self.description,
            "resource_types": self.resource_types,
            "severity": self.severity.value,
            "property_checks": self.property_checks,
            "remediation": self.remediation,
            "references": self.references,
            "tags": self.tags,
        }


# Azure Storage Security Baselines
STORAGE_BASELINES = [
    SecurityControl(
        control_id="STORAGE-001",
        title="Secure Transfer Required",
        description="Storage accounts should require secure transfer (HTTPS only) to ensure data is encrypted in transit.",
        resource_types=["Microsoft.Storage/storageAccounts"],
        severity=Severity.HIGH,
        property_checks=[
            {
                "property_path": "properties.supportsHttpsTrafficOnly",
                "expected_value": True,
                "operator": "equals"
            }
        ],
        remediation="Set 'supportsHttpsTrafficOnly' to true in storage account properties.",
        references=[
            "https://learn.microsoft.com/azure/storage/common/storage-require-secure-transfer"
        ],
        tags=["encryption", "data-protection"]
    ),
    SecurityControl(
        control_id="STORAGE-002",
        title="Minimum TLS Version",
        description="Storage accounts should use TLS 1.2 or higher for secure communications.",
        resource_types=["Microsoft.Storage/storageAccounts"],
        severity=Severity.MEDIUM,
        property_checks=[
            {
                "property_path": "properties.minimumTlsVersion",
                "expected_value": "TLS1_2",
                "operator": "in",
                "allowed_values": ["TLS1_2", "TLS1_3"]
            }
        ],
        remediation="Set 'minimumTlsVersion' to 'TLS1_2' or higher.",
        references=[
            "https://learn.microsoft.com/azure/storage/common/transport-layer-security-configure-minimum-version"
        ],
        tags=["encryption", "tls"]
    ),
    SecurityControl(
        control_id="STORAGE-003",
        title="Public Network Access",
        description="Storage accounts should disable public network access when not required.",
        resource_types=["Microsoft.Storage/storageAccounts"],
        severity=Severity.HIGH,
        property_checks=[
            {
                "property_path": "properties.publicNetworkAccess",
                "expected_value": "Disabled",
                "operator": "equals"
            }
        ],
        remediation="Set 'publicNetworkAccess' to 'Disabled' and use private endpoints.",
        references=[
            "https://learn.microsoft.com/azure/storage/common/storage-network-security"
        ],
        tags=["network-security", "private-endpoint"]
    ),
    SecurityControl(
        control_id="STORAGE-004",
        title="Blob Encryption at Rest",
        description="Enable encryption at rest for blob storage using Microsoft-managed or customer-managed keys.",
        resource_types=["Microsoft.Storage/storageAccounts"],
        severity=Severity.HIGH,
        property_checks=[
            {
                "property_path": "properties.encryption.services.blob.enabled",
                "expected_value": True,
                "operator": "equals"
            }
        ],
        remediation="Enable blob encryption in storage account encryption settings.",
        references=[
            "https://learn.microsoft.com/azure/storage/common/storage-service-encryption"
        ],
        tags=["encryption", "data-at-rest"]
    ),
]

# Azure Virtual Machine Security Baselines
VM_BASELINES = [
    SecurityControl(
        control_id="VM-001",
        title="Disk Encryption",
        description="Virtual machines should have disk encryption enabled using Azure Disk Encryption.",
        resource_types=["Microsoft.Compute/virtualMachines"],
        severity=Severity.CRITICAL,
        property_checks=[
            {
                "property_path": "properties.storageProfile.osDisk.encryptionSettings.enabled",
                "expected_value": True,
                "operator": "equals"
            }
        ],
        remediation="Enable Azure Disk Encryption for the virtual machine.",
        references=[
            "https://learn.microsoft.com/azure/virtual-machines/disk-encryption-overview"
        ],
        tags=["encryption", "disk-encryption"]
    ),
    SecurityControl(
        control_id="VM-002",
        title="Managed Identity",
        description="Virtual machines should use managed identities instead of storing credentials.",
        resource_types=["Microsoft.Compute/virtualMachines"],
        severity=Severity.HIGH,
        property_checks=[
            {
                "property_path": "identity.type",
                "expected_value": "SystemAssigned",
                "operator": "in",
                "allowed_values": ["SystemAssigned", "UserAssigned", "SystemAssigned,UserAssigned"]
            }
        ],
        remediation="Configure a managed identity for the virtual machine.",
        references=[
            "https://learn.microsoft.com/azure/active-directory/managed-identities-azure-resources/overview"
        ],
        tags=["identity", "authentication"]
    ),
]

# Azure Network Security Group Baselines
NSG_BASELINES = [
    SecurityControl(
        control_id="NSG-001",
        title="Restrict RDP Access",
        description="Network Security Groups should not allow unrestricted RDP (port 3389) access from the internet.",
        resource_types=["Microsoft.Network/networkSecurityGroups"],
        severity=Severity.CRITICAL,
        property_checks=[
            {
                "property_path": "properties.securityRules",
                "check_type": "no_rule_match",
                "rule_criteria": {
                    "destinationPortRange": ["3389", "*"],
                    "sourceAddressPrefix": ["*", "Internet", "0.0.0.0/0"],
                    "access": "Allow",
                    "direction": "Inbound"
                }
            }
        ],
        remediation="Remove or restrict RDP access rules to specific source IP addresses.",
        references=[
            "https://learn.microsoft.com/azure/virtual-network/network-security-groups-overview"
        ],
        tags=["network-security", "rdp"]
    ),
    SecurityControl(
        control_id="NSG-002",
        title="Restrict SSH Access",
        description="Network Security Groups should not allow unrestricted SSH (port 22) access from the internet.",
        resource_types=["Microsoft.Network/networkSecurityGroups"],
        severity=Severity.CRITICAL,
        property_checks=[
            {
                "property_path": "properties.securityRules",
                "check_type": "no_rule_match",
                "rule_criteria": {
                    "destinationPortRange": ["22", "*"],
                    "sourceAddressPrefix": ["*", "Internet", "0.0.0.0/0"],
                    "access": "Allow",
                    "direction": "Inbound"
                }
            }
        ],
        remediation="Remove or restrict SSH access rules to specific source IP addresses.",
        references=[
            "https://learn.microsoft.com/azure/virtual-network/network-security-groups-overview"
        ],
        tags=["network-security", "ssh"]
    ),
]

# Azure Key Vault Baselines
KEYVAULT_BASELINES = [
    SecurityControl(
        control_id="KV-001",
        title="Soft Delete Enabled",
        description="Key Vaults should have soft delete enabled to prevent accidental deletion of secrets.",
        resource_types=["Microsoft.KeyVault/vaults"],
        severity=Severity.HIGH,
        property_checks=[
            {
                "property_path": "properties.enableSoftDelete",
                "expected_value": True,
                "operator": "equals"
            }
        ],
        remediation="Enable soft delete on the Key Vault.",
        references=[
            "https://learn.microsoft.com/azure/key-vault/general/soft-delete-overview"
        ],
        tags=["data-protection", "recovery"]
    ),
    SecurityControl(
        control_id="KV-002",
        title="Purge Protection",
        description="Key Vaults should have purge protection enabled to prevent permanent deletion during retention period.",
        resource_types=["Microsoft.KeyVault/vaults"],
        severity=Severity.MEDIUM,
        property_checks=[
            {
                "property_path": "properties.enablePurgeProtection",
                "expected_value": True,
                "operator": "equals"
            }
        ],
        remediation="Enable purge protection on the Key Vault.",
        references=[
            "https://learn.microsoft.com/azure/key-vault/general/soft-delete-overview"
        ],
        tags=["data-protection", "recovery"]
    ),
]

# Azure SQL Database Baselines
SQL_BASELINES = [
    SecurityControl(
        control_id="SQL-001",
        title="Transparent Data Encryption",
        description="SQL databases should have Transparent Data Encryption (TDE) enabled.",
        resource_types=["Microsoft.Sql/servers/databases"],
        severity=Severity.HIGH,
        property_checks=[
            {
                "property_path": "properties.transparentDataEncryption",
                "expected_value": "Enabled",
                "operator": "equals"
            }
        ],
        remediation="Enable Transparent Data Encryption for the database.",
        references=[
            "https://learn.microsoft.com/azure/azure-sql/database/transparent-data-encryption-tde-overview"
        ],
        tags=["encryption", "database"]
    ),
    SecurityControl(
        control_id="SQL-002",
        title="Auditing Enabled",
        description="SQL servers should have auditing enabled for security monitoring.",
        resource_types=["Microsoft.Sql/servers"],
        severity=Severity.MEDIUM,
        property_checks=[
            {
                "property_path": "properties.auditingSettings.state",
                "expected_value": "Enabled",
                "operator": "equals"
            }
        ],
        remediation="Enable auditing on the SQL server.",
        references=[
            "https://learn.microsoft.com/azure/azure-sql/database/auditing-overview"
        ],
        tags=["auditing", "monitoring"]
    ),
]

# Combined baseline registry
BASELINE_REGISTRY: Dict[str, List[SecurityControl]] = {
    "Microsoft.Storage/storageAccounts": STORAGE_BASELINES,
    "Microsoft.Compute/virtualMachines": VM_BASELINES,
    "Microsoft.Network/networkSecurityGroups": NSG_BASELINES,
    "Microsoft.KeyVault/vaults": KEYVAULT_BASELINES,
    "Microsoft.Sql/servers": SQL_BASELINES,
    "Microsoft.Sql/servers/databases": SQL_BASELINES,
}
