"""Base parser interface for IaC files."""

from abc import ABC, abstractmethod
from typing import Dict, List, Any, Optional
from dataclasses import dataclass
from enum import Enum


class IacType(Enum):
    """Supported IaC types."""
    BICEP = "bicep"
    TERRAFORM = "terraform"
    ARM = "arm"
    UNKNOWN = "unknown"


@dataclass
class ResourceDefinition:
    """Represents a parsed resource from IaC code."""
    
    resource_type: str
    resource_name: str
    properties: Dict[str, Any]
    location: Optional[str] = None
    depends_on: List[str] = None
    tags: Dict[str, str] = None
    source_file: str = ""
    line_number: int = 0
    
    def __post_init__(self):
        """Initialize default values."""
        if self.depends_on is None:
            self.depends_on = []
        if self.tags is None:
            self.tags = {}
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "resource_type": self.resource_type,
            "resource_name": self.resource_name,
            "properties": self.properties,
            "location": self.location,
            "depends_on": self.depends_on,
            "tags": self.tags,
            "source_file": self.source_file,
            "line_number": self.line_number,
        }


class BaseParser(ABC):
    """Base class for IaC parsers."""
    
    def __init__(self, file_path: str):
        """Initialize parser with file path."""
        self.file_path = file_path
        self.resources: List[ResourceDefinition] = []
    
    @abstractmethod
    def parse(self) -> List[ResourceDefinition]:
        """Parse the IaC file and extract resource definitions."""
        pass
    
    @abstractmethod
    def validate(self) -> bool:
        """Validate if the file is parseable."""
        pass
    
    def get_resource_types(self) -> List[str]:
        """Get unique resource types from parsed resources."""
        return list(set(r.resource_type for r in self.resources))
    
    def get_resource_by_name(self, name: str) -> Optional[ResourceDefinition]:
        """Get resource by name."""
        for resource in self.resources:
            if resource.resource_name == name:
                return resource
        return None
    
    def get_resources_by_type(self, resource_type: str) -> List[ResourceDefinition]:
        """Get all resources of a specific type."""
        return [r for r in self.resources if r.resource_type == resource_type]
