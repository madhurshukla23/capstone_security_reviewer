"""Knowledge base manager for security baselines."""

from typing import List, Dict, Any, Optional
import json
from pathlib import Path

from .baselines import SecurityControl, BASELINE_REGISTRY, Severity


class KnowledgeBaseManager:
    """Manages security baseline knowledge base."""
    
    def __init__(self, kb_path: Optional[str] = None):
        """Initialize knowledge base manager."""
        self.kb_path = kb_path
        self.baselines: Dict[str, List[SecurityControl]] = BASELINE_REGISTRY.copy()
        
        # Load additional baselines from files if path provided
        if kb_path and Path(kb_path).exists():
            self._load_from_directory(kb_path)
    
    def get_baselines_for_resource(self, resource_type: str) -> List[SecurityControl]:
        """Get all security baselines for a specific resource type."""
        return self.baselines.get(resource_type, [])
    
    def get_baseline_by_id(self, control_id: str) -> Optional[SecurityControl]:
        """Get a specific baseline by control ID."""
        for baselines in self.baselines.values():
            for baseline in baselines:
                if baseline.control_id == control_id:
                    return baseline
        return None
    
    def get_all_resource_types(self) -> List[str]:
        """Get all resource types with baselines."""
        return list(self.baselines.keys())
    
    def get_baselines_by_severity(self, severity: Severity) -> List[SecurityControl]:
        """Get all baselines of a specific severity."""
        results = []
        for baselines in self.baselines.values():
            results.extend([b for b in baselines if b.severity == severity])
        return results
    
    def get_baselines_by_tag(self, tag: str) -> List[SecurityControl]:
        """Get all baselines with a specific tag."""
        results = []
        for baselines in self.baselines.values():
            results.extend([b for b in baselines if tag in b.tags])
        return results
    
    def search_baselines(self, query: str) -> List[SecurityControl]:
        """Search baselines by title or description."""
        query_lower = query.lower()
        results = []
        
        for baselines in self.baselines.values():
            for baseline in baselines:
                if (query_lower in baseline.title.lower() or
                    query_lower in baseline.description.lower()):
                    results.append(baseline)
        
        return results
    
    def add_baseline(self, baseline: SecurityControl) -> None:
        """Add a new security baseline."""
        for resource_type in baseline.resource_types:
            if resource_type not in self.baselines:
                self.baselines[resource_type] = []
            self.baselines[resource_type].append(baseline)
    
    def export_to_json(self, output_path: str) -> None:
        """Export baselines to JSON file."""
        export_data = {}
        
        for resource_type, baselines in self.baselines.items():
            export_data[resource_type] = [b.to_dict() for b in baselines]
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(export_data, f, indent=2, default=str)
    
    def _load_from_directory(self, directory: str) -> None:
        """Load baseline definitions from JSON files in directory."""
        path = Path(directory)
        
        for json_file in path.glob('*.json'):
            try:
                with open(json_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                
                # Parse JSON and create SecurityControl objects
                for resource_type, baseline_list in data.items():
                    if resource_type not in self.baselines:
                        self.baselines[resource_type] = []
                    
                    for baseline_dict in baseline_list:
                        baseline = self._dict_to_security_control(baseline_dict)
                        if baseline:
                            self.baselines[resource_type].append(baseline)
            
            except Exception as e:
                print(f"Error loading baseline file {json_file}: {e}")
    
    def _dict_to_security_control(self, data: Dict[str, Any]) -> Optional[SecurityControl]:
        """Convert dictionary to SecurityControl object."""
        try:
            return SecurityControl(
                control_id=data['control_id'],
                title=data['title'],
                description=data['description'],
                resource_types=data['resource_types'],
                severity=Severity(data['severity']),
                property_checks=data['property_checks'],
                remediation=data['remediation'],
                references=data.get('references', []),
                tags=data.get('tags', []),
            )
        except Exception as e:
            print(f"Error converting dict to SecurityControl: {e}")
            return None
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get statistics about the knowledge base."""
        total_baselines = sum(len(b) for b in self.baselines.values())
        
        severity_counts = {}
        for severity in Severity:
            severity_counts[severity.value] = len(self.get_baselines_by_severity(severity))
        
        return {
            "total_baselines": total_baselines,
            "resource_types": len(self.baselines),
            "severity_distribution": severity_counts,
            "resource_coverage": list(self.baselines.keys()),
        }
