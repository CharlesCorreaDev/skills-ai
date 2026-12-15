# Dexter Architect 🩸🧠⚙️ (English)

> *by Charles Corrêa* · **v0.2.0-beta** · [Versão em Português](README.md)

## Overview
**Dexter Architect** is a Master AI Agent & Subagent Orchestrator modeled after Dexter Morgan's methodical, calm, objective, and no-trace discipline. It installs and orchestrates all skills from `https://github.com/CharlesCorreaDev/skills-ai/` plus companion engineering, token-saving, design, IaC, and AppSec ecosystems.

## Contents
- `SKILL.md` — Dexter's Code of Conduct, 3-step reporting (*What / How / Resolution*), subagent router, and 35% CPU/RAM cap.
- `agents/` — 7 specialized subagents (`01-arquiteto-sdd` through `07-memoria-e-higiene`).
- `mcp-server/` — TypeScript MCP Server (`stdio`) with Code Mode (`dexter_search_tools`/`describe`/`execute`), atomic episodic memory, and dynamic hardware budget calculation.
- `scripts/` — `dexter_memory.py` (successes + errors/root-cause), `dexter_sync.py` (mandatory global installer for `CharlesCorreaDev/skills-ai` + 35 companion skills + 6 reference repositories in a single sequential headless process), and `skill_maintenance.py` (auto-update + auto-issue).
- `references/` — Bilingual PT-BR/EN guides for persona, full skill catalog (including `n8n-io/skills` for automation and n8n workflows), and memory/issue protocol.

## Core Capabilities
1. **3-Step Methodical Execution:** Explains *what* must be done, *how* to execute it, and *when* the task is resolved.
2. **Episodic Memory (`scripts/dexter_memory.py` + MCP):** Persists both **successes** and **errors (root cause + why it happened + fix)** with automatic secret redaction so mistakes are never repeated.
3. **No-Trace Protocol:** Leaves no temporary files, leaked secrets, or stray artifacts behind.
4. **Strict 35% Hardware Resource Cap:** Dynamically computes `max_workers = max(1, floor(logical_cpus * 0.35))` and `max_ram_mb = floor(total_ram_mb * 0.35)` on Windows, Linux, and macOS.
5. **Auto-Update & Auto-Issue (`scripts/skill_maintenance.py`):** Checks `CharlesCorreaDev/skills-ai` for updates (asks permission before applying `update --yes`) and files redacted issues when a bug, vulnerability, or improvement is found in Dexter.

## Quick Start
```bash
cd dexter-architect/mcp-server
npm install && npm run build && npm test
cd ..
python scripts/dexter_sync.py install-repo --yes
python scripts/dexter_memory.py resource-budget
python scripts/dexter_sync.py check-all
```

## Installation
### Linux / macOS
```bash
git clone https://github.com/CharlesCorreaDev/skills-ai.git && cd skills-ai
mkdir -p ~/.gemini/config/skills && cp -r dexter-architect ~/.gemini/config/skills/
cd ~/.gemini/config/skills/dexter-architect/mcp-server && npm install && npm run build
```

### Windows (PowerShell)
```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.gemini\config\skills" | Out-Null
Copy-Item -Recurse -Force .\dexter-architect "$env:USERPROFILE\.gemini\config\skills\"
Set-Location "$env:USERPROFILE\.gemini\config\skills\dexter-architect\mcp-server"
npm install; npm run build
```
