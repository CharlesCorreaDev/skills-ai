# Segurança — Permissões sobre recursos

> Tag OpenAPI original: `Security Permissions on Resources (View Menus)` — 6 endpoint(s).

Mapeamentos permissão × recurso (view menus).

[← Voltar ao índice da API](README.md) · [Autenticação](../autenticacao.md) · [Schemas](schemas.md)

## Resumo

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/security/permissions-resources/`](#get-api-v1-security-permissions-resources) | GET /api/v1/security/permissions-resources/ |
| `POST` | [`/api/v1/security/permissions-resources/`](#post-api-v1-security-permissions-resources) | POST /api/v1/security/permissions-resources/ |
| `GET` | [`/api/v1/security/permissions-resources/_info`](#get-api-v1-security-permissions-resources-info) | GET /api/v1/security/permissions-resources/_info |
| `GET` | [`/api/v1/security/permissions-resources/{pk}`](#get-api-v1-security-permissions-resources-pk) | GET /api/v1/security/permissions-resources/{pk} |
| `PUT` | [`/api/v1/security/permissions-resources/{pk}`](#put-api-v1-security-permissions-resources-pk) | PUT /api/v1/security/permissions-resources/{pk} |
| `DELETE` | [`/api/v1/security/permissions-resources/{pk}`](#delete-api-v1-security-permissions-resources-pk) | DELETE /api/v1/security/permissions-resources/{pk} |

---

<a id="get-api-v1-security-permissions-resources"></a>

## GET /api/v1/security/permissions-resources/

Obtém uma lista de itens do modelo.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `q` | query | [`get_list_schema`](schemas.md#get-list-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `count`: number, `description_columns`: object, `ids`: array<string>, `label_columns`: object, `list_columns`: array<string>, `list_title`: string, `order_columns`: array<string>, `result`: array<[`SupersetPermissionViewMenuApi.get_list`](schemas.md#supersetpermissionviewmenuapi-get-list)> } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-security-permissions-resources"></a>

## POST /api/v1/security/permissions-resources/

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

_Model schema_

- `application/json` → [`SupersetPermissionViewMenuApi.post`](schemas.md#supersetpermissionviewmenuapi-post)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `201` | Criado | `application/json` → { `id`: string, `result`: [`SupersetPermissionViewMenuApi.post`](schemas.md#supersetpermissionviewmenuapi-post) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-security-permissions-resources-info"></a>

## GET /api/v1/security/permissions-resources/_info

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

<a id="get-api-v1-security-permissions-resources-pk"></a>

## GET /api/v1/security/permissions-resources/{pk}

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
| `200` | OK | `application/json` → { `description_columns`: object, `id`: string, `label_columns`: object, `result`: [`SupersetPermissionViewMenuApi.get`](schemas.md#supersetpermissionviewmenuapi-get), `show_columns`: array<string>, `show_title`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="put-api-v1-security-permissions-resources-pk"></a>

## PUT /api/v1/security/permissions-resources/{pk}

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |

**Corpo da requisição** (obrigatório)

_Model schema_

- `application/json` → [`SupersetPermissionViewMenuApi.put`](schemas.md#supersetpermissionviewmenuapi-put)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: [`SupersetPermissionViewMenuApi.put`](schemas.md#supersetpermissionviewmenuapi-put) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="delete-api-v1-security-permissions-resources-pk"></a>

## DELETE /api/v1/security/permissions-resources/{pk}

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

