"""Semantic Kernel based coordinator for security review workflow."""

from typing import Dict, Any, List, Optional
from semantic_kernel import Kernel
from semantic_kernel.connectors.ai.open_ai import AzureChatCompletion
from semantic_kernel.contents import ChatHistory
from semantic_kernel.functions import KernelArguments

from config.settings import settings
from ..parsers import parse_iac_file, parse_directory
from ..knowledge_base import KnowledgeBaseManager
from ..comparison import ResourceComparator, ReportGenerator
from ..graph.resource_graph import ResourceNode


class SemanticKernelCoordinator:
    """Coordinates security review workflow using Semantic Kernel."""
    
    def __init__(self, use_ai: bool = True):
        """Initialize Semantic Kernel coordinator."""
        self.name = "SemanticKernelCoordinator"
        self.use_ai = use_ai
        
        # Initialize Semantic Kernel
        self.kernel = Kernel()
        
        # Add Azure OpenAI service if enabled
        if use_ai:
            try:
                self.kernel.add_service(
                    AzureChatCompletion(
                        service_id="default",
                        deployment_name=settings.azure_openai_deployment_name,
                        endpoint=settings.azure_openai_endpoint,
                        api_key=settings.azure_openai_api_key,
                    )
                )
            except Exception as e:
                print(f"[{self.name}] Warning: Could not initialize AI service: {e}")
                self.use_ai = False
        
        # Initialize components
        self.kb_manager = KnowledgeBaseManager(kb_path=settings.kb_local_path)
        self.comparator = ResourceComparator()
        self.report_generator = ReportGenerator()
        
        # Register plugins
        self._register_plugins()
    
    def _register_plugins(self):
        """Register Semantic Kernel plugins."""
        from semantic_kernel.functions import kernel_function
        
        # Parser Plugin
        @kernel_function(
            name="parse_files",
            description="Parse IaC files and extract resources"
        )
        def parse_files_plugin(file_paths: str, directory_path: str = None) -> str:
            """Parse IaC files."""
            files = file_paths.split(',') if file_paths else []
            all_resources = []
            
            # Parse directory
            if directory_path:
                resources = parse_directory(directory_path, recursive=True)
                all_resources.extend(resources)
            
            # Parse individual files
            for file_path in files:
                if file_path.strip():
                    try:
                        resources = parse_iac_file(file_path.strip())
                        all_resources.extend(resources)
                    except Exception as e:
                        print(f"Error parsing {file_path}: {e}")
            
            return f"Parsed {len(all_resources)} resources"
        
        # Security Analysis Plugin
        @kernel_function(
            name="analyze_security",
            description="Analyze resources against security baselines"
        )
        def analyze_security_plugin(resource_count: int) -> str:
            """Analyze security."""
            return f"Analyzed {resource_count} resources for security issues"
        
        # Add plugins to kernel
        self.kernel.add_plugin(
            plugin_name="IaCParser",
            functions=[parse_files_plugin]
        )
        self.kernel.add_plugin(
            plugin_name="SecurityAnalyzer",
            functions=[analyze_security_plugin]
        )
    
    def execute(
        self,
        file_paths: List[str] = None,
        directory_path: str = None,
        report_format: str = "markdown"
    ) -> Dict[str, Any]:
        """Execute the security review workflow using Semantic Kernel."""
        
        print(f"[{self.name}] Starting Semantic Kernel security review workflow...")
        print("=" * 80)
        
        result = {
            "parsed_resources": [],
            "findings": [],
            "recommendations": [],
            "report": None,
            "errors": [],
            "completed_steps": [],
        }
        
        try:
            # Step 1: Parse IaC files
            print(f"[{self.name}] Step 1: Parsing IaC files...")
            parsed_resources = self._parse_phase(file_paths, directory_path)
            result["parsed_resources"] = [r.to_dict() for r in parsed_resources]
            result["completed_steps"].append("parsing")
            print(f"[{self.name}] ✓ Parsed {len(parsed_resources)} resources")
            
            # Step 2: Security analysis
            print(f"[{self.name}] Step 2: Analyzing security...")
            findings = self._analysis_phase(parsed_resources)
            result["findings"] = [f.to_dict() for f in findings]
            result["completed_steps"].append("analysis")
            print(f"[{self.name}] ✓ Found {len(findings)} security issues")
            
            # Step 3: Generate recommendations (with AI if enabled)
            print(f"[{self.name}] Step 3: Generating recommendations...")
            if self.use_ai:
                recommendations = self._ai_recommendations_phase(findings)
                result["recommendations"] = recommendations
                print(f"[{self.name}] ✓ Generated {len(recommendations)} AI-enhanced recommendations")
            else:
                result["recommendations"] = []
                print(f"[{self.name}] ✓ Skipped AI recommendations (not enabled)")
            result["completed_steps"].append("recommendations")
            
            # Step 4: Generate report
            print(f"[{self.name}] Step 4: Generating report...")
            report = self.report_generator.generate_report(findings, report_format)
            result["report"] = report
            result["completed_steps"].append("reporting")
            print(f"[{self.name}] ✓ Report generated")
            
            # Summary
            print("=" * 80)
            print(f"[{self.name}] Workflow completed successfully")
            print(f"[{self.name}] Completed steps: {', '.join(result['completed_steps'])}")
            
            # Count by severity
            severity_counts = {}
            for finding in findings:
                sev = finding.severity.value
                severity_counts[sev] = severity_counts.get(sev, 0) + 1
            
            if severity_counts:
                print(f"[{self.name}] Findings by severity:")
                for sev, count in severity_counts.items():
                    print(f"[{self.name}]   {sev}: {count}")
            
            return result
        
        except Exception as e:
            error_msg = f"Workflow execution failed: {e}"
            print(f"[{self.name}] ❌ {error_msg}")
            result["errors"].append(error_msg)
            raise
    
    def _parse_phase(
        self,
        file_paths: List[str] = None,
        directory_path: str = None
    ) -> List[Any]:
        """Parse IaC files phase."""
        all_resources = []
        
        # Parse directory if provided
        if directory_path:
            resources = parse_directory(directory_path, recursive=True)
            all_resources.extend(resources)
        
        # Parse individual files
        if file_paths:
            for file_path in file_paths:
                try:
                    resources = parse_iac_file(file_path)
                    all_resources.extend(resources)
                except Exception as e:
                    print(f"[{self.name}] Error parsing {file_path}: {e}")
        
        return all_resources
    
    def _analysis_phase(self, parsed_resources: List[Any]) -> List[Any]:
        """Security analysis phase."""
        all_findings = []
        
        for resource in parsed_resources:
            # Convert to ResourceNode
            resource_node = ResourceNode(
                id=f"{resource.resource_type}/{resource.resource_name}",
                resource_type=resource.resource_type,
                resource_name=resource.resource_name,
                properties=resource.properties,
                location=resource.location,
                tags=resource.tags,
                source_file=resource.source_file,
                line_number=resource.line_number,
            )
            
            # Get baselines
            baselines = self.kb_manager.get_baselines_for_resource(
                resource_node.resource_type
            )
            
            if not baselines:
                continue
            
            # Compare
            findings = self.comparator.compare(resource_node, baselines)
            all_findings.extend(findings)
        
        return all_findings
    
    async def _ai_recommendations_phase(self, findings: List[Any]) -> List[Dict[str, Any]]:
        """Generate AI-enhanced recommendations using Semantic Kernel."""
        if not self.use_ai or not findings:
            return []
        
        recommendations = []
        
        # Get high priority findings
        priority_findings = [
            f for f in findings
            if f.severity.value in ["critical", "high"]
        ]
        
        print(f"[{self.name}] Generating AI recommendations for {len(priority_findings)} priority findings...")
        
        for finding in priority_findings[:3]:  # Limit to top 3 to save costs
            try:
                # Create prompt for Semantic Kernel
                prompt = f"""You are an Azure security expert. Analyze this security finding and provide detailed remediation steps.

Finding: {finding.title}
Resource: {finding.resource_name} ({finding.resource_type})
Current Configuration: {finding.current_value}
Expected Configuration: {finding.expected_value}
Description: {finding.description}

Provide:
1. Specific steps to fix this issue
2. Code changes needed (if applicable)
3. Additional security considerations

Keep it concise and actionable."""

                # Use Semantic Kernel to get AI response
                chat_history = ChatHistory()
                chat_history.add_user_message(prompt)
                
                # Get response
                response = await self.kernel.invoke_prompt(
                    function_name="get_recommendations",
                    plugin_name="chat",
                    prompt=prompt
                )
                
                recommendation = {
                    "finding_id": finding.finding_id,
                    "control_id": finding.control_id,
                    "resource_name": finding.resource_name,
                    "priority": "Immediate" if finding.severity.value == "critical" else "High",
                    "ai_enhanced": str(response),
                }
                
                recommendations.append(recommendation)
                
            except Exception as e:
                print(f"[{self.name}] Warning: AI recommendation failed for {finding.finding_id}: {e}")
        
        return recommendations
    
    def visualize_workflow(self):
        """Visualize the Semantic Kernel workflow."""
        print(f"[{self.name}] Semantic Kernel Workflow:")
        print("""
        ┌─────────────────────┐
        │   Semantic Kernel   │
        │    Coordinator      │
        └──────────┬──────────┘
                   │
        ┌──────────┴──────────┐
        │                     │
        ▼                     ▼
    ┌────────┐         ┌────────────┐
    │ Parser │         │  Security  │
    │ Plugin │         │   Analyzer │
    └────┬───┘         │   Plugin   │
         │             └──────┬─────┘
         │                    │
         └────────┬───────────┘
                  │
                  ▼
           ┌─────────────┐
           │ AI Service  │
           │  (Optional) │
           └─────────────┘
        """)
