# Camadas semânticas

> Tag OpenAPI original: `Semantic Layers` — 11 endpoint(s).

Gerenciar camadas semânticas externas (provedores de métricas).

[← Voltar ao índice da API](README.md) · [Autenticação](../autenticacao.md) · [Schemas](schemas.md)

## Resumo

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/semantic_layer/`](#get-api-v1-semantic-layer) | Listar todas as camadas semânticas |
| `POST` | [`/api/v1/semantic_layer/`](#post-api-v1-semantic-layer) | Criar uma camada semântica |
| `GET` | [`/api/v1/semantic_layer/connections/`](#get-api-v1-semantic-layer-connections) | Listar bancos de dados e camadas semânticas combinados |
| `POST` | [`/api/v1/semantic_layer/schema/configuration`](#post-api-v1-semantic-layer-schema-configuration) | Obter o schema de configuração de um tipo de camada semântica |
| `GET` | [`/api/v1/semantic_layer/types`](#get-api-v1-semantic-layer-types) | Listar os tipos de camada semântica disponíveis |
| `GET` | [`/api/v1/semantic_layer/{uuid}`](#get-api-v1-semantic-layer-uuid) | Obter uma camada semântica pelo UUID |
| `PUT` | [`/api/v1/semantic_layer/{uuid}`](#put-api-v1-semantic-layer-uuid) | Atualizar uma camada semântica |
| `DELETE` | [`/api/v1/semantic_layer/{uuid}`](#delete-api-v1-semantic-layer-uuid) | Excluir uma camada semântica |
| `POST` | [`/api/v1/semantic_layer/{uuid}/clear_cache`](#post-api-v1-semantic-layer-uuid-clear-cache) | Limpar o cache de uma camada semântica |
| `POST` | [`/api/v1/semantic_layer/{uuid}/schema/runtime`](#post-api-v1-semantic-layer-uuid-schema-runtime) | Obter o schema de runtime de uma camada semântica |
| `POST` | [`/api/v1/semantic_layer/{uuid}/views`](#post-api-v1-semantic-layer-uuid-views) | Listar as views disponíveis em uma camada semântica |

---

<a id="get-api-v1-semantic-layer"></a>

## GET /api/v1/semantic_layer/

**Listar todas as camadas semânticas**

<sub>Original: _List all semantic layers_</sub>

**Autenticação:** `api_key`, `jwt`

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK |  |
| `401` | Não autenticado | `application/json` → { `message`: string } |

---

<a id="post-api-v1-semantic-layer"></a>

## POST /api/v1/semantic_layer/

**Criar uma camada semântica**

<sub>Original: _Create a semantic layer_</sub>

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

- `application/json` → { `cache_timeout`: integer, `configuration`: object, `description`: string, `name`: string, `type`: string }

Campos (`application/json`):

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `cache_timeout` | integer |  |  |
| `configuration` | object |  |  |
| `description` | string |  |  |
| `name` | string |  |  |
| `type` | string |  |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `201` | Criado |  |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |

---

<a id="get-api-v1-semantic-layer-connections"></a>

## GET /api/v1/semantic_layer/connections/

**Listar bancos de dados e camadas semânticas combinados**

<sub>Original: _List databases and semantic layers combined_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `q` | query | [`get_list_schema`](schemas.md#get-list-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK |  |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-semantic-layer-schema-configuration"></a>

## POST /api/v1/semantic_layer/schema/configuration

**Obter o schema de configuração de um tipo de camada semântica**

<sub>Original: _Get configuration schema for a semantic layer type_</sub>

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

- `application/json` → { `configuration`: object, `type`: string }

Campos (`application/json`):

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `configuration` | object |  |  |
| `type` | string |  |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK |  |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |

---

<a id="get-api-v1-semantic-layer-types"></a>

## GET /api/v1/semantic_layer/types

**Listar os tipos de camada semântica disponíveis**

<sub>Original: _List available semantic layer types_</sub>

**Autenticação:** `api_key`, `jwt`

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK |  |
| `401` | Não autenticado | `application/json` → { `message`: string } |

---

<a id="get-api-v1-semantic-layer-uuid"></a>

## GET /api/v1/semantic_layer/{uuid}

**Obter uma camada semântica pelo UUID**

<sub>Original: _Get a semantic layer by UUID_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `uuid` | path | string | sim |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK |  |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |

---

<a id="put-api-v1-semantic-layer-uuid"></a>

## PUT /api/v1/semantic_layer/{uuid}

**Atualizar uma camada semântica**

<sub>Original: _Update a semantic layer_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `uuid` | path | string | sim |  |

**Corpo da requisição** (obrigatório)

- `application/json` → { `cache_timeout`: integer, `configuration`: object, `description`: string, `name`: string }

Campos (`application/json`):

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `cache_timeout` | integer |  |  |
| `configuration` | object |  |  |
| `description` | string |  |  |
| `name` | string |  |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK |  |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |

---

<a id="delete-api-v1-semantic-layer-uuid"></a>

## DELETE /api/v1/semantic_layer/{uuid}

**Excluir uma camada semântica**

<sub>Original: _Delete a semantic layer_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `uuid` | path | string | sim |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK |  |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `409` | Conflito | `application/json` → { `archived_count`: integer, `dependents`: array<object>, `inaccessible_count`: integer, `message`: string, `total`: integer } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |

---

<a id="post-api-v1-semantic-layer-uuid-clear-cache"></a>

## POST /api/v1/semantic_layer/{uuid}/clear_cache

**Limpar o cache de uma camada semântica**

<sub>Original: _Clear a semantic layer's cache_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `uuid` | path | string | sim |  |

**Corpo da requisição** (obrigatório)

- `application/json` → object

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK |  |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |

---

<a id="post-api-v1-semantic-layer-uuid-schema-runtime"></a>

## POST /api/v1/semantic_layer/{uuid}/schema/runtime

**Obter o schema de runtime de uma camada semântica**

<sub>Original: _Get runtime schema for a semantic layer_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `uuid` | path | string | sim |  |

**Corpo da requisição**

- `application/json` → { `runtime_data`: object }

Campos (`application/json`):

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `runtime_data` | object |  |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK |  |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |

---

<a id="post-api-v1-semantic-layer-uuid-views"></a>

## POST /api/v1/semantic_layer/{uuid}/views

**Listar as views disponíveis em uma camada semântica**

<sub>Original: _List available views from a semantic layer_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `uuid` | path | string | sim |  |

**Corpo da requisição**

- `application/json` → { `runtime_data`: object }

Campos (`application/json`):

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `runtime_data` | object |  |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK |  |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |

