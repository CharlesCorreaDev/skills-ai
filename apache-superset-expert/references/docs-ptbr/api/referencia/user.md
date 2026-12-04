# Usuário

> Tag OpenAPI original: `User` — 1 endpoint(s).

Perfil e preferências do usuário.

[← Voltar ao índice da API](README.md) · [Autenticação](../autenticacao.md) · [Schemas](schemas.md)

## Resumo

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/user/{user_id}/avatar.png`](#get-api-v1-user-user-id-avatar-png) | Obter o avatar do usuário |

---

<a id="get-api-v1-user-user-id-avatar-png"></a>

## GET /api/v1/user/{user_id}/avatar.png

**Obter o avatar do usuário**

<sub>Original: _Get the user avatar_</sub>

Obtém a URL do avatar do usuário com o ID informado, ou retorna 401 se não estiver autenticado.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `user_id` | path | string | sim | The ID of the user |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `301` | A redirect to the user's avatar URL |  |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |

