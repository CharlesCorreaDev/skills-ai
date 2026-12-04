# Segurança — Papéis (Roles)

> Tag OpenAPI original: `Security Roles` — 11 endpoint(s).

Gerenciar papéis de segurança e suas permissões.

[← Voltar ao índice da API](README.md) · [Autenticação](../autenticacao.md) · [Schemas](schemas.md)

## Resumo

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/security/roles/`](#get-api-v1-security-roles) | GET /api/v1/security/roles/ |
| `POST` | [`/api/v1/security/roles/`](#post-api-v1-security-roles) | POST /api/v1/security/roles/ |
| `GET` | [`/api/v1/security/roles/_info`](#get-api-v1-security-roles-info) | GET /api/v1/security/roles/_info |
| `GET` | [`/api/v1/security/roles/search/`](#get-api-v1-security-roles-search) | Listar papéis (roles) |
| `GET` | [`/api/v1/security/roles/{pk}`](#get-api-v1-security-roles-pk) | GET /api/v1/security/roles/{pk} |
| `PUT` | [`/api/v1/security/roles/{pk}`](#put-api-v1-security-roles-pk) | PUT /api/v1/security/roles/{pk} |
| `DELETE` | [`/api/v1/security/roles/{pk}`](#delete-api-v1-security-roles-pk) | DELETE /api/v1/security/roles/{pk} |
| `PUT` | [`/api/v1/security/roles/{role_id}/groups`](#put-api-v1-security-roles-role-id-groups) | PUT /api/v1/security/roles/{role_id}/groups |
| `POST` | [`/api/v1/security/roles/{role_id}/permissions`](#post-api-v1-security-roles-role-id-permissions) | POST /api/v1/security/roles/{role_id}/permissions |
| `GET` | [`/api/v1/security/roles/{role_id}/permissions/`](#get-api-v1-security-roles-role-id-permissions) | GET /api/v1/security/roles/{role_id}/permissions/ |
| `PUT` | [`/api/v1/security/roles/{role_id}/users`](#put-api-v1-security-roles-role-id-users) | PUT /api/v1/security/roles/{role_id}/users |

---

<a id="get-api-v1-security-roles"></a>

## GET /api/v1/security/roles/

Obtém uma lista de itens do modelo.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `q` | query | [`get_list_schema`](schemas.md#get-list-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `count`: number, `description_columns`: object, `ids`: array<string>, `label_columns`: object, `list_columns`: array<string>, `list_title`: string, `order_columns`: array<string>, `result`: array<[`SupersetRoleApi.get_list`](schemas.md#supersetroleapi-get-list)> } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-security-roles"></a>

## POST /api/v1/security/roles/

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

_Model schema_

- `application/json` → [`SupersetRoleApi.post`](schemas.md#supersetroleapi-post)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `201` | Criado | `application/json` → { `id`: string, `result`: [`SupersetRoleApi.post`](schemas.md#supersetroleapi-post) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-security-roles-info"></a>

## GET /api/v1/security/roles/_info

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

<a id="get-api-v1-security-roles-search"></a>

## GET /api/v1/security/roles/search/

**Listar papéis (roles)**

<sub>Original: _List roles_</sub>

Busca uma lista paginada de papéis com IDs de usuários e permissões.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `q` | query | object | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → [`RolesResponseSchema`](schemas.md#rolesresponseschema) |
| `400` | Requisição inválida | `application/json` → { `error`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `error`: string } |

---

<a id="get-api-v1-security-roles-pk"></a>

## GET /api/v1/security/roles/{pk}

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
| `200` | OK | `application/json` → { `description_columns`: object, `id`: string, `label_columns`: object, `result`: [`SupersetRoleApi.get`](schemas.md#supersetroleapi-get), `show_columns`: array<string>, `show_title`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="put-api-v1-security-roles-pk"></a>

## PUT /api/v1/security/roles/{pk}

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |

**Corpo da requisição** (obrigatório)

_Model schema_

- `application/json` → [`SupersetRoleApi.put`](schemas.md#supersetroleapi-put)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: [`SupersetRoleApi.put`](schemas.md#supersetroleapi-put) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="delete-api-v1-security-roles-pk"></a>

## DELETE /api/v1/security/roles/{pk}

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

<a id="put-api-v1-security-roles-role-id-groups"></a>

## PUT /api/v1/security/roles/{role_id}/groups

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `role_id` | path | integer | sim |  |

**Corpo da requisição** (obrigatório)

_Update role groups schema_

- `application/json` → [`RoleGroupPutSchema`](schemas.md#rolegroupputschema)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: [`RoleGroupPutSchema`](schemas.md#rolegroupputschema) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-security-roles-role-id-permissions"></a>

## POST /api/v1/security/roles/{role_id}/permissions

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `role_id` | path | integer | sim |  |

**Corpo da requisição** (obrigatório)

_Add role permissions schema_

- `application/json` → [`RolePermissionPostSchema`](schemas.md#rolepermissionpostschema)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: [`RolePermissionPostSchema`](schemas.md#rolepermissionpostschema) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-security-roles-role-id-permissions"></a>

## GET /api/v1/security/roles/{role_id}/permissions/

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `role_id` | path | integer | sim |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: array<[`RolePermissionListSchema`](schemas.md#rolepermissionlistschema)> } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="put-api-v1-security-roles-role-id-users"></a>

## PUT /api/v1/security/roles/{role_id}/users

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `role_id` | path | integer | sim |  |

**Corpo da requisição** (obrigatório)

_Update role users schema_

- `application/json` → [`RoleUserPutSchema`](schemas.md#roleuserputschema)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: [`RoleUserPutSchema`](schemas.md#roleuserputschema) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

