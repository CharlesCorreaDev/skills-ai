# Form data do Explore

> Tag OpenAPI original: `Explore Form Data` — 4 endpoint(s).

Gerenciar form data temporário da exploração de gráficos.

[← Voltar ao índice da API](README.md) · [Autenticação](../autenticacao.md) · [Schemas](schemas.md)

## Resumo

| Método | Caminho | Descrição |
|---|---|---|
| `POST` | [`/api/v1/explore/form_data`](#post-api-v1-explore-form-data) | Criar um novo form_data |
| `GET` | [`/api/v1/explore/form_data/{key}`](#get-api-v1-explore-form-data-key) | Obter um form_data |
| `PUT` | [`/api/v1/explore/form_data/{key}`](#put-api-v1-explore-form-data-key) | Atualizar um form_data existente |
| `DELETE` | [`/api/v1/explore/form_data/{key}`](#delete-api-v1-explore-form-data-key) | Excluir um form_data |

---

<a id="post-api-v1-explore-form-data"></a>

## POST /api/v1/explore/form_data

**Criar um novo form_data**

<sub>Original: _Create a new form_data_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `tab_id` | query | integer | não |  |

**Corpo da requisição** (obrigatório)

- `application/json` → [`FormDataPostSchema`](schemas.md#formdatapostschema)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `201` | Criado | `application/json` → { `key`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-explore-form-data-key"></a>

## GET /api/v1/explore/form_data/{key}

**Obter um form_data**

<sub>Original: _Get a form_data_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `key` | path | string | sim |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `form_data`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="put-api-v1-explore-form-data-key"></a>

## PUT /api/v1/explore/form_data/{key}

**Atualizar um form_data existente**

<sub>Original: _Update an existing form_data_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `key` | path | string | sim |  |
| `tab_id` | query | integer | não |  |

**Corpo da requisição** (obrigatório)

- `application/json` → [`FormDataPutSchema`](schemas.md#formdataputschema)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `key`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="delete-api-v1-explore-form-data-key"></a>

## DELETE /api/v1/explore/form_data/{key}

**Excluir um form_data**

<sub>Original: _Delete a form_data_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `key` | path | string | sim | The form_data key. |
| `tab_id` | query | integer | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `message`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

