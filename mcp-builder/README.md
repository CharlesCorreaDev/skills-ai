# MCP Builder — Model Context Protocol Architect & Security Shield 🛠️🛡️ (`v0.8.0-beta`)

> *by Charles Corrêa — Ecossistema Skills AI* · [SKILL.md](SKILL.md) · [Changelog](CHANGELOG.md) · [VERSION](VERSION)

---

## 🇧🇷 Português

### 📌 Visão Geral
O **MCP Builder** (`v0.8.0-beta`) é a suíte completa de engenharia, segurança, testes e empacotamento para servidores e clientes **Model Context Protocol (MCP)** alinhada à especificação oficial **`2026-07-28` (*Stateless Modern Era*)** com retrocompatibilidade automática para **`2025-11-25` (*Handshake Era*)**.

Cobre tanto os **5 SDKs Oficiais da organização `modelcontextprotocol`** quanto adaptadores nativos *zero-bloat*:
- **PHP 8.4+:** SDK oficial [`mcp/sdk`](https://github.com/modelcontextprotocol/php-sdk) (PHP Foundation + Symfony, `#[McpTool]`, `#[McpResource]`) + `adapters/Php84Adapter.php`.
- **TypeScript 5+ / Node.js 22+ / Bun / Deno:** SDK oficial **v2** [`@modelcontextprotocol/server` & `@modelcontextprotocol/client`](https://github.com/modelcontextprotocol/typescript-sdk) (Standard Schema Zod v4 + middlewares `node`, `express`, `fastify`, `hono`) + `adapters/typescript_adapter.py`.
- **Python 3.12+:** SDK oficial **v2** [`mcp[cli]`](https://github.com/modelcontextprotocol/python-sdk) (`MCPServer`, `Client`, `structured_content`) + `adapters/python_adapter.py`.
- **Go 1.22+:** SDK oficial `v1.7.0+` [`github.com/modelcontextprotocol/go-sdk`](https://github.com/modelcontextprotocol/go-sdk) (`mcp`, `auth`, `oauthex`, `extensions/skills`) + `adapters/go_adapter.py`.
- **Rust 2021+:** SDK oficial 3.x [`rmcp` + `rmcp-macros`](https://github.com/modelcontextprotocol/rust-sdk) (`tokio`, `schemars` JSON Schema 2020-12, `ClientLifecycleMode::Auto`) + `adapters/rust_adapter.py`.

### 🌐 Módulos e Referências Oficiais
| Módulo / Referência | Caminho | Cobertura |
| :--- | :--- | :--- |
| **Especificação MCP `2026-07-28`** | [`references/especificacao-oficial-mcp-2026.md`](references/especificacao-oficial-mcp-2026.md) | `server/discover`, `_meta`, MRTR (`input_required`), `subscriptions/listen`, `CacheableResult`, Streamable HTTP (`Mcp-Method`/`Mcp-Name`), OAuth 2.1 e depreciações (`SEP-2577`/`SEP-2596`) |
| **5 SDKs Oficiais & Reference Servers** | [`references/sdks-oficiais-poliglotas-mcp.md`](references/sdks-oficiais-poliglotas-mcp.md) | PHP, TypeScript v2, Python v2, Go v1.7+, Rust `rmcp` 3.x e `modelcontextprotocol/servers` |
| **Inspector v2, `.mcpb` & `ext-skills`** | [`references/inspector-mcpb-e-ext-skills.md`](references/inspector-mcpb-e-ext-skills.md) | `@modelcontextprotocol/inspector` (Web/`--cli`/`--tui`/`mcpdo`), MCP Bundles `.mcpb` (`manifest.json` v0.3) e `io.modelcontextprotocol/skills` (`SEP-2640`) |
| **Security Shield** | [`security/prompt_shield.py`](security/prompt_shield.py) | Defesa contra Prompt Injection, Tool Poisoning, vazamento de segredos e SAST |
| **Caminhos Multi-IDE & Publicação** | [`references/caminhos-mcp-multi-agente.md`](references/caminhos-mcp-multi-agente.md) · [`references/publicacao-opensource-mcp-e-skills.md`](references/publicacao-opensource-mcp-e-skills.md) | Configuração em 60+ clientes, `registry.modelcontextprotocol.io` e `skills.sh` |

---

## 🇺🇸 English

### 📌 Overview
**MCP Builder** (`v0.8.0-beta`) is a polyglot architecture, security hardening, deterministic testing, and packaging suite for **Model Context Protocol (MCP)** servers and clients compliant with the **`2026-07-28` stateless specification** and backward-compatible with **`2025-11-25`**, covering all 5 official SDKs (`php-sdk`, `typescript-sdk` v2, `python-sdk` v2, `go-sdk` v1.7+, `rust-sdk` `rmcp` 3.x), **MCP Inspector v2**, **MCP Bundles (`.mcpb`)**, and the official **Skills Over MCP (`io.modelcontextprotocol/skills`, SEP-2640)** extension.

---

## Instalação / Installation

### Via CLI Universal (Linux, macOS e Windows)
```bash
npx skills add CharlesCorreaDev/skills-ai --skill mcp-builder
```

### Instalação Manual por Sistema Operacional
- **Linux:** copie a pasta `mcp-builder` para `.agents/skills/mcp-builder` (no projeto) ou `~/.agents/skills/mcp-builder` (global).
- **macOS:** copie a pasta `mcp-builder` para `.agents/skills/mcp-builder` (no projeto) ou `~/.agents/skills/mcp-builder` (global).
- **Windows (PowerShell):** copie a pasta `mcp-builder` para `.agents\skills\mcp-builder` (no projeto) ou `$HOME\.agents\skills\mcp-builder` (global).
