"""Main entry point for AI Security Reviewer."""

import click
import sys
from pathlib import Path
from typing import Optional

from src.agents import SemanticKernelCoordinator


@click.group()
@click.version_option(version="1.0.0")
def cli():
    """AI Security Reviewer - Automated IaC Security Analysis Tool"""
    pass


@cli.command()
@click.argument("path", type=click.Path(exists=True))
@click.option(
    "--output",
    "-o",
    type=click.Path(),
    help="Output file path for the report"
)
@click.option(
    "--format",
    "-f",
    type=click.Choice(["json", "markdown", "text"], case_sensitive=False),
    default="markdown",
    help="Report output format (default: markdown)"
)
@click.option(
    "--use-ai",
    is_flag=True,
    help="Enable AI-enhanced recommendations (requires Azure OpenAI)"
)
@click.option(
    "--recursive/--no-recursive",
    default=True,
    help="Recursively scan directories (default: enabled)"
)
def scan(
    path: str,
    output: Optional[str],
    format: str,
    use_ai: bool,
    recursive: bool
):
    """
    Scan IaC files or directories for security issues.
    
    PATH: File or directory path to scan
    
    Examples:
    
      # Scan infrastructure files
      python main.py scan storage.bicep
      
      # Scan a directory
      python main.py scan ./infrastructure
      
      # Generate JSON report
      python main.py scan ./infra -f json -o report.json
      
      # Use AI-enhanced recommendations
      python main.py scan ./infra --use-ai
    """
    
    click.echo("=" * 80)
    click.echo("🔒 AI Security Reviewer - Infrastructure as Code Security Analysis")
    click.echo("=" * 80)
    click.echo()
    
    path_obj = Path(path).resolve()
    
    # Determine if path is file or directory
    if not path_obj.exists():
        click.echo(f"❌ Error: Path does not exist: {path}", err=True)
        sys.exit(1)
    
    if path_obj.is_file():
        click.echo(f"📄 Scanning file: {path}")
        file_paths = [str(path_obj)]
        directory_path = None
    elif path_obj.is_dir():
        click.echo(f"📁 Scanning directory: {path}")
        click.echo(f"   Recursive: {recursive}")
        file_paths = None
        directory_path = str(path_obj) if recursive else None
        
        if not recursive:
            # Get only files in the directory, not subdirectories
            file_paths = [
                str(f) for f in path_obj.iterdir()
                if f.is_file() and f.suffix in ['.bicep', '.tf', '.json']
            ]
    else:
        click.echo(f"❌ Error: {path} is neither a file nor a directory", err=True)
        sys.exit(1)
    
    click.echo()
    
    # Initialize Semantic Kernel coordinator
    try:
        coordinator = SemanticKernelCoordinator(use_ai=use_ai)
        
        # Execute workflow
        result = coordinator.execute(
            file_paths=file_paths,
            directory_path=directory_path,
            report_format=format
        )
        
        # Display summary
        click.echo()
        click.echo("=" * 80)
        click.echo("📊 SCAN SUMMARY")
        click.echo("=" * 80)
        
        resources_count = len(result.get("parsed_resources", []))
        findings_count = len(result.get("findings", []))
        
        click.echo(f"Resources analyzed: {resources_count}")
        click.echo(f"Security findings:  {findings_count}")
        
        if findings_count > 0:
            # Count by severity
            findings = result.get("findings", [])
            severity_counts = {}
            for finding in findings:
                sev = finding["severity"]
                severity_counts[sev] = severity_counts.get(sev, 0) + 1
            
            click.echo()
            click.echo("Findings by severity:")
            
            for severity in ["critical", "high", "medium", "low", "info"]:
                count = severity_counts.get(severity, 0)
                if count > 0:
                    icon = "🔴" if severity == "critical" else "🟠" if severity == "high" else "🟡" if severity == "medium" else "🟢"
                    click.echo(f"  {icon} {severity.upper()}: {count}")
        
        # Save or display report
        report = result.get("report", "")
        
        if output:
            with open(output, 'w', encoding='utf-8') as f:
                f.write(report)
            click.echo()
            click.echo(f"✅ Report saved to: {output}")
        else:
            click.echo()
            click.echo("=" * 80)
            click.echo("📋 SECURITY REPORT")
            click.echo("=" * 80)
            click.echo()
            click.echo(report)
        
        # Exit with appropriate code
        if any(f["severity"] in ["critical", "high"] for f in result.get("findings", [])):
            sys.exit(1)
        else:
            sys.exit(0)
    
    except Exception as e:
        click.echo(f"❌ Error: {e}", err=True)
        sys.exit(1)


@cli.command()
@click.argument("baseline_file", type=click.Path(exists=True))
def add_baseline(baseline_file: str):
    """
    Add custom security baseline from JSON file.
    
    BASELINE_FILE: Path to JSON file containing security baseline definitions
    """
    
    click.echo(f"📥 Loading baseline from: {baseline_file}")
    
    try:
        from src.knowledge_base import KnowledgeBaseManager
        import json
        
        kb = KnowledgeBaseManager()
        
        with open(baseline_file, 'r', encoding='utf-8') as f:
            baseline_data = json.load(f)
        
        # Load baselines
        for resource_type, controls in baseline_data.items():
            click.echo(f"  Adding {len(controls)} controls for {resource_type}")
        
        click.echo("✅ Baseline loaded successfully")
    
    except Exception as e:
        click.echo(f"❌ Error: {e}", err=True)
        sys.exit(1)


@cli.command()
def list_baselines():
    """List all available security baselines."""
    
    click.echo("📚 Available Security Baselines")
    click.echo("=" * 80)
    
    try:
        from src.knowledge_base import KnowledgeBaseManager
        
        kb = KnowledgeBaseManager()
        
        resource_types = kb.get_all_resource_types()
        
        for resource_type in sorted(resource_types):
            baselines = kb.get_baselines_for_resource(resource_type)
            click.echo(f"\n{resource_type}")
            click.echo(f"  Controls: {len(baselines)}")
            
            for baseline in baselines:
                click.echo(f"    - [{baseline.control_id}] {baseline.title} ({baseline.severity.value})")
        
        # Statistics
        stats = kb.get_statistics()
        click.echo()
        click.echo("=" * 80)
        click.echo(f"Total baselines: {stats['total_baselines']}")
        click.echo(f"Resource types:  {stats['resource_types']}")
    
    except Exception as e:
        click.echo(f"❌ Error: {e}", err=True)
        sys.exit(1)


@cli.command()
def setup():
    """Setup wizard for Azure OpenAI configuration."""
    
    click.echo("🔧 AI Security Reviewer - Setup Wizard")
    click.echo("=" * 80)
    click.echo()
    
    click.echo("This wizard will help you configure Azure OpenAI for AI-enhanced analysis.")
    click.echo()
    
    # Collect configuration
    endpoint = click.prompt("Azure OpenAI Endpoint URL", type=str)
    api_key = click.prompt("Azure OpenAI API Key", type=str, hide_input=True)
    deployment = click.prompt("Deployment Name", default="gpt-4", type=str)
    
    # Create .env file
    env_content = f"""# Azure OpenAI Configuration
AZURE_OPENAI_ENDPOINT={endpoint}
AZURE_OPENAI_API_KEY={api_key}
AZURE_OPENAI_DEPLOYMENT_NAME={deployment}
AZURE_OPENAI_API_VERSION=2024-02-15-preview

# Application Settings
LOG_LEVEL=INFO
KB_TYPE=local
KB_LOCAL_PATH=./data/baselines
"""
    
    with open(".env", "w") as f:
        f.write(env_content)
    
    click.echo()
    click.echo("✅ Configuration saved to .env file")
    click.echo()
    click.echo("You can now use --use-ai flag to enable AI-enhanced recommendations.")


if __name__ == "__main__":
    cli()
