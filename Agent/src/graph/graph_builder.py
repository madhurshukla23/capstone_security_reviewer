"""Graph builder to construct resource graphs from parsed IaC files."""

from typing import List, Dict, Any
import re

from ..parsers.base_parser import ResourceDefinition
from .resource_graph import ResourceGraph, ResourceNode, ResourceEdge


class GraphBuilder:
    """Builds resource graphs from parsed IaC resources."""
    
    def __init__(self):
        """Initialize graph builder."""
        self.graph = ResourceGraph()
    
    def build_from_resources(self, resources: List[ResourceDefinition]) -> ResourceGraph:
        """Build resource graph from list of resource definitions."""
        self.graph = ResourceGraph()
        
        # Step 1: Add all nodes
        for resource in resources:
            node = ResourceNode.from_resource_definition(resource)
            self.graph.add_node(node)
        
        # Step 2: Add explicit dependencies (depends_on)
        for resource in resources:
            source_id = f"{resource.resource_type}/{resource.resource_name}"
            
            if resource.depends_on:
                for dependency in resource.depends_on:
                    target_id = self._resolve_dependency(dependency, resources)
                    if target_id:
                        edge = ResourceEdge(
                            source=source_id,
                            target=target_id,
                            relationship_type="depends_on"
                        )
                        self.graph.add_edge(edge)
        
        # Step 3: Infer implicit relationships from properties
        self._infer_relationships(resources)
        
        return self.graph
    
    def _resolve_dependency(
        self,
        dependency: str,
        resources: List[ResourceDefinition]
    ) -> str:
        """Resolve dependency reference to resource ID."""
        # Handle various dependency formats
        # ARM: [resourceId('type', 'name')]
        # Bicep: resourceName
        # Terraform: resource.type.name
        
        # Simple name match
        for resource in resources:
            if resource.resource_name == dependency:
                return f"{resource.resource_type}/{resource.resource_name}"
            
            # Handle Terraform format
            if '.' in dependency:
                parts = dependency.split('.')
                if len(parts) >= 2 and resource.resource_name == parts[-1]:
                    return f"{resource.resource_type}/{resource.resource_name}"
        
        return ""
    
    def _infer_relationships(self, resources: List[ResourceDefinition]) -> None:
        """Infer implicit relationships from resource properties."""
        
        # Build name to resource mapping
        resource_map = {
            resource.resource_name: f"{resource.resource_type}/{resource.resource_name}"
            for resource in resources
        }
        
        for resource in resources:
            source_id = f"{resource.resource_type}/{resource.resource_name}"
            
            # Check properties for references to other resources
            self._check_properties_for_references(
                source_id,
                resource.properties,
                resource_map
            )
    
    def _check_properties_for_references(
        self,
        source_id: str,
        properties: Dict[str, Any],
        resource_map: Dict[str, str]
    ) -> None:
        """Recursively check properties for resource references."""
        
        if isinstance(properties, dict):
            for key, value in properties.items():
                if isinstance(value, str):
                    # Check if value references another resource
                    for resource_name, resource_id in resource_map.items():
                        if resource_name in value and source_id != resource_id:
                            edge = ResourceEdge(
                                source=source_id,
                                target=resource_id,
                                relationship_type="references",
                                metadata={"property": key}
                            )
                            self.graph.add_edge(edge)
                
                elif isinstance(value, (dict, list)):
                    self._check_properties_for_references(source_id, value, resource_map)
        
        elif isinstance(properties, list):
            for item in properties:
                if isinstance(item, (dict, list)):
                    self._check_properties_for_references(source_id, item, resource_map)
    
    def add_containment_relationships(self) -> None:
        """Add parent-child containment relationships."""
        
        # Identify parent-child patterns
        # Example: Storage Account contains Blob Services contains Containers
        containment_patterns = [
            ('Microsoft.Storage/storageAccounts', 'Microsoft.Storage/storageAccounts/blobServices'),
            ('Microsoft.Storage/storageAccounts/blobServices', 'Microsoft.Storage/storageAccounts/blobServices/containers'),
            ('Microsoft.Network/virtualNetworks', 'Microsoft.Network/virtualNetworks/subnets'),
            ('Microsoft.Sql/servers', 'Microsoft.Sql/servers/databases'),
        ]
        
        for parent_type, child_type in containment_patterns:
            parent_nodes = self.graph.get_nodes_by_type(parent_type)
            child_nodes = self.graph.get_nodes_by_type(child_type)
            
            for parent in parent_nodes:
                for child in child_nodes:
                    # Check if child name contains parent name
                    if parent.resource_name in child.resource_name:
                        edge = ResourceEdge(
                            source=child.id,
                            target=parent.id,
                            relationship_type="contains"
                        )
                        self.graph.add_edge(edge)
    
    def get_graph(self) -> ResourceGraph:
        """Get the constructed resource graph."""
        return self.graph
    
    def reset(self) -> None:
        """Reset the graph builder."""
        self.graph = ResourceGraph()
