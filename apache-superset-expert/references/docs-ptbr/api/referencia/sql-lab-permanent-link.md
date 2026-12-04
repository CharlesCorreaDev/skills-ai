# Link permanente do SQL Lab

> Tag OpenAPI original: `SQL Lab Permanent Link` — 2 endpoint(s).

Links permanentes para estados do SQL Lab.

[← Voltar ao índice da API](README.md) · [Autenticação](../autenticacao.md) · [Schemas](schemas.md)

## Resumo

| Método | Caminho | Descrição |
|---|---|---|
| `POST` | [`/api/v1/sqllab/permalink`](#post-api-v1-sqllab-permalink) | Criar um novo link permanente |
| `GET` | [`/api/v1/sqllab/permalink/{key}`](#get-api-v1-sqllab-permalink-key) | Obter o estado do link permanente do editor do SQL Lab. |

---

<a id="post-api-v1-sqllab-permalink"></a>

## POST /api/v1/sqllab/permalink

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
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-sqllab-permalink-key"></a>

## GET /api/v1/sqllab/permalink/{key}

**Obter o estado do link permanente do editor do SQL Lab.**

<sub>Original: _Get permanent link state for SQLLab editor._</sub>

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

