# Dashboard incorporado (Embedded)

> Tag OpenAPI original: `Embedded Dashboard` — 1 endpoint(s).

Configuração de dashboards incorporados.

[← Voltar ao índice da API](README.md) · [Autenticação](../autenticacao.md) · [Schemas](schemas.md)

## Resumo

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/embedded_dashboard/{uuid}`](#get-api-v1-embedded-dashboard-uuid) | Obter um log de agendamento de relatório |

---

<a id="get-api-v1-embedded-dashboard-uuid"></a>

## GET /api/v1/embedded_dashboard/{uuid}

**Obter um log de agendamento de relatório**

<sub>Original: _Get a report schedule log_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `uuid` | path | string | sim | The embedded configuration uuid |
| `uiConfig` | query | number | não | The ui config of embedded dashboard (optional). |
| `show_filters` | query | boolean | não | Show filters (optional). |
| `expand_filters` | query | boolean | não | Expand filters (optional). |
| `native_filters_key` | query | string | não | Native filters key to apply filters. (optional). |
| `permalink_key` | query | string | não | Permalink key to apply filters. (optional). |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: [`EmbeddedDashboardResponseSchema`](schemas.md#embeddeddashboardresponseschema) }; `text/html` → string |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

