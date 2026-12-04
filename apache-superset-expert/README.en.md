# Apache Superset Expert 📊

> Version `1.1.0-beta` · Skills AI ecosystem · by Charles Corrêa
> 🇧🇷 Português: see [README.md](README.md)

## What it is
A skill that makes your AI agent an **[Apache Superset](https://github.com/apache/superset) expert** for three roles: **user**, **administrator** and **developer**. It ships the official docs translated to PT-BR (250 files) and a **task router** so the agent opens only the 1–3 relevant files instead of loading everything.

## What it is for
| Role | Example tasks |
|---|---|
| **Developer** | Call the REST API (JWT, API key, CSRF, Rison filters), build themes, chart plugins and full-stack `.supx` extensions, MCP tools, semantic layers, contribute PRs. |
| **Access control** | Full RLS guide: users only see allowed dashboards/regions (e.g. Sales yes, Billing no) combining dataset roles, group viewers and RLS. |
| **Corporate login** | Step-by-step OAuth/SSO manual for Google and Microsoft 365 (Entra ID): consoles, superset_config.py, roles, common errors. |
| **Administrator** | Install (Docker, Kubernetes, PyPI), configure Celery, cache, alerts & reports, feature flags, timezone, OAuth/SSO, RBAC, RLS, hardening and CVEs. |
| **User** | Build dashboards, explore data, SQL Lab, embedding, exports, n8n and AI integrations. |

## What's inside
- **`SKILL.md`**: "if the task is X → open file Y" table, canonical facts, workflow and safety rules (PT-BR/EN).
- **`references/docs-ptbr/`**: `api/` (auth, recipes, per-resource reference, Python/Node/Go/PHP/Rust examples), `admin-docs/`, `user-docs/`, `extensions/`, `contributing/`, `testing/`, `components/`, `REA/` (architecture reverse-engineering).
- **`references/INDEX.md`**: titled index of every document.
- **`scripts/superset_client.py`**: dependency-free API client (JWT/API key login, automatic CSRF, Rison).
- **`scripts/skill_maintenance.py`**: weekly version check and improvement issue reporting.
- **`templates/superset_mcp_server.py`**: optional code-mode MCP server (`search`/`describe`/`execute`).

## How the agent works
1. Classifies the task and the Superset version.
2. Reads the minimum and **cites the source file**.
3. Uses the ready client for real API calls.
4. Checks the official sites when details are missing.
5. Asks for confirmation before destructive actions (DELETE, import with overwrite, role/RLS changes).

## Quick start
```bash
export SUPERSET_URL=http://localhost:8088 SUPERSET_USERNAME=admin SUPERSET_PASSWORD=***
python scripts/superset_client.py GET /api/v1/dashboard/ --rison "(page:0,page_size:5)"
```
Example prompts: *"Generate a guest token to embed dashboard 12"*, *"How do I configure Celery for async queries?"*, *"Create an extension that adds a panel to SQL Lab."*

## Auto-maintenance (beta)
- **Weekly:** `python scripts/skill_maintenance.py check` reports new versions from https://github.com/CharlesCorreaDev/skills-ai/ and updates only with your consent.
- **Improvements:** when the agent finds a bug or a faster way, it files a (secret-free) issue in that repository asking for a skill update.

## Installation

### Linux
- **Manual:** copy the `apache-superset-expert/` folder to `<project>/.agents/skills/` or `~/.gemini/config/skills/`.
- **Terminal:** `mkdir -p ~/.gemini/config/skills && cp -r apache-superset-expert ~/.gemini/config/skills/`

### macOS
- **Manual:** in Finder, copy `apache-superset-expert` to `~/.gemini/config/skills/` (Cmd+Shift+. shows hidden folders).
- **Terminal:** `mkdir -p ~/.gemini/config/skills && cp -R apache-superset-expert ~/.gemini/config/skills/`

### Windows
- **Manual:** copy the `apache-superset-expert` folder to `%USERPROFILE%\.gemini\config\skills\` or `<project>\.agents\skills\`.
- **PowerShell:** `New-Item -ItemType Directory -Force "$env:USERPROFILE\.gemini\config\skills" | Out-Null; Copy-Item -Recurse -Force .\apache-superset-expert "$env:USERPROFILE\.gemini\config\skills\"`

Other agents (Claude Code, Codex, Cursor, Gemini CLI): change the target folder (e.g. `.claude/skills`). Restart the agent after installing.
