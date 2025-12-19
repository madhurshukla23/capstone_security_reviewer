# Semantic Kernel Implementation Guide

## Overview

The AI Security Reviewer now supports **Semantic Kernel** as the primary agent orchestration framework. Semantic Kernel provides a lightweight, extensible framework for building AI-powered applications with plugins and connectors.

## Architecture

### Semantic Kernel Components

1. **SemanticKernelCoordinator** (`sk_coordinator.py`)
   - Main orchestrator using Semantic Kernel
   - Manages workflow execution
   - Integrates Azure OpenAI for AI-enhanced recommendations
   - Coordinates plugins and services

2. **Plugins** (`sk_plugins.py`)
   - `IaCParserPlugin`: Parse Bicep and Terraform files
   - `SecurityAnalysisPlugin`: Analyze Azure resource security
   - `RecommendationPlugin`: Generate remediation steps
   - `CompliancePlugin`: Check compliance requirements

### Workflow

```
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
```

## Usage

### Basic Scan with Semantic Kernel (Default)

```bash
python main.py scan ./infrastructure
```

### Explicit Semantic Kernel Usage

```bash
python main.py scan ./infrastructure --engine semantic-kernel
```

or shorter:

```bash
python main.py scan ./infrastructure --engine sk
```

### With AI Enhancements

```bash
python main.py scan ./infrastructure --use-ai --engine sk
```

### Compare: Langgraph vs Semantic Kernel

```bash
# Use Langgraph
python main.py scan ./infra --engine langgraph

# Use Semantic Kernel (default)
python main.py scan ./infra --engine semantic-kernel
```

## Configuration

Semantic Kernel uses the same environment variables as Langgraph:

```env
# Azure OpenAI (optional but recommended for AI features)
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_API_KEY=your-api-key
AZURE_OPENAI_DEPLOYMENT_NAME=gpt-4
AZURE_OPENAI_API_VERSION=2024-02-15-preview
```

## Plugin Development

### Creating a Custom Plugin

```python
from typing import Annotated
from semantic_kernel.functions import kernel_function

class CustomSecurityPlugin:
    """Custom security plugin."""
    
    @kernel_function(
        name="check_custom_rule",
        description="Check a custom security rule"
    )
    def check_custom_rule(
        self,
        resource_config: Annotated[str, "Resource configuration JSON"]
    ) -> Annotated[str, "Check result"]:
        """Check custom rule."""
        # Your logic here
        return "Rule check complete"
```

### Registering Plugin

```python
from semantic_kernel import Kernel
from my_plugins import CustomSecurityPlugin

kernel = Kernel()
kernel.add_plugin(
    plugin=CustomSecurityPlugin(),
    plugin_name="CustomSecurity"
)
```

## Key Features

### 1. Plugin-Based Architecture

Semantic Kernel uses a **plugin-based architecture** where each capability is a plugin:

- **IaC Parser Plugin**: Parses infrastructure code
- **Security Analysis Plugin**: Runs security checks
- **Recommendation Plugin**: Generates remediation steps
- **Compliance Plugin**: Validates compliance requirements

### 2. Native Azure OpenAI Integration

```python
from semantic_kernel.connectors.ai.open_ai import AzureChatCompletion

# Add Azure OpenAI service
kernel.add_service(
    AzureChatCompletion(
        service_id="default",
        deployment_name="gpt-4",
        endpoint="https://your-resource.openai.azure.com/",
        api_key="your-api-key",
    )
)
```

### 3. Function Decorators

Clean, declarative function definitions:

```python
@kernel_function(
    name="analyze_security",
    description="Analyze resources against security baselines"
)
def analyze_security(resource_count: int) -> str:
    return f"Analyzed {resource_count} resources"
```

### 4. Type Annotations

Strong typing with `Annotated`:

```python
def parse_bicep(
    self,
    file_content: Annotated[str, "The content of the Bicep file"]
) -> Annotated[str, "Summary of parsed resources"]:
    pass
```

## Semantic Kernel vs Langgraph

| Feature | Semantic Kernel | Langgraph |
|---------|----------------|-----------|
| **Architecture** | Plugin-based | Graph-based state machine |
| **Azure Integration** | Native connectors | Custom implementation |
| **Learning Curve** | Simple, decorator-based | More complex, graph concepts |
| **Flexibility** | High (modular plugins) | High (custom graph flows) |
| **AI Integration** | Built-in | Custom |
| **Use Case** | Plugin-style workflows | Complex state transitions |

## Best Practices

### 1. Use Semantic Kernel When:
- You want clean, plugin-based architecture
- You need native Azure OpenAI integration
- You prefer declarative function definitions
- Your workflow is plugin/service-oriented

### 2. Use Langgraph When:
- You need complex state management
- You want fine-grained control over workflow
- Your process has many conditional branches
- You need advanced graph visualization

### 3. Plugin Organization
```
src/agents/
  ├── sk_coordinator.py      # Main coordinator
  ├── sk_plugins.py           # Core plugins
  └── sk_plugins/             # Optional: plugin directory
      ├── parser_plugin.py
      ├── security_plugin.py
      └── custom_plugin.py
```

### 4. Error Handling

```python
try:
    result = await kernel.invoke_prompt(
        function_name="get_recommendations",
        prompt=prompt
    )
except Exception as e:
    print(f"Plugin error: {e}")
    # Fallback logic
```

## Advanced Usage

### Chaining Plugins

```python
# Execute plugins in sequence
parse_result = await kernel.invoke(
    function_name="parse_files",
    plugin_name="IaCParser",
    arguments=KernelArguments(file_paths="storage.bicep")
)

analysis_result = await kernel.invoke(
    function_name="analyze_security",
    plugin_name="SecurityAnalyzer",
    arguments=KernelArguments(resource_count=parse_result)
)
```

### Custom Prompts

```python
prompt = """Analyze this security configuration:
{{$resource_config}}

Provide recommendations."""

result = await kernel.invoke_prompt(
    function_name="analyze",
    prompt=prompt,
    arguments=KernelArguments(resource_config=config)
)
```

## Troubleshooting

### Issue: AI Features Not Working

**Solution**: Verify Azure OpenAI configuration:

```bash
# Check .env file
cat .env | grep AZURE_OPENAI

# Test with --use-ai flag
python main.py scan ./infra --use-ai --engine sk
```

### Issue: Plugin Not Found

**Solution**: Ensure plugin is registered:

```python
# Check registered plugins
print(kernel.plugins)

# Re-register if needed
kernel.add_plugin(plugin=MyPlugin(), plugin_name="MyPlugin")
```

### Issue: Import Errors

**Solution**: Install Semantic Kernel:

```bash
pip install semantic-kernel>=1.0.0
```

## Migration from Langgraph

If you're currently using Langgraph and want to switch:

```bash
# Old (Langgraph)
python main.py scan ./infra

# New (Semantic Kernel)
python main.py scan ./infra --engine semantic-kernel
```

Both engines produce the same output format, so reports are compatible.

## Resources

- [Semantic Kernel Documentation](https://learn.microsoft.com/en-us/semantic-kernel/)
- [Azure OpenAI Service](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Plugin Development Guide](https://learn.microsoft.com/en-us/semantic-kernel/agents-plugins/plugins/)

## Summary

Semantic Kernel is now the **default orchestration engine** for the AI Security Reviewer. It provides:

✅ Clean plugin architecture  
✅ Native Azure integration  
✅ Simple function decorators  
✅ Strong typing support  
✅ Extensible design  

Both Semantic Kernel and Langgraph remain available - choose based on your needs!
