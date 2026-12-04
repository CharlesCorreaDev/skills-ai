# Estado de filtros do dashboard

> Tag OpenAPI original: `Dashboard Filter State` — 4 endpoint(s).

Gerenciar o estado temporário de filtros de dashboards.

[← Voltar ao índice da API](README.md) · [Autenticação](../autenticacao.md) · [Schemas](schemas.md)

## Resumo

| Método | Caminho | Descrição |
|---|---|---|
| `POST` | [`/api/v1/dashboard/{pk}/filter_state`](#post-api-v1-dashboard-pk-filter-state) | Criar o estado de filtro de um dashboard |
| `GET` | [`/api/v1/dashboard/{pk}/filter_state/{key}`](#get-api-v1-dashboard-pk-filter-state-key) | Obter um valor de estado de filtro de um dashboard |
| `PUT` | [`/api/v1/dashboard/{pk}/filter_state/{key}`](#put-api-v1-dashboard-pk-filter-state-key) | Atualizar um valor de estado de filtro de um dashboard |
| `DELETE` | [`/api/v1/dashboard/{pk}/filter_state/{key}`](#delete-api-v1-dashboard-pk-filter-state-key) | Excluir um valor de estado de filtro de um dashboard |

---

<a id="post-api-v1-dashboard-pk-filter-state"></a>

## POST /api/v1/dashboard/{pk}/filter_state

**Criar o estado de filtro de um dashboard**

<sub>Original: _Create a dashboard's filter state_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |
| `tab_id` | query | integer | não |  |

**Corpo da requisição** (obrigatório)

- `application/json` → [`TemporaryCachePostSchema`](schemas.md#temporarycachepostschema)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `201` | Criado | `application/json` → { `key`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-dashboard-pk-filter-state-key"></a>

## GET /api/v1/dashboard/{pk}/filter_state/{key}

**Obter um valor de estado de filtro de um dashboard**

<sub>Original: _Get a dashboard's filter state value_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |
| `key` | path | string | sim |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `names`: object, `value`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="put-api-v1-dashboard-pk-filter-state-key"></a>

## PUT /api/v1/dashboard/{pk}/filter_state/{key}

**Atualizar um valor de estado de filtro de um dashboard**

<sub>Original: _Update a dashboard's filter state value_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |
| `key` | path | string | sim |  |
| `tab_id` | query | integer | não |  |

**Corpo da requisição** (obrigatório)

- `application/json` → [`TemporaryCachePutSchema`](schemas.md#temporarycacheputschema)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `key`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="delete-api-v1-dashboard-pk-filter-state-key"></a>

## DELETE /api/v1/dashboard/{pk}/filter_state/{key}

**Excluir um valor de estado de filtro de um dashboard**

<sub>Original: _Delete a dashboard's filter state value_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |
| `key` | path | string | sim | The value key. |
| `tab_id` | query | integer | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `message`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

