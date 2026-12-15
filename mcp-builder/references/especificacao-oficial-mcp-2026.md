# Especificação Oficial Model Context Protocol (`2026-07-28` & Retrocompatibilidade `2025-11-25`)

> *by Charles Corrêa — Ecossistema Skills AI (`mcp-builder`)*  
> *Fontes primárias auditadas:* [`modelcontextprotocol/modelcontextprotocol`](https://github.com/modelcontextprotocol/modelcontextprotocol) · [Portal Oficial MCP](https://modelcontextprotocol.io/) · [MCP Specification `2026-07-28` (Latest)](https://modelcontextprotocol.io/specification/latest) · [Key Changes `2025-11-25` → `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

---

## 1. As Duas Eras do Protocolo MCP (Compatibilidade Dual)

O ecossistema MCP opera hoje em **duas eras de protocolo** sobre **JSON-RPC 2.0**. Os SDKs oficiais modernos (`php-sdk`, `typescript-sdk` v2, `python-sdk` v2, `go-sdk` v1.7+, `rust-sdk` `rmcp` 3.x) servem e consomem **ambas automaticamente**:

| Dimensão | Era *Handshake* (`2024-11-05` a `2025-11-25`) | Era Moderna *Stateless* (**`2026-07-28` — Latest**) |
|---|---|---|
| **Abertura de Conexão** | `initialize` + `notifications/initialized` | **Sem handshake** (requisições autocontidas e *stateless*) |
| **Descoberta** | Resultado de `initialize` | RPC obrigatório **`server/discover`** |
| **Versão e Capabilities** | Negociadas 1 vez na sessão (ou header `MCP-Protocol-Version`) | Declaradas **em cada requisição** via `params._meta` (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`, `clientInfo`) |
| **Sessão HTTP** | `Mcp-Session-Id` opcional | **Removido** (SEP-2567): qualquer worker/processo responde qualquer requisição; estado entre chamadas usa *handles* explícitos nos argumentos da tool |
| **Pedidos Servidor → Cliente** | Requisições JSON-RPC iniciadas pelo servidor (`sampling`, `roots`, `elicitation`) | **Multi Round-Trip Requests (MRTR — SEP-2322):** o servidor devolve `resultType: "input_required"` com `inputRequests`, e o cliente reenvia a chamada original com `inputResponses` |
| **Campo `resultType`** | Ausente (clientes modernos tratam ausência como `"complete"`) | **Obrigatório em todo resultado:** `"complete"` ou `"input_required"` |
| **Notificações de Mudança** | HTTP GET SSE + `resources/subscribe` / `unsubscribe` | **`subscriptions/listen`** (stream único POST-response opt-in para `toolsListChanged`, `promptsListChanged`, `resourcesListChanged`, `resourceSubscriptions` com `io.modelcontextprotocol/subscriptionId`) |
| **Cache de Metadados** | Sem contrato nativo | **`CacheableResult` obrigatório** (`ttlMs` + `cacheScope: "public" \| "private"`) em `server/discover`, `tools/list`, `prompts/list`, `resources/list`, `resources/read` e `resources/templates/list` (SEP-2549) |
| **Logging & Keepalive** | `ping` e `logging/setLevel` | `ping` e `logging/setLevel` **removidos**; nível de log é opt-in **por requisição** via `_meta["io.modelcontextprotocol/logLevel"]` |

### Probe Automático de Retrocompatibilidade (Cliente → Servidor)
Ao conectar (`stdio` ou `Streamable HTTP`), um cliente dual-era envia primeiro `server/discover` carimbado com `2026-07-28`:
1. Se receber `DiscoverResult` listando `2026-07-28` → opera no modo *Stateless Moderno*;
2. Se receber erro `-32022` (`UnsupportedProtocolVersion`) listando apenas revisões anteriores (ou erro/recusa de método desconhecido em servidor pré-2026) → faz **fallback transparente para o handshake `initialize` (`2025-11-25`)**;
3. Respostas HTTP `3xx`, `401` ou `403` falham imediatamente sem fallback silencioso.

---

## 2. Envelope Stateless, `_meta` e OpenTelemetry (`2026-07-28`)

Toda requisição na revisão `2026-07-28` carrega metadados padronizados em `params._meta`:
```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "consultar_cve",
    "arguments": { "cve_id": "CVE-2026-0001" },
    "_meta": {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientCapabilities": {},
      "io.modelcontextprotocol/clientInfo": { "name": "antigravity-host", "version": "2.0.0" },
      "io.modelcontextprotocol/logLevel": "warning",
      "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-00f067aa0ba902b7-01"
    }
  }
}
```
- **Observabilidade (SEP-414):** propague contexto distribuído OpenTelemetry nas chaves `traceparent`, `tracestate` e `baggage` dentro de `_meta`.
- **Ordem Determinística de `tools/list`:** servidores **DEVEM** retornar ferramentas sempre na mesma ordem determinística para maximizar *hit rate* de Prompt Cache nos provedores de LLM.

---

## 3. Transportes Padrão: `stdio` vs. `Streamable HTTP`

1. **`stdio` (Padrão Local / Subprocesso):**
   - O cliente inicia o servidor como subprocesso e troca mensagens JSON-RPC delimitadas por quebra de linha via `stdin` / `stdout` (zero portas TCP abertas).
   - **Regra Inviolável:** **nunca** escreva logs, banners ou warnings em `stdout` — envie tudo para `stderr`.
2. **`Streamable HTTP` (Padrão Remoto / Multi-Cliente — ex.: `POST /mcp`):**
   - Substitui definitivamente o antigo transporte `HTTP+SSE` (`/sse` + `/message`).
   - **Cabeçalhos HTTP de Roteamento Obrigatórios (SEP-2243):** requisições POST devem incluir **`Mcp-Method`** (ex.: `tools/call`) e, quando aplicável, **`Mcp-Name`** (nome da tool/prompt), facilitando roteamento em API Gateways/WAFs sem inspecionar o body; parâmetros de tool podem ser mapeados para headers via `x-mcp-header`.
   - **Sem Resumability SSE (`Last-Event-ID` removido):** se um stream cair no meio de uma requisição em voo, o cliente **deve** reemitir uma nova requisição com novo `id`.
   - **Mitigação de DNS Rebinding:** em servidores HTTP locais (`127.0.0.1`), valide sempre o header `Host` e `Origin`.

---

## 4. Tools, JSON Schema 2020-12, `structuredContent` e MRTR

- **JSON Schema 2020-12 Completo (SEP-2106):** `inputSchema` e `outputSchema` aceitam qualquer palavra-chave do JSON Schema 2020-12 (com limites seguros para `$ref` e `allOf`/`anyOf`/`oneOf`), e **`structuredContent`** pode retornar **qualquer valor JSON válido** (objeto, array, escalar ou booleano — antes de `2026-07-28` era restrito a objetos JSON).
- **Tool Annotations (Dicas Semânticas — nunca confie nelas isoladamente para segurança se o servidor não for confiável):** `readOnlyHint`, `destructiveHint`, `idempotentHint`, `openWorldHint`.
- **Erros de Execução vs. Erros de Protocolo:**
  - Falha de negócio/validação dentro da tool → resposta JSON-RPC normal com `"isError": true` em `result` para o modelo poder autocorrigir;
  - Violação de protocolo → objeto `error` JSON-RPC respeitando a **faixa oficial reservada**:
    - `-32602`: *Invalid Params* (usado também para *Resource Not Found* desde o SEP-2164, substituindo `-32002`);
    - `-32000` a `-32019`: reservado para uso específico de implementação/SDK;
    - `-32020` a `-32099`: reservado para a especificação MCP (`-32020` `HeaderMismatchError`, `-32021` `MissingRequiredClientCapability`, `-32022` `UnsupportedProtocolVersion`).
- **Multi Round-Trip Requests (MRTR — `resultType: "input_required"`):** quando uma tool precisa de confirmação/input adicional do usuário (*Elicitation*), o servidor retorna `InputRequiredResult` contendo `inputRequests` e um `requestState` opaco; o host coleta a resposta e reexecuta a chamada enviando `inputResponses`.

---

## 5. Autorização OAuth 2.1 e Extensão Oficial de Tasks

- **OAuth 2.1 & Metadados:**
  - Servidores de autorização devem incluir o parâmetro **`iss`** nas respostas de autorização (**RFC 9207**), e clientes MCP **DEVEM** validar `iss` antes de trocar o `code` por token (SEP-2468).
  - **Client ID Metadata Documents (PR #2858):** mecanismo preferencial de identificação de clientes OAuth no MCP, substituindo o DCR RFC 7591 (agora depreciado, mantido apenas como fallback para AS legados). Quando DCR for usado, clientes devem declarar `application_type` explícito (SEP-837).
  - **Isolamento Estrito de Credenciais por Issuer (SEP-2352):** clientes **DEVEM** indexar credenciais persistidas pelo identificador do `issuer` e **JAMAIS** reutilizar `client_id`/`client_secret` em outro Authorization Server.
- **Tasks de Longa Duração (`io.modelcontextprotocol/tasks` — SEP-2663):** movidas do core para extensão oficial; substituem o antigo bloqueio `tasks/result` por polling não bloqueante via **`tasks/get`** e envio de input intermediário via **`tasks/update`**.

---

## 6. Registro Oficial de Recursos Depreciados (Janela Mínima de 12 Meses — SEP-2596)

**NÃO adote em novos servidores ou clientes MCP:**
1. **Transporte `HTTP+SSE` legado** (`/sse` + POST separado) → use **Streamable HTTP** (`/mcp`).
2. **Roots, Sampling e Logging de protocolo (SEP-2577):**
   - Em vez de *Roots* → receba diretórios/arquivos explicitamente via parâmetros de tool, URIs de recursos ou configuração do servidor;
   - Em vez de *Sampling* (e `includeContext: "thisServer" | "allServers"`) → chame a API do provedor LLM diretamente no backend quando necessário;
   - Em vez de *Logging MCP* → grave em `stderr` (no `stdio`) ou exporte telemetria via **OpenTelemetry**.
3. **OAuth 2.0 DCR (RFC 7591)** como mecanismo primário → prefira **Client ID Metadata Documents**.
