# Link permanente do Explore

> Tag OpenAPI original: `Explore Permanent Link` — 2 endpoint(s).

Links permanentes para estados de exploração de gráficos.

[← Voltar ao índice da API](README.md) · [Autenticação](../autenticacao.md) · [Schemas](schemas.md)

## Resumo

| Método | Caminho | Descrição |
|---|---|---|
| `POST` | [`/api/v1/explore/permalink`](#post-api-v1-explore-permalink) | Criar um novo link permanente |
| `GET` | [`/api/v1/explore/permalink/{key}`](#get-api-v1-explore-permalink-key) | Obter o estado do link permanente de um gráfico |

---

<a id="post-api-v1-explore-permalink"></a>

## POST /api/v1/explore/permalink

**Criar um novo link permanente**

<sub>Original: _Create a new permanent link_</sub>

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

- `application/json` → [`ExplorePermalinkStateSchema`](schemas.md#explorepermalinkstateschema)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `201` | Criado | `application/json` → { `key`: string, `url`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-explore-permalink-key"></a>

## GET /api/v1/explore/permalink/{key}

**Obter o estado do link permanente de um gráfico**

<sub>Original: _Get chart's permanent link state_</sub>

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
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

