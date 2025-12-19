"""Comparison engine to check resources against security baselines."""

from typing import List, Dict, Any, Optional
from dataclasses import dataclass, field
from datetime import datetime

from ..graph.resource_graph import ResourceNode
from ..knowledge_base.baselines import SecurityControl, Severity


@dataclass
class SecurityFinding:
    """Represents a security issue found during comparison."""
    
    finding_id: str
    control_id: str
    resource_id: str
    resource_type: str
    resource_name: str
    severity: Severity
    title: str
    description: str
    current_value: Any
    expected_value: Any
    remediation: str
    references: List[str] = field(default_factory=list)
    source_file: str = ""
    line_number: int = 0
    timestamp: datetime = field(default_factory=datetime.now)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "finding_id": self.finding_id,
            "control_id": self.control_id,
            "resource_id": self.resource_id,
            "resource_type": self.resource_type,
            "resource_name": self.resource_name,
            "severity": self.severity.value,
            "title": self.title,
            "description": self.description,
            "current_value": str(self.current_value),
            "expected_value": str(self.expected_value),
            "remediation": self.remediation,
            "references": self.references,
            "source_file": self.source_file,
            "line_number": self.line_number,
            "timestamp": self.timestamp.isoformat(),
        }


class ResourceComparator:
    """Compares resources against security baselines."""
    
    def __init__(self):
        """Initialize comparator."""
        self.findings: List[SecurityFinding] = []
        self.finding_counter = 0
    
    def compare(
        self,
        resource: ResourceNode,
        controls: List[SecurityControl]
    ) -> List[SecurityFinding]:
        """Compare resource against security controls."""
        findings = []
        
        for control in controls:
            # Check if control applies to this resource type
            if resource.resource_type not in control.resource_types:
                continue
            
            # Evaluate each property check
            for check in control.property_checks:
                finding = self._evaluate_check(resource, control, check)
                if finding:
                    findings.append(finding)
        
        self.findings.extend(findings)
        return findings
    
    def _evaluate_check(
        self,
        resource: ResourceNode,
        control: SecurityControl,
        check: Dict[str, Any]
    ) -> Optional[SecurityFinding]:
        """Evaluate a single property check."""
        
        check_type = check.get("check_type", "property")
        
        if check_type == "property":
            return self._evaluate_property_check(resource, control, check)
        elif check_type == "no_rule_match":
            return self._evaluate_no_rule_match(resource, control, check)
        
        return None
    
    def _evaluate_property_check(
        self,
        resource: ResourceNode,
        control: SecurityControl,
        check: Dict[str, Any]
    ) -> Optional[SecurityFinding]:
        """Evaluate a property value check."""
        
        property_path = check.get("property_path", "")
        expected_value = check.get("expected_value")
        operator = check.get("operator", "equals")
        allowed_values = check.get("allowed_values", [])
        
        # Get current value from resource properties
        current_value = self._get_nested_property(resource.properties, property_path)
        
        # Check if property exists
        if current_value is None:
            # Property not found - this might be a finding
            self.finding_counter += 1
            return SecurityFinding(
                finding_id=f"F-{self.finding_counter:04d}",
                control_id=control.control_id,
                resource_id=resource.id,
                resource_type=resource.resource_type,
                resource_name=resource.resource_name,
                severity=control.severity,
                title=control.title,
                description=f"Property '{property_path}' is not configured.",
                current_value="Not configured",
                expected_value=expected_value,
                remediation=control.remediation,
                references=control.references,
                source_file=resource.source_file,
                line_number=resource.line_number,
            )
        
        # Evaluate based on operator
        is_compliant = self._check_compliance(
            current_value,
            expected_value,
            operator,
            allowed_values
        )
        
        if not is_compliant:
            self.finding_counter += 1
            return SecurityFinding(
                finding_id=f"F-{self.finding_counter:04d}",
                control_id=control.control_id,
                resource_id=resource.id,
                resource_type=resource.resource_type,
                resource_name=resource.resource_name,
                severity=control.severity,
                title=control.title,
                description=control.description,
                current_value=current_value,
                expected_value=expected_value if not allowed_values else allowed_values,
                remediation=control.remediation,
                references=control.references,
                source_file=resource.source_file,
                line_number=resource.line_number,
            )
        
        return None
    
    def _evaluate_no_rule_match(
        self,
        resource: ResourceNode,
        control: SecurityControl,
        check: Dict[str, Any]
    ) -> Optional[SecurityFinding]:
        """Evaluate that no rule matches certain criteria (e.g., no open RDP)."""
        
        property_path = check.get("property_path", "")
        rule_criteria = check.get("rule_criteria", {})
        
        # Get the list of rules
        rules = self._get_nested_property(resource.properties, property_path)
        
        if not isinstance(rules, list):
            return None
        
        # Check if any rule matches the forbidden criteria
        for rule in rules:
            if self._rule_matches_criteria(rule, rule_criteria):
                self.finding_counter += 1
                return SecurityFinding(
                    finding_id=f"F-{self.finding_counter:04d}",
                    control_id=control.control_id,
                    resource_id=resource.id,
                    resource_type=resource.resource_type,
                    resource_name=resource.resource_name,
                    severity=control.severity,
                    title=control.title,
                    description=f"{control.description} Found rule: {rule.get('name', 'unnamed')}",
                    current_value=rule,
                    expected_value="No matching rule should exist",
                    remediation=control.remediation,
                    references=control.references,
                    source_file=resource.source_file,
                    line_number=resource.line_number,
                )
        
        return None
    
    def _get_nested_property(self, obj: Any, path: str) -> Any:
        """Get nested property from object using dot notation."""
        if not path:
            return obj
        
        parts = path.split('.')
        current = obj
        
        for part in parts:
            if isinstance(current, dict):
                current = current.get(part)
                if current is None:
                    return None
            else:
                return None
        
        return current
    
    def _check_compliance(
        self,
        current_value: Any,
        expected_value: Any,
        operator: str,
        allowed_values: List[Any]
    ) -> bool:
        """Check if current value complies with expected value."""
        
        if operator == "equals":
            return current_value == expected_value
        
        elif operator == "not_equals":
            return current_value != expected_value
        
        elif operator == "in":
            if allowed_values:
                return current_value in allowed_values
            return current_value == expected_value
        
        elif operator == "not_in":
            if allowed_values:
                return current_value not in allowed_values
            return current_value != expected_value
        
        elif operator == "contains":
            if isinstance(current_value, (list, str)):
                return expected_value in current_value
            return False
        
        elif operator == "exists":
            return current_value is not None
        
        return False
    
    def _rule_matches_criteria(self, rule: Dict[str, Any], criteria: Dict[str, Any]) -> bool:
        """Check if a rule matches the given criteria."""
        
        for key, value in criteria.items():
            rule_value = rule.get(key)
            
            if isinstance(value, list):
                # Check if rule value is in the list
                if rule_value not in value:
                    return False
            else:
                # Exact match
                if rule_value != value:
                    return False
        
        return True
    
    def get_findings_by_severity(self, severity: Severity) -> List[SecurityFinding]:
        """Get findings of a specific severity."""
        return [f for f in self.findings if f.severity == severity]
    
    def get_findings_by_resource(self, resource_id: str) -> List[SecurityFinding]:
        """Get all findings for a specific resource."""
        return [f for f in self.findings if f.resource_id == resource_id]
    
    def get_critical_findings(self) -> List[SecurityFinding]:
        """Get all critical findings."""
        return self.get_findings_by_severity(Severity.CRITICAL)
    
    def reset(self) -> None:
        """Reset the comparator state."""
        self.findings = []
        self.finding_counter = 0
