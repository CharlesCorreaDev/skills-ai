# Segurança em nível de linha (RLS)

> Tag OpenAPI original: `Row Level Security` — 8 endpoint(s).

Gerenciar regras de RLS para controle de acesso aos dados.

[← Voltar ao índice da API](README.md) · [Autenticação](../autenticacao.md) · [Schemas](schemas.md)

## Resumo

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/rowlevelsecurity/`](#get-api-v1-rowlevelsecurity) | Listar regras de RLS |
| `POST` | [`/api/v1/rowlevelsecurity/`](#post-api-v1-rowlevelsecurity) | Criar uma nova regra de RLS |
| `DELETE` | [`/api/v1/rowlevelsecurity/`](#delete-api-v1-rowlevelsecurity) | Excluir regras de RLS em lote |
| `GET` | [`/api/v1/rowlevelsecurity/_info`](#get-api-v1-rowlevelsecurity-info) | Obter metadados sobre este recurso da API |
| `GET` | [`/api/v1/rowlevelsecurity/related/{column_name}`](#get-api-v1-rowlevelsecurity-related-column-name) | Obter dados de campos relacionados |
| `GET` | [`/api/v1/rowlevelsecurity/{pk}`](#get-api-v1-rowlevelsecurity-pk) | Obter uma regra de RLS |
| `PUT` | [`/api/v1/rowlevelsecurity/{pk}`](#put-api-v1-rowlevelsecurity-pk) | Atualizar uma regra de RLS |
| `DELETE` | [`/api/v1/rowlevelsecurity/{pk}`](#delete-api-v1-rowlevelsecurity-pk) | Excluir uma regra de RLS |

---

<a id="get-api-v1-rowlevelsecurity"></a>

## GET /api/v1/rowlevelsecurity/

**Listar regras de RLS**

<sub>Original: _Get a list of RLS_</sub>

Lista regras de RLS; use parâmetros de consulta Rison ou JSON para filtrar, ordenar, paginar e selecionar colunas e metadados específicos.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `q` | query | [`get_list_schema`](schemas.md#get-list-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `count`: number, `description_columns`: object, `ids`: array<string>, `label_columns`: object, `list_columns`: array<string>, `list_title`: string, `order_columns`: array<string>, `result`: array<[`RLSRestApi.get_list`](schemas.md#rlsrestapi-get-list)> } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-rowlevelsecurity"></a>

## POST /api/v1/rowlevelsecurity/

**Criar uma nova regra de RLS**

<sub>Original: _Create a new RLS rule_</sub>

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

_RLS schema_

- `application/json` → [`RLSRestApi.post`](schemas.md#rlsrestapi-post)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `201` | Criado | `application/json` → { `id`: number, `result`: [`RLSRestApi.post`](schemas.md#rlsrestapi-post) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="delete-api-v1-rowlevelsecurity"></a>

## DELETE /api/v1/rowlevelsecurity/

**Excluir regras de RLS em lote**

<sub>Original: _Bulk delete RLS rules_</sub>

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
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-rowlevelsecurity-info"></a>

## GET /api/v1/rowlevelsecurity/_info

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

<a id="get-api-v1-rowlevelsecurity-related-column-name"></a>

## GET /api/v1/rowlevelsecurity/related/{column_name}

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

<a id="get-api-v1-rowlevelsecurity-pk"></a>

## GET /api/v1/rowlevelsecurity/{pk}

**Obter uma regra de RLS**

<sub>Original: _Get an RLS_</sub>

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
| `200` | OK | `application/json` → { `description_columns`: object, `id`: string, `label_columns`: object, `result`: [`RLSRestApi.get`](schemas.md#rlsrestapi-get), `show_columns`: array<string>, `show_title`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="put-api-v1-rowlevelsecurity-pk"></a>

## PUT /api/v1/rowlevelsecurity/{pk}

**Atualizar uma regra de RLS**

<sub>Original: _Update an RLS rule_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim | The Rule pk |

**Corpo da requisição** (obrigatório)

_RLS schema_

- `application/json` → [`RLSRestApi.put`](schemas.md#rlsrestapi-put)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `id`: number, `result`: [`RLSRestApi.put`](schemas.md#rlsrestapi-put) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="delete-api-v1-rowlevelsecurity-pk"></a>

## DELETE /api/v1/rowlevelsecurity/{pk}

**Excluir uma regra de RLS**

<sub>Original: _Delete an RLS_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim | The rule id |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

