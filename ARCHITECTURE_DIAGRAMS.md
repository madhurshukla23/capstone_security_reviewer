# System Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│                          CAPSTONE SECURITY REVIEWER                                 │
│                                                                                     │
│  ┌─────────────────────────────────────────────────────────────────────────────┐  │
│  │                              REPOSITORY                                      │  │
│  │                                                                              │  │
│  │  ┌────────────────┐  ┌──────────────────┐  ┌─────────────────────────┐    │  │
│  │  │     Agent      │  │   AVM Modules    │  │ Infrastructure Deployment│    │  │
│  │  │  (Scan Tool)   │  │  (14 Modules)    │  │  (Test Environments)    │    │  │
│  │  │                │  │                  │  │                         │    │  │
│  │  │  • main.py     │  │  • Storage       │  │  • dev/                 │    │  │
│  │  │  • parsers     │  │  • Key Vault     │  │    - main.tf (insecure) │    │  │
│  │  │  • analyzers   │  │  • VM            │  │  • production/          │    │  │
│  │  │  • reporters   │  │  • SQL           │  │    - main.tf (secure)   │    │  │
│  │  └────────┬───────┘  │  • AKS           │  └──────────┬──────────────┘    │  │
│  │           │          │  • ... (10 more) │             │                   │  │
│  │           │          └──────────────────┘             │                   │  │
│  │           │                                           │                   │  │
│  └───────────┼───────────────────────────────────────────┼───────────────────┘  │
│              │                                           │                       │
└──────────────┼───────────────────────────────────────────┼───────────────────────┘
               │                                           │
               │                                           │
               ▼                                           ▼
         ┌─────────────────────────────────────────────────────────┐
         │                 SCAN WORKFLOW                            │
         │                                                          │
         │  Step 1: Parse                                          │
         │  ┌──────────────────────────────────────────────────┐  │
         │  │  Input: IaC Files (.tf, .bicep, .json)          │  │
         │  │  ├─► Terraform Parser (python-hcl2)             │  │
         │  │  │   - Resources                                │  │
         │  │  │   - Modules                                  │  │
         │  │  │   - Properties                               │  │
         │  │  ├─► Bicep Parser (regex)                       │  │
         │  │  └─► ARM Parser (JSON)                          │  │
         │  │  Output: List[ResourceDefinition]               │  │
         │  └──────────────────────────────────────────────────┘  │
         │                      ▼                                  │
         │  Step 2: Analyze                                       │
         │  ┌──────────────────────────────────────────────────┐  │
         │  │  Security Comparator                             │  │
         │  │  ├─► Load Security Baselines                     │  │
         │  │  │   - Storage Controls (5)                     │  │
         │  │  │   - Key Vault Controls (3)                   │  │
         │  │  │   - VM Controls (2)                          │  │
         │  │  │   - SQL Controls (3)                         │  │
         │  │  │   - NSG Controls (2)                         │  │
         │  │  ├─► Compare Properties                         │  │
         │  │  │   - Validate configurations                  │  │
         │  │  │   - Check expected values                    │  │
         │  │  └─► Classify Severity                          │  │
         │  │      - Critical, High, Medium, Low              │  │
         │  │  Output: List[Finding]                          │  │
         │  └──────────────────────────────────────────────────┘  │
         │                      ▼                                  │
         │  Step 3: Recommend (Optional)                          │
         │  ┌──────────────────────────────────────────────────┐  │
         │  │  AI-Enhanced Recommendations                     │  │
         │  │  ├─► Azure OpenAI (optional)                     │  │
         │  │  └─► Contextual suggestions                      │  │
         │  │  Output: List[Recommendation]                    │  │
         │  └──────────────────────────────────────────────────┘  │
         │                      ▼                                  │
         │  Step 4: Report                                        │
         │  ┌──────────────────────────────────────────────────┐  │
         │  │  Report Generator                                │  │
         │  │  ├─► Markdown Formatter                          │  │
         │  │  │   - Detailed findings                        │  │
         │  │  │   - File links                               │  │
         │  │  │   - Remediation guidance                     │  │
         │  │  ├─► JSON Formatter                             │  │
         │  │  │   - Machine-readable                         │  │
         │  │  │   - CI/CD integration                        │  │
         │  │  └─► Console Formatter                          │  │
         │  │      - Color-coded output                        │  │
         │  │  Output: Security Report                         │  │
         │  └──────────────────────────────────────────────────┘  │
         │                                                          │
         └──────────────────────────────────────────────────────────┘
                                    ▼
         ┌──────────────────────────────────────────────────────────┐
         │                    OUTPUTS                               │
         │                                                          │
         │  ┌────────────────────┐  ┌────────────────────┐        │
         │  │  dev-report.md     │  │ prod-report.md     │        │
         │  │  ─────────────     │  │ ──────────────     │        │
         │  │  • 8 findings      │  │ • 7 findings       │        │
         │  │  • 1 CRITICAL      │  │ • 0 CRITICAL       │        │
         │  │  • 5 HIGH          │  │ • 4 HIGH           │        │
         │  │  • 2 MEDIUM        │  │ • 3 MEDIUM         │        │
         │  └────────────────────┘  └────────────────────┘        │
         │                                                          │
         │  ┌─────────────────────────────────────────────────┐   │
         │  │  avm-storage-report.md                          │   │
         │  │  ──────────────────────                         │   │
         │  │  • 179 resources analyzed                       │   │
         │  │  • 8 findings                                   │   │
         │  │  • Module baseline validation                   │   │
         │  └─────────────────────────────────────────────────┘   │
         │                                                          │
         └──────────────────────────────────────────────────────────┘
```

---

## Data Flow Diagram

```
User Command
    │
    ├─► python main.py scan "../Infrastructure Deployment/dev"
    │
    ▼
┌───────────────────────────┐
│   CLI (main.py)           │
│   - Parse arguments       │
│   - Validate paths        │
└───────────┬───────────────┘
            │
            ▼
┌───────────────────────────────────────────┐
│   Semantic Kernel Coordinator             │
│   - Initialize kernel                     │
│   - Load plugins                          │
│   - Orchestrate 4-phase workflow         │
└───────────┬───────────────────────────────┘
            │
            ├─► Phase 1: Parse
            │   ┌────────────────────────────────┐
            │   │  Parser Factory                │
            │   │  ├─► Detect file type          │
            │   │  ├─► Create parser             │
            │   │  └─► Extract resources         │
            │   └────────────────────────────────┘
            │        │
            │        ├─► main.tf (Terraform)
            │        │   ├─► terraform { }
            │        │   ├─► provider { }
            │        │   ├─► module "dev_storage" { }
            │        │   │   - source = "../../AVM..."
            │        │   │   - enable_https_traffic_only = false  ❌
            │        │   │   - min_tls_version = "TLS1_0"        ❌
            │        │   │   - public_network_access = "Enabled" ❌
            │        │   ├─► module "dev_keyvault" { }
            │        │   │   - enable_soft_delete = false        ❌
            │        │   │   - enable_purge_protection = false   ❌
            │        │   └─► module "dev_vm" { }
            │        │       - admin_username = "admin"          ❌
            │        │       - disable_password_auth = false     ❌
            │        │
            │        └─► ResourceDefinition objects
            │            - resource_type: "Microsoft.Storage/storageAccounts"
            │            - resource_name: "dev_storage"
            │            - properties: { enable_https_traffic_only: false, ... }
            │
            ├─► Phase 2: Analyze
            │   ┌────────────────────────────────┐
            │   │  Security Comparator           │
            │   │  ├─► Load baselines            │
            │   │  │   - BASELINE_REGISTRY       │
            │   │  │   - SecurityControl objects │
            │   │  ├─► Match resources           │
            │   │  │   - By resource_type        │
            │   │  ├─► Validate properties       │
            │   │  │   - Check expected values   │
            │   │  │   - Nested property paths   │
            │   │  └─► Create findings           │
            │   │      - Severity classification │
            │   └────────────────────────────────┘
            │        │
            │        └─► Finding objects
            │            - id: "F-0001"
            │            - control_id: "STORAGE-001"
            │            - resource: "dev_storage"
            │            - severity: "high"
            │            - description: "HTTPS not enforced"
            │            - remediation: "Set enable_https..."
            │
            ├─► Phase 3: Recommend (Optional)
            │   ┌────────────────────────────────┐
            │   │  AI Recommendations            │
            │   │  └─► Azure OpenAI (if enabled) │
            │   └────────────────────────────────┘
            │
            └─► Phase 4: Report
                ┌────────────────────────────────┐
                │  Report Generator              │
                │  ├─► Group by severity         │
                │  ├─► Format findings           │
                │  ├─► Add remediation           │
                │  └─► Write output file         │
                └────────────────────────────────┘
                     │
                     └─► dev-security-report.md
                         ├─► Summary
                         ├─► CRITICAL findings (1)
                         ├─► HIGH findings (5)
                         ├─► MEDIUM findings (2)
                         └─► Detailed recommendations
```

---

## Component Interaction Diagram

```
┌──────────────────────────────────────────────────────────────────────────┐
│                        SEMANTIC KERNEL COORDINATOR                       │
│                                                                          │
│  ┌────────────────────────────────────────────────────────────────────┐ │
│  │                           KERNEL                                   │ │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │ │
│  │  │  IaCParser   │  │  Security    │  │ Recommender  │  ...     │ │
│  │  │   Plugin     │  │   Plugin     │  │   Plugin     │          │ │
│  │  │              │  │              │  │              │          │ │
│  │  │ parse_files()│  │ analyze_sec()│  │ recommend()  │          │ │
│  │  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘          │ │
│  └─────────┼──────────────────┼──────────────────┼──────────────────┘ │
└────────────┼──────────────────┼──────────────────┼────────────────────┘
             │                  │                  │
             ▼                  ▼                  ▼
     ┌───────────────┐  ┌───────────────┐  ┌───────────────┐
     │   Parsers     │  │  Comparator   │  │  AI Service   │
     ├───────────────┤  ├───────────────┤  ├───────────────┤
     │ • Bicep       │  │ • Baselines   │  │ • Azure       │
     │ • Terraform   │  │ • Validation  │  │   OpenAI      │
     │ • ARM         │  │ • Findings    │  │ • Context     │
     └───────┬───────┘  └───────┬───────┘  └───────┬───────┘
             │                  │                  │
             ▼                  ▼                  ▼
     ┌───────────────────────────────────────────────────────┐
     │              SHARED DATA STRUCTURES                   │
     │  • ResourceDefinition                                 │
     │  • SecurityControl                                    │
     │  • Finding                                            │
     │  • Recommendation                                     │
     └───────────────────────────────────────────────────────┘
```

---

## Test Scenario Flow

```
Developer writes infrastructure code
    │
    ├─► dev/main.tf
    │   module "dev_storage" {
    │     enable_https_traffic_only = false  ← Security issue!
    │   }
    │
    ▼
Developer runs scan
    │
    ├─► python main.py scan "../Infrastructure Deployment/dev"
    │
    ▼
Agent analyzes configuration
    │
    ├─► Parses: 3 resources (Storage, KeyVault, VM)
    ├─► Compares: Against 12+ security controls
    └─► Finds: 8 security issues
    │
    ▼
Report generated
    │
    └─► dev-security-report.md
        ├─► 🔴 CRITICAL: Disk encryption missing
        ├─► 🟠 HIGH: HTTPS not enforced
        ├─► 🟠 HIGH: Public access enabled
        └─► ... (6 more findings)
    │
    ▼
Developer reviews findings
    │
    ├─► Reads remediation guidance
    ├─► Fixes security issues in code
    └─► Re-runs scan
    │
    ▼
Issues resolved ✅
```

---

## File Relationship Map

```
Repository Root
├── Agent/
│   ├── main.py ──────────────┐
│   │                          │
│   ├── src/                   │
│   │   ├── agents/            │
│   │   │   └── sk_coordinator.py ─────► Orchestrates workflow
│   │   │                      │
│   │   ├── parsers/           │
│   │   │   ├── __init__.py ───┼───────► parse_iac_file()
│   │   │   ├── terraform_parser.py ───► Parses .tf files
│   │   │   ├── bicep_parser.py ───────► Parses .bicep files
│   │   │   └── arm_parser.py ─────────► Parses .json files
│   │   │                      │
│   │   ├── knowledge_base/    │
│   │   │   └── baselines.py ──┼───────► Security controls
│   │   │                      │
│   │   ├── comparison/        │
│   │   │   ├── comparator.py ─┼───────► Validates resources
│   │   │   └── report_generator.py ───► Formats output
│   │   │                      │
│   │   └── graph/             │
│   │       └── resource_graph.py ─────► Builds dependencies
│   │                          │
│   └── config/                │
│       └── settings.py ────────┼───────► Configuration
│                               │
├── AVM Modules/ ───────────────┼───────► Scanned by Agent
│   ├── terraform-azurerm-avm-res-storage-storageaccount-main/
│   ├── terraform-azurerm-avm-res-keyvault-vault-main/
│   └── ... (12 more)          │
│                               │
└── Infrastructure Deployment/ ─┘
    ├── dev/main.tf ───────────────────► References AVM modules
    └── production/main.tf ────────────► References AVM modules
```

**Legend:**
- `──►` : Uses/Calls
- `┼` : Integration point
- `└──` : Contains

---

**Visual Guide Version:** 1.0  
**Last Updated:** December 19, 2025
