"""Parser factory and utilities."""

from pathlib import Path
from typing import Optional, List

from .base_parser import BaseParser, ResourceDefinition, IacType
from .bicep_parser import BicepParser
from .terraform_parser import TerraformParser
from .arm_parser import ArmParser


class ParserFactory:
    """Factory class to create appropriate parser based on file type."""
    
    @staticmethod
    def create_parser(file_path: str) -> Optional[BaseParser]:
        """Create appropriate parser for the given file."""
        path = Path(file_path)
        
        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")
        
        suffix = path.suffix.lower()
        
        if suffix == '.bicep':
            return BicepParser(file_path)
        elif suffix == '.tf':
            return TerraformParser(file_path)
        elif suffix == '.json':
            # Try ARM parser
            parser = ArmParser(file_path)
            if parser.validate():
                return parser
            return None
        else:
            return None
    
    @staticmethod
    def detect_iac_type(file_path: str) -> IacType:
        """Detect IaC type from file."""
        path = Path(file_path)
        suffix = path.suffix.lower()
        
        if suffix == '.bicep':
            return IacType.BICEP
        elif suffix == '.tf':
            return IacType.TERRAFORM
        elif suffix == '.json':
            parser = ArmParser(file_path)
            if parser.validate():
                return IacType.ARM
        
        return IacType.UNKNOWN


def parse_iac_file(file_path: str) -> List[ResourceDefinition]:
    """Parse an IaC file and return resource definitions."""
    parser = ParserFactory.create_parser(file_path)
    
    if parser is None:
        raise ValueError(f"Unable to parse file: {file_path}")
    
    return parser.parse()


def parse_directory(directory_path: str, recursive: bool = True) -> List[ResourceDefinition]:
    """Parse all IaC files in a directory."""
    all_resources = []
    path = Path(directory_path)
    
    # File patterns to search for
    patterns = ['*.bicep', '*.tf', '*.json']
    
    for pattern in patterns:
        if recursive:
            files = path.rglob(pattern)
        else:
            files = path.glob(pattern)
        
        for file in files:
            try:
                parser = ParserFactory.create_parser(str(file))
                if parser:
                    resources = parser.parse()
                    all_resources.extend(resources)
            except Exception as e:
                print(f"Error parsing {file}: {e}")
    
    return all_resources
