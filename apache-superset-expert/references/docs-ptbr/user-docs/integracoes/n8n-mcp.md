# n8n + MCP server do Superset

Há duas formas de usar o MCP do Superset no n8n:

| Forma | Node | Quando usar |
| --- | --- | --- |
| **Agente de IA** | *AI Agent* + **MCP Client Tool** | Perguntas livres em linguagem natural ("qual filial mais cresceu este mês?"): o modelo escolhe e encadeia as ferramentas |
| **Chamada direta** | *HTTP Request* (JSON-RPC) + *Code* | Fluxos fixos e auditáveis: você define exatamente qual ferramenta chamar e com quais argumentos |

Workflows prontos (pasta [`n8n/`](./n8n/)):

| Arquivo | Conteúdo |
| --- | --- |
| [`superset-mcp-agente-ia.json`](./n8n/superset-mcp-agente-ia.json) | Chat Trigger → AI Agent (Gemini + memória) com o MCP Client Tool apontando para o Superset |
| [`superset-mcp-http-request.json`](./n8n/superset-mcp-http-request.json) | Manual → HTTP Request `tools/call execute_sql` → Code que lê SSE/JSON e devolve as linhas |

## 1. Pré-requisitos

- MCP server do Superset rodando (`superset mcp run --port 5008`) e acessível a partir do n8n.
  Em Docker Compose, coloque os dois na mesma rede e use `http://superset-mcp:5008/mcp`
  (ajuste ao nome do seu serviço).
- Uma **API key** do Superset (recomendado) — ou um JWT aceito pela configuração
  `MCP_AUTH_ENABLED` — de um usuário de serviço com as permissões que o agente pode ter.
- n8n com o node **MCP Client Tool** que suporta *HTTP Streamable* (versões recentes do n8n;
  nas antigas só havia SSE, que o Superset não usa).
- Os workflows leem `SUPERSET_MCP_URL` de `$env`; se o acesso a variáveis de ambiente estiver
  bloqueado (`N8N_BLOCK_ENV_ACCESS_IN_NODE`), digite a URL direto no node.

Credencial no n8n: **Credentials → New → Bearer Auth**, nome `Superset API key`, token = API key.

## 2. Agente de IA com MCP Client Tool

```
[When chat message received] → [AI Agent] ─┬─ Chat Model:  Google Gemini (ou OpenAI, Anthropic, Ollama…)
                                           ├─ Memory:      Simple Memory (10 mensagens)
                                           └─ Tool:        MCP Client Tool → Superset
```

Configuração do **MCP Client Tool**:

| Campo | Valor |
| --- | --- |
| Endpoint | `http://superset-mcp:5008/mcp` (ou `https://superset.suaempresa.com.br/mcp`) |
| Server Transport | **HTTP Streamable** |
| Authentication | **Bearer Auth** → credencial `Superset API key` |
| Tools to Include | **Selected** — escolha só o que o agente deve poder usar |

Sugestão de ferramentas para um agente **somente leitura**:
`health_check`, `get_catalog`, `list_datasets`, `get_dataset_info`, `list_charts`, `get_chart_info`,
`get_chart_data`, `list_dashboards`, `get_dashboard_info`, `list_metrics`, `get_table`.
Acrescente `execute_sql`, `generate_chart` e `generate_explore_link` se ele puder rodar SQL e montar
prévias de gráficos. Deixe de fora as de exclusão/edição (`delete_chart`, `update_dataset_metric`…)
a menos que seja realmente necessário. O workflow de exemplo já vem com uma seleção — ajuste à sua
versão do Superset (os nomes aparecem no próprio node depois de conectar).

**System message** usada no exemplo (adapte):

> Você é um analista de dados com acesso ao Apache Superset via MCP. Responda em português do Brasil.
> Antes de criar gráficos, liste os datasets e confira as colunas. Nunca salve gráficos ou dashboards
> sem confirmação explícita do usuário. Mostre números formatados no padrão brasileiro.

Perguntas para testar:

- "Quais dashboards existem sobre vendas?"
- "Me mostre as colunas do dataset `vendas_aereo`."
- "Qual foi o total por filial no último mês? Use a camada semântica se houver métrica pronta."
- "Monte um gráfico de barras com o total por companhia aérea e me dê o link do Explore (não salve)."

Dicas:

- **Respostas grandes:** o Superset corta respostas acima do limite de tamanho; peça ao agente para
  filtrar, limitar linhas ou usar `get_table` com métricas agregadas.
- **Modelo:** escolha um modelo com bom suporte a *tool calling*; temperatura baixa (0–0.3) reduz
  chamadas erradas.
- **Exposição no Teams/Slack/WhatsApp:** troque o Chat Trigger por um Webhook (ou pelo trigger do
  canal) e passe o texto para o AI Agent; mantenha uma chave de sessão por usuário na memória.
- **Identidade por usuário:** a API key define *quem* consulta. Para que cada pessoa veja só os
  próprios dados, use uma API key por perfil (ex.: um workflow/credencial por papel) ou JWT por
  usuário via `MCP_AUTH_ENABLED` — o RBAC/RLS do Superset é aplicado ao dono do token.

### Se o MCP Client Tool der erro

Nodes de agente/LangChain às vezes falham com mensagens pouco claras. Antes de investigar a
abstração, teste a conexão "crua" com o workflow de chamada direta abaixo (ou com `curl`): se ele
funcionar, o problema está na configuração do node/modelo, não no Superset.

| Sintoma | Causa provável |
| --- | --- |
| `401` / "Unauthorized" | Credencial errada, API key revogada ou o MCP espera JWT (`MCP_AUTH_ENABLED`) e não reconhece a chave |
| "Could not connect" / timeout | URL sem `/mcp`, rede Docker diferente, ou proxy sem repassar `Authorization`/com buffering de SSE |
| `406 Not Acceptable` (chamada direta) | Faltou `Accept: application/json, text/event-stream` |
| Lista de ferramentas vazia | `Tools to Include` filtrando nomes inexistentes, ou escopos da API key restritivos |
| Agente "inventa" colunas | Instrua no system message a chamar `get_dataset_info` antes de consultar |

## 3. Chamada direta via HTTP Request

Como o MCP do Superset não exige sessão por padrão (`MCP_STATELESS_HTTP = True`), um único POST
com `tools/call` funciona — sem `initialize`.

**HTTP Request**:

| Campo | Valor |
| --- | --- |
| Method | `POST` |
| URL | `{{ $env.SUPERSET_MCP_URL }}` |
| Authentication | Generic → Bearer Auth → `Superset API key` |
| Header | `Accept: application/json, text/event-stream` |
| Body (JSON) | ver abaixo |
| Options → Response → Response Format | **Text** (a resposta costuma vir em SSE) |

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "execute_sql",
    "arguments": { "request": { "database_id": 1, "sql": "SELECT 1 AS teste" } }
  }
}
```

**Code** (lê SSE ou JSON e devolve uma linha por item):

```js
const raw = $input.first().json.data;
let msg;
if (typeof raw === 'string' && raw.includes('data:')) {
  const payloads = raw.split(/\r?\n\r?\n/)
    .map(ev => ev.split(/\r?\n/).filter(l => l.startsWith('data:')).map(l => l.slice(5).trim()).join('\n'))
    .filter(Boolean)
    .map(s => JSON.parse(s));
  msg = payloads.find(m => m.id !== undefined);
} else {
  msg = typeof raw === 'string' ? JSON.parse(raw) : raw;
}
if (msg.error) throw new Error(`JSON-RPC ${msg.error.code}: ${msg.error.message}`);
const res = msg.result;
if (res.isError) throw new Error((res.content ?? []).map(c => c.text).join(''));
const data = res.structuredContent ?? JSON.parse((res.content ?? []).map(c => c.text ?? '').join(''));
return (data.rows ?? [data]).map(r => ({ json: r }));
```

Troque `name`/`arguments` para chamar outras ferramentas (`get_chart_data`, `get_dashboard_data`,
`list_dashboards`…). O node Code não usa módulos restritos (`require`), então roda também em
runners self-hosted com restrições.

Se o seu MCP estiver com `MCP_STATELESS_HTTP = False`, faça antes um POST `initialize` com
**Include Response Headers** ligado, guarde o header `mcp-session-id` e envie-o como
`Mcp-Session-Id` nas chamadas seguintes (mais `notifications/initialized`).

## 4. Padrão recomendado: dados via MCP/API + texto via LLM

Para relatórios recorrentes (ex.: resumo semanal por gerente), costuma ser mais confiável e barato:

1. **Schedule** → buscar os dados com chamada direta (`get_dashboard_data`/`get_table`) ou pela
   [API REST](./n8n-api.md);
2. **Loop Over Items** por gerente/filial, com **Wait** entre iterações para respeitar limites do
   LLM e do banco;
3. **LLM** (chamada simples, sem agente) para redigir o texto;
4. enviar por e-mail/Teams.

Reserve o AI Agent com MCP para perguntas abertas, em que não dá para prever as consultas.
