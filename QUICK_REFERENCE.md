# Quick Reference Card

## Installation
```bash
cd Agent
python -m venv ../.venv
../.venv/Scripts/activate
pip install -r requirements_python.txt
```

## Common Commands

### Scan Infrastructure
```bash
# Scan directory recursively
python main.py scan "/path/to/infrastructure" -f markdown -o report.md

# Scan single file
python main.py scan "./main.tf" -f json -o findings.json

# Scan without recursion
python main.py scan "./directory" --no-recursive

# Console output only
python main.py scan "./infrastructure" -f console
```

### List Security Controls
```bash
# Show all available security baselines
python main.py list-baselines

# Filter by resource type
python main.py list-baselines | grep "Storage"
```

### Output Formats
- `markdown` - Detailed markdown report with links
- `json` - Machine-readable JSON format
- `console` - Terminal output with colors

## Test Scenarios

### Development Environment (Insecure)
```bash
python main.py scan "../Infrastructure Deployment/dev" -f markdown -o dev-report.md
# Expected: 8 issues (1 critical, 5 high, 2 medium)
```

### Production Environment (Secure)
```bash
python main.py scan "../Infrastructure Deployment/production" -f markdown -o prod-report.md
# Expected: 7 issues (0 critical, 4 high, 3 medium)
```

### AVM Module Analysis
```bash
python main.py scan "../AVM Modules/terraform-azurerm-avm-res-storage-storageaccount-main" -f markdown -o avm-report.md
# Expected: Module baseline validation
```

## File Paths

### Relative Paths (from Agent directory)
```bash
../Infrastructure Deployment/dev
../AVM Modules/terraform-azurerm-avm-res-keyvault-vault-main
```

### Absolute Paths
```bash
C:/Users/.../capstone_security_reviewer/Infrastructure Deployment/production
```

## Exit Codes
- `0` - Success
- `1` - Error or findings detected

## Environment Variables (Optional)
```env
AZURE_OPENAI_ENDPOINT=https://your-endpoint.openai.azure.com/
AZURE_OPENAI_API_KEY=your-api-key
LOG_LEVEL=INFO
SEVERITY_THRESHOLD=medium
```

## Troubleshooting

### Import Errors
```bash
pip install --upgrade -r requirements_python.txt
```

### Module Not Found
```bash
# Ensure you're in the Agent directory
cd Agent
python main.py scan ...
```

### Path Not Found
```bash
# Use absolute paths or check relative path from Agent directory
python main.py scan "$(pwd)/../Infrastructure Deployment/dev"
```

## Quick Tests

### Verify Installation
```bash
python -c "from src.agents import SemanticKernelCoordinator; print('OK')"
```

### Test Parser
```bash
python -c "from src.parsers import parse_iac_file; print(f'Parsed: {len(parse_iac_file(\"../Infrastructure Deployment/dev/main.tf\"))} resources')"
```

### Check Baselines
```bash
python -c "from src.knowledge_base import kb_manager; print(f'Controls: {len(kb_manager.get_all_controls())}')"
```

## Report Examples

### Markdown Report Structure
```markdown
# Security Assessment Report
## Summary
- Total Findings: 8
- Critical: 1
- High: 5
...

## CRITICAL Severity Findings
### Disk Encryption
**Resource:** dev_vm
**Remediation:** Enable Azure Disk Encryption
...
```

### JSON Report Structure
```json
{
  "summary": {
    "total_findings": 8,
    "critical": 1,
    "high": 5
  },
  "findings": [
    {
      "id": "F-0001",
      "severity": "high",
      "resource": "dev_storage",
      "control_id": "STORAGE-001"
    }
  ]
}
```

## Performance

| Environment | Resources | Findings | Time |
|-------------|-----------|----------|------|
| Dev | 3 | 8 | ~2s |
| Production | 3 | 7 | ~2s |
| AVM Module | 179 | 8 | ~5s |

## Security Controls Checked

### Storage (5 controls)
- HTTPS enforcement
- TLS version
- Public access
- Blob encryption
- Infrastructure encryption

### Key Vault (3 controls)
- Soft delete
- Purge protection
- RBAC authentication

### Virtual Machines (2 controls)
- Disk encryption
- Managed identity

### SQL (3 controls)
- TLS version
- Public access
- Transparent encryption

### NSG (2 controls)
- Inbound rules
- SSH/RDP restrictions

---

**Need Help?** See [README.md](README.md) for full documentation
