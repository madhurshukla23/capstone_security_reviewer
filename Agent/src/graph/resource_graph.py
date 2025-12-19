"""Resource graph representation and management."""

import networkx as nx
from typing import List, Dict, Any, Optional, Set
from dataclasses import dataclass, field
import json

from ..parsers.base_parser import ResourceDefinition


@dataclass
class ResourceNode:
    """Represents a node in the resource graph."""
    
    id: str
    resource_type: str
    resource_name: str
    properties: Dict[str, Any]
    location: Optional[str] = None
    tags: Dict[str, str] = field(default_factory=dict)
    source_file: str = ""
    line_number: int = 0
    
    @classmethod
    def from_resource_definition(cls, resource_def: ResourceDefinition) -> 'ResourceNode':
        """Create ResourceNode from ResourceDefinition."""
        node_id = f"{resource_def.resource_type}/{resource_def.resource_name}"
        
        return cls(
            id=node_id,
            resource_type=resource_def.resource_type,
            resource_name=resource_def.resource_name,
            properties=resource_def.properties,
            location=resource_def.location,
            tags=resource_def.tags,
            source_file=resource_def.source_file,
            line_number=resource_def.line_number
        )
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "id": self.id,
            "resource_type": self.resource_type,
            "resource_name": self.resource_name,
            "properties": self.properties,
            "location": self.location,
            "tags": self.tags,
            "source_file": self.source_file,
            "line_number": self.line_number,
        }


@dataclass
class ResourceEdge:
    """Represents a relationship between resources."""
    
    source: str
    target: str
    relationship_type: str  # depends_on, references, contains
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "source": self.source,
            "target": self.target,
            "relationship_type": self.relationship_type,
            "metadata": self.metadata,
        }


class ResourceGraph:
    """Graph representation of infrastructure resources and their relationships."""
    
    def __init__(self):
        """Initialize resource graph."""
        self.graph = nx.DiGraph()
        self.nodes: Dict[str, ResourceNode] = {}
        self.edges: List[ResourceEdge] = []
    
    def add_node(self, node: ResourceNode) -> None:
        """Add a resource node to the graph."""
        self.nodes[node.id] = node
        self.graph.add_node(
            node.id,
            resource_type=node.resource_type,
            resource_name=node.resource_name,
            properties=node.properties,
            location=node.location,
            tags=node.tags,
            source_file=node.source_file,
            line_number=node.line_number
        )
    
    def add_edge(self, edge: ResourceEdge) -> None:
        """Add a relationship edge between resources."""
        if edge.source in self.nodes and edge.target in self.nodes:
            self.edges.append(edge)
            self.graph.add_edge(
                edge.source,
                edge.target,
                relationship_type=edge.relationship_type,
                **edge.metadata
            )
    
    def get_node(self, node_id: str) -> Optional[ResourceNode]:
        """Get a resource node by ID."""
        return self.nodes.get(node_id)
    
    def get_nodes_by_type(self, resource_type: str) -> List[ResourceNode]:
        """Get all nodes of a specific resource type."""
        return [
            node for node in self.nodes.values()
            if node.resource_type == resource_type
        ]
    
    def get_dependencies(self, node_id: str) -> List[str]:
        """Get all resources that the given resource depends on."""
        if node_id in self.graph:
            return list(self.graph.successors(node_id))
        return []
    
    def get_dependents(self, node_id: str) -> List[str]:
        """Get all resources that depend on the given resource."""
        if node_id in self.graph:
            return list(self.graph.predecessors(node_id))
        return []
    
    def get_resource_types(self) -> Set[str]:
        """Get all unique resource types in the graph."""
        return {node.resource_type for node in self.nodes.values()}
    
    def get_all_nodes(self) -> List[ResourceNode]:
        """Get all nodes in the graph."""
        return list(self.nodes.values())
    
    def get_subgraph_by_type(self, resource_type: str) -> 'ResourceGraph':
        """Create a subgraph containing only resources of a specific type."""
        subgraph = ResourceGraph()
        
        for node in self.get_nodes_by_type(resource_type):
            subgraph.add_node(node)
        
        # Add edges between nodes in the subgraph
        for edge in self.edges:
            if edge.source in subgraph.nodes and edge.target in subgraph.nodes:
                subgraph.add_edge(edge)
        
        return subgraph
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert graph to dictionary representation."""
        return {
            "nodes": [node.to_dict() for node in self.nodes.values()],
            "edges": [edge.to_dict() for edge in self.edges],
            "metadata": {
                "total_nodes": len(self.nodes),
                "total_edges": len(self.edges),
                "resource_types": list(self.get_resource_types()),
            }
        }
    
    def to_json(self, indent: int = 2) -> str:
        """Convert graph to JSON string."""
        return json.dumps(self.to_dict(), indent=indent, default=str)
    
    def save_to_file(self, file_path: str) -> None:
        """Save graph to JSON file."""
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(self.to_json())
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get graph statistics."""
        resource_type_counts = {}
        for node in self.nodes.values():
            resource_type_counts[node.resource_type] = \
                resource_type_counts.get(node.resource_type, 0) + 1
        
        return {
            "total_resources": len(self.nodes),
            "total_relationships": len(self.edges),
            "resource_types": len(self.get_resource_types()),
            "resource_type_distribution": resource_type_counts,
            "average_dependencies": (
                sum(len(self.get_dependencies(nid)) for nid in self.nodes) / len(self.nodes)
                if self.nodes else 0
            ),
        }
    
    def visualize(self, output_file: Optional[str] = None) -> None:
        """Generate visualization of the resource graph."""
        try:
            import matplotlib.pyplot as plt
            
            plt.figure(figsize=(16, 12))
            
            # Create layout
            pos = nx.spring_layout(self.graph, k=2, iterations=50)
            
            # Draw nodes by type with different colors
            resource_types = self.get_resource_types()
            color_map = plt.cm.get_cmap('tab20', len(resource_types))
            type_colors = {rt: color_map(i) for i, rt in enumerate(resource_types)}
            
            for resource_type in resource_types:
                nodes_of_type = [
                    nid for nid, node in self.nodes.items()
                    if node.resource_type == resource_type
                ]
                nx.draw_networkx_nodes(
                    self.graph, pos,
                    nodelist=nodes_of_type,
                    node_color=[type_colors[resource_type]],
                    node_size=1000,
                    label=resource_type.split('/')[-1],
                    alpha=0.7
                )
            
            # Draw edges
            nx.draw_networkx_edges(
                self.graph, pos,
                edge_color='gray',
                arrows=True,
                arrowsize=20,
                alpha=0.5
            )
            
            # Draw labels
            labels = {
                nid: node.resource_name
                for nid, node in self.nodes.items()
            }
            nx.draw_networkx_labels(self.graph, pos, labels, font_size=8)
            
            plt.legend(loc='upper left', fontsize=8)
            plt.title("Infrastructure Resource Graph", fontsize=16)
            plt.axis('off')
            plt.tight_layout()
            
            if output_file:
                plt.savefig(output_file, dpi=300, bbox_inches='tight')
            else:
                plt.show()
            
        except ImportError:
            print("matplotlib not installed. Skipping visualization.")
