# Setup Guide - AI Security Reviewer

This guide will walk you through setting up the complete solution with Azure resources and running your first security scan.

## 🎯 Prerequisites

### Required
- Python 3.10 or higher
- pip (Python package manager)
- Git

### Optional (for AI-Enhanced Features)
- Azure Subscription
- Azure OpenAI Service access

## 📦 Step 1: Install Python Dependencies

```bash
# Navigate to project directory
cd capstone_security_reviewer

# Install dependencies
pip install -r requirements_python.txt
```

### Verify Installation

```bash
python --version  # Should be 3.10+
python -c "import langgraph; print('Langgraph installed')"
```

## ☁️ Step 2: Set Up Azure Resources (Optional)

### 2.1 Create Azure OpenAI Resource

1. **Go to Azure Portal** (portal.azure.com)
2. **Create Azure OpenAI resource:**
   - Search for "Azure OpenAI"
   - Click "Create"
   - Select subscription and resource group
   - Choose region (e.g., East US)
   - Select pricing tier

3. **Deploy a Model:**
   - Navigate to your Azure OpenAI resource
   - Go to "Model deployments"
   - Click "Create new deployment"
   - Select model: **gpt-4** or **gpt-35-turbo**
   - Name deployment: `gpt-4`

4. **Get Credentials:**
   - Go to "Keys and Endpoint"
   - Copy:
     - Endpoint URL
     - Key 1

### 2.2 Create Azure AI Search (Optional)

For advanced knowledge base features:

```bash
# Using Azure CLI
az search service create \
  --name "security-baselines-search" \
  --resource-group "your-rg" \
  --sku Basic \
  --location "eastus"
```

## ⚙️ Step 3: Configure the Application

### Option A: Use Setup Wizard (Recommended)

```bash
python main.py setup
```

Follow the prompts to enter:
- Azure OpenAI Endpoint
- API Key
- Deployment Name

### Option B: Manual Configuration

1. **Copy the template:**
```bash
copy .env.template .env
```

2. **Edit .env file:**
```env
# Azure OpenAI Configuration
AZURE_OPENAI_ENDPOINT=https://your-resource-name.openai.azure.com/
AZURE_OPENAI_API_KEY=your-api-key-here
AZURE_OPENAI_DEPLOYMENT_NAME=gpt-4
AZURE_OPENAI_API_VERSION=2024-02-15-preview

# Application Settings
LOG_LEVEL=INFO
KB_TYPE=local
KB_LOCAL_PATH=./data/baselines
```

## 🧪 Step 4: Test the Installation

### 4.1 List Available Baselines

```bash
python main.py list-baselines
```

Expected output:
```
📚 Available Security Baselines
================================================================================

Microsoft.Storage/storageAccounts
  Controls: 4
    - [STORAGE-001] Secure Transfer Required (high)
    - [STORAGE-002] Minimum TLS Version (medium)
    ...
```

### 4.2 Run First Security Scan

```bash
python main.py scan data/sample_iac/insecure_sample.bicep
```

Expected output:
```
================================================================================
AI Security Reviewer - Infrastructure as Code Security Analysis
================================================================================

📄 Scanning file: data/sample_iac/insecure_sample.bicep

[ParserAgent] Starting IaC file parsing...
[ParserAgent] Parsed 4 resources
[SecurityAnalystAgent] Starting security analysis...
[SecurityAnalystAgent] Analysis complete
[SecurityAnalystAgent] Total findings: 8
  critical: 2
  high: 3
  medium: 2
  low: 1

================================================================================
📊 SCAN SUMMARY
================================================================================
Resources analyzed: 4
Security findings:  8
```

## 🎨 Step 5: Generate Different Report Formats

### Markdown Report
```bash
python main.py scan data/sample_iac/insecure_sample.bicep -f markdown -o report.md
```

### JSON Report
```bash
python main.py scan data/sample_iac/insecure_sample.bicep -f json -o report.json
```

### Plain Text Report
```bash
python main.py scan data/sample_iac/insecure_sample.bicep -f text -o report.txt
```

## 🤖 Step 6: Enable AI-Enhanced Recommendations

If you configured Azure OpenAI:

```bash
python main.py scan data/sample_iac/insecure_sample.bicep --use-ai
```

This will use GPT-4 to provide:
- Detailed security analysis
- Context-aware recommendations
- Code fix suggestions

## 📁 Step 7: Scan Your Own Infrastructure

### Scan a Directory

```bash
python main.py scan ./your-infrastructure-folder -o security-report.md
```

### Scan Specific Files

```bash
python main.py scan ./bicep/storage.bicep ./bicep/network.bicep
```

## 🔍 Understanding the Output

### Security Findings Include:

1. **Finding ID**: Unique identifier (e.g., F-0001)
2. **Control ID**: Security control reference (e.g., STORAGE-001)
3. **Severity**: critical, high, medium, low, info
4. **Resource Details**: Name, type, location in code
5. **Current vs Expected**: What's wrong and what it should be
6. **Remediation**: Step-by-step fix instructions
7. **References**: Links to Microsoft documentation

### Exit Codes

- `0`: No critical/high findings
- `1`: Critical or high severity findings detected

Use in CI/CD:
```bash
python main.py scan ./infra || echo "Security issues found!"
```

## 🐛 Troubleshooting

### Issue: "Module not found"

```bash
pip install -r requirements_python.txt --upgrade
```

### Issue: "Azure OpenAI authentication failed"

Check:
1. Endpoint URL is correct (include `https://`)
2. API key is valid
3. Model deployment exists and is named correctly

### Issue: "No baselines found"

The knowledge base is embedded in the code. If you see this for standard Azure resources, please report an issue.

### Issue: "Parser error"

Ensure your IaC files are syntactically correct:
```bash
# For Bicep
az bicep build --file your-file.bicep

# For Terraform
terraform validate
```

## 📊 Next Steps

1. **Integrate with CI/CD:**
   ```yaml
   # Azure DevOps example
   - task: PythonScript@0
     inputs:
       scriptPath: 'main.py'
       arguments: 'scan ./infrastructure -f json -o scan-results.json'
   ```

2. **Add Custom Baselines:**
   Create a JSON file with your organization's security policies

3. **Automate Reports:**
   Generate reports on schedule or trigger events

4. **Integrate with Azure DevOps/GitHub Actions:**
   Fail builds on critical findings

## 🎓 Learning Resources

- [Microsoft Cloud Security Benchmark](https://learn.microsoft.com/security/benchmark/azure/)
- [Azure Well-Architected Framework - Security](https://learn.microsoft.com/azure/well-architected/security/)
- [Infrastructure as Code Best Practices](https://learn.microsoft.com/azure/architecture/framework/devops/iac)

## 🆘 Support

If you encounter issues:
1. Check this guide
2. Review sample files in `data/sample_iac/`
3. Check logs (set `LOG_LEVEL=DEBUG` in .env)
4. Open an issue on GitHub

---

✅ **You're all set!** Start scanning your infrastructure code for security issues.
