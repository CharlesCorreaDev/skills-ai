# Changelog

## [0.1.1-beta] - 2026-12-10

### Fixed
- Regra **Zero Janelas Novas & Execução Sequencial** (Windows/Linux/macOS) e `headless-shim` (`CREATE_NO_WINDOW`) em scripts Python (#8, #9).
- `dexter_sync.py`: injeta `NODE_OPTIONS` e `GOMAXPROCS` no `env` dos subprocessos em `cmd_install_companions`.

All notable changes to `dexter-architect` will be documented in this file.

## [0.1.0-beta] - 2026-12-10
### Added / Adicionado
- **PT-BR:** Skill `dexter-architect` (`v0.1.0-beta`) com personalidade metódica Dexter Morgan, comunicação em 3 tempos, protocolo Sem Rastros (*No-Trace*), 7 subagentes em `agents/`, memória episódica atômica (`dexter_memory.py` + MCP), instalador global (`dexter_sync.py`), auto-update + auto-issue (`skill_maintenance.py`), Servidor MCP TypeScript (Code Mode) e teto dinâmico de 35% CPU & RAM.
- **EN:** Released `dexter-architect` (`v0.1.0-beta`) featuring Dexter Morgan's methodical no-trace persona, 7 specialized subagents, atomic secret-redacting episodic memory, global `CharlesCorreaDev/skills-ai` installer, auto-update/auto-issue maintenance, TypeScript MCP server (Code Mode), and dynamic 35% CPU/RAM cap.
