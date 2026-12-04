# Views semânticas

> Tag OpenAPI original: `SemanticViewRestApi` — 5 endpoint(s).

Gerenciar views semânticas expostas por uma camada semântica.

[← Voltar ao índice da API](README.md) · [Autenticação](../autenticacao.md) · [Schemas](schemas.md)

## Resumo

| Método | Caminho | Descrição |
|---|---|---|
| `POST` | [`/api/v1/semantic_view/`](#post-api-v1-semantic-view) | Criar views semânticas |
| `DELETE` | [`/api/v1/semantic_view/`](#delete-api-v1-semantic-view) | Excluir views semânticas em lote |
| `PUT` | [`/api/v1/semantic_view/{pk}`](#put-api-v1-semantic-view-pk) | Atualizar uma view semântica |
| `DELETE` | [`/api/v1/semantic_view/{pk}`](#delete-api-v1-semantic-view-pk) | Excluir uma view semântica |
| `GET` | [`/api/v1/semantic_view/{pk}/structure`](#get-api-v1-semantic-view-pk-structure) | Obter a estrutura de uma view semântica |

---

<a id="post-api-v1-semantic-view"></a>

## POST /api/v1/semantic_view/

**Criar views semânticas**

<sub>Original: _Create semantic views_</sub>

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

- `application/json` → { `views`: array<object> }

Campos (`application/json`):

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `views` | array<object> |  | At most SEMANTIC_VIEW_BULK_CREATE_MAX_VIEWS views. Views not validated within SEMANTIC_VIEW_BULK_CREATE_TIMEOUT seconds are reported with error_type TIMEOUT. |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `201` | Criado |  |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |

---

<a id="delete-api-v1-semantic-view"></a>

## DELETE /api/v1/semantic_view/

**Excluir views semânticas em lote**

<sub>Original: _Bulk delete semantic views_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `q` | query | [`get_delete_ids_schema`](schemas.md#get-delete-ids-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `409` | Conflito | `application/json` → { `archived_count`: integer, `blocked_view_ids`: array<integer>, `blocked_views`: array<object>, `dependents`: array<object>, `inaccessible_count`: integer, `message`: string, `total`: integer } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |

---

<a id="put-api-v1-semantic-view-pk"></a>

## PUT /api/v1/semantic_view/{pk}

**Atualizar uma view semântica**

<sub>Original: _Update a semantic view_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |

**Corpo da requisição** (obrigatório)

_Semantic view schema_

- `application/json` → [`SemanticViewRestApi.put`](schemas.md#semanticviewrestapi-put)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `id`: number, `result`: [`SemanticViewRestApi.put`](schemas.md#semanticviewrestapi-put) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="delete-api-v1-semantic-view-pk"></a>

## DELETE /api/v1/semantic_view/{pk}

**Excluir uma view semântica**

<sub>Original: _Delete a semantic view_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |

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

<a id="get-api-v1-semantic-view-pk-structure"></a>

## GET /api/v1/semantic_view/{pk}/structure

**Obter a estrutura de uma view semântica**

<sub>Original: _Get semantic view structure_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK |  |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |

