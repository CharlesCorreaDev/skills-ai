# SQL Lab

> Tag OpenAPI original: `SQL Lab` — 7 endpoint(s).

Executar consultas SQL e gerenciar sessões do SQL Lab.

[← Voltar ao índice da API](README.md) · [Autenticação](../autenticacao.md) · [Schemas](schemas.md)

## Resumo

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/sqllab/`](#get-api-v1-sqllab) | Obter os dados de bootstrap da página do SQL Lab |
| `POST` | [`/api/v1/sqllab/estimate/`](#post-api-v1-sqllab-estimate) | Estimar o custo de execução da consulta SQL |
| `POST` | [`/api/v1/sqllab/execute/`](#post-api-v1-sqllab-execute) | Executar uma consulta SQL |
| `GET` | [`/api/v1/sqllab/export/{client_id}/`](#get-api-v1-sqllab-export-client-id) | Exportar os resultados da consulta SQL para CSV |
| `POST` | [`/api/v1/sqllab/export_streaming/`](#post-api-v1-sqllab-export-streaming) | Exportar resultados de consulta SQL para CSV com streaming |
| `POST` | [`/api/v1/sqllab/format_sql/`](#post-api-v1-sqllab-format-sql) | Formatar código SQL |
| `GET` | [`/api/v1/sqllab/results/`](#get-api-v1-sqllab-results) | Obter o resultado da execução de uma consulta SQL |

---

<a id="get-api-v1-sqllab"></a>

## GET /api/v1/sqllab/

**Obter os dados de bootstrap da página do SQL Lab**

<sub>Original: _Get the bootstrap data for SqlLab page_</sub>

Reúne em um único endpoint os dados de bootstrap do SQL Lab (active_tab, databases, queries, tab_state_ids), a partir do id do usuário atual.

**Autenticação:** `api_key`, `jwt`

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → [`SQLLabBootstrapSchema`](schemas.md#sqllabbootstrapschema) |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-sqllab-estimate"></a>

## POST /api/v1/sqllab/estimate/

**Estimar o custo de execução da consulta SQL**

<sub>Original: _Estimate the SQL query execution cost_</sub>

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

_SQL query and params_

- `application/json` → [`EstimateQueryCostSchema`](schemas.md#estimatequerycostschema)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: object } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-sqllab-execute"></a>

## POST /api/v1/sqllab/execute/

**Executar uma consulta SQL**

<sub>Original: _Execute a SQL query_</sub>

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

_SQL query and params_

- `application/json` → [`ExecutePayloadSchema`](schemas.md#executepayloadschema)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → [`QueryExecutionResponseSchema`](schemas.md#queryexecutionresponseschema) |
| `202` | Aceito (processamento assíncrono) | `application/json` → [`QueryExecutionResponseSchema`](schemas.md#queryexecutionresponseschema) |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-sqllab-export-client-id"></a>

## GET /api/v1/sqllab/export/{client_id}/

**Exportar os resultados da consulta SQL para CSV**

<sub>Original: _Export the SQL query results to a CSV_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `client_id` | path | integer | sim | The SQL query result identifier |
| `download_reason` | query | string | não | Why the data is being downloaded. Required when the REQUIRE_DOWNLOAD_REASON setting is enabled; recorded in the event log. |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `text/csv` → string |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-sqllab-export-streaming"></a>

## POST /api/v1/sqllab/export_streaming/

**Exportar resultados de consulta SQL para CSV com streaming**

<sub>Original: _Export SQL query results to CSV with streaming_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `download_reason` | query | string | não | Why the data is being downloaded. Required when the REQUIRE_DOWNLOAD_REASON setting is enabled; recorded in the event log. |

**Corpo da requisição** (obrigatório)

_Export parameters_

- `application/x-www-form-urlencoded` → { `client_id`: string, `expected_rows`: integer, `filename`: string }

Campos (`application/x-www-form-urlencoded`):

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `client_id` | string |  | The SQL query result identifier |
| `expected_rows` | integer |  | Optional expected row count for progress tracking |
| `filename` | string |  | Optional filename for the export |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `text/csv` → string |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-sqllab-format-sql"></a>

## POST /api/v1/sqllab/format_sql/

**Formatar código SQL**

<sub>Original: _Format SQL code_</sub>

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

_SQL query_

- `application/json` → [`FormatQueryPayloadSchema`](schemas.md#formatquerypayloadschema)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-sqllab-results"></a>

## GET /api/v1/sqllab/results/

**Obter o resultado da execução de uma consulta SQL**

<sub>Original: _Get the result of a SQL query execution_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `q` | query | [`sql_lab_get_results_schema`](schemas.md#sql-lab-get-results-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → [`QueryExecutionResponseSchema`](schemas.md#queryexecutionresponseschema) |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `410` | Removido (Gone) | `application/json` → { `errors`: array<object>, `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

