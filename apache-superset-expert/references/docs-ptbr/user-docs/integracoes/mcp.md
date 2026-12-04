# MCP server do Superset: uso em PHP, Python, Rust, Go e Node.js

O Superset (5.0+) traz um servidor [Model Context Protocol](https://modelcontextprotocol.io/)
que expõe o Superset como **ferramentas** para agentes de IA: listar datasets, ler dados de
gráficos, rodar SQL, criar gráficos e dashboards, consultar a camada semântica etc. Qualquer
programa que fale MCP pode usar essas ferramentas — não só assistentes como Claude e ChatGPT.

> Visão do usuário final (prompts, ferramentas disponíveis, conexão do Claude/ChatGPT):
> [Usando IA com o Superset](../using-superset/using-ai-with-superset.md).

## 1. Subindo o servidor

O MCP roda como processo separado, ao lado do servidor web:

```bash
pip install fastmcp            # dependência do MCP server
superset mcp run --host 0.0.0.0 --port 5008
```

O endpoint fica em `http://<host>:5008/mcp`. Configuração mínima no `superset_config.py`:

```python
MCP_SERVICE_HOST = "0.0.0.0"
MCP_SERVICE_PORT = 5008
MCP_SERVICE_URL = "https://superset.suaempresa.com.br"  # base pública para os links gerados

# Desenvolvimento local (sem autenticação, tudo roda como esse usuário):
# MCP_AUTH_ENABLED = False
# MCP_DEV_USERNAME = "admin"
```

Atrás de um proxy (Nginx/Caddy), encaminhe `/mcp` para a porta 5008 **repassando o header
`Authorization`** e desligue o buffering para SSE (`proxy_buffering off;`).

## 2. Autenticação

Toda requisição leva `Authorization: Bearer <token>`. O token pode ser:

| Tipo | Configuração | Quando usar |
| --- | --- | --- |
| **API key do Superset** | `FAB_API_KEY_ENABLED = True` (+ feature flag) | Scripts, n8n, integrações de serviço. Pode ter **escopos** (ex.: `superset:dashboard:read`, `superset:chart:write`, `superset:sqllab:write`) que o MCP aplica além do RBAC |
| **JWT do seu IdP** | `MCP_AUTH_ENABLED = True` + `MCP_JWT_ALGORITHM` e `MCP_JWKS_URI` (RS256) ou `MCP_JWT_SECRET` (HS256), `MCP_JWT_ISSUER`, `MCP_JWT_AUDIENCE`, `MCP_REQUIRED_SCOPES` | Produção com SSO/OAuth; o `sub`/`email`/`username` do token precisa existir em `ab_user` |
| **Guest token** | `FEATURE_FLAGS["EMBEDDED_SUPERSET"]` + `MCP_EMBEDDED_GUEST_AUTH_ENABLED = True` | Chatbot ao lado de um dashboard incorporado; limitado a `MCP_GUEST_ALLOWED_TOOLS` |
| (nenhum) | `MCP_AUTH_ENABLED = False` + `MCP_DEV_USERNAME` | Só em desenvolvimento |

Em todos os casos vale o **RBAC do Superset** (`MCP_RBAC_ENABLED = True` por padrão): a ferramenta
só faz o que o usuário dono do token pode fazer na interface.

## 3. Como o protocolo funciona (para quem vai programar sem SDK)

O transporte é *Streamable HTTP*: **um único endpoint** que recebe `POST` com mensagens
JSON-RPC 2.0.

```
POST /mcp
Content-Type: application/json
Accept: application/json, text/event-stream     ← obrigatório incluir os dois
Authorization: Bearer <token>
Mcp-Session-Id: <id>                            ← só se o servidor devolveu um
```

Sequência típica:

| # | Mensagem | Observação |
| --- | --- | --- |
| 1 | `{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"meu-app","version":"1.0"}}}` | Resposta traz `serverInfo` e capacidades. Se vier o header `Mcp-Session-Id`, reenvie-o daí em diante |
| 2 | `{"jsonrpc":"2.0","method":"notifications/initialized"}` | Notificação (sem `id`); resposta `202` sem corpo |
| 3 | `{"jsonrpc":"2.0","id":2,"method":"tools/list"}` | Lista ferramentas e o `inputSchema` de cada uma; pode paginar com `nextCursor` |
| 4 | `{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"list_dashboards","arguments":{"request":{"page":1,"page_size":10}}}}` | Executa a ferramenta |

A resposta pode vir como JSON puro ou como **SSE** (`Content-Type: text/event-stream`):

```
event: message
data: {"jsonrpc":"2.0","id":3,"result":{"content":[{"type":"text","text":"{\"dashboards\":[...]}"}],"isError":false}}
```

Pontos importantes sobre o MCP do Superset:

- **Os argumentos vão dentro de `request`**: `{"request": {...}}`. Confira o `inputSchema` de
  cada ferramenta em `tools/list` — os campos podem mudar entre versões.
- **O resultado vem como texto JSON** em `content[0].text`. Com
  `MCP_STRUCTURED_OUTPUT_ENABLED = True`, vem também em `structuredContent`. Os clientes desta
  página tratam os dois casos.
- **Erros de ferramenta** chegam com `isError: true` (o HTTP continua 200). Erros de protocolo
  vêm em `error` (JSON-RPC). Token inválido → HTTP `401`.
- **Sem sessão por padrão** (`MCP_STATELESS_HTTP = True`): cada POST é independente e até uma
  chamada `tools/call` isolada funciona. Com `False`, o servidor devolve `Mcp-Session-Id` e, em
  Kubernetes, o balanceador precisa de afinidade por esse header.
- Listagens usam `page`/`page_size` (máx. 100) e respondem `has_next`; respostas grandes são
  cortadas para caber no contexto de um LLM — peça menos colunas/linhas.

Teste rápido com `curl`:

```bash
curl -sN -X POST "$SUPERSET_MCP_URL" \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -H "Authorization: Bearer $SUPERSET_MCP_TOKEN" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"health_check","arguments":{}}}'
```

## 4. Ferramentas mais usadas em integrações

| Ferramenta | Para quê | Argumentos (exemplo) |
| --- | --- | --- |
| `health_check` | Monitorar o servidor | `{}` |
| `get_catalog` | Inventário compacto e paginado de bancos/datasets/gráficos/dashboards | `{"request": {"asset_type": "dashboards", "page_size": 50}}` |
| `list_dashboards`, `list_charts`, `list_datasets` | Busca com filtros e paginação | `{"request": {"page": 1, "page_size": 20}}` |
| `get_chart_data` | Dados de um gráfico (JSON, CSV ou Excel) | `{"request": {"identifier": 42}}` |
| `get_dashboard_data` | Dados de todos os gráficos de um dashboard, respeitando filtros | `{"request": {"identifier": 10}}` |
| `execute_sql` | SQL com RBAC | `{"request": {"database_id": 1, "sql": "SELECT ..."}}` |
| `list_metrics` / `get_table` | Camada semântica: consultar por métrica e dimensão, sem SQL | ver [Usando IA](../using-superset/using-ai-with-superset.md) |
| `generate_chart` / `generate_explore_link` | Criar gráfico (prévia por padrão; `save_chart` para salvar) | conforme `get_chart_type_schema` |
| `generate_dashboard` | Criar dashboard com gráficos existentes | — |

A lista completa (com permissões exigidas) está na página do usuário e no guia do administrador.
Administradores podem esconder ferramentas com `MCP_DISABLED_TOOLS = {"execute_sql"}`.

## 5. Clientes de exemplo

Todos leem `SUPERSET_MCP_URL` (padrão `http://localhost:5008/mcp`) e `SUPERSET_MCP_TOKEN`, fazem o
handshake, listam as ferramentas e chamam `health_check`, `list_dashboards` e `execute_sql`. Foram
testados contra um mock em `fastmcp` nos modos com e sem sessão, com respostas SSE.

| Linguagem | Arquivo | Abordagem |
| --- | --- | --- |
| Python | [`python/superset_mcp_fastmcp.py`](./codigo/mcp/python/superset_mcp_fastmcp.py) | SDK `fastmcp` (o mesmo do servidor) |
| Python | [`python/superset_mcp_http.py`](./codigo/mcp/python/superset_mcp_http.py) | JSON-RPC "cru" com `requests` |
| Node.js | [`nodejs/superset-mcp-client.mjs`](./codigo/mcp/nodejs/superset-mcp-client.mjs) | SDK oficial `@modelcontextprotocol/sdk` |
| PHP | [`php/SupersetMcpClient.php`](./codigo/mcp/php/SupersetMcpClient.php) | `curl` + parser SSE |
| Go | [`go/supersetmcp`](./codigo/mcp/go/) | só biblioteca padrão |
| Rust | [`rust/src/lib.rs`](./codigo/mcp/rust/) | `reqwest` + `tokio` + `serde_json` |

### Python — SDK `fastmcp`

```python
import asyncio, json, os
from fastmcp import Client

async def main():
    async with Client(os.environ["SUPERSET_MCP_URL"], auth=os.environ["SUPERSET_MCP_TOKEN"]) as c:
        res = await c.call_tool("list_dashboards", {"request": {"page": 1, "page_size": 5}})
        data = res.structured_content or json.loads(res.content[0].text)
        for d in data["dashboards"]:
            print(d["id"], d["dashboard_title"])

asyncio.run(main())
```

`auth="<token>"` envia o header Bearer. A versão "crua" (`superset_mcp_http.py`) expõe a classe
`SupersetMCP` com `initialize()`, `list_tools()` e `call(nome, argumentos)` e é um bom ponto de
partida para entender o protocolo.

> O pacote oficial `mcp` mudou bastante na versão 2.x (`FastMCP` virou `MCPServer`, novo
> `Client`). O `fastmcp` mantém a API `Client(url, auth=...)` estável, por isso é o usado aqui.

### Node.js — `@modelcontextprotocol/sdk`

```js
import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StreamableHTTPClientTransport } from "@modelcontextprotocol/sdk/client/streamableHttp.js";

const transport = new StreamableHTTPClientTransport(new URL(process.env.SUPERSET_MCP_URL), {
  requestInit: { headers: { Authorization: `Bearer ${process.env.SUPERSET_MCP_TOKEN}` } },
});
const client = new Client({ name: "meu-app", version: "1.0.0" });
await client.connect(transport);

const r = await client.callTool({ name: "execute_sql",
  arguments: { request: { database_id: 1, sql: "SELECT 1 AS um" } } });
const data = r.structuredContent ?? JSON.parse(r.content[0].text);
console.log(data.rows);
await client.close();
```

### PHP

```php
require 'SupersetMcpClient.php';

$mcp = new SupersetMcpClient(getenv('SUPERSET_MCP_URL'), getenv('SUPERSET_MCP_TOKEN'));
$mcp->initialize();
$dash = $mcp->call('list_dashboards', ['request' => ['page' => 1, 'page_size' => 5]]);
foreach ($dash['dashboards'] as $d) {
    echo "#{$d['id']} {$d['dashboard_title']}\n";
}
```

A classe trata SSE e JSON, guarda `Mcp-Session-Id` quando existir e lança `RuntimeException` para
`401`, erros JSON-RPC e `isError`.

### Go

```go
c := supersetmcp.New(os.Getenv("SUPERSET_MCP_URL"), os.Getenv("SUPERSET_MCP_TOKEN"))
if _, err := c.Initialize(ctx); err != nil {
	log.Fatal(err)
}
var sql struct {
	Rows []map[string]any `json:"rows"`
}
err := c.CallTool(ctx, "execute_sql",
	map[string]any{"request": map[string]any{"database_id": 1, "sql": "SELECT 1"}}, &sql)
```

Módulo `exemplo/superset-mcp`; rode com `go run ./cmd/exemplo`. Para usar o SDK oficial em Go,
veja `github.com/modelcontextprotocol/go-sdk` (`mcp.StreamableClientTransport` com um
`http.Client` cujo `RoundTripper` injeta o header Bearer).

### Rust

```rust
use serde_json::json;
use superset_mcp::SupersetMcp;

let mcp = SupersetMcp::new(&url, Some(&token))?;
mcp.initialize().await?;
let dash = mcp.call_tool("list_dashboards", json!({"request": {"page": 1, "page_size": 5}})).await?;
for d in dash["dashboards"].as_array().into_iter().flatten() {
    println!("#{} {}", d["id"], d["dashboard_title"]);
}
```

Rode com `cargo run --bin exemplo`. Alternativa com SDK: o crate `rmcp` (feature
`transport-streamable-http-client`).

## 6. Exemplo de uso: resumo diário com IA

Um padrão comum é combinar o MCP com um LLM sem um agente completo: o seu código decide quais
ferramentas chamar e o LLM só redige.

1. `get_dashboard_data` do dashboard de vendas (com o filtro do dia).
2. Envie o JSON ao LLM com um prompt fixo ("resuma variações relevantes em 5 tópicos").
3. Publique o texto no Teams/e-mail com o link do dashboard.

Quando quiser que o próprio modelo escolha as ferramentas (perguntas livres), use um agente —
veja [n8n + MCP](./n8n-mcp.md).

## 7. Segurança

- Prefira **API keys com escopos** de leitura (`superset:dashboard:read`, `superset:chart:read`)
  para integrações que só consultam; só dê `superset:sqllab:write` a quem precisa de SQL.
- Desative ferramentas desnecessárias (`MCP_DISABLED_TOOLS`) e mantenha `MCP_RBAC_ENABLED = True`.
- Publique o MCP só via HTTPS; nunca use `MCP_DEV_USERNAME` em ambiente exposto.
- Agentes podem executar ações de escrita (criar/excluir gráficos). Use um usuário de serviço
  com papel restrito e revise o que o agente pode fazer.
