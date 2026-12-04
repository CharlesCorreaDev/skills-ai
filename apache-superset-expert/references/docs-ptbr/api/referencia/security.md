# Segurança — Autenticação

> Tag OpenAPI original: `Security` — 6 endpoint(s).

Login, refresh de token, CSRF, guest token e recuperação de senha.

[← Voltar ao índice da API](README.md) · [Autenticação](../autenticacao.md) · [Schemas](schemas.md)

## Resumo

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/security/csrf_token/`](#get-api-v1-security-csrf-token) | Obter o token CSRF |
| `POST` | [`/api/v1/security/guest_token/`](#post-api-v1-security-guest-token) | Obter um guest token (token de convidado) |
| `POST` | [`/api/v1/security/login`](#post-api-v1-security-login) | POST /api/v1/security/login |
| `POST` | [`/api/v1/security/password_recovery/`](#post-api-v1-security-password-recovery) | Solicitar um link de redefinição de senha |
| `POST` | [`/api/v1/security/password_recovery/reset/`](#post-api-v1-security-password-recovery-reset) | Redefinir uma senha com um token de recuperação |
| `POST` | [`/api/v1/security/refresh`](#post-api-v1-security-refresh) | POST /api/v1/security/refresh |

---

<a id="get-api-v1-security-csrf-token"></a>

## GET /api/v1/security/csrf_token/

**Obter o token CSRF**

<sub>Original: _Get the CSRF token_</sub>

**Autenticação:** `api_key`, `jwt`

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-security-guest-token"></a>

## POST /api/v1/security/guest_token/

**Obter um guest token (token de convidado)**

<sub>Original: _Get a guest token_</sub>

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

_Parameters for the guest token_

- `application/json` → [`GuestTokenCreate`](schemas.md#guesttokencreate)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `token`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-security-login"></a>

## POST /api/v1/security/login

Autentica e obtém tokens JWT de acesso e de refresh.

**Corpo da requisição** (obrigatório)

- `application/json` → { `password`: string, `provider`: string (enum: `db`, `ldap`), `refresh`: boolean, `username`: string }

Campos (`application/json`):

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `password` | string |  | The password for authentication |
| `provider` | string (enum: `db`, `ldap`) |  | Choose an authentication provider |
| `refresh` | boolean |  | If true a refresh token is provided also |
| `username` | string |  | The username for authentication |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `access_token`: string, `refresh_token`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-security-password-recovery"></a>

## POST /api/v1/security/password_recovery/

**Solicitar um link de redefinição de senha**

<sub>Original: _Request a password reset link_</sub>

Envia por e-mail um link de redefinição de senha de uso único se o endereço pertencer a uma conta ativa com senha local. A resposta é a mesma em qualquer caso.

**Autenticação:** nenhuma (público)

**Corpo da requisição** (obrigatório)

- `application/json` → [`PasswordRecoveryRequestSchema`](schemas.md#passwordrecoveryrequestschema)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `message`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `429` | Muitas requisições |  |

---

<a id="post-api-v1-security-password-recovery-reset"></a>

## POST /api/v1/security/password_recovery/reset/

**Redefinir uma senha com um token de recuperação**

<sub>Original: _Reset a password with a recovery token_</sub>

Consome o token de uso único de um link de redefinição de senha e define a nova senha da conta. Todas as sessões de navegador existentes da conta são encerradas.

**Autenticação:** nenhuma (público)

**Corpo da requisição** (obrigatório)

- `application/json` → [`PasswordRecoveryResetSchema`](schemas.md#passwordrecoveryresetschema)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `message`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: object } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `429` | Muitas requisições |  |

---

<a id="post-api-v1-security-refresh"></a>

## POST /api/v1/security/refresh

Usa o refresh token para obter um novo token JWT de acesso.

**Autenticação:** `jwt_refresh`

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `access_token`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

