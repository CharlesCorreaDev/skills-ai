# Link permanente de dashboard

> Tag OpenAPI original: `Dashboard Permanent Link` — 2 endpoint(s).

Links permanentes para estados de dashboards.

[← Voltar ao índice da API](README.md) · [Autenticação](../autenticacao.md) · [Schemas](schemas.md)

## Resumo

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/dashboard/permalink/{key}`](#get-api-v1-dashboard-permalink-key) | Obter o estado do link permanente de um dashboard |
| `POST` | [`/api/v1/dashboard/{pk}/permalink`](#post-api-v1-dashboard-pk-permalink) | Criar um novo link permanente de dashboard |

---

<a id="get-api-v1-dashboard-permalink-key"></a>

## GET /api/v1/dashboard/permalink/{key}

**Obter o estado do link permanente de um dashboard**

<sub>Original: _Get dashboard's permanent link state_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `key` | path | string | sim |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `state`: object } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-dashboard-pk-permalink"></a>

## POST /api/v1/dashboard/{pk}/permalink

**Criar um novo link permanente de dashboard**

<sub>Original: _Create a new dashboard's permanent link_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | string | sim |  |

**Corpo da requisição** (obrigatório)

- `application/json` → [`DashboardPermalinkStateSchema`](schemas.md#dashboardpermalinkstateschema)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `201` | Criado | `application/json` → { `key`: string, `url`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

