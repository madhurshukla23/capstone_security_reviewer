"""Report generator for security findings."""

from typing import List, Dict, Any
import json
from datetime import datetime
from pathlib import Path

from .comparator import SecurityFinding
from ..knowledge_base.baselines import Severity


class ReportGenerator:
    """Generates security assessment reports."""
    
    def __init__(self):
        """Initialize report generator."""
        self.findings: List[SecurityFinding] = []
    
    def generate_report(
        self,
        findings: List[SecurityFinding],
        output_format: str = "json"
    ) -> str:
        """Generate report in specified format."""
        
        self.findings = findings
        
        if output_format == "json":
            return self._generate_json_report()
        elif output_format == "markdown":
            return self._generate_markdown_report()
        elif output_format == "text":
            return self._generate_text_report()
        else:
            return self._generate_json_report()
    
    def _generate_json_report(self) -> str:
        """Generate JSON format report."""
        
        report = {
            "generated_at": datetime.now().isoformat(),
            "summary": self._get_summary(),
            "findings": [f.to_dict() for f in self.findings],
        }
        
        return json.dumps(report, indent=2, default=str)
    
    def _generate_markdown_report(self) -> str:
        """Generate Markdown format report."""
        
        summary = self._get_summary()
        
        md = "# Security Assessment Report\n\n"
        md += f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
        
        # Summary
        md += "## Summary\n\n"
        md += f"- **Total Findings:** {summary['total_findings']}\n"
        md += f"- **Critical:** {summary['critical']}\n"
        md += f"- **High:** {summary['high']}\n"
        md += f"- **Medium:** {summary['medium']}\n"
        md += f"- **Low:** {summary['low']}\n"
        md += f"- **Info:** {summary['info']}\n\n"
        
        # Findings by severity
        for severity in [Severity.CRITICAL, Severity.HIGH, Severity.MEDIUM, Severity.LOW, Severity.INFO]:
            severity_findings = [f for f in self.findings if f.severity == severity]
            
            if severity_findings:
                md += f"## {severity.value.upper()} Severity Findings\n\n"
                
                for finding in severity_findings:
                    md += f"### {finding.title}\n\n"
                    md += f"**Finding ID:** {finding.finding_id}  \n"
                    md += f"**Control ID:** {finding.control_id}  \n"
                    md += f"**Resource:** {finding.resource_name} ({finding.resource_type})  \n"
                    md += f"**File:** [{finding.source_file}]({finding.source_file}#L{finding.line_number})  \n\n"
                    
                    md += f"**Description:**  \n{finding.description}\n\n"
                    
                    md += f"**Current Value:** `{finding.current_value}`  \n"
                    md += f"**Expected Value:** `{finding.expected_value}`\n\n"
                    
                    md += f"**Remediation:**  \n{finding.remediation}\n\n"
                    
                    if finding.references:
                        md += "**References:**\n"
                        for ref in finding.references:
                            md += f"- [{ref}]({ref})\n"
                        md += "\n"
                    
                    md += "---\n\n"
        
        return md
    
    def _generate_text_report(self) -> str:
        """Generate plain text format report."""
        
        summary = self._get_summary()
        
        text = "=" * 80 + "\n"
        text += "SECURITY ASSESSMENT REPORT\n"
        text += "=" * 80 + "\n\n"
        text += f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
        
        # Summary
        text += "SUMMARY\n"
        text += "-" * 80 + "\n"
        text += f"Total Findings: {summary['total_findings']}\n"
        text += f"  Critical: {summary['critical']}\n"
        text += f"  High:     {summary['high']}\n"
        text += f"  Medium:   {summary['medium']}\n"
        text += f"  Low:      {summary['low']}\n"
        text += f"  Info:     {summary['info']}\n\n"
        
        # Findings
        for idx, finding in enumerate(self.findings, 1):
            text += "=" * 80 + "\n"
            text += f"FINDING #{idx} [{finding.severity.value.upper()}]\n"
            text += "=" * 80 + "\n\n"
            
            text += f"Finding ID:    {finding.finding_id}\n"
            text += f"Control ID:    {finding.control_id}\n"
            text += f"Title:         {finding.title}\n"
            text += f"Resource:      {finding.resource_name}\n"
            text += f"Resource Type: {finding.resource_type}\n"
            text += f"File:          {finding.source_file}:{finding.line_number}\n\n"
            
            text += f"Description:\n{finding.description}\n\n"
            
            text += f"Current Value:  {finding.current_value}\n"
            text += f"Expected Value: {finding.expected_value}\n\n"
            
            text += f"Remediation:\n{finding.remediation}\n\n"
            
            if finding.references:
                text += "References:\n"
                for ref in finding.references:
                    text += f"  - {ref}\n"
                text += "\n"
        
        return text
    
    def _get_summary(self) -> Dict[str, int]:
        """Get summary statistics of findings."""
        
        summary = {
            "total_findings": len(self.findings),
            "critical": 0,
            "high": 0,
            "medium": 0,
            "low": 0,
            "info": 0,
        }
        
        for finding in self.findings:
            severity_key = finding.severity.value
            if severity_key in summary:
                summary[severity_key] += 1
        
        return summary
    
    def save_report(
        self,
        findings: List[SecurityFinding],
        output_file: str,
        output_format: str = "json"
    ) -> None:
        """Generate and save report to file."""
        
        report = self.generate_report(findings, output_format)
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(report)
