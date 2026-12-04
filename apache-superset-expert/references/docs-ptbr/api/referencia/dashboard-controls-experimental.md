# Controles de dashboard (experimental)

> Tag OpenAPI original: `Dashboard Controls (experimental)` — 4 endpoint(s).

Schemas e validação de controles de widgets/dashboard.

[← Voltar ao índice da API](README.md) · [Autenticação](../autenticacao.md) · [Schemas](schemas.md)

## Resumo

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/widgets/type/{widget_type}/control-schema`](#get-api-v1-widgets-type-widget-type-control-schema) | Obter o schema base de controles de um tipo de widget |
| `POST` | [`/api/v1/widgets/type/{widget_type}/control-schema`](#post-api-v1-widgets-type-widget-type-control-schema) | Obter o schema de controles enriquecido (ou as subárvores solicitadas) |
| `POST` | [`/api/v1/widgets/type/{widget_type}/validate`](#post-api-v1-widgets-type-widget-type-validate) | Validar valores de controles de um tipo de widget |
| `GET` | [`/api/v1/widgets/types`](#get-api-v1-widgets-types) | Listar tipos de widget que possuem painel de controles orientado a schema |

---

<a id="get-api-v1-widgets-type-widget-type-control-schema"></a>

## GET /api/v1/widgets/type/{widget_type}/control-schema

**Obter o schema base de controles de um tipo de widget**

<sub>Original: _Get the base control schema for a widget type_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `widget_type` | path | string | sim |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: object } |
| `404` | Não encontrado | `application/json` → { `message`: string } |

---

<a id="post-api-v1-widgets-type-widget-type-control-schema"></a>

## POST /api/v1/widgets/type/{widget_type}/control-schema

**Obter o schema de controles enriquecido (ou as subárvores solicitadas)**

<sub>Original: _Get the enriched control schema (or requested subtrees)_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `widget_type` | path | string | sim |  |

**Corpo da requisição**

- `application/json` → { `control_values`: object, `paths`: array<string>, `series`: array<string> }

Campos (`application/json`):

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `control_values` | object |  |  |
| `paths` | array<string> |  | When given, return a `{path: schema}` map of just these drill-in subtrees instead of the whole schema. |
| `series` | array<string> |  |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: object, `warning`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |

---

<a id="post-api-v1-widgets-type-widget-type-validate"></a>

## POST /api/v1/widgets/type/{widget_type}/validate

**Validar valores de controles de um tipo de widget**

<sub>Original: _Validate control values for a widget type_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `widget_type` | path | string | sim |  |

**Corpo da requisição** (obrigatório)

- `application/json` → { `control_values`: object }

Campos (`application/json`):

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `control_values` | object |  |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: object } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |

---

<a id="get-api-v1-widgets-types"></a>

## GET /api/v1/widgets/types

**Listar tipos de widget que possuem painel de controles orientado a schema**

<sub>Original: _List widget types that have a schema-driven control panel_</sub>

**Autenticação:** `api_key`, `jwt`

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: array<object> } |
| `401` | Não autenticado | `application/json` → { `message`: string } |

