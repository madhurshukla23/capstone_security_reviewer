"""Bicep file parser."""

import re
import json
from typing import List, Dict, Any, Optional
from pathlib import Path

from .base_parser import BaseParser, ResourceDefinition, IacType


class BicepParser(BaseParser):
    """Parser for Azure Bicep files."""
    
    def __init__(self, file_path: str):
        """Initialize Bicep parser."""
        super().__init__(file_path)
        self.iac_type = IacType.BICEP
        self.content = ""
    
    def validate(self) -> bool:
        """Validate if the file is a valid Bicep file."""
        try:
            with open(self.file_path, 'r', encoding='utf-8') as f:
                self.content = f.read()
            return self.file_path.endswith('.bicep') and len(self.content) > 0
        except Exception:
            return False
    
    def parse(self) -> List[ResourceDefinition]:
        """Parse Bicep file and extract resource definitions."""
        if not self.validate():
            raise ValueError(f"Invalid Bicep file: {self.file_path}")
        
        self.resources = []
        lines = self.content.split('\n')
        
        # Parse resource declarations
        i = 0
        while i < len(lines):
            line = lines[i].strip()
            
            # Match resource declaration: resource name 'type@version' = {
            resource_match = re.match(
                r"resource\s+(\w+)\s+'([^']+)'\s*=\s*\{",
                line
            )
            
            if resource_match:
                resource_name = resource_match.group(1)
                type_and_version = resource_match.group(2)
                resource_type = type_and_version.split('@')[0]
                
                # Extract properties
                properties, end_line = self._extract_resource_block(lines, i + 1)
                
                resource_def = ResourceDefinition(
                    resource_type=resource_type,
                    resource_name=resource_name,
                    properties=properties,
                    location=properties.get('location'),
                    tags=properties.get('tags', {}),
                    source_file=self.file_path,
                    line_number=i + 1
                )
                
                # Extract depends_on if present
                if 'dependsOn' in properties:
                    resource_def.depends_on = properties['dependsOn']
                
                self.resources.append(resource_def)
                i = end_line
            
            i += 1
        
        return self.resources
    
    def _extract_resource_block(self, lines: List[str], start_line: int) -> tuple[Dict[str, Any], int]:
        """Extract properties from a resource block."""
        properties = {}
        brace_count = 1
        current_line = start_line
        
        # Simple property extraction
        while current_line < len(lines) and brace_count > 0:
            line = lines[current_line].strip()
            
            # Count braces
            brace_count += line.count('{') - line.count('}')
            
            # Extract simple key-value pairs
            # name: 'value'
            kv_match = re.match(r"(\w+):\s*'([^']*)'", line)
            if kv_match:
                key, value = kv_match.groups()
                properties[key] = value
            
            # name: { ... } (nested objects)
            nested_match = re.match(r"(\w+):\s*\{", line)
            if nested_match:
                key = nested_match.group(1)
                nested_props, end = self._extract_nested_object(lines, current_line)
                properties[key] = nested_props
                current_line = end
                continue
            
            current_line += 1
        
        return properties, current_line
    
    def _extract_nested_object(self, lines: List[str], start_line: int) -> tuple[Dict[str, Any], int]:
        """Extract nested object properties."""
        obj = {}
        brace_count = 1
        current_line = start_line + 1
        
        while current_line < len(lines) and brace_count > 0:
            line = lines[current_line].strip()
            brace_count += line.count('{') - line.count('}')
            
            # Simple key-value
            kv_match = re.match(r"(\w+):\s*'([^']*)'", line)
            if kv_match:
                key, value = kv_match.groups()
                obj[key] = value
            
            # Boolean values
            bool_match = re.match(r"(\w+):\s*(true|false)", line)
            if bool_match:
                key, value = bool_match.groups()
                obj[key] = value.lower() == 'true'
            
            current_line += 1
        
        return obj, current_line
    
    def get_parameters(self) -> Dict[str, Any]:
        """Extract parameters from Bicep file."""
        params = {}
        param_pattern = r"param\s+(\w+)\s+(\w+)"
        
        for match in re.finditer(param_pattern, self.content):
            param_name, param_type = match.groups()
            params[param_name] = {"type": param_type}
        
        return params
    
    def get_variables(self) -> Dict[str, Any]:
        """Extract variables from Bicep file."""
        variables = {}
        var_pattern = r"var\s+(\w+)\s*=\s*'([^']*)'"
        
        for match in re.finditer(var_pattern, self.content):
            var_name, var_value = match.groups()
            variables[var_name] = var_value
        
        return variables
