# Cache (CacheRestApi)

> Tag OpenAPI original: `CacheRestApi` — 1 endpoint(s).

Gerenciamento e invalidação de cache.

[← Voltar ao índice da API](README.md) · [Autenticação](../autenticacao.md) · [Schemas](schemas.md)

## Resumo

| Método | Caminho | Descrição |
|---|---|---|
| `POST` | [`/api/v1/cachekey/invalidate`](#post-api-v1-cachekey-invalidate) | Invalidar registros de cache e remover os registros do banco |

---

<a id="post-api-v1-cachekey-invalidate"></a>

## POST /api/v1/cachekey/invalidate

**Invalidar registros de cache e remover os registros do banco**

<sub>Original: _Invalidate cache records and remove the database records_</sub>

Recebe uma lista de fontes de dados, localiza e invalida os registros de cache associados e remove os registros do banco.

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

_A list of datasources uuid or the tuples of database and datasource names_

- `application/json` → [`CacheInvalidationRequestSchema`](schemas.md#cacheinvalidationrequestschema)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `201` | Criado |  |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

