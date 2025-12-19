"""Terraform file parser."""

import hcl2
import json
from typing import List, Dict, Any
from pathlib import Path

from .base_parser import BaseParser, ResourceDefinition, IacType


class TerraformParser(BaseParser):
    """Parser for Terraform (.tf) files."""
    
    def __init__(self, file_path: str):
        """Initialize Terraform parser."""
        super().__init__(file_path)
        self.iac_type = IacType.TERRAFORM
        self.parsed_data = {}
    
    def validate(self) -> bool:
        """Validate if the file is a valid Terraform file."""
        try:
            return self.file_path.endswith('.tf') or self.file_path.endswith('.tfvars')
        except Exception:
            return False
    
    def parse(self) -> List[ResourceDefinition]:
        """Parse Terraform file and extract resource definitions."""
        if not self.validate():
            raise ValueError(f"Invalid Terraform file: {self.file_path}")
        
        try:
            with open(self.file_path, 'r', encoding='utf-8') as f:
                self.parsed_data = hcl2.load(f)
        except Exception as e:
            # Fallback to simple parsing if hcl2 fails
            return self._simple_parse()
        
        self.resources = []
        
        # Parse resource blocks
        if 'resource' in self.parsed_data:
            for resource_blocks in self.parsed_data['resource']:
                for resource_type, resources in resource_blocks.items():
                    for resource_name, properties in resources.items():
                        resource_def = self._create_resource_definition(
                            resource_type=resource_type,
                            resource_name=resource_name,
                            properties=properties
                        )
                        self.resources.append(resource_def)
        
        # Parse module blocks (treat as resources)
        if 'module' in self.parsed_data:
            for module_blocks in self.parsed_data['module']:
                for module_name, module_config in module_blocks.items():
                    # Infer resource type from module source path
                    source = module_config.get('source', [''])[0] if isinstance(module_config.get('source'), list) else module_config.get('source', '')
                    resource_type = self._infer_type_from_module_source(source)
                    
                    resource_def = self._create_resource_definition(
                        resource_type=resource_type,
                        resource_name=module_name,
                        properties=module_config
                    )
                    self.resources.append(resource_def)
        
        return self.resources
    
    def _create_resource_definition(
        self,
        resource_type: str,
        resource_name: str,
        properties: Dict[str, Any]
    ) -> ResourceDefinition:
        """Create ResourceDefinition from parsed Terraform data."""
        
        # Map Terraform Azure provider types to Azure resource types
        azure_type = self._map_terraform_to_azure_type(resource_type)
        
        # Extract location
        location = properties.get('location', properties.get('region'))
        
        # Extract tags
        tags = properties.get('tags', {})
        
        # Extract depends_on
        depends_on = properties.get('depends_on', [])
        
        return ResourceDefinition(
            resource_type=azure_type,
            resource_name=resource_name,
            properties=properties,
            location=location,
            tags=tags,
            depends_on=depends_on,
            source_file=self.file_path,
            line_number=0
        )
    
    def _infer_type_from_module_source(self, source: str) -> str:
        """Infer Azure resource type from module source path."""
        source_lower = source.lower()
        
        # Map module source keywords to Azure types
        if 'storage' in source_lower or 'storageaccount' in source_lower:
            return 'Microsoft.Storage/storageAccounts'
        elif 'keyvault' in source_lower or 'vault' in source_lower:
            return 'Microsoft.KeyVault/vaults'
        elif 'virtualmachine' in source_lower or 'compute' in source_lower:
            return 'Microsoft.Compute/virtualMachines'
        elif 'sql' in source_lower and 'server' in source_lower:
            return 'Microsoft.Sql/servers'
        elif 'kubernetes' in source_lower or 'aks' in source_lower or 'managedcluster' in source_lower:
            return 'Microsoft.ContainerService/managedClusters'
        elif 'postgresql' in source_lower:
            return 'Microsoft.DBforPostgreSQL/servers'
        elif 'mysql' in source_lower:
            return 'Microsoft.DBforMySQL/servers'
        elif 'cosmosdb' in source_lower:
            return 'Microsoft.DocumentDB/databaseAccounts'
        
        return f'Module:{source}'
    
    def _map_terraform_to_azure_type(self, tf_type: str) -> str:
        """Map Terraform resource type to Azure resource type."""
        mapping = {
            'azurerm_storage_account': 'Microsoft.Storage/storageAccounts',
            'azurerm_virtual_machine': 'Microsoft.Compute/virtualMachines',
            'azurerm_virtual_network': 'Microsoft.Network/virtualNetworks',
            'azurerm_subnet': 'Microsoft.Network/virtualNetworks/subnets',
            'azurerm_network_security_group': 'Microsoft.Network/networkSecurityGroups',
            'azurerm_public_ip': 'Microsoft.Network/publicIPAddresses',
            'azurerm_network_interface': 'Microsoft.Network/networkInterfaces',
            'azurerm_key_vault': 'Microsoft.KeyVault/vaults',
            'azurerm_sql_server': 'Microsoft.Sql/servers',
            'azurerm_sql_database': 'Microsoft.Sql/servers/databases',
            'azurerm_postgresql_server': 'Microsoft.DBforPostgreSQL/servers',
            'azurerm_mysql_server': 'Microsoft.DBforMySQL/servers',
            'azurerm_cosmosdb_account': 'Microsoft.DocumentDB/databaseAccounts',
            'azurerm_kubernetes_cluster': 'Microsoft.ContainerService/managedClusters',
            'azurerm_container_registry': 'Microsoft.ContainerRegistry/registries',
            'azurerm_app_service': 'Microsoft.Web/sites',
            'azurerm_function_app': 'Microsoft.Web/sites',
            'azurerm_application_insights': 'Microsoft.Insights/components',
            'azurerm_log_analytics_workspace': 'Microsoft.OperationalInsights/workspaces',
        }
        
        return mapping.get(tf_type, tf_type)
    
    def _simple_parse(self) -> List[ResourceDefinition]:
        """Simple fallback parser for Terraform files."""
        import re
        
        self.resources = []
        
        try:
            with open(self.file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Match resource blocks: resource "type" "name" {
            resource_pattern = r'resource\s+"([^"]+)"\s+"([^"]+)"\s*\{'
            
            for match in re.finditer(resource_pattern, content):
                resource_type = match.group(1)
                resource_name = match.group(2)
                
                azure_type = self._map_terraform_to_azure_type(resource_type)
                
                resource_def = ResourceDefinition(
                    resource_type=azure_type,
                    resource_name=resource_name,
                    properties={},
                    source_file=self.file_path,
                    line_number=content[:match.start()].count('\n') + 1
                )
                
                self.resources.append(resource_def)
        
        except Exception as e:
            print(f"Error in simple parse: {e}")
        
        return self.resources
    
    def get_variables(self) -> Dict[str, Any]:
        """Extract variables from Terraform file."""
        variables = {}
        
        if 'variable' in self.parsed_data:
            for var_blocks in self.parsed_data['variable']:
                for var_name, var_config in var_blocks.items():
                    variables[var_name] = var_config
        
        return variables
    
    def get_outputs(self) -> Dict[str, Any]:
        """Extract outputs from Terraform file."""
        outputs = {}
        
        if 'output' in self.parsed_data:
            for output_blocks in self.parsed_data['output']:
                for output_name, output_config in output_blocks.items():
                    outputs[output_name] = output_config
        
        return outputs
