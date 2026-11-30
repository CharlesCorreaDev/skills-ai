# Reverse Engineering Pro (REP) 🕵️‍♂️🔬
> *by Charles Corrêa — Skills AI Ecosystem* • **Multi-Agent Reverse Engineering, Security Auditing & Polyglot Transpilation Suite**

[Português (Brasil)](README.md) · [Technical Documentation (SKILL.md)](SKILL.md)

---

## 1. 📖 Thorough Overview
**Reverse Engineering Pro (REP)** is a professional reverse engineering and code intelligence suite for AI agents. It transforms the challenging task of deconstructing legacy software, closed binaries, compiled scripts, npm/pip packages, or unfamiliar repositories into a scientific, reproducible, and fully documented Markdown workflow.

The suite dissects how target systems were built, their programming languages and frameworks, dependency trees, architecture and data workflows, audits security vulnerabilities, and provides mechanisms to transpile or re-architect code into any language requested by the developer.

---

## 2. 💡 Why REP Assists Your Tasks
1. **Instant Codebase Comprehension:** Eliminates weeks of manual code spelunking through automated fingerprinting and structured decompilation.
2. **Security & Vulnerability Auditing:** Discovers hardcoded credentials, exposed API tokens, and checks for critical vulnerabilities across kernel (NoisyTCP, Vghost, Fragnesia, Copyfail, COW) and web runtimes (Broccoli2Shell in Node.js, Pillow EPS in Python, PHP2Shell in PHP, React2Shell in Next.js).
3. **Architecture Mapping in Visual Diagrams:** Automatically produces Mermaid flowcharts and sequence diagrams documenting the full data lifecycle.
4. **Safe Modernization & Transpilation:** If you need to migrate an older PHP backend to Python FastAPI or Rust, REP creates Golden Master parity tests to guarantee zero business logic loss.
5. **Autonomous Skill Synthesis via Skill Builder:** Consolidates dissected knowledge into a permanent new skill for immediate reuse by other AI agents.

---

## 3. 🎯 Usage Scenarios & Practical Applications

| Scenario | Description | Agent Behavior |
| :--- | :--- | :--- |
| **Compiled App or Binary Audit** | User provides an ELF/PE executable, `.jar`, `.apk`, compiled `.pyc` package, or minified bundle. | REP triggers the `Decompiler Specialist`, extracts readable strings and ASTs, and reconstructs approximate source code. |
| **Stack Migration & Portability** | User wants to rewrite a system from an older language into a modern stack. | The `Polyglot Transpiler` maps API contracts, sets up parity tests, and invokes local companion skills (`python-dev-expert`, `php-dev-expert`). |
| **Pre-Deployment Security Sweep** | Scanning a repository for leaked secrets or architectural antipatterns. | `scripts/scan_target.py` masks secrets, checks file permissions, and outputs risk assessments. |
| **Reverse Technical Documentation** | Creating engineering manuals for legacy systems lacking original documentation. | `Technical Writer` generates structured bilingual documentation in Markdown with architecture diagrams. |

---

## 4. 🚀 Practical Prompt & Execution Examples

### Example: Deconstructing a Repository
**User Prompt:**
> "Reverse engineer the project in `./legacy-api`, detect the stack, check for security flaws, and create a Markdown report."

**Agent Behavior:**
1. Runs `python scripts/scan_target.py ./legacy-api --output reverse_report.md`.
2. Identifies languages, frameworks, entrypoints, and static API keys.
3. Maps endpoints into Mermaid workflow diagrams.
4. Delivers the complete structured Markdown report.

---

## 5. 🛠️ Command and Tooling Reference

| Tool / Script | Purpose | How to Run |
| :--- | :--- | :--- |
| `scripts/scan_target.py` | Automated fingerprinting of languages, frameworks, and secrets. | `python scripts/scan_target.py <path> [--output report.md]` |

---

## 6. 📦 Universal Installation

REP is automatically distributed and installed in:
- **Google Antigravity & Gemini CLI:** `~/.gemini/config/skills/reverse-engineering-pro/`
- **Claude Code & OpenCode:** `~/.claude/skills/reverse-engineering-pro/`
- **Cursor & Windsurf:** `~/.cursor/skills/reverse-engineering-pro/`
- **Project Central Repo:** `d:\ProjetosPHP\Repositórios-teste\Skills\.agents\skills\reverse-engineering-pro/`

---

## 7. 🗣️ How to Invoke the Skill

AI agents trigger REP when detecting:
- *"Reverse engineer [program/system/binary]"*
- *"Analyze how this software was built, its tools and languages"*
- *"Check vulnerabilities and workflow in this codebase"*
- *"Transpile or migrate this project to [another language]"*
- `/reverse-engineering-pro` or `/rep`
