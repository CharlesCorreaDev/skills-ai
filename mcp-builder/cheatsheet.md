# MCP Builder - Cheatsheet & Tabela Rápida (`2026-07-28` + Retrocompatibilidade `2025-11-25`) 🛠️⚡

## 1. Era Moderna Stateless (`2026-07-28` — Latest)

### 1.1 Descoberta (`server/discover` — substitui `initialize`)
```json
// Requisição do Cliente (probe inicial ou descoberta explícita)
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "server/discover",
  "params": {
    "_meta": {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientCapabilities": {},
      "io.modelcontextprotocol/clientInfo": { "name": "antigravity", "version": "2.0.0" }
    }
  }
}

// Resposta do Servidor (CacheableResult obrigatório: ttlMs + cacheScope + resultType)
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "resultType": "complete",
    "ttlMs": 300000,
    "cacheScope": "public",
    "protocolVersions": ["2026-07-28", "2025-11-25"],
    "serverInfo": { "name": "meu-servidor-mcp", "version": "1.0.0" },
    "capabilities": {
      "tools": {},
      "resources": {},
      "extensions": {
        "io.modelcontextprotocol/skills": { "directoryRead": true }
      }
    }
  }
}
```

### 1.2 Chamada Stateless de Tool (`tools/call` — JSON Schema 2020-12 & `structuredContent`)
```json
// Em Streamable HTTP POST /mcp, enviar também headers: Mcp-Method: tools/call e Mcp-Name: somar_centavos
{
  "jsonrpc": "2.0",
  "id": 2,
  "method": "tools/call",
  "params": {
    "name": "somar_centavos",
    "arguments": { "a": 1050, "b": 450 },
    "_meta": {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientCapabilities": {}
    }
  }
}

// Resposta (resultType obrigatório em 2026-07-28; structuredContent aceita qualquer JSON válido)
{
  "jsonrpc": "2.0",
  "id": 2,
  "result": {
    "resultType": "complete",
    "content": [{ "type": "text", "text": "1500" }],
    "structuredContent": { "total_centavos": 1500 }
  }
}
```

---

## 2. Era Handshake (`2025-11-25` / `2024-11-05` — Fallback Legado)

```json
// 1) initialize -> 2) notifications/initialized -> 3) tools/list & tools/call
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "initialize",
  "params": {
    "protocolVersion": "2025-11-25",
    "capabilities": {},
    "clientInfo": { "name": "antigravity", "version": "1.0.0" }
  }
}
```

---

## 3. Comandos Rápidos: SDKs Oficiais, Inspector v2 & MCPB (`.mcpb`)

| Tarefa | Comando Oficial |
|---|---|
| **PHP SDK Oficial** | `composer require mcp/sdk symfony/finder` |
| **TypeScript SDK v2** | `npm install @modelcontextprotocol/server zod` *(HTTP: `@modelcontextprotocol/hono` ou `node`)* |
| **Python SDK v2** | `uv add "mcp[cli]"` · Dev UI: `uv run mcp dev server.py` · HTTP: `uv run mcp run server.py --transport streamable-http` |
| **Go SDK v1.7+** | `go get github.com/modelcontextprotocol/go-sdk/mcp@latest` |
| **Rust SDK 3.x (`rmcp`)** | `cargo add rmcp --features server tokio serde schemars` |
| **Inspector v2 (Web / CLI / TUI / `mcpdo`)** | `npx @modelcontextprotocol/inspector` · `--cli` · `--tui` · `npx -p @modelcontextprotocol/inspector mcpdo --help` |
| **MCP Bundles (`.mcpb`, ex-DXT)** | `npm install -g @anthropic-ai/mcpb && mcpb init && mcpb pack` |
