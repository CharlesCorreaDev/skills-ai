# API REST do Superset em PHP, Python, Rust, Go e Node.js

A API REST é a forma mais completa e previsível de integrar o Superset a outros sistemas.
Esta página reúne o que você precisa para usá-la nas cinco linguagens e mostra o **mesmo caso
de uso** implementado em cada uma.

- Referência completa dos endpoints: [Referência da API](../../api/README.md)
- Autenticação em detalhe (JWT, refresh, CSRF, API keys, guest token): [Autenticação](../../api/autenticacao.md)
- Filtros, paginação e o parâmetro `q` (Rison): [Rison, filtros e paginação](../../api/rison-filtros-paginacao.md)
- Coletânea de chamadas com `curl`: [Receitas](../../api/receitas.md)

## Clientes prontos

Cada cliente faz login (ou usa uma API key), renova o token automaticamente em `401`, busca e
reenvia o token CSRF com o cookie de sessão nas requisições que alteram estado, e expõe atalhos
para os casos mais comuns.

| Linguagem | Arquivo | Dependências | Guia |
| --- | --- | --- | --- |
| Python | [`superset_client.py`](../../api/exemplos/codigo/python/superset_client.py) | `requests` | [python.md](../../api/exemplos/python.md) |
| Node.js | [`superset-client.mjs`](../../api/exemplos/codigo/nodejs/superset-client.mjs) | nenhuma (Node 18+, `fetch`) | [nodejs.md](../../api/exemplos/nodejs.md) |
| PHP | [`SupersetClient.php`](../../api/exemplos/codigo/php/SupersetClient.php) | `ext-curl`, `ext-json` (PHP 8.1+) | [php.md](../../api/exemplos/php.md) |
| Go | [`go/superset`](../../api/exemplos/codigo/go/) | só biblioteca padrão | [go.md](../../api/exemplos/go.md) |
| Rust | [`rust/src/lib.rs`](../../api/exemplos/codigo/rust/) | `reqwest`, `tokio`, `serde` | [rust.md](../../api/exemplos/rust.md) |

Métodos disponíveis em todos (com o nome na convenção de cada linguagem):

| Método | Endpoint |
| --- | --- |
| `login` / refresh automático | `POST /api/v1/security/login`, `POST /api/v1/security/refresh` |
| `request` (genérico) | qualquer endpoint, com CSRF automático em POST/PUT/DELETE |
| `iter_list` / `ListAll` / `list_all` | `GET /api/v1/<recurso>/?q=(...)`, paginando até o fim |
| `chart_data` | `GET /api/v1/chart/{id}/data/` |
| `execute_sql` | `POST /api/v1/sqllab/execute/` |
| `guest_token` | `POST /api/v1/security/guest_token/` |
| `export_dashboards` | `GET /api/v1/dashboard/export/?q=!(...)` (ZIP) |

## O mesmo caso de uso nas cinco linguagens

**Cenário:** um job diário usa uma **API key** de conta de serviço para (1) listar os dashboards
publicados, (2) ler os dados do gráfico 42 e (3) rodar uma consulta no SQL Lab.

Variáveis de ambiente usadas em todos os exemplos:

```bash
export SUPERSET_URL=https://superset.suaempresa.com.br
export SUPERSET_API_KEY=...            # ou SUPERSET_USER / SUPERSET_PASSWORD
```

### Python

```python
import os
from superset_client import SupersetClient

sup = SupersetClient(os.environ["SUPERSET_URL"], api_key=os.environ["SUPERSET_API_KEY"])

# 1) dashboards publicados (paginação automática)
for d in sup.iter_list("dashboard", filters=[{"col": "published", "opr": "eq", "value": True}]):
    print(d["id"], d["dashboard_title"])

# 2) dados do gráfico 42 (usa o query_context salvo no gráfico)
payload = sup.chart_data(42)
rows = payload["result"][0]["data"]
print(len(rows), "linhas")

# CSV pronto para salvar
open("grafico42.csv", "wb").write(sup.chart_data(42, fmt="csv"))

# 3) SQL Lab síncrono
res = sup.execute_sql(1, "SELECT regiao, SUM(valor) AS total FROM vendas GROUP BY 1", limit=500)
print(res["data"][:3])
```

### Node.js

```js
import { SupersetClient } from './superset-client.mjs';

const sup = await SupersetClient.connect({
  baseUrl: process.env.SUPERSET_URL,
  apiKey: process.env.SUPERSET_API_KEY,
});

// 1) dashboards publicados
const q = "(filters:!((col:published,opr:eq,value:!t)),page:0,page_size:100)";
const { result: dashboards } = await sup.request('GET', '/api/v1/dashboard/', { params: { q } });
dashboards.forEach((d) => console.log(d.id, d.dashboard_title));

// 2) dados do gráfico 42
const payload = await sup.chartData(42);
console.log(payload.result[0].data.length, 'linhas');

// 3) SQL Lab síncrono
const res = await sup.executeSql(1, 'SELECT regiao, SUM(valor) AS total FROM vendas GROUP BY 1', { limit: 500 });
console.log(res.data.slice(0, 3));
```

### PHP

```php
<?php
require 'SupersetClient.php';

$sup = new SupersetClient(getenv('SUPERSET_URL'), apiKey: getenv('SUPERSET_API_KEY'));

// 1) dashboards publicados (generator que pagina sozinho)
foreach ($sup->iterList('dashboard', [['col' => 'published', 'opr' => 'eq', 'value' => true]]) as $d) {
    echo $d['id'], ' ', $d['dashboard_title'], PHP_EOL;
}

// 2) dados do gráfico 42
$payload = $sup->chartData(42);
echo count($payload['result'][0]['data']), " linhas\n";

// 3) SQL Lab síncrono
$res = $sup->executeSql(1, 'SELECT regiao, SUM(valor) AS total FROM vendas GROUP BY 1', limit: 500);
print_r(array_slice($res['data'], 0, 3));
```

### Go

```go
package main

import (
	"context"
	"fmt"
	"log"
	"os"

	"exemplo/superset-client/superset"
)

func main() {
	ctx := context.Background()
	sup, err := superset.New(ctx, superset.Config{
		BaseURL: os.Getenv("SUPERSET_URL"),
		APIKey:  os.Getenv("SUPERSET_API_KEY"),
	})
	if err != nil {
		log.Fatal(err)
	}

	// 1) dashboards publicados (ListAll pagina e chama a função para cada item)
	err = sup.ListAll(ctx, "dashboard",
		[]superset.Filter{{Col: "published", Opr: "eq", Value: true}}, 100,
		func(d map[string]any) error {
			fmt.Println(d["id"], d["dashboard_title"])
			return nil
		})
	if err != nil {
		log.Fatal(err)
	}

	// 2) dados do gráfico 42
	payload, err := sup.ChartData(ctx, 42)
	if err != nil {
		log.Fatal(err)
	}
	rows := payload["result"].([]any)[0].(map[string]any)["data"].([]any)
	fmt.Println(len(rows), "linhas")

	// 3) SQL Lab síncrono
	res, err := sup.ExecuteSQL(ctx, 1, "SELECT regiao, SUM(valor) AS total FROM vendas GROUP BY 1", "", 500)
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println(res.Data)
}
```

### Rust

```rust
use serde_json::json;
use superset_client::{Config, SupersetClient};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let sup = SupersetClient::connect(Config {
        base_url: std::env::var("SUPERSET_URL")?,
        username: String::new(),
        password: String::new(),
        provider: None,
        api_key: std::env::var("SUPERSET_API_KEY").ok(),
    })
    .await?;

    // 1) dashboards publicados
    let filtros = json!([{ "col": "published", "opr": "eq", "value": true }]);
    for d in sup.list_all("dashboard", filtros, 100).await? {
        println!("{} {}", d["id"], d["dashboard_title"]);
    }

    // 2) dados do gráfico 42
    let payload = sup.chart_data(42).await?;
    println!("{} linhas", payload["result"][0]["data"].as_array().map_or(0, |a| a.len()));

    // 3) SQL Lab síncrono
    let res = sup.execute_sql(1, "SELECT regiao, SUM(valor) AS total FROM vendas GROUP BY 1", None).await?;
    println!("{}", res["data"]);
    Ok(())
}
```

## Outros casos de uso frequentes

| Objetivo | Como fazer | Detalhes |
| --- | --- | --- |
| Alimentar uma planilha/ERP com os números de um gráfico | `GET /api/v1/chart/{id}/data/?format=csv` (ou `xlsx`) | Use `force=true` para ignorar o cache após a carga do DW |
| Consulta com filtros dinâmicos sem criar gráfico | `POST /api/v1/chart/data` com um `query_context` próprio | [Receitas §2](../../api/receitas.md) |
| Backup/promoção entre ambientes | `GET /api/v1/dashboard/export/?q=!(1,2,3)` e `POST /api/v1/dashboard/import/` | [Receitas §5](../../api/receitas.md) |
| Incorporar dashboard no seu portal | habilitar embedding (`POST /api/v1/dashboard/{id}/embedded`) + `guest_token` no backend + SDK `@superset-ui/embedded-sdk` | [Embedding](../using-superset/embedding.md) |
| Restringir dados por cliente/filial no embed | campo `rls` do guest token: `[{"clause": "filial = 'POA'"}]` | Escape aspas do valor! |
| Aquecer cache após carga | `PUT /api/v1/chart/warm_up_cache` | [Receitas §8](../../api/receitas.md) |
| Auditoria de uso | `GET /api/v1/log/` | requer permissão em Log |

## Boas práticas

- **Reaproveite a sessão HTTP.** O login e o token CSRF ficam vinculados ao cookie `session`;
  todos os clientes acima usam um "cookie jar" por instância. Crie um cliente por processo/job,
  não por requisição.
- **Trate 401 com refresh, não com novo login a cada chamada.** O access token expira (padrão:
  15 minutos); o refresh token dura mais.
- **Paginação:** `page_size` máximo costuma ser 100; percorra até `len(result) < page_size` ou até
  atingir `count`.
- **Timeouts:** consultas pesadas no SQL Lab devem usar `runAsync: true` (exige Celery +
  `RESULTS_BACKEND`) e consulta periódica de `GET /api/v1/query/?q=...`.
- **Erros:** respostas 4xx/5xx trazem `message` ou `errors[]` (com `error_type` e, às vezes,
  [códigos de issue](../using-superset/issue-codes.md)). Registre o corpo da resposta.
- **Segurança:** use HTTPS, contas de serviço com o mínimo de permissões e nunca exponha
  credenciais ou API keys no navegador; o frontend só deve receber guest tokens.

Para automatizar tudo isso sem código, veja [n8n + API REST](./n8n-api.md). Para dar acesso ao
Superset a um agente de IA, veja [MCP server](./mcp.md).
