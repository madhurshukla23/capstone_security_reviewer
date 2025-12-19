# Testing & Verification Checklist

Use this checklist to verify that all components of the AI Security Reviewer are working correctly.

## ✅ Installation Verification

- [ ] Python 3.10+ installed
- [ ] All dependencies installed successfully
  ```bash
  pip install -r requirements_python.txt
  ```
- [ ] No import errors when running:
  ```bash
  python -c "from src.agents import CoordinatorAgent; print('OK')"
  ```

## ✅ Basic Functionality Tests

### 1. CLI Help
- [ ] Main help displays
  ```bash
  python main.py --help
  ```
- [ ] Scan command help displays
  ```bash
  python main.py scan --help
  ```

### 2. Baseline Listing
- [ ] List baselines command works
  ```bash
  python main.py list-baselines
  ```
- [ ] Output shows resource types (Storage, VM, NSG, KeyVault, SQL)
- [ ] Output shows control counts

### 3. Sample File Scanning

#### Test 1: Insecure Bicep File
- [ ] Scan completes without errors
  ```bash
  python main.py scan data/sample_iac/insecure_sample.bicep
  ```
- [ ] Finds 8+ security issues
- [ ] Shows CRITICAL findings for NSG rules
- [ ] Shows HIGH findings for Storage Account
- [ ] Displays severity summary (Critical, High, Medium, Low)

#### Test 2: Secure Bicep File
- [ ] Scan completes
  ```bash
  python main.py scan data/sample_iac/secure_sample.bicep
  ```
- [ ] Shows fewer or zero findings
- [ ] Resources are parsed correctly

#### Test 3: Terraform File
- [ ] Scan works on .tf file
  ```bash
  python main.py scan data/sample_iac/insecure_sample.tf
  ```
- [ ] Terraform resources mapped to Azure types
- [ ] Findings generated

## ✅ Parser Tests

### Bicep Parser
- [ ] Parses resource declarations
- [ ] Extracts resource type and name
- [ ] Captures properties
- [ ] Identifies location
- [ ] Handles nested objects

### Terraform Parser
- [ ] Parses .tf files
- [ ] Maps Terraform types to Azure types
- [ ] Extracts properties
- [ ] Handles dependencies

### ARM Parser
- [ ] Validates ARM template structure
- [ ] Parses resources array
- [ ] Handles nested resources
- [ ] Extracts parameters and variables

## ✅ Report Generation Tests

### Markdown Format
- [ ] Generate markdown report
  ```bash
  python main.py scan data/sample_iac/insecure_sample.bicep -f markdown -o test-report.md
  ```
- [ ] File created successfully
- [ ] Contains summary section
- [ ] Findings grouped by severity
- [ ] Includes remediation steps
- [ ] Has clickable references

### JSON Format
- [ ] Generate JSON report
  ```bash
  python main.py scan data/sample_iac/insecure_sample.bicep -f json -o test-report.json
  ```
- [ ] Valid JSON structure
- [ ] Contains generated_at timestamp
- [ ] Has summary object
- [ ] Findings array present
- [ ] All required fields in findings

### Text Format
- [ ] Generate text report
  ```bash
  python main.py scan data/sample_iac/insecure_sample.bicep -f text -o test-report.txt
  ```
- [ ] Readable plain text format
- [ ] Section headers visible
- [ ] Finding details complete

## ✅ Agent Workflow Tests

### Parser Agent
- [ ] Parses single file
- [ ] Parses directory
- [ ] Handles multiple file types
- [ ] Returns resource definitions
- [ ] Error handling for invalid files

### Security Analyst Agent
- [ ] Loads knowledge base
- [ ] Retrieves baselines for resource types
- [ ] Compares resources against baselines
- [ ] Generates findings
- [ ] Counts findings by severity

### Recommendation Agent
- [ ] Generates recommendations
- [ ] Prioritizes findings
- [ ] Creates remediation steps
- [ ] (Optional) AI enhancement works

### Report Agent
- [ ] Converts findings to report format
- [ ] Applies selected format (JSON/Markdown/Text)
- [ ] Includes all finding details

### Coordinator Agent
- [ ] Orchestrates full workflow
- [ ] Executes agents in correct order
- [ ] Handles state between agents
- [ ] Captures and reports errors
- [ ] Returns final state

## ✅ Knowledge Base Tests

### Baseline Manager
- [ ] Loads embedded baselines
- [ ] Retrieves baselines by resource type
- [ ] Gets baseline by control ID
- [ ] Searches baselines
- [ ] Returns statistics

### Security Controls
- [ ] Storage Account controls present (4)
- [ ] VM controls present (2)
- [ ] NSG controls present (2)
- [ ] KeyVault controls present (2)
- [ ] SQL controls present (2)

## ✅ Comparison Engine Tests

### Property Checks
- [ ] Equals operator works
- [ ] In operator (allowed values) works
- [ ] Exists check works
- [ ] Property path navigation works
- [ ] Missing property detected

### Rule Checks
- [ ] No-rule-match logic works
- [ ] NSG rule validation works
- [ ] Multiple rules evaluated

### Finding Generation
- [ ] Unique finding IDs assigned
- [ ] Severity set correctly
- [ ] Resource details captured
- [ ] Current vs expected values recorded
- [ ] Remediation text included
- [ ] Source file and line number recorded

## ✅ Configuration Tests

### Environment Variables
- [ ] .env.template exists
- [ ] Settings class loads from .env
- [ ] Default values work without .env
- [ ] Required fields validated

### Setup Wizard (Optional)
- [ ] Setup command runs
  ```bash
  python main.py setup
  ```
- [ ] Prompts for Azure OpenAI details
- [ ] Creates .env file
- [ ] Values saved correctly

## ✅ Azure OpenAI Integration Tests (Optional)

Only if you have Azure OpenAI configured:

- [ ] Azure OpenAI client initializes
- [ ] Connection successful
- [ ] AI-enhanced scan runs
  ```bash
  python main.py scan data/sample_iac/insecure_sample.bicep --use-ai
  ```
- [ ] AI recommendations generated
- [ ] No API errors

## ✅ Error Handling Tests

### Invalid Input
- [ ] Non-existent file handled gracefully
  ```bash
  python main.py scan non-existent-file.bicep
  ```
- [ ] Non-existent directory handled
- [ ] Invalid file format handled

### Malformed Files
- [ ] Syntax errors in IaC file handled
- [ ] Empty files handled
- [ ] Corrupted JSON handled

## ✅ Integration Tests

### Directory Scanning
- [ ] Recursive scan works
  ```bash
  python main.py scan data/sample_iac/
  ```
- [ ] Multiple files processed
- [ ] Different formats handled
- [ ] All findings aggregated

### CI/CD Simulation
- [ ] Exit code 0 for no critical/high findings
  ```bash
  python main.py scan data/sample_iac/secure_sample.bicep
  echo $?  # Should be 0
  ```
- [ ] Exit code 1 for critical/high findings
  ```bash
  python main.py scan data/sample_iac/insecure_sample.bicep
  echo $?  # Should be 1
  ```

## ✅ Performance Tests

- [ ] Small file (1-5 resources) scans in < 5 seconds
- [ ] Medium file (10-20 resources) scans in < 15 seconds
- [ ] Directory with 10+ files completes reasonably

## ✅ Documentation Tests

- [ ] README.md renders correctly
- [ ] SETUP.md instructions clear
- [ ] QUICKSTART.md works for new users
- [ ] Code examples in docs are accurate
- [ ] All links work

## ✅ Code Quality Checks

### Python Best Practices
- [ ] No syntax errors
- [ ] Type hints used
- [ ] Docstrings present
- [ ] Proper error handling
- [ ] Clean code structure

### Dependencies
- [ ] All imports resolve
- [ ] No unused dependencies
- [ ] Version constraints reasonable

## 📊 Test Results Summary

| Category | Tests Passed | Tests Failed | Notes |
|----------|--------------|--------------|-------|
| Installation | | | |
| Basic Functionality | | | |
| Parsers | | | |
| Reports | | | |
| Agents | | | |
| Knowledge Base | | | |
| Comparison Engine | | | |
| Configuration | | | |
| Error Handling | | | |
| Integration | | | |
| Documentation | | | |

## 🐛 Known Issues

Document any issues found during testing:

1. 
2. 
3. 

## ✅ Final Verification

- [ ] All core features work
- [ ] No blocking errors
- [ ] Documentation accurate
- [ ] Ready for demonstration
- [ ] Ready for production use

---

**Tested by:** _______________  
**Date:** _______________  
**Version:** 1.0.0  
**Overall Status:** ☐ PASS ☐ FAIL ☐ NEEDS FIXES
