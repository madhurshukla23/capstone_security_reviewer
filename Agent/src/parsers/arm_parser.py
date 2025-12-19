"""ARM template parser."""

import json
from typing import List, Dict, Any
from pathlib import Path

from .base_parser import BaseParser, ResourceDefinition, IacType


class ArmParser(BaseParser):
    """Parser for Azure Resource Manager (ARM) templates."""
    
    def __init__(self, file_path: str):
        """Initialize ARM parser."""
        super().__init__(file_path)
        self.iac_type = IacType.ARM
        self.template_data = {}
    
    def validate(self) -> bool:
        """Validate if the file is a valid ARM template."""
        try:
            with open(self.file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # Check for required ARM template fields
            return (
                isinstance(data, dict) and
                '$schema' in data and
                'resources' in data
            )
        except Exception:
            return False
    
    def parse(self) -> List[ResourceDefinition]:
        """Parse ARM template and extract resource definitions."""
        if not self.validate():
            raise ValueError(f"Invalid ARM template: {self.file_path}")
        
        with open(self.file_path, 'r', encoding='utf-8') as f:
            self.template_data = json.load(f)
        
        self.resources = []
        
        # Parse resources
        resources = self.template_data.get('resources', [])
        
        for idx, resource in enumerate(resources):
            resource_def = self._create_resource_definition(resource, idx)
            self.resources.append(resource_def)
            
            # Handle nested resources
            if 'resources' in resource:
                for nested_idx, nested_resource in enumerate(resource['resources']):
                    nested_def = self._create_resource_definition(
                        nested_resource,
                        idx,
                        parent_type=resource.get('type'),
                        parent_name=resource.get('name')
                    )
                    self.resources.append(nested_def)
        
        return self.resources
    
    def _create_resource_definition(
        self,
        resource: Dict[str, Any],
        index: int,
        parent_type: str = None,
        parent_name: str = None
    ) -> ResourceDefinition:
        """Create ResourceDefinition from ARM resource object."""
        
        resource_type = resource.get('type', 'Unknown')
        resource_name = resource.get('name', f'resource_{index}')
        
        # Handle nested resources
        if parent_type:
            resource_type = f"{parent_type}/{resource_type}"
            resource_name = f"{parent_name}/{resource_name}"
        
        # Extract properties
        properties = resource.get('properties', {})
        
        # Extract location
        location = resource.get('location')
        
        # Extract tags
        tags = resource.get('tags', {})
        
        # Extract dependsOn
        depends_on = resource.get('dependsOn', [])
        
        # Merge all resource data into properties for analysis
        full_properties = {
            **properties,
            'sku': resource.get('sku'),
            'kind': resource.get('kind'),
            'identity': resource.get('identity'),
            'apiVersion': resource.get('apiVersion'),
        }
        
        # Remove None values
        full_properties = {k: v for k, v in full_properties.items() if v is not None}
        
        return ResourceDefinition(
            resource_type=resource_type,
            resource_name=resource_name,
            properties=full_properties,
            location=location,
            tags=tags,
            depends_on=depends_on,
            source_file=self.file_path,
            line_number=index + 1
        )
    
    def get_parameters(self) -> Dict[str, Any]:
        """Extract parameters from ARM template."""
        return self.template_data.get('parameters', {})
    
    def get_variables(self) -> Dict[str, Any]:
        """Extract variables from ARM template."""
        return self.template_data.get('variables', {})
    
    def get_outputs(self) -> Dict[str, Any]:
        """Extract outputs from ARM template."""
        return self.template_data.get('outputs', {})
    
    def get_functions(self) -> List[Dict[str, Any]]:
        """Extract user-defined functions from ARM template."""
        return self.template_data.get('functions', [])
