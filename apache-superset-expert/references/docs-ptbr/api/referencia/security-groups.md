# Segurança — Grupos

> Tag OpenAPI original: `Security Groups` — 6 endpoint(s).

Gerenciar grupos de usuários.

[← Voltar ao índice da API](README.md) · [Autenticação](../autenticacao.md) · [Schemas](schemas.md)

## Resumo

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/security/groups/`](#get-api-v1-security-groups) | GET /api/v1/security/groups/ |
| `POST` | [`/api/v1/security/groups/`](#post-api-v1-security-groups) | POST /api/v1/security/groups/ |
| `GET` | [`/api/v1/security/groups/_info`](#get-api-v1-security-groups-info) | GET /api/v1/security/groups/_info |
| `GET` | [`/api/v1/security/groups/{pk}`](#get-api-v1-security-groups-pk) | GET /api/v1/security/groups/{pk} |
| `PUT` | [`/api/v1/security/groups/{pk}`](#put-api-v1-security-groups-pk) | PUT /api/v1/security/groups/{pk} |
| `DELETE` | [`/api/v1/security/groups/{pk}`](#delete-api-v1-security-groups-pk) | DELETE /api/v1/security/groups/{pk} |

---

<a id="get-api-v1-security-groups"></a>

## GET /api/v1/security/groups/

Obtém uma lista de itens do modelo.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `q` | query | [`get_list_schema`](schemas.md#get-list-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `count`: number, `description_columns`: object, `ids`: array<string>, `label_columns`: object, `list_columns`: array<string>, `list_title`: string, `order_columns`: array<string>, `result`: array<[`SupersetGroupApi.get_list`](schemas.md#supersetgroupapi-get-list)> } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-security-groups"></a>

## POST /api/v1/security/groups/

**Autenticação:** `api_key`, `jwt`

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `201` | Criado |  |
| `400` | Requisição inválida |  |
| `500` | Erro interno do servidor |  |

---

<a id="get-api-v1-security-groups-info"></a>

## GET /api/v1/security/groups/_info

Obtém metadados sobre este recurso da API.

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

<a id="get-api-v1-security-groups-pk"></a>

## GET /api/v1/security/groups/{pk}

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
| `200` | OK | `application/json` → { `description_columns`: object, `id`: string, `label_columns`: object, `result`: [`SupersetGroupApi.get`](schemas.md#supersetgroupapi-get), `show_columns`: array<string>, `show_title`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="put-api-v1-security-groups-pk"></a>

## PUT /api/v1/security/groups/{pk}

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK |  |
| `400` | Requisição inválida |  |
| `404` | Não encontrado |  |
| `500` | Erro interno do servidor |  |

---

<a id="delete-api-v1-security-groups-pk"></a>

## DELETE /api/v1/security/groups/{pk}

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

