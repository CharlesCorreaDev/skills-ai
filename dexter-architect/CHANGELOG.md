# Changelog

## [0.2.0-beta] - 2026-12-15

### Added / Adicionado
- **Pacote Obrigatório Expandido na Instalação (`scripts/dexter_sync.py` & `references/catalogo-skills-e-subagentes.md`):**
  - `install-repo --yes` agora encadeia obrigatoriamente (em 1 único processo sequencial headless sob teto de 35% CPU/RAM) a instalação das **35 skills companheiras** (`find-skills`, `hallmark`, `antialgorithm`, `superpowers`, `skill-creator` em `anthropics/skills` e `claude-plugins-official`, `webapp-testing`, `frontend-design`, `canva-skills`, `canvas-design`, `canva-design-feedback`, `web-artifacts-builder` em `open-design` e `claude-code-templates`, `content-strategy`, `obsidian-markdown`, `discordbot`, `skill-telegram`, `telegram-skills`, `dev-workflow-skill`, `TerminalSkills/skills`, `Power-Agent/PowerSkills`, além da suíte de tokens/SDD/TDD/SecOps) + **6 referências obrigatórias materializadas** (`Panniantong/agent-reach`, `MCP-Builder-ai/mcpbuilder-ai`, `upstash/context7`, `vinta/awesome-python`, `ohmyzsh/ohmyzsh`, `public-apis/public-apis`), com fallback direto de download de `SKILL.md` para monorepos profundamente aninhados.
- **Catálogo de Automação & n8n (`references/catalogo-skills-e-subagentes.md`):** inclusão oficial de [`n8n-io/skills`](https://github.com/n8n-io/skills/tree/main/skills) como referência dedicada para tarefas de automação e workflows n8n.

## [0.1.1-beta] - 2026-12-10

### Fixed
- Regra **Zero Janelas Novas & Execução Sequencial** (Windows/Linux/macOS) e `headless-shim` (`CREATE_NO_WINDOW`) em scripts Python (#8, #9).
- `dexter_sync.py`: injeta `NODE_OPTIONS` e `GOMAXPROCS` no `env` dos subprocessos em `cmd_install_companions`.

All notable changes to `dexter-architect` will be documented in this file.

## [0.1.0-beta] - 2026-12-10
### Added / Adicionado
- **PT-BR:** Skill `dexter-architect` (`v0.1.0-beta`) com personalidade metódica Dexter Morgan, comunicação em 3 tempos, protocolo Sem Rastros (*No-Trace*), 7 subagentes em `agents/`, memória episódica atômica (`dexter_memory.py` + MCP), instalador global (`dexter_sync.py`), auto-update + auto-issue (`skill_maintenance.py`), Servidor MCP TypeScript (Code Mode) e teto dinâmico de 35% CPU & RAM.
- **EN:** Released `dexter-architect` (`v0.1.0-beta`) featuring Dexter Morgan's methodical no-trace persona, 7 specialized subagents, atomic secret-redacting episodic memory, global `CharlesCorreaDev/skills-ai` installer, auto-update/auto-issue maintenance, TypeScript MCP server (Code Mode), and dynamic 35% CPU/RAM cap.
