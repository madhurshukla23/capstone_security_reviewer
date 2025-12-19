# Semantic Kernel vs Langgraph: Choosing Your Orchestration Engine

## Quick Comparison

| Aspect | Semantic Kernel ⭐ | Langgraph |
|--------|-------------------|-----------|
| **Default Engine** | ✅ Yes | No |
| **Architecture** | Plugin-based | State graph |
| **Code Style** | Declarative decorators | Programmatic graph building |
| **Azure Integration** | Native connectors | Custom implementation |
| **Learning Curve** | Easier | Steeper |
| **Best For** | Standard workflows | Complex state machines |
| **Extensibility** | Plugins | Custom nodes |
| **Community** | Microsoft-backed | Langchain ecosystem |

## When to Use Semantic Kernel

### ✅ Recommended For:
- **Standard security workflows** - Plugin-based architecture fits security analysis perfectly
- **Azure-native projects** - Native Azure OpenAI and Azure service integration
- **Team familiarity** - Team knows Microsoft stack (Azure, .NET, etc.)
- **Quick development** - Faster to implement with decorators
- **Modular design** - Want to add/remove capabilities as plugins
- **Production deployments** - Backed by Microsoft with enterprise support

### Example Use Cases:
```bash
# Standard security scan
python main.py scan ./infrastructure

# With AI enhancements
python main.py scan ./infrastructure --use-ai

# Custom plugin development
# Add your own security checks as plugins
```

### Code Example:
```python
@kernel_function(
    name="check_encryption",
    description="Check if encryption is enabled"
)
def check_encryption(self, config: str) -> str:
    # Simple, declarative function
    return "Encryption status checked"
```

## When to Use Langgraph

### ✅ Recommended For:
- **Complex workflows** - Multiple conditional branches
- **Custom state management** - Need fine-grained control over state transitions
- **Graph visualization** - Want to visualize complex workflows
- **Research/experimentation** - Exploring new agent patterns
- **Advanced features** - Need features like parallel execution, cycles, subgraphs

### Example Use Cases:
```bash
# Complex workflow with custom state
python main.py scan ./infrastructure --engine langgraph

# When you need complex conditionals
# When you have multiple decision points
```

### Code Example:
```python
workflow = StateGraph(AgentState)
workflow.add_node("parse", parser_agent.execute)
workflow.add_node("analyze", security_analyst.execute)
workflow.add_conditional_edges("analyze", route_function)
workflow.set_entry_point("parse")
```

## Feature Comparison

### Semantic Kernel Features

#### ✅ Pros:
- **Native Azure Integration**: Built-in Azure OpenAI connectors
- **Simple Syntax**: Decorator-based function definitions
- **Plugin Ecosystem**: Extensible with custom plugins
- **Type Safety**: Strong typing with annotations
- **Microsoft Support**: Enterprise-grade support
- **Clean Architecture**: Separation of concerns via plugins
- **Easy Testing**: Plugins are independently testable

#### ⚠️ Considerations:
- Less flexibility for complex state machines
- Newer framework (still evolving)
- Smaller community compared to Langchain

### Langgraph Features

#### ✅ Pros:
- **State Management**: Fine-grained control over state transitions
- **Graph Visualization**: Built-in visualization tools
- **Conditional Logic**: Complex branching and routing
- **Parallel Execution**: Run multiple agents in parallel
- **Mature Framework**: Part of established Langchain ecosystem
- **Research-Friendly**: Great for experimenting with new patterns

#### ⚠️ Considerations:
- Steeper learning curve
- More boilerplate code
- Custom Azure integration needed
- Complex for simple workflows

## Performance

Both engines have similar performance for typical security scanning workflows:

| Metric | Semantic Kernel | Langgraph |
|--------|----------------|-----------|
| **Startup Time** | ~1-2s | ~1-2s |
| **Scan Time** | Equivalent | Equivalent |
| **Memory Usage** | Lower | Slightly higher |
| **AI Calls** | Optimized | Optimized |

## Migration Guide

### From Langgraph to Semantic Kernel

Already using Langgraph? Easy to switch:

```bash
# Old command (still works)
python main.py scan ./infra --engine langgraph

# New command (default)
python main.py scan ./infra --engine semantic-kernel
# or simply
python main.py scan ./infra
```

### From Semantic Kernel to Langgraph

Want more control? Switch to Langgraph:

```bash
# From Semantic Kernel
python main.py scan ./infra

# To Langgraph
python main.py scan ./infra --engine langgraph
```

## Real-World Scenarios

### Scenario 1: Enterprise Security Team
**Recommendation**: **Semantic Kernel** ⭐

**Why?**
- Native Azure integration
- Easy to extend with custom plugins
- Microsoft enterprise support
- Team already familiar with Azure/Microsoft stack

```bash
python main.py scan ./production-infra --use-ai
```

### Scenario 2: Research Project
**Recommendation**: **Langgraph**

**Why?**
- Experimenting with new agent patterns
- Need complex conditional logic
- Want to visualize workflow
- Part of larger Langchain project

```bash
python main.py scan ./research-infra --engine langgraph
```

### Scenario 3: CI/CD Pipeline
**Recommendation**: **Semantic Kernel** ⭐

**Why?**
- Fast startup time
- Reliable, production-ready
- Minimal dependencies
- Clean error handling

```bash
# In CI/CD pipeline
python main.py scan ./infrastructure -f json -o report.json
```

### Scenario 4: Custom Security Framework
**Recommendation**: **Either** (based on needs)

**Semantic Kernel** if:
- Plugin-based extension model fits
- Want clean separation of concerns
- Need Azure-native features

**Langgraph** if:
- Need complex state transitions
- Want fine-grained workflow control
- Have conditional branching requirements

## Our Recommendation

### 🎯 Default Choice: Semantic Kernel

We've made **Semantic Kernel the default** engine for this project because:

1. **Better fit for security analysis** - Plugin architecture maps naturally to security checks
2. **Azure-native** - Seamless Azure OpenAI integration
3. **Simpler code** - Decorator-based, easier to maintain
4. **Production-ready** - Microsoft enterprise support
5. **Extensible** - Easy to add custom security plugins

### When to Override

Use Langgraph when you specifically need:
- Complex state machines
- Advanced conditional routing
- Graph visualization
- Integration with existing Langchain projects

## Code Comparison

### Same Task, Different Engines

#### Semantic Kernel:
```python
@kernel_function(name="analyze_storage")
def analyze_storage(self, config: str) -> str:
    # Check security settings
    issues = check_https(config)
    return f"Found {len(issues)} issues"
```

#### Langgraph:
```python
def analyze_storage(state: AgentState) -> AgentState:
    # Check security settings
    issues = check_https(state["config"])
    state["findings"].extend(issues)
    return state
```

Both work, but Semantic Kernel is more concise.

## Getting Started

### Try Both Engines

```bash
# Run with Semantic Kernel (default)
python main.py scan ./sample --use-ai

# Run with Langgraph
python main.py scan ./sample --use-ai --engine langgraph

# Compare results
diff report-sk.json report-lg.json
```

### See What Works for Your Team

Both engines produce identical results, so you can:
1. Start with Semantic Kernel (default)
2. Try Langgraph if you need more control
3. Switch between engines anytime with `--engine` flag

## Summary

| Question | Answer |
|----------|--------|
| **Which is default?** | Semantic Kernel |
| **Which is faster?** | Both equivalent |
| **Which is easier?** | Semantic Kernel |
| **Which is more flexible?** | Langgraph |
| **Which for production?** | Semantic Kernel |
| **Which for research?** | Langgraph |
| **Can I use both?** | Yes! Use `--engine` flag |

## Learn More

- [Semantic Kernel Guide](SEMANTIC_KERNEL_GUIDE.md) - Complete Semantic Kernel documentation
- [Semantic Kernel Docs](https://learn.microsoft.com/semantic-kernel/)
- [Langgraph Docs](https://langchain-ai.github.io/langgraph/)

---

**TL;DR**: Use **Semantic Kernel** (default) for most cases. Switch to Langgraph with `--engine langgraph` if you need complex state management.
