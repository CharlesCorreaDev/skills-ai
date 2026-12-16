---
name: mcp-builder
description: Gerador, blindador de segurança e configurador universal de servidores e clientes Model Context Protocol (MCP — revisão oficial 2026-07-28 stateless e retrocompatibilidade 2025-11-25) com SDKs oficiais para PHP 8.4+ (mcp/sdk), TypeScript v2 (@modelcontextprotocol/server & client), Python 3.12+ v2 (mcp[cli]), Go 1.22+ (go-sdk v1.7+) e Rust 2021+ (rmcp 3.x), além de MCP Inspector v2 (Web/CLI/TUI/mcpdo), empacotamento MCP Bundles (.mcpb, ex-DXT), extensão oficial Skills Over MCP (io.modelcontextprotocol/skills SEP-2640) e adaptadores zero-bloat. Use quando criar, auditar, testar, empacotar ou configurar servidores/clientes MCP em qualquer IDE ou runtime.
---

# MCP Builder 🔌🛠️
> *by Charles Corrêa — Ecossistema Skills AI* • **Suíte Federada de 10 Subagentes para Model Context Protocol (`v0.9.0-beta`)**
> 
> **Skills Companheiras Obrigatórias:** `find-skills` (busca de skills), `agent-reach` (pesquisa na internet sem taxas de API — Web, GitHub, YouTube, Reddit, X/Twitter, Bilibili).

[Documentação & Instalação](README.md) · [Changelog](CHANGELOG.md) · [VERSION](VERSION)

---

## 🏛️ Topologia dos 10 Subagentes Especializados

| # | Subagente | Responsabilidade Principal | Referências Sob Demanda |
|---|---|---|---|
| 1 | **Showrunner & Orquestrador MCP** | Triagem de escopo, era do protocolo (`2026-07-28` vs `2025-11-25`) e escolha entre SDK oficial vs zero-bloat | `SKILL.md`, [`references/arquitetura-subagentes-mcp-builder.md`](references/arquitetura-subagentes-mcp-builder.md) |
| 2 | **Specs, SDD, JSON Schema 2020-12 & Handoff** | Modela `inputSchema`/`outputSchema`, `structuredContent`, ordem determinística de `tools/list` e `CacheableResult` | [`references/especificacao-oficial-mcp-2026.md`](references/especificacao-oficial-mcp-2026.md), [`references/sdd-handoff-grillme-tdd.md`](references/sdd-handoff-grillme-tdd.md) |
| 3 | **Engenheiro de Protocolo (`stdio` & `Streamable HTTP`)** | `server/discover` + fallback `initialize`, `_meta`, MRTR (`input_required`), `subscriptions/listen`, headers `Mcp-Method`/`Mcp-Name` e OAuth 2.1 | [`references/especificacao-oficial-mcp-2026.md`](references/especificacao-oficial-mcp-2026.md), [`cheatsheet.md`](cheatsheet.md), [`patterns.md`](patterns.md) |
| 4 | **Desenvolvedor Poliglota (SDKs Oficiais & Adapters)** | Implementa em `mcp/sdk` (PHP), `@modelcontextprotocol/server` v2 (TS), `mcp[cli]` v2 (Python), `go-sdk` v1.7+ e `rmcp` 3.x (Rust) | [`references/sdks-oficiais-poliglotas-mcp.md`](references/sdks-oficiais-poliglotas-mcp.md), [`adapters/`](adapters/Php84Adapter.php) |
| 5 | **Blindador de Segurança (Security Shield)** | Defende contra Prompt Injection, Tool Poisoning, DNS Rebinding, vazamento de `.env` e `secrets.json` do Inspector | [`security/prompt_shield.py`](security/prompt_shield.py), [`patterns.md`](patterns.md) |
| 6 | **Auditor SAST & Tipagem Estrita** | Valida TypeScript strict / Standard Schema, PHPStan L9, Mypy strict, `go vet` e `cargo clippy` | [`patterns.md`](patterns.md) |
| 7 | **Conectividade Multi-IDE, `.mcpb` & `ext-skills`** | Configura 60+ clientes, empacota MCP Bundles (`.mcpb` `manifest.json` v0.3) e publica `io.modelcontextprotocol/skills` (`SEP-2640`) | [`references/inspector-mcpb-e-ext-skills.md`](references/inspector-mcpb-e-ext-skills.md), [`references/caminhos-mcp-multi-agente.md`](references/caminhos-mcp-multi-agente.md) |
| 8 | **QA Determinístico (`mcp-inspector` v2) & Latência** | Smoke tests via `npx @modelcontextprotocol/inspector --cli`, `--tui`, `mcpdo` e matriz de conformidade | [`references/inspector-mcpb-e-ext-skills.md`](references/inspector-mcpb-e-ext-skills.md) |
| 9 | **Guardião SemVer 2.0.0 & Publicação Registry** | Versionamento, `registry.modelcontextprotocol.io`, `skills.sh`, npm, PyPI, Packagist e Crates.io | [`references/publicacao-opensource-mcp-e-skills.md`](references/publicacao-opensource-mcp-e-skills.md) |
| 10 | **Documentador Técnico Bilíngue (PT-BR / EN)** | Mantém READMEs, glossário e guias multi-OS sob autoria de **Charles Corrêa** | [`README.md`](README.md), [`glossary.md`](glossary.md) |

---

## ⚡ Regras Canônicas & Portões Obrigatórios (Fast Gates)

1. **Conformidade MCP `2026-07-28` + Dual-Era:** Priorize os **SDKs oficiais** (que suportam `server/discover` stateless `2026-07-28` + fallback `initialize` `2025-11-25`). **Não utilize recursos depreciados** (`HTTP+SSE` legado `/sse`, *Roots*, *Sampling*, *Logging* de protocolo SEP-2577 ou DCR RFC 7591 como primário) em projetos novos; use **Streamable HTTP** (`/mcp` com `Mcp-Method`/`Mcp-Name`), parâmetros explícitos, OpenTelemetry (`_meta.traceparent`) e **Client ID Metadata Documents** (com validação de `iss` RFC 9207).
2. **Blindagem de Segurança & Zero Poluição `stdout`:** Nunca escreva logs em `stdout` no transporte `stdio` (use `stderr`). Sanitize entradas/saídas contra Prompt Injection, Tool Poisoning e bytes ANSI C1 (`0x80-0x9F`), valide headers `Host`/`Origin` em HTTP local e nunca deixe `~/.mcp-inspector/secrets.json` exposto em máquinas headless.
3. **JSON Schema 2020-12, `CacheableResult` & Ordem Determinística:** Declare `inputSchema` (e `outputSchema` / `structuredContent` quando aplicável) estritos, retorne `tools/list` em ordem determinística (otimizando Prompt Cache do LLM) e inclua `resultType`, `ttlMs` e `cacheScope` nas respostas `2026-07-28`. Erros de negócio de tools retornam `"isError": true` em `result`; erros de protocolo respeitam a faixa reservada (`-32602`, `-32020`..`-32022`).
4. **Empacotamento `.mcpb` & Skills Over MCP (`SEP-2640`):** Ao distribuir MCPs locais desktop, gere `manifest.json` `v0.3` com `@anthropic-ai/mcpb` (`mcpb pack`, preferindo `server.type: "node"`, `"uv"` ou `"binary"` — nunca `.dxt` antigo). Ao servir skills via MCP (`io.modelcontextprotocol/skills`), exponha `skill://<path>/SKILL.md`, valide digests e exija consentimento fresco para *nested skills*.
5. **Teto de 35% CPU & RAM, Zero Janelas Novas & SemVer:** Calcule dinamicamente `max_workers = max(1, floor(logical_cpus * 0.35))` e `max_ram_mb = floor(total_ram_mb * 0.35)`, execute tudo **headless/inline** em 1 processo sequencial (`CREATE_NO_WINDOW` no Windows), inclua `scripts/skill_maintenance.py`, mantenha autoria de **Charles Corrêa** e limpe artefatos temporários (*No-Trace* / `dexter_memory.py`).

---

## 📚 Índice Modular de Referências (Carregamento Sob Demanda)

- [Especificação Oficial MCP `2026-07-28` vs `2025-11-25` (`server/discover`, MRTR, `Streamable HTTP`, OAuth 2.1 e Depreciações)](references/especificacao-oficial-mcp-2026.md)
- [SDKs Oficiais Poliglotas (`php-sdk`, `typescript-sdk` v2, `python-sdk` v2, `go-sdk` v1.7+, `rust-sdk` `rmcp` 3.x) & Reference Servers](references/sdks-oficiais-poliglotas-mcp.md)
- [MCP Inspector v2 (Web/CLI/TUI/`mcpdo`), MCP Bundles (`.mcpb` v0.3) & Skills Over MCP (`io.modelcontextprotocol/skills` SEP-2640)](references/inspector-mcpb-e-ext-skills.md)
- [Cheatsheet JSON-RPC (`2026-07-28` & `2025-11-25`) e Comandos CLI](cheatsheet.md)
- [Padrões de Arquitetura, Transportes e Security Shield](patterns.md)
- [Glossário Técnico Oficial MCP](glossary.md)
- [Caminhos MCP Multi-Agente (60+ Clientes e Regra Windows `cmd /c npx` vs `uvx`)](references/caminhos-mcp-multi-agente.md)
- [Publicação Open-Source (`registry.modelcontextprotocol.io`, `.mcpb`, `skills.sh`, npm, PyPI, Packagist)](references/publicacao-opensource-mcp-e-skills.md)
- [Arquitetura dos 10 Subagentes](references/arquitetura-subagentes-mcp-builder.md) · [Metodologias SDD, Handoff, Grill-Me & TDD](references/sdd-handoff-grillme-tdd.md)
- [Pesquisa na Internet sem Taxas (`agent-reach`)](references/agent-reach-web-research.md)
- [Financeiro & Gestão Financeira](references/financeiro-gestao-financeira.md): Contabilidade, controladoria, tesouraria, fiscal, FP&A, automação financeira.
