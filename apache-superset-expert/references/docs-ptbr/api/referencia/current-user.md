# Usuário atual

> Tag OpenAPI original: `Current User` — 4 endpoint(s).

Informações sobre o usuário autenticado.

[← Voltar ao índice da API](README.md) · [Autenticação](../autenticacao.md) · [Schemas](schemas.md)

## Resumo

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/me/`](#get-api-v1-me) | Obter o objeto do usuário |
| `PUT` | [`/api/v1/me/`](#put-api-v1-me) | Atualizar o usuário atual |
| `GET` | [`/api/v1/me/api_key_scopes/`](#get-api-v1-me-api-key-scopes) | Obter os escopos de API key que o próprio usuário pode emitir |
| `GET` | [`/api/v1/me/roles/`](#get-api-v1-me-roles) | Obter os papéis (roles) do usuário |

---

<a id="get-api-v1-me"></a>

## GET /api/v1/me/

**Obter o objeto do usuário**

<sub>Original: _Get the user object_</sub>

Obtém o objeto do usuário que fez a requisição, ou retorna erro 401 se não estiver autenticado.

**Autenticação:** `api_key`, `jwt`

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: [`UserResponseSchema`](schemas.md#userresponseschema) } |
| `401` | Não autenticado | `application/json` → { `message`: string } |

---

<a id="put-api-v1-me"></a>

## PUT /api/v1/me/

**Atualizar o usuário atual**

<sub>Original: _Update the current user_</sub>

Atualiza nome, sobrenome ou senha do usuário atual.

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

- `application/json` → [`CurrentUserPutSchema`](schemas.md#currentuserputschema)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: [`UserResponseSchema`](schemas.md#userresponseschema) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |

---

<a id="get-api-v1-me-api-key-scopes"></a>

## GET /api/v1/me/api_key_scopes/

**Obter os escopos de API key que o próprio usuário pode emitir**

<sub>Original: _Get the self-issuable API-key scopes_</sub>

Lista os escopos de API key ``superset:<resource>:<action>`` que o usuário atual pode colocar em uma nova API key, ou seja, o subconjunto do catálogo de escopos que não excede as permissões do próprio usuário. Retorna 401 se não estiver autenticado.

**Autenticação:** `api_key`, `jwt`

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: array<string> } |
| `401` | Não autenticado | `application/json` → { `message`: string } |

---

<a id="get-api-v1-me-roles"></a>

## GET /api/v1/me/roles/

**Obter os papéis (roles) do usuário**

<sub>Original: _Get the user roles_</sub>

Obtém os papéis (roles) do usuário que fez a requisição, ou retorna 401 se não estiver autenticado.

**Autenticação:** `api_key`, `jwt`

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: [`UserResponseSchema`](schemas.md#userresponseschema) } |
| `401` | Não autenticado | `application/json` → { `message`: string } |

