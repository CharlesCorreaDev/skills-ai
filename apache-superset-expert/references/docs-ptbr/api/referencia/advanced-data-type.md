# Advanced Data Types

> Tag OpenAPI original: `Advanced Data Type` — 2 endpoint(s).

Operações e conversões de tipos de dados avançados.

[← Voltar ao índice da API](README.md) · [Autenticação](../autenticacao.md) · [Schemas](schemas.md)

## Resumo

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/advanced_data_type/convert`](#get-api-v1-advanced-data-type-convert) | Retornar um AdvancedDataTypeResponse |
| `GET` | [`/api/v1/advanced_data_type/types`](#get-api-v1-advanced-data-type-types) | Retornar a lista de advanced data types disponíveis |

---

<a id="get-api-v1-advanced-data-type-convert"></a>

## GET /api/v1/advanced_data_type/convert

**Retornar um AdvancedDataTypeResponse**

<sub>Original: _Return an AdvancedDataTypeResponse_</sub>

Retorna um objeto AdvancedDataTypeResponse preenchido com os argumentos informados.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `q` | query | [`advanced_data_type_convert_schema`](schemas.md#advanced-data-type-convert-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → [`AdvancedDataTypeSchema`](schemas.md#advanceddatatypeschema) |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-advanced-data-type-types"></a>

## GET /api/v1/advanced_data_type/types

**Retornar a lista de advanced data types disponíveis**

<sub>Original: _Return a list of available advanced data types_</sub>

**Autenticação:** `api_key`, `jwt`

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: array<string> } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

