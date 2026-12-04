# Architecture and Engineering Directives: Skill Builder 🛠️⚡

[Português (Brasil)](arquitetura.md) | [Back to SKILL.md](../SKILL.md) | [README](../README.md)

This document establishes the in-depth architectural specification, execution contracts, software design guidelines, and lifecycle management for skills engineered and operated by **Skill Builder** in the Skills AI ecosystem.

---

## 1. 🏛️ Systemic Architectural Vision

**Skill Builder** is architected as an autonomous modular pipeline that transforms abstract technical knowledge into deterministic, executable procedures for AI agents, decoupling high-level reasoning from repetitive procedural overhead.

```mermaid
flowchart TD
    subgraph Inbound
        RawNeed([User Demand or Long-Running Task])
        Discovery[Heuristic Context & Complexity Analysis]
    end

    subgraph Alignment_Layer [1. Alignment & Requirements Engineering]
        GrillMe[Grill-Me Protocol: 2-4 Focused Questions]
        SpecSynthesis[Formal Technical Specification Synthesis]
        SummaryApproval{Present Structured Proposal & Approval Gate}
    end

    subgraph Design_Layer [2. Design & Semantic Token Shrinking]
        Taxonomy[YAML Frontmatter & Trigger Modeling]
        TokenShrinking[Progressive Disclosure & Token Shrinking Headroom/Caveman]
        Decomposition[Fractal Decomposition & On-Demand Mapping]
    end

    subgraph Build_Layer [3. Scaffolding, Scripts & Templates]
        Scaffolding[Directory Scaffolding & Lightweight SKILL.md]
        Tooling[Python/Node.js Automation Utilities]
        BilingualDocs[Exhaustive Documentation in EN & PT-BR]
    end

    subgraph Audit_Layer [4. Quality, Hardening & Curation]
        AntiShortcut[Anti-Rationalization Matrix & GodMode Tests]
        JanitorCheck[Skills Janitor: Anti-Collision & Catalog Hygiene]
        SecurityCheck[SAST Audit, CVE Screening & Hardening]
    end

    subgraph Distribution_Layer [5. Universal Multi-Agent Deployment]
        MultiAgentDeploy[Deploy: Antigravity, Claude Code, Cursor, .agents]
        VersionControl[SemVer 2.0.0 & Keep a Changelog]
    end

    RawNeed --> Discovery
    Discovery --> GrillMe
    GrillMe --> SpecSynthesis
    SpecSynthesis --> SummaryApproval
    SummaryApproval -- No / Adjustments --> GrillMe
    SummaryApproval -- Yes / Approved --> Taxonomy
    Taxonomy --> TokenShrinking
    TokenShrinking --> Decomposition
    Decomposition --> Scaffolding
    Scaffolding --> Tooling
    Tooling --> BilingualDocs
    BilingualDocs --> AntiShortcut
    AntiShortcut --> JanitorCheck
    JanitorCheck --> SecurityCheck
    SecurityCheck --> MultiAgentDeploy
    MultiAgentDeploy --> VersionControl
```

---

## 2. 🧩 The Five Structural Pillars of an Agent Skill

Every skill created or maintained by Skill Builder adheres to five architectural pillars:

### 2.1. Lightweight Entrypoint (`SKILL.md`)
- **Golden Rule:** The `SKILL.md` file must never exceed 150 to 250 functional instruction lines.
- It acts strictly as a semantic router: contains non-negotiable canonical rules (*Fast Quality Gates*), visual architecture overviews, and markdown links directing the agent to on-demand files in `references/`.

### 2.2. On-Demand Knowledge Base (`references/`)
- Contains the full technical depth: API specifications, grammar rules, tooling matrices, security guidelines, and design patterns.
- Consumed by the agent only when the currently executing subtask demands those specific details (*Progressive Disclosure*).

### 2.3. Deterministic Automation Utilities (`scripts/`)
- Any workflow that can be executed deterministically (syntax verification, math calculation, filesystem scans, build/deploy commands) MUST be implemented as a Python, Node.js, or Shell script.
- Prevents LLMs from performing probabilistic computations prone to hallucinations.

### 2.4. Tested Boilerplates and Schemas (`templates/`)
- Supplies pre-verified project templates, API contracts, JSON schemas, and configuration stubs.

### 2.5. Exhaustive Public Manual (`README.md` & `README.en.md`)
- Comprehensive documentation for human engineers and autonomous agents, detailing usage scenarios, step-by-step prompt examples, CLI commands, and installation paths.

---

## 3. 🛡️ Mandatory Engineering Hard Gates

No skill is considered ready or certified without passing all 6 canonical hard gates:

| Engineering Gate | Validation Criteria | Action on Failure |
| :--- | :--- | :--- |
| **Gate 1: Prior Authorization (`grill-me`)** | Proposal summary explicitly approved by the user. | Halt scaffolding and refine specifications with user. |
| **Gate 2: Mandatory Bilingual Parity** | References, manuals, and READMEs with complete versions in EN and PT-BR. | Block delivery until parity is achieved. |
| **Gate 3: Token Budget (< 10KB in SKILL.md)** | `SKILL.md` focused on rapid rules and routing without bloat. | Move large text blocks into on-demand `references/`. |
| **Gate 4: Empirical Terminal Proof (`GodMode`)** | Scripts and validators tested with exit code 0. | Fix code until terminal verification succeeds. |
| **Gate 5: Catalog Anti-Collision (`Skills Janitor`)** | Unique name and triggers with zero conflicts against existing skills. | Refine triggers and rename cleanly. |
| **Gate 6: SemVer 2.0.0 Compliance** | `VERSION` file with semantic tag and updated `CHANGELOG.md`. | Initialize and register standard `0.1.0-alpha` or release tag. |
