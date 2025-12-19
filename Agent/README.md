# AI Security Reviewer

An intelligent Infrastructure as Code (IaC) security analysis tool that automatically reviews Bicep, Terraform, and ARM templates against Microsoft Cloud Security Benchmarks.

## 🎯 Overview

AI Security Reviewer is a multi-agent AI system that helps you "shift left" security in your development lifecycle by identifying security issues in your infrastructure code before deployment. It uses Azure OpenAI to provide intelligent analysis and actionable recommendations.

## ✨ Features

- **Multi-Format Support**: Analyze Bicep, Terraform (.tf), and ARM templates
- **Automated Security Analysis**: Compare resources against Microsoft Cloud Security Benchmarks
- **Semantic Kernel Framework**: Microsoft's enterprise-grade AI orchestration framework
- **AI-Enhanced Recommendations**: Optional Azure OpenAI integration for intelligent suggestions
- **Plugin Architecture**: Extensible Semantic Kernel plugins for custom security checks
- **Resource Graph Analysis**: Understands resource relationships and dependencies
- **Comprehensive Reporting**: Generate reports in JSON, Markdown, or plain text formats
- **CLI Interface**: Easy-to-use command-line interface
- **Extensible Baseline System**: Add custom security baselines

## 🏗️ Architecture

```
┌─────────────┐     ┌──────────────┐     ┌──────────────┐
│  IaC Files  │────▶│ Parser Agent │────▶│ Resource     │
│             │     │              │     │ Graph        │
└─────────────┘     └──────────────┘     └──────┬───────┘
                                                 │
                                                 ▼
┌─────────────┐     ┌──────────────┐     ┌──────────────┐
│   Report    │◀────│ Report Agent │◀────│  Security    │
│             │     │              │     │  Analyst     │
└─────────────┘     └──────────────┘     └──────┬───────┘
                                                 │
                                                 ▼
                                          ┌──────────────┐
                                          │Recommendation│
                                          │   Agent      │
                                          └──────────────┘
```

## 📋 Prerequisites

- Python 3.10 or higher
- Azure Subscription (for AI-enhanced features)
- Azure OpenAI service deployment (optional)

## 🚀 Installation

1. **Clone the repository:**
```bash
git clone <repository-url>
cd capstone_security_reviewer
```

2. **Install Python dependencies:**
```bash
pip install -r requirements_python.txt
```

3. **Set up Azure OpenAI (optional for AI-enhanced features):**
```bash
python main.py setup
```

Or manually create a `.env` file:
```env
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_API_KEY=your-api-key
AZURE_OPENAI_DEPLOYMENT_NAME=gpt-4
AZURE_OPENAI_API_VERSION=2024-02-15-preview
```

## 💻 Usage

### Scan a Single File

```bash
python main.py scan storage.bicep
```

### Scan a Directory

```bash
python main.py scan ./infrastructure
```

### Generate Report in Different Formats

```bash
# JSON format
python main.py scan ./infra -f json -o report.json

# Markdown format
python main.py scan ./infra -f markdown -o report.md

# Plain text format
python main.py scan ./infra -f text -o report.txt
```

### Use AI-Enhanced Recommendations

```bash
python main.py scan ./infrastructure --use-ai
```

### List Available Security Baselines

```bash
python main.py list-baselines
```

## 📝 Example Output

```markdown
# Security Assessment Report

**Generated:** 2025-12-16 10:30:00

## Summary

- **Total Findings:** 8
- **Critical:** 2
- **High:** 3
- **Medium:** 2
- **Low:** 1

## CRITICAL Severity Findings

### Restrict RDP Access

**Finding ID:** F-0001  
**Control ID:** NSG-001  
**Resource:** myNsg (Microsoft.Network/networkSecurityGroups)  
**File:** [insecure_sample.bicep](insecure_sample.bicep#L15)  

**Description:**  
Network Security Groups should not allow unrestricted RDP (port 3389) access from the internet.

**Current Value:** `{"name": "AllowRDP", "sourceAddressPrefix": "*"}`  
**Expected Value:** `No matching rule should exist`

**Remediation:**  
Remove or restrict RDP access rules to specific source IP addresses.

**References:**
- [https://learn.microsoft.com/azure/virtual-network/network-security-groups-overview](https://learn.microsoft.com/azure/virtual-network/network-security-groups-overview)
```

## 🏢 Supported Azure Resources

Currently includes security baselines for:

- ✅ Storage Accounts
- ✅ Virtual Machines
- ✅ Network Security Groups
- ✅ Key Vaults
- ✅ SQL Databases/Servers
- ✅ Virtual Networks
- ✅ And more...

## 🔧 Configuration

Configuration is managed through environment variables or `.env` file:

| Variable | Description | Default |
|----------|-------------|---------|
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI endpoint URL | Required for AI features |
| `AZURE_OPENAI_API_KEY` | API key | Required for AI features |
| `AZURE_OPENAI_DEPLOYMENT_NAME` | Model deployment name | gpt-4 |
| `LOG_LEVEL` | Logging level | INFO |
| `KB_TYPE` | Knowledge base type | local |
| `KB_LOCAL_PATH` | Local baseline path | ./data/baselines |

## 📊 Sample Files

Test the tool with the provided sample files:

- `data/sample_iac/insecure_sample.bicep` - Contains intentional security issues
- `data/sample_iac/secure_sample.bicep` - Follows security best practices
- `data/sample_iac/insecure_sample.tf` - Terraform with security issues

## 🧪 Development

### Project Structure

```
capstone_security_reviewer/
├── src/
│   ├── agents/          # Semantic Kernel agent system
│   │   ├── sk_coordinator.py      # Semantic Kernel coordinator
│   │   └── sk_plugins.py          # Semantic Kernel plugins
│   ├── parsers/         # IaC file parsers
│   ├── graph/           # Resource graph system
│   ├── knowledge_base/  # Security baselines
│   ├── comparison/      # Comparison engine
│   └── utils/           # Utilities
├── data/
│   ├── baselines/       # Security baseline data
│   └── sample_iac/      # Sample IaC files
├── config/              # Configuration
├── tests/               # Test suite
├── main.py              # CLI entry point
└── requirements_python.txt
```

### Running Tests

```bash
pytest tests/
```

## 📚 Documentation

- [**Semantic Kernel Guide**](SEMANTIC_KERNEL_GUIDE.md) - Comprehensive guide for Semantic Kernel usage
- [Setup Guide](SETUP.md) - Detailed setup instructions
- [Quick Start](QUICKSTART.md) - Get started quickly
- [Testing Checklist](TESTING_CHECKLIST.md) - Test your implementation
- [Microsoft Cloud Security Benchmark](https://learn.microsoft.com/security/benchmark/azure/)
- [Azure Security Best Practices](https://learn.microsoft.com/azure/security/)
- [Semantic Kernel Documentation](https://learn.microsoft.com/semantic-kernel/)

## 🤝 Contributing

Contributions are welcome! Please feel free to submit issues and pull requests.

## 📄 License

This project is licensed under the MIT License.

## 👤 Author

**Madhur Shukla**

## 🙏 Acknowledgments

- Microsoft Cloud Security Benchmarks
- Azure Security Center recommendations
- Langgraph framework
- Azure OpenAI

---

**Note:** This tool is designed for educational and assessment purposes. Always review recommendations and test changes in non-production environments before deploying to production.
