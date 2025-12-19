# 🚀 Quick Start: Semantic Kernel Edition

Get started with AI Security Reviewer using Semantic Kernel in 5 minutes!

## Step 1: Install Dependencies (1 minute)

```bash
# Clone or navigate to project
cd capstone_security_reviewer

# Install Python packages
pip install -r requirements_python.txt
```

**Key packages installed:**
- `semantic-kernel>=1.0.0` - Microsoft's AI orchestration framework
- `openai>=1.0.0` - For Azure OpenAI integration
- Other dependencies for parsing, analysis, etc.

## Step 2: Configure (Optional - 2 minutes)

### Option A: Use without AI (Quick Test)

No configuration needed! The tool works without AI:

```bash
# Scan immediately
python main.py scan ./data/sample_iac/insecure_sample.bicep
```

### Option B: Enable AI Features (Recommended)

Create `.env` file:

```env
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_API_KEY=your-api-key-here
AZURE_OPENAI_DEPLOYMENT_NAME=gpt-4
AZURE_OPENAI_API_VERSION=2024-02-15-preview
```

Or use the setup command:

```bash
python main.py setup
```

## Step 3: Run Your First Scan (1 minute)

### Basic Scan

```bash
python main.py scan ./data/sample_iac/insecure_sample.bicep
```

**Expected output:**
```
🔒 AI Security Reviewer
🤖 Using Semantic Kernel orchestration engine

[SemanticKernelCoordinator] Starting Semantic Kernel security review workflow...
================================================================================
[SemanticKernelCoordinator] Step 1: Parsing IaC files...
[SemanticKernelCoordinator] ✓ Parsed 3 resources
[SemanticKernelCoordinator] Step 2: Analyzing security...
[SemanticKernelCoordinator] ✓ Found 5 security issues
[SemanticKernelCoordinator] Step 3: Generating recommendations...
[SemanticKernelCoordinator] ✓ Skipped AI recommendations (not enabled)
[SemanticKernelCoordinator] Step 4: Generating report...
[SemanticKernelCoordinator] ✓ Report generated
================================================================================
[SemanticKernelCoordinator] Workflow completed successfully
[SemanticKernelCoordinator] Findings by severity:
[SemanticKernelCoordinator]   high: 3
[SemanticKernelCoordinator]   medium: 2
```

### With AI Recommendations

```bash
python main.py scan ./data/sample_iac/insecure_sample.bicep --use-ai
```

### Save Report

```bash
python main.py scan ./data/sample_iac/insecure_sample.bicep -o report.md
```

## Step 4: Scan Your Own Infrastructure (1 minute)

### Single File

```bash
# Bicep file
python main.py scan ./your-infrastructure/storage.bicep

# Terraform file
python main.py scan ./your-infrastructure/main.tf

# ARM template
python main.py scan ./your-infrastructure/template.json
```

### Entire Directory

```bash
python main.py scan ./your-infrastructure
```

## Understanding the Output

### Example Report (Markdown Format)

```markdown
# Security Assessment Report

**Generated:** 2025-12-16 10:30:00

## Summary

- **Total Resources Analyzed:** 3
- **Security Findings:** 5
  - 🔴 Critical: 0
  - 🟠 High: 3
  - 🟡 Medium: 2
  - 🔵 Low: 0

---

## Findings

### 🟠 HIGH - Storage Account - HTTPS Not Enforced

**Resource:** mystorageaccount (Microsoft.Storage/storageAccounts)
**Control ID:** STORAGE-001
**Location:** storage.bicep:15

**Issue:** HTTPS-only traffic is not enforced
**Current Value:** false
**Expected Value:** true

**Recommendation:**
Enable HTTPS-only traffic to ensure data in transit is encrypted.

**Remediation Steps:**
1. Update Bicep file
2. Set `supportsHttpsTrafficOnly: true`
3. Redeploy storage account
```

## Common Commands Reference

### Basic Scanning

```bash
# Scan with Semantic Kernel (default)
python main.py scan ./infrastructure

# Explicit Semantic Kernel
python main.py scan ./infrastructure --engine semantic-kernel

# Short form
python main.py scan ./infrastructure --engine sk
```

### Report Formats

```bash
# Markdown (default, human-readable)
python main.py scan ./infra -f markdown -o report.md

# JSON (for CI/CD integration)
python main.py scan ./infra -f json -o report.json

# Plain text
python main.py scan ./infra -f text -o report.txt
```

### AI Features

```bash
# Enable AI recommendations
python main.py scan ./infra --use-ai

# AI + custom output
python main.py scan ./infra --use-ai -o report.md
```

### List Security Controls

```bash
# See all available security baselines
python main.py list-baselines
```

## Semantic Kernel Advantages

### 1. Plugin Architecture

Add custom security checks easily:

```python
# Create custom plugin
@kernel_function(name="check_custom_rule")
def check_custom_rule(self, config: str) -> str:
    # Your security logic
    return "Check complete"
```

### 2. Native Azure Integration

Azure OpenAI works out-of-the-box:

```python
# Automatic Azure OpenAI connection
kernel.add_service(AzureChatCompletion(
    deployment_name="gpt-4",
    endpoint=AZURE_OPENAI_ENDPOINT,
    api_key=AZURE_OPENAI_API_KEY
))
```

### 3. Clean, Declarative Code

Simple function decorators:

```python
@kernel_function(
    name="analyze_storage",
    description="Analyze storage account security"
)
def analyze_storage(config: str) -> str:
    # Analysis logic
    pass
```

## Next Steps

### 1. Review Sample Files

```bash
# Insecure Bicep (intentional issues)
python main.py scan ./data/sample_iac/insecure_sample.bicep

# Secure Bicep (best practices)
python main.py scan ./data/sample_iac/secure_sample.bicep

# Compare results
```

### 2. Integrate into CI/CD

```yaml
# GitHub Actions example
- name: Security Scan
  run: |
    pip install -r requirements_python.txt
    python main.py scan ./infrastructure -f json -o security-report.json
    
- name: Upload Report
  uses: actions/upload-artifact@v3
  with:
    name: security-report
    path: security-report.json
```

### 3. Customize Security Baselines

Edit `src/knowledge_base/baselines.py`:

```python
# Add custom control
SecurityControl(
    control_id="CUSTOM-001",
    title="My Custom Security Check",
    description="Custom security requirement",
    severity=Severity.HIGH,
    category=Category.IDENTITY,
    check_type=CheckType.PROPERTY_CHECK,
    check_config={
        "property_path": "properties.myCustomProperty",
        "expected_value": "secure_value",
        "operator": "equals"
    }
)
```

### 4. Develop Custom Plugins

See [SEMANTIC_KERNEL_GUIDE.md](SEMANTIC_KERNEL_GUIDE.md) for:
- Creating custom plugins
- Extending security checks
- Advanced AI integration
- Plugin development best practices

## Troubleshooting

### Issue: "Module not found"

```bash
# Solution: Reinstall dependencies
pip install -r requirements_python.txt --force-reinstall
```

### Issue: AI features not working

```bash
# Check .env configuration
cat .env | grep AZURE_OPENAI

# Test without AI first
python main.py scan ./data/sample_iac/insecure_sample.bicep
```

### Issue: No findings

**Possible reasons:**
1. Infrastructure is secure ✅
2. Resource type not yet supported
3. Baseline not loaded

```bash
# Check supported resources
python main.py list-baselines
```

## Quick Win: Scan in 30 Seconds

Complete workflow start to finish:

```bash
# 1. Install (15 seconds)
pip install -r requirements_python.txt

# 2. Scan sample (10 seconds)
python main.py scan ./data/sample_iac/insecure_sample.bicep

# 3. View report (5 seconds)
cat report.md
```

## Learn More

📖 **Documentation:**
- [Semantic Kernel Guide](SEMANTIC_KERNEL_GUIDE.md) - Complete guide
- [Engine Comparison](ENGINE_COMPARISON.md) - SK vs Langgraph
- [Setup Guide](SETUP.md) - Detailed setup
- [README](README.md) - Full documentation

🔗 **External Resources:**
- [Semantic Kernel Docs](https://learn.microsoft.com/semantic-kernel/)
- [Azure OpenAI](https://learn.microsoft.com/azure/ai-services/openai/)
- [Azure Security Benchmark](https://learn.microsoft.com/security/benchmark/azure/)

## Success!

You've successfully:
✅ Installed AI Security Reviewer  
✅ Ran your first security scan with Semantic Kernel  
✅ Generated a security report  
✅ Understand basic commands  

**Ready for production?** Start scanning your real infrastructure:

```bash
python main.py scan ./production-infrastructure --use-ai -o security-report.md
```

Happy securing! 🔒🚀
