"""Semantic Kernel plugins for IaC security analysis."""

from typing import Annotated
from semantic_kernel.functions import kernel_function


class IaCParserPlugin:
    """Semantic Kernel plugin for parsing IaC files."""
    
    @kernel_function(
        name="parse_bicep",
        description="Parse Azure Bicep files and extract resource definitions"
    )
    def parse_bicep(
        self,
        file_content: Annotated[str, "The content of the Bicep file to parse"]
    ) -> Annotated[str, "Summary of parsed resources"]:
        """Parse Bicep file content."""
        # Count resource declarations
        resource_count = file_content.count('resource ')
        param_count = file_content.count('param ')
        var_count = file_content.count('var ')
        
        return f"Bicep file contains: {resource_count} resources, {param_count} parameters, {var_count} variables"
    
    @kernel_function(
        name="parse_terraform",
        description="Parse Terraform files and extract resource definitions"
    )
    def parse_terraform(
        self,
        file_content: Annotated[str, "The content of the Terraform file to parse"]
    ) -> Annotated[str, "Summary of parsed resources"]:
        """Parse Terraform file content."""
        resource_count = file_content.count('resource "')
        var_count = file_content.count('variable "')
        output_count = file_content.count('output "')
        
        return f"Terraform file contains: {resource_count} resources, {var_count} variables, {output_count} outputs"


class SecurityAnalysisPlugin:
    """Semantic Kernel plugin for security analysis."""
    
    @kernel_function(
        name="analyze_storage_security",
        description="Analyze Azure Storage Account security configuration"
    )
    def analyze_storage_security(
        self,
        properties: Annotated[str, "JSON string of storage account properties"]
    ) -> Annotated[str, "Security analysis results"]:
        """Analyze storage account security."""
        import json
        
        try:
            props = json.loads(properties)
            issues = []
            
            # Check HTTPS requirement
            if not props.get("supportsHttpsTrafficOnly", False):
                issues.append("HTTPS-only traffic is not enforced")
            
            # Check TLS version
            tls_version = props.get("minimumTlsVersion", "TLS1_0")
            if tls_version not in ["TLS1_2", "TLS1_3"]:
                issues.append(f"Outdated TLS version: {tls_version}")
            
            # Check public access
            if props.get("publicNetworkAccess") != "Disabled":
                issues.append("Public network access is enabled")
            
            if issues:
                return "Security issues found: " + "; ".join(issues)
            else:
                return "No security issues found"
        
        except Exception as e:
            return f"Error analyzing: {str(e)}"
    
    @kernel_function(
        name="analyze_nsg_rules",
        description="Analyze Network Security Group rules for vulnerabilities"
    )
    def analyze_nsg_rules(
        self,
        rules: Annotated[str, "JSON string of NSG security rules"]
    ) -> Annotated[str, "Rule analysis results"]:
        """Analyze NSG rules."""
        import json
        
        try:
            rules_list = json.loads(rules)
            issues = []
            
            for rule in rules_list:
                # Check for open RDP
                if (rule.get("destinationPortRange") in ["3389", "*"] and
                    rule.get("sourceAddressPrefix") == "*" and
                    rule.get("access") == "Allow"):
                    issues.append(f"Rule '{rule.get('name')}' allows unrestricted RDP access")
                
                # Check for open SSH
                if (rule.get("destinationPortRange") in ["22", "*"] and
                    rule.get("sourceAddressPrefix") == "*" and
                    rule.get("access") == "Allow"):
                    issues.append(f"Rule '{rule.get('name')}' allows unrestricted SSH access")
            
            if issues:
                return "CRITICAL: " + "; ".join(issues)
            else:
                return "NSG rules are secure"
        
        except Exception as e:
            return f"Error analyzing rules: {str(e)}"


class RecommendationPlugin:
    """Semantic Kernel plugin for generating security recommendations."""
    
    @kernel_function(
        name="generate_remediation",
        description="Generate detailed remediation steps for a security finding"
    )
    async def generate_remediation(
        self,
        finding_description: Annotated[str, "Description of the security finding"],
        resource_type: Annotated[str, "Type of Azure resource"],
        current_config: Annotated[str, "Current configuration"],
        expected_config: Annotated[str, "Expected secure configuration"]
    ) -> Annotated[str, "Detailed remediation steps"]:
        """Generate remediation steps."""
        
        remediation = f"""
Remediation Steps for {resource_type}:

1. Review Current Configuration:
   - Current: {current_config}
   - Expected: {expected_config}

2. Update Configuration:
   - Modify the resource properties to match expected configuration
   - Ensure changes align with security best practices

3. Test Changes:
   - Validate in non-production environment first
   - Verify resource functionality after changes

4. Deploy:
   - Follow your change management process
   - Monitor for any issues post-deployment

5. Document:
   - Record the security improvement
   - Update runbooks if applicable
"""
        return remediation


class CompliancePlugin:
    """Semantic Kernel plugin for compliance checking."""
    
    @kernel_function(
        name="check_compliance",
        description="Check resource configuration against compliance standards"
    )
    def check_compliance(
        self,
        resource_type: Annotated[str, "Azure resource type"],
        configuration: Annotated[str, "Resource configuration JSON"]
    ) -> Annotated[str, "Compliance check results"]:
        """Check compliance."""
        
        # Map resource types to compliance requirements
        compliance_checks = {
            "Microsoft.Storage/storageAccounts": [
                "Encryption at rest enabled",
                "HTTPS only traffic",
                "Minimum TLS 1.2",
                "No public blob access"
            ],
            "Microsoft.Compute/virtualMachines": [
                "Disk encryption enabled",
                "Managed identity configured",
                "No public IP (if possible)"
            ],
            "Microsoft.KeyVault/vaults": [
                "Soft delete enabled",
                "Purge protection enabled",
                "Private endpoint configured"
            ]
        }
        
        requirements = compliance_checks.get(resource_type, [])
        
        if requirements:
            return f"Compliance requirements for {resource_type}: " + ", ".join(requirements)
        else:
            return f"No specific compliance requirements defined for {resource_type}"
