# Architecture Diagram: Semantic Kernel Integration

## System Overview

```
┌─────────────────────────────────────────────────────────────────────┐
│                    AI Security Reviewer System                      │
│                   (Infrastructure as Code Scanner)                  │
└─────────────────────────────────────────────────────────────────────┘
                                    │
                    ┌───────────────┴───────────────┐
                    │       CLI Interface           │
                    │        (main.py)              │
                    │   --engine [sk|langgraph]     │
                    └───────────────┬───────────────┘
                                    │
            ┌───────────────────────┴───────────────────────┐
            │                                               │
            ▼                                               ▼
┌──────────────────────┐                     ┌──────────────────────┐
│  Semantic Kernel     │                     │     Langgraph        │
│   (DEFAULT) ⭐       │                     │   (Alternative)      │
│  sk_coordinator.py   │                     │   coordinator.py     │
└──────────┬───────────┘                     └──────────┬───────────┘
           │                                            │
           │ Plugin-Based                               │ Graph-Based
           │                                            │
           ▼                                            ▼
┌──────────────────────┐                     ┌──────────────────────┐
│   SK Plugins         │                     │   Agent Graph        │
│  sk_plugins.py       │                     │   (StateGraph)       │
│                      │                     │                      │
│ • IaC Parser         │                     │ • Parser Agent       │
│ • Security Analyzer  │                     │ • Security Agent     │
│ • Recommendation     │                     │ • Recommendation     │
│ • Compliance         │                     │ • Report Agent       │
└──────────┬───────────┘                     └──────────┬───────────┘
           │                                            │
           └────────────────┬───────────────────────────┘
                            │
                            │ Both engines use shared components:
                            │
        ┌───────────────────┴───────────────────────────┐
        │                                               │
        ▼                                               ▼
┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐
│   IaC Parsers    │  │  Knowledge Base  │  │  Comparison      │
│                  │  │                  │  │  Engine          │
│ • Bicep Parser   │  │ • Baselines      │  │                  │
│ • Terraform      │  │ • Security       │  │ • Property Check │
│ • ARM Templates  │  │   Controls       │  │ • Rule Validation│
└──────────────────┘  └──────────────────┘  └──────────────────┘
```

## Semantic Kernel Architecture (Default)

```
┌──────────────────────────────────────────────────────────────┐
│             SemanticKernelCoordinator                        │
│                                                              │
│  ┌────────────┐                                             │
│  │   Kernel   │  (Microsoft Semantic Kernel)                │
│  └─────┬──────┘                                             │
│        │                                                     │
│        ├─► Azure OpenAI Service (Optional)                  │
│        │   └─► GPT-4 for AI Recommendations                 │
│        │                                                     │
│        └─► Registered Plugins:                              │
│            ┌────────────────────────────┐                   │
│            │   IaCParserPlugin          │                   │
│            ├────────────────────────────┤                   │
│            │  @kernel_function          │                   │
│            │  - parse_bicep()           │                   │
│            │  - parse_terraform()       │                   │
│            └────────────────────────────┘                   │
│            ┌────────────────────────────┐                   │
│            │  SecurityAnalysisPlugin    │                   │
│            ├────────────────────────────┤                   │
│            │  @kernel_function          │                   │
│            │  - analyze_storage()       │                   │
│            │  - analyze_nsg_rules()     │                   │
│            └────────────────────────────┘                   │
│            ┌────────────────────────────┐                   │
│            │  RecommendationPlugin      │                   │
│            ├────────────────────────────┤                   │
│            │  @kernel_function          │                   │
│            │  - generate_remediation()  │                   │
│            └────────────────────────────┘                   │
│            ┌────────────────────────────┐                   │
│            │  CompliancePlugin          │                   │
│            ├────────────────────────────┤                   │
│            │  @kernel_function          │                   │
│            │  - check_compliance()      │                   │
│            └────────────────────────────┘                   │
│                                                              │
└──────────────────────────────────────────────────────────────┘
```

## Execution Flow: Semantic Kernel

```
User Command
     │
     ▼
┌─────────────────────────────────────────┐
│  python main.py scan ./infrastructure   │
│  [--engine sk]  [--use-ai]              │
└────────────────┬────────────────────────┘
                 │
                 ▼
         ┌───────────────┐
         │ Initialize SK │
         │  Coordinator  │
         └───────┬───────┘
                 │
    ┌────────────┼────────────┐
    │            │            │
    ▼            ▼            ▼
┌────────┐  ┌────────┐  ┌─────────┐
│ Kernel │  │Plugins │  │Azure AI │
└────┬───┘  └────┬───┘  └────┬────┘
     │           │           │
     └───────────┴───────────┘
                 │
                 ▼
    ┌────────────────────────┐
    │   Execute Workflow     │
    └────────────┬───────────┘
                 │
    ┌────────────┼────────────┐
    │            │            │
    ▼            ▼            ▼
┌────────┐  ┌──────────┐  ┌──────────┐
│ Parse  │→ │ Analyze  │→ │Recommend │
│ Files  │  │ Security │  │   AI     │
└────────┘  └──────────┘  └──────────┘
                                │
                                ▼
                        ┌───────────────┐
                        │ Generate      │
                        │ Report        │
                        └───────┬───────┘
                                │
                                ▼
                        ┌───────────────┐
                        │ Output to     │
                        │ User/File     │
                        └───────────────┘
```

## Langgraph Architecture (Alternative)

```
┌──────────────────────────────────────────────────────────────┐
│                CoordinatorAgent                              │
│                                                              │
│  ┌────────────┐                                             │
│  │ StateGraph │  (Langgraph Framework)                      │
│  └─────┬──────┘                                             │
│        │                                                     │
│        └─► Nodes (Agents):                                  │
│            ┌────────────────────────────┐                   │
│            │   ParserAgent              │                   │
│            │   - execute(state)         │                   │
│            └────────────────────────────┘                   │
│                        │                                     │
│                        ▼                                     │
│            ┌────────────────────────────┐                   │
│            │   SecurityAnalystAgent     │                   │
│            │   - execute(state)         │                   │
│            └────────────────────────────┘                   │
│                        │                                     │
│                        ▼                                     │
│            ┌────────────────────────────┐                   │
│            │   RecommendationAgent      │                   │
│            │   - execute(state)         │                   │
│            └────────────────────────────┘                   │
│                        │                                     │
│                        ▼                                     │
│            ┌────────────────────────────┐                   │
│            │   ReportAgent              │                   │
│            │   - execute(state)         │                   │
│            └────────────────────────────┘                   │
│                                                              │
└──────────────────────────────────────────────────────────────┘
```

## Component Dependencies

```
┌────────────────────────────────────────────────────────────┐
│                     Shared Components                      │
│                  (Used by Both Engines)                    │
└────────────────────────────────────────────────────────────┘
                             │
        ┌────────────────────┼────────────────────┐
        │                    │                    │
        ▼                    ▼                    ▼
┌──────────────┐    ┌──────────────┐    ┌──────────────┐
│   Parsers    │    │ Knowledge    │    │  Comparison  │
│              │    │    Base      │    │   Engine     │
└──────────────┘    └──────────────┘    └──────────────┘
        │                    │                    │
        ▼                    ▼                    ▼
┌──────────────┐    ┌──────────────┐    ┌──────────────┐
│ BicepParser  │    │  Baselines   │    │  Comparator  │
│ TerraformP.  │    │  Registry    │    │  Validator   │
│ ArmParser    │    │  Controls    │    │  Checker     │
└──────────────┘    └──────────────┘    └──────────────┘
                                                │
                                                ▼
                                        ┌──────────────┐
                                        │   Report     │
                                        │  Generator   │
                                        └──────────────┘
```

## Data Flow

```
┌─────────────┐
│  IaC Files  │  (.bicep, .tf, .json)
└──────┬──────┘
       │
       ▼
┌─────────────┐
│   Parser    │  Extracts resources
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  Resources  │  [ResourceNode, ResourceNode, ...]
└──────┬──────┘
       │
       ├─────────────────────────────┐
       │                             │
       ▼                             ▼
┌─────────────┐              ┌─────────────┐
│  Knowledge  │              │   Resource  │
│    Base     │              │    Graph    │
│  (Baselines)│              │ (Optional)  │
└──────┬──────┘              └─────────────┘
       │
       ▼
┌─────────────┐
│ Comparison  │  Compare against baselines
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  Findings   │  [Finding, Finding, ...]
└──────┬──────┘
       │
       ├────────────────┐
       │                │
       ▼                ▼
┌─────────────┐  ┌─────────────┐
│ AI Service  │  │   Report    │
│ (Optional)  │  │  Generator  │
│Recommend.   │  │             │
└──────┬──────┘  └──────┬──────┘
       │                │
       └────────┬───────┘
                │
                ▼
        ┌──────────────┐
        │    Report    │  (JSON/MD/Text)
        │   findings   │
        │recommendations│
        └──────────────┘
```

## Configuration Flow

```
┌─────────────────┐
│   .env file     │
│  or            │
│ Environment     │
│  Variables      │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  settings.py    │  (Pydantic config)
└────────┬────────┘
         │
         ├──────────────────────────────┐
         │                              │
         ▼                              ▼
┌─────────────────┐          ┌─────────────────┐
│ SK Coordinator  │          │ LG Coordinator  │
│                 │          │                 │
│ • Azure OpenAI  │          │ • Azure OpenAI  │
│ • API Keys      │          │ • API Keys      │
│ • Endpoints     │          │ • Endpoints     │
└─────────────────┘          └─────────────────┘
```

## Comparison: SK vs Langgraph

### Semantic Kernel Flow (Simple)
```
Initialize Kernel
    ↓
Register Plugins
    ↓
Execute Functions (Plugins)
    ↓
Return Results
```

### Langgraph Flow (Advanced)
```
Define State Schema
    ↓
Create Graph
    ↓
Add Nodes (Agents)
    ↓
Define Edges (Transitions)
    ↓
Execute Graph
    ↓
Track State Changes
    ↓
Return Final State
```

## File Organization

```
capstone_security_reviewer/
│
├── src/
│   ├── agents/
│   │   ├── sk_coordinator.py      ◄── Semantic Kernel (NEW)
│   │   ├── sk_plugins.py          ◄── SK Plugins (NEW)
│   │   ├── coordinator.py         ◄── Langgraph
│   │   ├── parser_agent.py        ◄── Langgraph
│   │   ├── security_analyst.py    ◄── Langgraph
│   │   ├── recommendation_agent.py ◄── Langgraph
│   │   └── report_agent.py        ◄── Langgraph
│   │
│   ├── parsers/                   ◄── Shared
│   ├── knowledge_base/            ◄── Shared
│   ├── comparison/                ◄── Shared
│   └── utils/                     ◄── Shared
│
├── Documentation/
│   ├── SEMANTIC_KERNEL_GUIDE.md   ◄── SK Guide
│   ├── ENGINE_COMPARISON.md       ◄── SK vs LG
│   ├── QUICKSTART_SK.md           ◄── SK Quick Start
│   └── README.md                  ◄── Updated
│
└── main.py                        ◄── Updated (engine flag)
```

## Decision Tree: Which Engine to Use?

```
                    Start Scan
                        │
                        ▼
            ┌──────────────────────┐
            │   --engine flag?     │
            └──────────┬───────────┘
                       │
         ┌─────────────┴─────────────┐
         │                           │
         ▼                           ▼
    ┌─────────┐               ┌─────────┐
    │   No    │               │   Yes   │
    │(default)│               │         │
    └────┬────┘               └────┬────┘
         │                         │
         ▼                         │
┌──────────────────┐              │
│ Semantic Kernel  │◄─────────────┼─── engine=sk
└──────────────────┘              │
                                  │
                                  ▼
                          ┌─────────────┐
                          │  Langgraph  │◄─── engine=langgraph
                          └─────────────┘
```

## Summary

**Current Architecture:**
- ✅ **Dual Engine Support** - Semantic Kernel (default) + Langgraph
- ✅ **Shared Components** - Parsers, Knowledge Base, Comparison
- ✅ **Plugin System** - Semantic Kernel plugins for extensibility
- ✅ **Backward Compatible** - Langgraph still available
- ✅ **Production Ready** - Both engines tested and working

**Key Innovation:**
The system now offers **choice** - use simple, Microsoft-native Semantic Kernel for standard workflows, or powerful Langgraph for complex state management.
