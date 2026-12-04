# Explore

> Tag OpenAPI original: `Explore` — 1 endpoint(s).

Endpoints de exploração de gráficos e consulta de dados.

[← Voltar ao índice da API](README.md) · [Autenticação](../autenticacao.md) · [Schemas](schemas.md)

## Resumo

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/explore/`](#get-api-v1-explore) | Reunir as informações do Explore em um único endpoint |

---

<a id="get-api-v1-explore"></a>

## GET /api/v1/explore/

**Reunir as informações do Explore em um único endpoint**

<sub>Original: _Assemble Explore related information in a single endpoint_</sub>

Reúne em um único endpoint as informações do Explore (form_data, slice, dataset).<br/><br/>As informações podem vir de:<br/> - Cache, usando um form_data_key<br/> - Banco de metadados, usando um permalink_key<br/> - Construção do zero, usando identificadores de dataset ou slice.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `form_data_key` | query | string | não |  |
| `permalink_key` | query | string | não |  |
| `slice_id` | query | integer | não |  |
| `datasource_id` | query | integer | não |  |
| `datasource_type` | query | string | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → [`ExploreContextSchema`](schemas.md#explorecontextschema) |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

