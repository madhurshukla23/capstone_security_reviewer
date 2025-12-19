# Azure Infrastructure Security Reviewer

Automated security scanning and compliance validation for Azure Infrastructure as Code (IaC) using Microsoft Semantic Kernel.

## 🎯 Project Overview

This repository contains:
- **Agent**: Security reviewer tool powered by Semantic Kernel
- **AVM Modules**: 14 Azure Verified Modules (Terraform)
- **Infrastructure Deployment**: Sample infrastructure code for testing

The Agent scans IaC files (Bicep, Terraform, ARM templates) against Azure security baselines and generates detailed security reports with remediation guidance.

---

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- Git
- (Optional) Azure OpenAI for AI-enhanced recommendations

### Installation

```bash
# Clone the repository
git clone <repository-url>
cd capstone_security_reviewer

# Set up Python virtual environment
cd Agent
python -m venv ../.venv
../.venv/Scripts/activate  # Windows
# source ../.venv/bin/activate  # Linux/Mac

# Install dependencies
pip install -r requirements_python.txt
```

### Run Your First Scan

```bash
# Scan development environment (intentionally insecure)
python main.py scan "../Infrastructure Deployment/dev" -f markdown -o dev-report.md

# Scan production environment (secure configuration)
python main.py scan "../Infrastructure Deployment/production" -f markdown -o prod-report.md

# Scan an AVM module
python main.py scan "../AVM Modules/terraform-azurerm-avm-res-storage-storageaccount-main" -f markdown -o avm-report.md
```

---

## 📁 Repository Structure

```
capstone_security_reviewer/
│
├── Agent/                                  # Security Reviewer Tool
│   ├── main.py                             # CLI entry point
│   ├── requirements_python.txt             # Python dependencies
│   ├── src/
│   │   ├── agents/
│   │   │   ├── sk_coordinator.py           # Semantic Kernel orchestrator
│   │   │   └── sk_plugins.py               # SK plugins
│   │   ├── parsers/
│   │   │   ├── bicep_parser.py             # Bicep file parser
│   │   │   ├── terraform_parser.py         # Terraform/HCL2 parser
│   │   │   └── arm_parser.py               # ARM template parser
│   │   ├── knowledge_base/
│   │   │   └── baselines.py                # Security control definitions
│   │   ├── comparison/
│   │   │   ├── comparator.py               # Security analysis engine
│   │   │   └── report_generator.py         # Report formatter
│   │   └── graph/
│   │       └── resource_graph.py           # Resource dependency graph
│   ├── config/
│   │   └── settings.py                     # Configuration management
│   └── docs/                               # Documentation
│
├── AVM Modules/                            # Azure Verified Modules (14 modules)
│   ├── terraform-azurerm-avm-res-storage-storageaccount-main/
│   ├── terraform-azurerm-avm-res-keyvault-vault-main/
│   ├── terraform-azurerm-avm-res-compute-virtualmachine/
│   ├── terraform-azurerm-avm-res-sql-server-main/
│   └── ... (10 more modules)
│
└── Infrastructure Deployment/              # Sample Infrastructure Code
    ├── dev/
    │   └── main.tf                         # Development environment (insecure)
    └── production/
        └── main.tf                         # Production environment (secure)
```

---

## 🔍 Features

### Core Capabilities

✅ **Multi-Format IaC Parsing**
- Bicep (.bicep)
- Terraform (.tf) - including `module` blocks
- ARM Templates (.json)

✅ **Security Baseline Validation**
- 12+ security controls for Storage, Key Vault, Virtual Machines, SQL, NSGs
- Property-level validation
- Severity classification (Critical, High, Medium, Low, Info)

✅ **Comprehensive Reporting**
- Markdown, JSON, and Console output formats
- File path and line number references
- Remediation guidance with documentation links

✅ **Semantic Kernel Orchestration**
- 4-phase workflow: Parse → Analyze → Recommend → Report
- Extensible plugin architecture
- Optional AI-enhanced recommendations

✅ **AVM Module Support**
- Parses Terraform module references
- Infers resource types from module sources
- Validates module configurations

---

## 🛡️ Security Controls

### Storage Accounts
- ✅ HTTPS-only traffic enforcement
- ✅ Minimum TLS version (1.2+)
- ✅ Public network access restrictions
- ✅ Blob encryption at rest

### Key Vaults
- ✅ Soft delete enabled
- ✅ Purge protection enabled
- ✅ RBAC authentication

### Virtual Machines
- ✅ Disk encryption enabled
- ✅ Managed identity configured
- ✅ NSG restrictions

### SQL Servers
- ✅ Minimum TLS version
- ✅ Public network access disabled
- ✅ Transparent Data Encryption (TDE)

### Network Security Groups
- ✅ No unrestricted inbound rules
- ✅ SSH/RDP access restrictions

---

## 📊 Usage Examples

### Example 1: Basic Scan

```bash
python main.py scan /path/to/infrastructure -f markdown -o security-report.md
```

**Output:**
```
🔒 AI Security Reviewer
📁 Scanning directory: /path/to/infrastructure
   Recursive: True

✓ Parsed 5 resources
✓ Found 3 security issues

📊 SCAN SUMMARY
Resources analyzed: 5
Security findings: 3

Findings by severity:
  🟠 HIGH: 2
  🟡 MEDIUM: 1

✅ Report saved to: security-report.md
```

### Example 2: Scan Single File

```bash
python main.py scan ./main.tf -f json -o findings.json
```

### Example 3: Non-Recursive Scan

```bash
python main.py scan /path/to/directory --no-recursive -f console
```

### Example 4: List Available Baselines

```bash
python main.py list-baselines
```

**Output:**
```
Available security baselines:
  • STORAGE-001: Secure Transfer Required
  • STORAGE-002: Minimum TLS Version
  • KV-001: Soft Delete Enabled
  • VM-001: Disk Encryption
  ...
```

---

## 🧪 Testing

### End-to-End Test Results

**Test Date:** December 19, 2025  
**Status:** ✅ **PASSED**

#### Development Environment Scan
- **Resources:** 3 (Storage, Key Vault, VM)
- **Findings:** 8 issues
  - 🔴 1 Critical
  - 🟠 5 High
  - 🟡 2 Medium

#### Production Environment Scan
- **Resources:** 3 (Storage, Key Vault, SQL)
- **Findings:** 7 issues
  - 🟠 4 High
  - 🟡 3 Medium

#### AVM Storage Module Scan
- **Resources:** 179 (all module resources)
- **Findings:** 8 issues
- **Validation:** Module structure analyzed

See [INTEGRATION_TEST_RESULTS.md](INTEGRATION_TEST_RESULTS.md) for detailed test report.

---

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the `Agent` directory (optional):

```env
# Azure OpenAI (optional - for AI-enhanced recommendations)
AZURE_OPENAI_ENDPOINT=https://your-endpoint.openai.azure.com/
AZURE_OPENAI_API_KEY=your-api-key
AZURE_OPENAI_DEPLOYMENT_NAME=gpt-4
AZURE_OPENAI_API_VERSION=2024-02-15-preview

# Application Settings
LOG_LEVEL=INFO
SEVERITY_THRESHOLD=medium
```

**Note:** Azure OpenAI is optional. The tool works with baseline security checks without AI enhancement.

---

## 🏗️ Architecture

### Workflow Pipeline

```
┌─────────────┐
│  IaC Files  │
│ (.tf, .bicep)│
└──────┬──────┘
       │
       ▼
┌──────────────────┐
│  Semantic Kernel │
│   Coordinator    │
└──────┬───────────┘
       │
       ├──► Phase 1: Parse
       │    ├─ Bicep Parser
       │    ├─ Terraform Parser
       │    └─ ARM Parser
       │
       ├──► Phase 2: Analyze
       │    ├─ Security Baseline Comparator
       │    └─ Property Validation
       │
       ├──► Phase 3: Recommend
       │    └─ AI-Enhanced Suggestions (optional)
       │
       └──► Phase 4: Report
            ├─ Markdown Generator
            ├─ JSON Generator
            └─ Console Output
```

### Key Components

1. **Semantic Kernel Coordinator** (`sk_coordinator.py`)
   - Orchestrates 4-phase workflow
   - Manages plugin execution
   - Handles error recovery

2. **Parsers** (`parsers/`)
   - Extract resource definitions from IaC files
   - Normalize to common `ResourceDefinition` format
   - Support for modules and nested resources

3. **Knowledge Base** (`knowledge_base/`)
   - Security control definitions
   - Baseline configurations
   - Compliance mappings

4. **Comparator** (`comparison/comparator.py`)
   - Validates resources against baselines
   - Property-level analysis
   - Severity classification

5. **Report Generator** (`comparison/report_generator.py`)
   - Multi-format output (Markdown, JSON, Console)
   - Finding aggregation
   - Remediation guidance

---

## 🔌 Extending the Tool

### Add a New Security Control

Edit `Agent/src/knowledge_base/baselines.py`:

```python
SecurityControl(
    id="CUSTOM-001",
    name="Custom Security Control",
    description="Description of the control",
    resource_type="Microsoft.YourService/resourceType",
    severity="high",
    property_path="properties.securitySetting",
    expected_value=True,
    remediation="How to fix this issue",
    references=["https://docs.microsoft.com/..."]
)
```

### Add a New IaC Parser

1. Create `Agent/src/parsers/your_parser.py`
2. Inherit from `BaseParser`
3. Implement `validate()` and `parse()` methods
4. Register in `Agent/src/parsers/__init__.py`

---

## 📈 CI/CD Integration

### GitHub Actions Example

```yaml
name: Infrastructure Security Scan

on:
  pull_request:
    paths:
      - 'infrastructure/**'

jobs:
  security-scan:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.10'
      
      - name: Install dependencies
        run: |
          cd Agent
          pip install -r requirements_python.txt
      
      - name: Run security scan
        run: |
          cd Agent
          python main.py scan ../infrastructure -f json -o scan-results.json
      
      - name: Upload results
        uses: actions/upload-artifact@v3
        with:
          name: security-scan-results
          path: Agent/scan-results.json
```

### Azure Pipelines Example

```yaml
trigger:
  branches:
    include:
      - main
  paths:
    include:
      - infrastructure/*

pool:
  vmImage: 'ubuntu-latest'

steps:
- task: UsePythonVersion@0
  inputs:
    versionSpec: '3.10'
  
- script: |
    cd Agent
    pip install -r requirements_python.txt
  displayName: 'Install dependencies'

- script: |
    cd Agent
    python main.py scan ../infrastructure -f markdown -o $(Build.ArtifactStagingDirectory)/security-report.md
  displayName: 'Run security scan'

- task: PublishBuildArtifacts@1
  inputs:
    pathToPublish: '$(Build.ArtifactStagingDirectory)'
    artifactName: 'security-reports'
```

---

## 📚 Documentation

- [START_HERE.md](Agent/START_HERE.md) - Detailed getting started guide
- [SEMANTIC_KERNEL_IMPLEMENTATION.md](Agent/SEMANTIC_KERNEL_IMPLEMENTATION.md) - SK architecture details
- [INTEGRATION_TEST_RESULTS.md](INTEGRATION_TEST_RESULTS.md) - Test results and validation
- [Infrastructure Deployment README](Infrastructure%20Deployment/README.md) - Test environment guide

---

## 🤝 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Add tests for new features
4. Submit a pull request

---

## 📝 License

[Specify your license here]

---

## 🙏 Acknowledgments

- **Microsoft Semantic Kernel**: Orchestration framework
- **Azure Verified Modules**: Reference module library
- **python-hcl2**: Terraform parsing
- **PyYAML**: ARM template parsing

---

## 📞 Support

For issues, questions, or feature requests:
- Open an issue on GitHub
- Contact the maintainers

---

## 🗺️ Roadmap

### Version 1.1 (Planned)
- [ ] Azure Policy integration
- [ ] Custom baseline definitions via YAML
- [ ] Resource dependency graph visualization
- [ ] HTML report format

### Version 1.2 (Planned)
- [ ] Real-time Azure resource scanning
- [ ] Drift detection (IaC vs deployed resources)
- [ ] Multi-cloud support (AWS, GCP)
- [ ] VS Code extension

---

**Built with ❤️ using Microsoft Semantic Kernel**
