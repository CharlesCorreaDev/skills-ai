# Segurança — Usuários

> Tag OpenAPI original: `Security Users` — 7 endpoint(s).

Gerenciar contas de usuário.

[← Voltar ao índice da API](README.md) · [Autenticação](../autenticacao.md) · [Schemas](schemas.md)

## Resumo

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/security/users/`](#get-api-v1-security-users) | GET /api/v1/security/users/ |
| `POST` | [`/api/v1/security/users/`](#post-api-v1-security-users) | POST /api/v1/security/users/ |
| `GET` | [`/api/v1/security/users/_info`](#get-api-v1-security-users-info) | GET /api/v1/security/users/_info |
| `GET` | [`/api/v1/security/users/{pk}`](#get-api-v1-security-users-pk) | GET /api/v1/security/users/{pk} |
| `PUT` | [`/api/v1/security/users/{pk}`](#put-api-v1-security-users-pk) | PUT /api/v1/security/users/{pk} |
| `DELETE` | [`/api/v1/security/users/{pk}`](#delete-api-v1-security-users-pk) | DELETE /api/v1/security/users/{pk} |
| `DELETE` | [`/api/v1/security/users/{pk}/sessions`](#delete-api-v1-security-users-pk-sessions) | DELETE /api/v1/security/users/{pk}/sessions |

---

<a id="get-api-v1-security-users"></a>

## GET /api/v1/security/users/

Obtém uma lista de itens do modelo.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `q` | query | [`get_list_schema`](schemas.md#get-list-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `count`: number, `description_columns`: object, `ids`: array<string>, `label_columns`: object, `list_columns`: array<string>, `list_title`: string, `order_columns`: array<string>, `result`: array<[`SupersetUserApi.get_list`](schemas.md#supersetuserapi-get-list)> } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-security-users"></a>

## POST /api/v1/security/users/

**Autenticação:** `api_key`, `jwt`

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `201` | Criado |  |
| `400` | Requisição inválida |  |
| `500` | Erro interno do servidor |  |

---

<a id="get-api-v1-security-users-info"></a>

## GET /api/v1/security/users/_info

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

<a id="get-api-v1-security-users-pk"></a>

## GET /api/v1/security/users/{pk}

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
| `200` | OK | `application/json` → { `description_columns`: object, `id`: string, `label_columns`: object, `result`: [`SupersetUserApi.get`](schemas.md#supersetuserapi-get), `show_columns`: array<string>, `show_title`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="put-api-v1-security-users-pk"></a>

## PUT /api/v1/security/users/{pk}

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

<a id="delete-api-v1-security-users-pk"></a>

## DELETE /api/v1/security/users/{pk}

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

---

<a id="delete-api-v1-security-users-pk-sessions"></a>

## DELETE /api/v1/security/users/{pk}/sessions

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK |  |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

