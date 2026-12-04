# Fontes de dados (Datasources)

> Tag OpenAPI original: `Datasources` — 6 endpoint(s).

Consultar metadados e valores de colunas de fontes de dados.

[← Voltar ao índice da API](README.md) · [Autenticação](../autenticacao.md) · [Schemas](schemas.md)

## Resumo

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/datasource/`](#get-api-v1-datasource) | Listar datasets e views semânticas combinados |
| `GET` | [`/api/v1/datasource/{datasource_type}/{datasource_id}`](#get-api-v1-datasource-datasource-type-datasource-id) | Obter metadados e capacidades de uma fonte de dados |
| `GET` | [`/api/v1/datasource/{datasource_type}/{datasource_id}/column/{column_name}/values/`](#get-api-v1-datasource-datasource-type-datasource-id-column-column-name-values) | Obter os valores possíveis de uma coluna da fonte de dados |
| `POST` | [`/api/v1/datasource/{datasource_type}/{datasource_id}/compatible`](#post-api-v1-datasource-datasource-type-datasource-id-compatible) | Obter métricas e dimensões compatíveis |
| `POST` | [`/api/v1/datasource/{datasource_type}/{datasource_id}/query`](#post-api-v1-datasource-datasource-type-datasource-id-query) | Consultar uma fonte de dados por suas definições semânticas |
| `POST` | [`/api/v1/datasource/{datasource_type}/{datasource_id}/validate_expression/`](#post-api-v1-datasource-datasource-type-datasource-id-validate-expression) | Validar uma expressão SQL contra uma fonte de dados |

---

<a id="get-api-v1-datasource"></a>

## GET /api/v1/datasource/

**Listar datasets e views semânticas combinados**

<sub>Original: _List datasets and semantic views combined_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `q` | query | [`get_list_schema`](schemas.md#get-list-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK |  |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-datasource-datasource-type-datasource-id"></a>

## GET /api/v1/datasource/{datasource_type}/{datasource_id}

**Obter metadados e capacidades de uma fonte de dados**

<sub>Original: _Get datasource metadata and capabilities_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `datasource_type` | path | string | sim |  |
| `datasource_id` | path | integer | sim |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: object } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |

---

<a id="get-api-v1-datasource-datasource-type-datasource-id-column-column-name-values"></a>

## GET /api/v1/datasource/{datasource_type}/{datasource_id}/column/{column_name}/values/

**Obter os valores possíveis de uma coluna da fonte de dados**

<sub>Original: _Get possible values for a datasource column_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `datasource_type` | path | string | sim | The type of datasource |
| `datasource_id` | path | integer | sim | The id of the datasource |
| `column_name` | path | string | sim | The name of the column to get values for |
| `q` | query | string | não | Optional substring search for SQL dataset columns and text semantic dimensions. Semantic non-text dimensions return the bounded page without server-side search. Case sensitivity follows the datasource or semantic provider. |
| `semantic_selection_version` | query | string | não | Identity version from the saved or explicitly initialized field selections. Required for versioned semantic views; never infer it from current datasource metadata for legacy selections. |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: array<oneOf(string, integer, number, boolean, object)>, `suggestions_status`: string (enum: `unavailable_versioned_view`) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `errors`: array<object>, `message`: string } |

---

<a id="post-api-v1-datasource-datasource-type-datasource-id-compatible"></a>

## POST /api/v1/datasource/{datasource_type}/{datasource_id}/compatible

**Obter métricas e dimensões compatíveis**

<sub>Original: _Get compatible metrics and dimensions_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `datasource_type` | path | string | sim |  |
| `datasource_id` | path | integer | sim |  |

**Corpo da requisição** (obrigatório)

- `application/json` → { `selected_dimensions`: array<string>, `selected_metrics`: array<string> }

Campos (`application/json`):

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `selected_dimensions` | array<string> |  |  |
| `selected_metrics` | array<string> |  |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: object } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |

---

<a id="post-api-v1-datasource-datasource-type-datasource-id-query"></a>

## POST /api/v1/datasource/{datasource_type}/{datasource_id}/query

**Consultar uma fonte de dados por suas definições semânticas**

<sub>Original: _Query a datasource by its semantic definitions_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `datasource_type` | path | string | sim |  |
| `datasource_id` | path | integer | sim |  |

**Corpo da requisição** (obrigatório)

- `application/json` → [`DatasourceQuerySchema`](schemas.md#datasourcequeryschema)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: array<object> }; `application/vnd.apache.arrow.stream` → string (binary) |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |

---

<a id="post-api-v1-datasource-datasource-type-datasource-id-validate-expression"></a>

## POST /api/v1/datasource/{datasource_type}/{datasource_id}/validate_expression/

**Validar uma expressão SQL contra uma fonte de dados**

<sub>Original: _Validate a SQL expression against a datasource_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `datasource_type` | path | string | sim | The type of datasource |
| `datasource_id` | path | integer | sim | The id of the datasource |

**Corpo da requisição** (obrigatório)

- `application/json` → { `clause`: string (enum: `WHERE`, `HAVING`), `expression`: string, `expression_type`: string (enum: `column`, `metric`, `where`, `having`) }

Campos (`application/json`):

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `clause` | string (enum: `WHERE`, `HAVING`) |  | SQL clause type for filter expressions |
| `expression` | string | sim | The SQL expression to validate |
| `expression_type` | string (enum: `column`, `metric`, `where`, `having`) |  | The type of SQL expression |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: array<object> } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

