# Widgets

> Tag OpenAPI original: `Widgets` — 7 endpoint(s).

Widgets reutilizáveis posicionados em canvases.

[← Voltar ao índice da API](README.md) · [Autenticação](../autenticacao.md) · [Schemas](schemas.md)

## Resumo

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/widget/`](#get-api-v1-widget) | Listar widgets |
| `POST` | [`/api/v1/widget/`](#post-api-v1-widget) | Criar um widget |
| `GET` | [`/api/v1/widget/_info`](#get-api-v1-widget-info) | Obter metadados sobre este recurso da API |
| `GET` | [`/api/v1/widget/related/{column_name}`](#get-api-v1-widget-related-column-name) | Obter dados de campos relacionados |
| `GET` | [`/api/v1/widget/{widget_uuid}`](#get-api-v1-widget-widget-uuid) | Obter um widget |
| `PUT` | [`/api/v1/widget/{widget_uuid}`](#put-api-v1-widget-widget-uuid) | Atualizar um widget |
| `DELETE` | [`/api/v1/widget/{widget_uuid}`](#delete-api-v1-widget-widget-uuid) | Excluir um widget |

---

<a id="get-api-v1-widget"></a>

## GET /api/v1/widget/

**Listar widgets**

<sub>Original: _Get a list of widgets_</sub>

Lista widgets salvos; use parâmetros de consulta Rison ou JSON para filtrar, ordenar, paginar e selecionar colunas e metadados específicos.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `q` | query | [`get_list_schema`](schemas.md#get-list-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `count`: number, `description_columns`: object, `ids`: array<string>, `label_columns`: object, `list_columns`: array<string>, `list_title`: string, `order_columns`: array<string>, `result`: array<[`WidgetRestApi.get_list`](schemas.md#widgetrestapi-get-list)> } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-widget"></a>

## POST /api/v1/widget/

**Criar um widget**

<sub>Original: _Create a widget_</sub>

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

_Widget schema_

- `application/json` → [`WidgetRestApi.post`](schemas.md#widgetrestapi-post)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `201` | Criado | `application/json` → { `result`: [`WidgetRestApi.get`](schemas.md#widgetrestapi-get) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |

---

<a id="get-api-v1-widget-info"></a>

## GET /api/v1/widget/_info

**Obter metadados sobre este recurso da API**

<sub>Original: _Get metadata information about this API resource_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `q` | query | [`get_info_schema`](schemas.md#get-info-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `add_columns`: object, `edit_columns`: object, `filters`: object, `permissions`: array<string> } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-widget-related-column-name"></a>

## GET /api/v1/widget/related/{column_name}

**Obter dados de campos relacionados**

<sub>Original: _Get related fields data_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `column_name` | path | string | sim |  |
| `q` | query | [`get_related_schema`](schemas.md#get-related-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → [`RelatedResponseSchema`](schemas.md#relatedresponseschema) |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-widget-widget-uuid"></a>

## GET /api/v1/widget/{widget_uuid}

**Obter um widget**

<sub>Original: _Get a widget_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `widget_uuid` | path | string (uuid) | sim |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: [`WidgetRestApi.get`](schemas.md#widgetrestapi-get) } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |

---

<a id="put-api-v1-widget-widget-uuid"></a>

## PUT /api/v1/widget/{widget_uuid}

**Atualizar um widget**

<sub>Original: _Update a widget_</sub>

Envie no header If-Match a revisão em que a alteração se baseia; uma revisão desatualizada é rejeitada com 409 e a revisão atual.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `widget_uuid` | path | string (uuid) | sim |  |
| `If-Match` | header | string | não |  |

**Corpo da requisição** (obrigatório)

_Widget schema_

- `application/json` → [`WidgetRestApi.put`](schemas.md#widgetrestapi-put)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: [`WidgetRestApi.get`](schemas.md#widgetrestapi-get) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `409` | Conflito |  |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |

---

<a id="delete-api-v1-widget-widget-uuid"></a>

## DELETE /api/v1/widget/{widget_uuid}

**Excluir um widget**

<sub>Original: _Delete a widget_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `widget_uuid` | path | string (uuid) | sim |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK |  |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |

