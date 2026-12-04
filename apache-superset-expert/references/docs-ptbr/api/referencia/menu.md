# Menu

> Tag OpenAPI original: `Menu` — 1 endpoint(s).

Estrutura de menu do Superset.

[← Voltar ao índice da API](README.md) · [Autenticação](../autenticacao.md) · [Schemas](schemas.md)

## Resumo

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/menu/`](#get-api-v1-menu) | GET /api/v1/menu/ |

---

<a id="get-api-v1-menu"></a>

## GET /api/v1/menu/

Obtém a estrutura de dados do menu. Retorna uma estrutura em floresta com os menus aos quais o usuário tem acesso.

**Autenticação:** `api_key`, `jwt`

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: array<object> } |
| `401` | Não autenticado | `application/json` → { `message`: string } |

