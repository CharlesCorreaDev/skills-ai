# Glossário Técnico - Model Context Protocol & MCP Builder 📖

| Termo | Definição no Ecossistema MCP (`2026-07-28` & `2025-11-25`) |
| :--- | :--- |
| **Model Context Protocol (MCP)** | Padrão aberto baseado em JSON-RPC 2.0 que conecta aplicações de LLM (*Hosts*/*Clients*) a fontes de dados, ferramentas e workflows externos (*Servers*). |
| **`server/discover`** | RPC obrigatório introduzido na revisão `2026-07-28` (era *stateless*) para anunciar versões suportadas, identidade e `capabilities` sem handshake `initialize`. |
| **Streamable HTTP** | Transporte HTTP padrão para servidores MCP remotos/multi-cliente (endpoint único como `/mcp` com headers `Mcp-Method` e `Mcp-Name`), substituindo o antigo `HTTP+SSE` depreciado. |
| **Transport (`stdio`)** | Comunicação local por subprocesso via `stdin`/`stdout` (zero portas abertas; logs exclusivamente em `stderr`). |
| **MRTR (*Multi Round-Trip Requests*)** | Padrão `2026-07-28` (`SEP-2322`) em que o servidor retorna `resultType: "input_required"` + `inputRequests` e o cliente reenvia a requisição original com `inputResponses`. |
| **`CacheableResult`** | Contrato `2026-07-28` (`SEP-2549`) que exige `ttlMs` e `cacheScope` (`"public"` ou `"private"`) em listagens e leituras de recursos para reduzir polling. |
| **`structuredContent`** | Retorno tipado de uma tool validado contra `outputSchema` (JSON Schema 2020-12; aceita qualquer valor JSON válido desde `2026-07-28`). |
| **MCPB (`.mcpb`)** | *MCP Bundles* (antigo *DXT* `.dxt`): arquivo ZIP contendo servidor MCP local + `manifest.json` (`v0.3`) para distribuição e instalação desktop em 1 clique (`@anthropic-ai/mcpb`). |
| **`io.modelcontextprotocol/skills`** | Extensão oficial *Skills Over MCP* (`SEP-2640` / `modelcontextprotocol/ext-skills`) que serve diretórios `SKILL.md` (`agentskills.io`) sobre MCP Resources (`skill://`, `skills/list`, `skills/get`). |
| **MCP Inspector v2** | Ferramenta oficial `@modelcontextprotocol/inspector` para testes determinísticos via Web UI, `--cli`, `--tui` e daemon `mcpdo`. |
| **Security Shield** | Camada de blindagem do `mcp-builder` contra *Prompt Injection*, *Tool Poisoning*, vazamento de segredos e vulnerabilidades SAST. |
