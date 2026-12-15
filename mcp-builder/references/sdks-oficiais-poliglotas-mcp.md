# SDKs Oficiais Model Context Protocol (PHP, TypeScript v2, Python v2, Go & Rust) e Reference Servers

> *by Charles Corrêa — Ecossistema Skills AI (`mcp-builder`)*  
> *Fontes oficiais auditadas:* [`php-sdk`](https://github.com/modelcontextprotocol/php-sdk) · [`typescript-sdk`](https://github.com/modelcontextprotocol/typescript-sdk) · [`python-sdk`](https://github.com/modelcontextprotocol/python-sdk) · [`go-sdk`](https://github.com/modelcontextprotocol/go-sdk) · [`rust-sdk`](https://github.com/modelcontextprotocol/rust-sdk) · [`servers`](https://github.com/modelcontextprotocol/servers).

---

## Matriz Comparativa dos 5 SDKs Oficiais (`modelcontextprotocol/*`)

| Linguagem | Pacote Oficial | Revisão MCP Suportada | Destaques Arquiteturais |
|---|---|---|---|
| **PHP 8.2+ / 8.4+** | `mcp/sdk` (`mcp/server`, `mcp/client`, `mcp/schema`) | `2026-07-28` & `2025-11-25` | Colaboração oficial **PHP Foundation + Symfony**; atributos `#[McpTool]` e `#[McpResource]`, descoberta automática com `symfony/finder`. |
| **TypeScript / Node 22+ / Bun / Deno** | **v2:** `@modelcontextprotocol/server` & `@modelcontextprotocol/client` *(v1.x legado: `@modelcontextprotocol/sdk`)* | `2026-07-28` (v2) / `2025-11-25` (v1.x) | **Standard Schema** (Zod v4, Valibot, ArkType) + middlewares finos `@modelcontextprotocol/node`, `express`, `fastify`, `hono` com validação de header `Host`. |
| **Python 3.11+ / 3.12+** | `mcp` / `mcp[cli]` (v2) | `2026-07-28` & anteriores | `MCPServer` declarativo por *type hints* (zero JSON Schema manual), CLI integrada (`mcp dev`, `mcp run --transport streamable-http`) e `Client` assíncrono (`result.structured_content`). |
| **Go 1.22+** | `github.com/modelcontextprotocol/go-sdk` (`v1.7.0+`) | `2026-07-28` a `2024-11-05` | Subpacotes `mcp`, `jsonrpc`, `auth`, `oauthex` (`ProtectedResourceMetadata`) e suporte nativo opt-in à extensão **`extensions/skills`** (`SEP-2640`). |
| **Rust 2021+** | `rmcp` + `rmcp-macros` (3.x) | `2026-07-28` & `2025-11-25` | Runtime `tokio` + `serde` + `schemars` (JSON Schema 2020-12), `ClientLifecycleMode::{Discover, Auto, Initialize}`, tasks, caching e stateless HTTP. |

---

## 1. PHP Oficial — `modelcontextprotocol/php-sdk` (`php.sdk.modelcontextprotocol.io`)

```bash
composer require mcp/sdk symfony/finder
# Ou pacotes granulares: composer require mcp/server  |  composer require mcp/client
```

### Servidor e Cliente Idiomáticos em PHP 8.4+
```php
<?php
declare(strict_types=1);

require __DIR__ . '/vendor/autoload.php';

use Mcp\Server\Capability\Attribute\McpResource;
use Mcp\Server\Capability\Attribute\McpTool;
use Mcp\Server\Server;
use Mcp\Server\Transport\StdioTransport;

final class SecurityAuditTools
{
    /** Soma ou consolida score de risco em inteiros. */
    #[McpTool]
    public function riskScore(int $severity, int $exposure): int
    {
        return $severity * $exposure;
    }

    #[McpResource(uri: 'config://security/policy')]
    public function policy(): array
    {
        return ['max_cpu_ratio' => 0.35, 'zero_new_windows' => true];
    }
}

exit(Server::builder()
    ->setServerInfo('SecurityAuditMcp', '1.0.0')
    ->setDiscovery(__DIR__, ['.'], excludeDirs: ['vendor'])
    ->build()
    ->run(new StdioTransport()));
```
- **Integrações oficiais do ecossistema PHP:** `symfony/mcp-bundle`, `api-platform/mcp`, `drupal/mcp_server`, `josbeir/cakephp-synapse`, `bnomei/kirby-mcp` e `nette/mcp-inspector`.

---

## 2. TypeScript Oficial v2 — `modelcontextprotocol/typescript-sdk` (`ts.sdk.modelcontextprotocol.io/v2/`)

> **Atenção na Migração v1 → v2:** a linha **v2** dividiu o antigo pacote monolítico `@modelcontextprotocol/sdk` em **`@modelcontextprotocol/server`** e **`@modelcontextprotocol/client`** (mais adaptadores HTTP finos `@modelcontextprotocol/node`, `@modelcontextprotocol/express`, `@modelcontextprotocol/fastify` e `@modelcontextprotocol/hono`).

```bash
npm install @modelcontextprotocol/server zod
# Para Streamable HTTP: npm install @modelcontextprotocol/hono hono  (ou @modelcontextprotocol/node)
```

```typescript
import { McpServer } from '@modelcontextprotocol/server';
import { StdioServerTransport } from '@modelcontextprotocol/server/stdio';
import * as z from 'zod/v4';

const server = new McpServer({ name: 'dexter-audit-mcp', version: '1.0.0' });

server.registerTool(
  'inspect_endpoint',
  {
    description: 'Valida cabecalhos obrigatorios de um endpoint interno',
    inputSchema: z.object({ url: z.url() }),
  },
  async ({ url }) => ({
    content: [{ type: 'text', text: `Endpoint validado: ${url}` }],
  })
);

const transport = new StdioServerTransport();
await server.connect(transport);
```

---

## 3. Python Oficial v2 — `modelcontextprotocol/python-sdk` (`py.sdk.modelcontextprotocol.io`)

```bash
uv add "mcp[cli]"
# Inspecionar localmente: uv run mcp dev server.py
# Servir em producao HTTP: uv run mcp run server.py --transport streamable-http
```

```python
from mcp.server import MCPServer

mcp = MCPServer("PagamentosAudit")

@mcp.tool()
def calcular_split_bps(valor_centavos: int, bps: int) -> int:
    """Calcula parcela em centavos inteiros a partir de basis points (0..10000)."""
    return (valor_centavos * bps) // 10_000

@mcp.resource("policy://limits/{tier}")
def obter_limite(tier: str) -> str:
    """Retorna politica de limite para o tier informado."""
    return f"Tier {tier}: max_workers=35% CPU"
```

### Cliente Python v2 Consumindo `structured_content` via Streamable HTTP
```python
import asyncio
from mcp import Client

async def main() -> None:
    async with Client("http://127.0.0.1:8000/mcp") as client:
        res = await client.call_tool("calcular_split_bps", {"valor_centavos": 15000, "bps": 1500})
        print(res.structured_content)

asyncio.run(main())
```

---

## 4. Go Oficial `v1.7.0+` — `modelcontextprotocol/go-sdk`

```bash
go get github.com/modelcontextprotocol/go-sdk/mcp@latest
```

```go
package main

import (
	"context"
	"log"

	"github.com/modelcontextprotocol/go-sdk/mcp"
)

type HealthInput struct {
	Service string `json:"service" jsonschema:"nome do servico a verificar"`
}

type HealthOutput struct {
	Status string `json:"status" jsonschema:"estado operacional"`
}

func CheckHealth(ctx context.Context, req *mcp.CallToolRequest, in HealthInput) (*mcp.CallToolResult, HealthOutput, error) {
	return nil, HealthOutput{Status: in.Service + ":ok"}, nil
}

func main() {
	srv := mcp.NewServer(&mcp.Implementation{Name: "go-health-mcp", Version: "v1.0.0"}, nil)
	mcp.AddTool(srv, &mcp.Tool{Name: "check_health", Description: "Verifica saude do servico"}, CheckHealth)
	if err := srv.Run(context.Background(), &mcp.StdioTransport{}); err != nil {
		log.Fatal(err)
	}
}
```
- **Pacotes extras oficiais em Go:** `github.com/modelcontextprotocol/go-sdk/oauthex` (*Protected Resource Metadata*) e `github.com/modelcontextprotocol/go-sdk/extensions/skills` (descoberta, leitura de diretórios e verificação de digest da extensão `io.modelcontextprotocol/skills`).

---

## 5. Rust Oficial 3.x (`rmcp`) — `modelcontextprotocol/rust-sdk`

```bash
cargo add rmcp --features server tokio serde schemars
```
- Suporta `ClientLifecycleMode::Auto { preferred_versions: vec![ProtocolVersion::V_2026_07_28], legacy_version: Some(ProtocolVersion::V_2025_11_25) }` (faz probe `server/discover` com timeout de 10s e fallback automático para `initialize`), geração nativa de **JSON Schema 2020-12** via `schemars` e macros procedurais em `rmcp-macros`.

---

## 6. Servidores Oficiais de Referência (`modelcontextprotocol/servers`) & Registry

- **Catálogo Público Oficial:** para descoberta de servidores de produção de terceiros, consulte sempre o **[Official MCP Registry](https://registry.modelcontextprotocol.io/)**.
- **7 Reference Servers Ativos em `modelcontextprotocol/servers`:**
  1. `everything` (`@modelcontextprotocol/server-everything` — servidor de teste completo com tools, resources, prompts e `streamableHttp`);
  2. `fetch` (`uvx mcp-server-fetch` — extração web limpa para LLMs);
  3. `filesystem` (`@modelcontextprotocol/server-filesystem` — acesso a arquivos restrito por *allowlist* de diretórios);
  4. `git` (`uvx mcp-server-git` — leitura, busca e manipulação Git);
  5. `memory` (`@modelcontextprotocol/server-memory` — memória persistente em grafo de conhecimento);
  6. `sequentialthinking` (`@modelcontextprotocol/server-sequential-thinking`);
  7. `time` (`uvx mcp-server-time`).
  *(Servidores antigos como Brave Search, GitHub, GitLab, Postgres, Puppeteer, Redis, Sentry, Slack e SQLite foram movidos para `modelcontextprotocol/servers-archived` ou migrados para repositórios oficiais próprios dos respectivos fornecedores.)*
- **Regra Crítica no Windows (`npx` vs `uvx`):** em clientes desktop no Windows (ex.: Claude Desktop), entradas baseadas em `npx` devem usar `"command": "cmd", "args": ["/c", "npx", "-y", "@org/pacote"]`, enquanto entradas **`uvx` permanecem diretas** (`"command": "uvx", "args": ["mcp-server-git"]`), sempre respeitando execução headless (`CREATE_NO_WINDOW`) em automações.
