# Logs (LogRestApi)

> Tag OpenAPI original: `LogRestApi` — 4 endpoint(s).

Acessar logs de auditoria e histórico de atividades.

[← Voltar ao índice da API](README.md) · [Autenticação](../autenticacao.md) · [Schemas](schemas.md)

## Resumo

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/log/`](#get-api-v1-log) | Listar logs |
| `POST` | [`/api/v1/log/`](#post-api-v1-log) | POST /api/v1/log/ |
| `GET` | [`/api/v1/log/recent_activity/`](#get-api-v1-log-recent-activity) | Obter dados de atividade recente de um usuário |
| `GET` | [`/api/v1/log/{pk}`](#get-api-v1-log-pk) | Obter informações detalhadas de um log |

---

<a id="get-api-v1-log"></a>

## GET /api/v1/log/

**Listar logs**

<sub>Original: _Get a list of logs_</sub>

Lista logs; use parâmetros de consulta Rison ou JSON para filtrar, ordenar, paginar e selecionar colunas e metadados específicos.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `q` | query | [`get_list_schema`](schemas.md#get-list-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `count`: number, `description_columns`: object, `ids`: array<string>, `label_columns`: object, `list_columns`: array<string>, `list_title`: string, `order_columns`: array<string>, `result`: array<[`LogRestApi.get_list`](schemas.md#logrestapi-get-list)> } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-log"></a>

## POST /api/v1/log/

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

_Model schema_

- `application/json` → [`LogRestApi.post`](schemas.md#logrestapi-post)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `201` | Criado | `application/json` → { `id`: string, `result`: [`LogRestApi.post`](schemas.md#logrestapi-post) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-log-recent-activity"></a>

## GET /api/v1/log/recent_activity/

**Obter dados de atividade recente de um usuário**

<sub>Original: _Get recent activity data for a user_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `user_id` | path | integer | sim | The id of the user |
| `q` | query | [`get_recent_activity_schema`](schemas.md#get-recent-activity-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → [`RecentActivityResponseSchema`](schemas.md#recentactivityresponseschema) |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-log-pk"></a>

## GET /api/v1/log/{pk}

**Obter informações detalhadas de um log**

<sub>Original: _Get a log detail information_</sub>

Obtém um item do modelo.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |
| `q` | query | [`get_item_schema`](schemas.md#get-item-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `description_columns`: object, `id`: string, `label_columns`: object, `result`: [`LogRestApi.get`](schemas.md#logrestapi-get), `show_columns`: array<string>, `show_title`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

