# Changelog - MCP Builder 🛠️⚡

## [0.9.0-beta] - 2026-12-16

### Added
- **Integração obrigatória com `agent-reach`** (`Panniantong/agent-reach`) como skill companheira: pesquisa na internet sem taxas de API (Web, GitHub, YouTube, Reddit, X/Twitter, Bilibili) quando o agente não tem conhecimento sobre a tarefa de construção/desenvolvimento de skills ou MCP.
- Nova referência [`references/agent-reach-web-research.md`](references/agent-reach-web-research.md): guia de uso, pipeline obrigatório e ferramentas MCP.
- Atualização no `SKILL.md`: `agent-reach` e `find-skills` adicionados como skills companheiras obrigatórias; versão `v0.9.0-beta`.
- Pipeline de pesquisa obrigatório: 1) `find-skills` para skills existentes, 2) `agent-reach` para pesquisa na internet quando não há conhecimento.

## [0.8.0-beta] - 2026-12-15

### Added / Adicionado
- **Especificação Oficial MCP `2026-07-28` & Compatibilidade Dual-Era (`references/especificacao-oficial-mcp-2026.md`):**
  - Arquitetura *stateless* sem handshake `initialize` e sem `Mcp-Session-Id`, RPC `server/discover` com probe de fallback automático para `2025-11-25`, metadados por requisição em `params._meta` (incluindo OpenTelemetry `traceparent`/`tracestate`/`baggage` e `logLevel` por chamada), **Multi Round-Trip Requests (MRTR — `resultType: "input_required"`)**, `subscriptions/listen`, `CacheableResult` (`ttlMs` + `cacheScope`), JSON Schema 2020-12 em `inputSchema`/`outputSchema`, `structuredContent` para qualquer valor JSON, headers `Mcp-Method`/`Mcp-Name` no Streamable HTTP, OAuth 2.1 (`iss` RFC 9207 + **Client ID Metadata Documents** + isolamento por `issuer`), extensão `io.modelcontextprotocol/tasks` (`tasks/get`, `tasks/update`), política de códigos `-32020..-32022` e registro de depreciações (`HTTP+SSE`, *Roots*, *Sampling*, *Logging* `SEP-2577` e DCR RFC 7591).
- **5 SDKs Oficiais `modelcontextprotocol/*` & Reference Servers (`references/sdks-oficiais-poliglotas-mcp.md`):**
  - Guias e exemplos executáveis para **`php-sdk`** (`mcp/sdk` — PHP Foundation + Symfony, `#[McpTool]`, `#[McpResource]`), **`typescript-sdk` v2** (`@modelcontextprotocol/server` & `@modelcontextprotocol/client` + middlewares `node`/`express`/`fastify`/`hono` e Standard Schema Zod v4), **`python-sdk` v2** (`mcp[cli]`, `MCPServer`, `Client`, `structured_content`), **`go-sdk` v1.7.0+** (`mcp`, `auth`, `oauthex`, `extensions/skills`), **`rust-sdk` 3.x** (`rmcp` + `rmcp-macros`, `ClientLifecycleMode::Auto`) e os 7 servidores de referência ativos em `modelcontextprotocol/servers` + `registry.modelcontextprotocol.io`.
- **MCP Inspector v2, MCP Bundles (`.mcpb`) & Skills Over MCP (`references/inspector-mcpb-e-ext-skills.md`):**
  - Cobertura das 4 interfaces do `@modelcontextprotocol/inspector` v2 (Web, `--cli`, `--tui` e `mcpdo`) e blindagem contra `~/.mcp-inspector/secrets.json` em máquinas headless;
  - Empacotamento desktop 1-clique com **MCPB (`@anthropic-ai/mcpb`, substituto oficial do DXT `.dxt`)** e schema `manifest.json` `v0.3` (`node`, `uv`, `python`, `binary`);
  - Extensão oficial **Skills Over MCP (`io.modelcontextprotocol/skills` — `SEP-2640` / `modelcontextprotocol/ext-skills`)** com esquema `skill://`, métodos `skills/list`, `skills/get`, `resources/directory/read`, verificação de digests e consentimento fresco para skills aninhadas.
- Atualização de `SKILL.md`, `README.md` (com seção padronizada `## Instalação / Installation` multi-OS), `cheatsheet.md`, `patterns.md` e `glossary.md`.

## [0.7.1-beta] - 2026-12-10

### Fixed
- Regra **Zero Janelas Novas & Execução Sequencial** (Windows/Linux/macOS) e `headless-shim` (`CREATE_NO_WINDOW`) em scripts Python (#8, #9).

Todas as alterações notáveis na skill **mcp-builder** serão documentadas neste arquivo.

O formato é baseado no [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/) e adere ao [Semantic Versioning](https://semver.org/lang/pt-BR/).

---

## [0.7.0-beta] - 2026-12-09

### Added / Adicionado
- **Publicação Open-Source de Servidores MCP & Companion Skills (`references/publicacao-opensource-mcp-e-skills.md`):**
  - Empacotamento zero-friction (`npx`, `uvx`, GHCR/GitHub Releases), divulgação em registries (`registry.modelcontextprotocol.io`, `skills.sh`, `mcpmarket.com`, `smithery.ai`) e integração com o guia oficial Vercel Agent Skills (`npx skills add <owner>/<repo>`).

---

## [0.4.0-beta] - 2026-11-13

### Added / Adicionado
- **Integração com `GoogleChrome/modern-web-guidance` e WebMCP:**
  - Diretrizes para arquitetura híbrida de servidores MCP conectando-se a endpoints WebMCP (`agentic-forms` e `agentic-javascript-tools`).
  - Auditoria automatizada de adaptadores e bridges web via `modern-web-guidance legacy-scan <path>`.

---

## [0.3.0-beta] - 2026-11-13

### Added / Adicionado
- **Suporte a Code Mode (Programmatic Tool Calling) e OWASP MCP Top 10:**
  - Orientação e templates para gateways MCP de 2 ferramentas (`search` + `execute`) para grandes catálogos de APIs, economizando até 95% de tokens de contexto.
  - Padronização de erros operacionais de ferramentas com `"isError": true` em `result.content` (em conformidade com a especificação JSON-RPC do MCP).
  - Blindagem contra ataques de Tool Poisoning e injeções de prompt indiretas em descrições de ferramentas.

---

## [0.2.0-beta] - 2026-11-09

### Added / Adicionado
- **Auditoria Adversarial Cloudflare & Anti-Alucinação NVIDIA:** Diretrizes obrigatórias de segurança via cloudflare/security-audit-skill e blindagem contra esquemas/números inexistentes com NVIDIA/auto-ontology.

---

## [0.1.0-beta] - 2026-11-04

### Adicionado / Added
- **Fundação da Skill (`mcp-builder`):**
  - Diretrizes mestras no `SKILL.md` para agentes de IA atuarem como engenheiros e arquitetos de protocolos MCP.
  - Espelhamento automático para o diretório `.agents/skills/mcp-builder/SKILL.md`.
- **Security Shield (Blindagem de Segurança e Anti-Prompt Injection):**
  - Motor de detecção e contenção de injeções de prompt (`security/prompt_shield.py`), jailbreaks e escapes de delimitadores em documentações de entrada.
  - Scanner de credenciais e alta entropia para prevenir vazamento acidental de tokens e API keys.
  - Analisador estático (SAST) para validar código de MCPs gerados contra falhas de segurança (SQLi, XSS, Path Traversal, SSRF, Command Injection).
- **Adapters de Código Multilinguagem:**
  - **PHP 8.4+ Adapter**: Suporte a tipagem estrita, classes `readonly`, enums, FlightPHP v3 e JSON-RPC 2.0 via `stdio`.
  - **Python 3.12+ Adapter**: Async-first, suporte a stdio puro e FastMCP.
  - **Node.js 22+ Adapter**: Padrão ECMAScript Modules (ESM) nativo sem dependências inchadas.
  - **TypeScript 5+ Adapter** (`adapters/typescript_adapter.py`): Geração com interfaces estritas para schemas, requisições e respostas JSON-RPC 2.0.
  - **Go 1.22+ Adapter** (`adapters/go_adapter.py`): Standard library pura (`bufio`, `encoding/json`), buffer de 10MB para payloads grandes e concorrência nativa.
  - **Rust 2021+ Adapter** (`adapters/rust_adapter.py`): Segurança estrita de tipos e memória com `serde` e `serde_json`, locking de I/O em stdout e compilação de binário de alta performance.
- **Fail-Safe & Auto Issue Reporter (`scripts/issue_reporter.py`):**
  - Monitoramento de falhas em tempo de compilação ou teste de handshake do servidor MCP.
  - Comunicação transparente ao usuário no chat com abertura automática em segundo plano de Issue no repositório GitHub oficial (`CharlesCorreaDev/skills-ai`) com diagnóstico estruturado e proposta de solução.
- **Self-Updater & Monitor de Atualizações (`scripts/check_updates.py`):**
  - Verificação de novas versões da skill no GitHub Releases com cache TTL e notificação ao usuário.
- **Configurador de MCPs Externos (`scripts/configure_external_mcp.py`):**
  - Assistente para configuração automática de MCPs no Antigravity IDE (`mcp_config.json`), Claude Desktop e Cursor.
- **Documentação de Engenharia:**
  - `cheatsheet.md`: Tabela rápida de templates, métodos JSON-RPC e validações.
  - `patterns.md`: Padrões arquiteturais de servidores MCP (stdio vs sse, buffer pooling, sanitização de inputs).
  - `glossary.md`: Glossário técnico com os principais termos da especificação Model Context Protocol.
