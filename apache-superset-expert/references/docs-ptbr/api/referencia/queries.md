# Consultas (Queries)

> Tag OpenAPI original: `Queries` — 17 endpoint(s).

Ver e gerenciar o histórico de consultas do SQL Lab e as consultas salvas.

[← Voltar ao índice da API](README.md) · [Autenticação](../autenticacao.md) · [Schemas](schemas.md)

## Resumo

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/query/`](#get-api-v1-query) | Listar consultas |
| `GET` | [`/api/v1/query/distinct/{column_name}`](#get-api-v1-query-distinct-column-name) | Obter valores distintos de um campo |
| `GET` | [`/api/v1/query/related/{column_name}`](#get-api-v1-query-related-column-name) | Obter dados de campos relacionados |
| `POST` | [`/api/v1/query/stop`](#post-api-v1-query-stop) | Parar manualmente uma consulta pelo client_id |
| `GET` | [`/api/v1/query/updated_since`](#get-api-v1-query-updated-since) | Listar consultas alteradas após last_updated_ms |
| `GET` | [`/api/v1/query/{pk}`](#get-api-v1-query-pk) | Obter informações detalhadas de uma consulta |
| `GET` | [`/api/v1/saved_query/`](#get-api-v1-saved-query) | Listar consultas salvas |
| `POST` | [`/api/v1/saved_query/`](#post-api-v1-saved-query) | Criar uma consulta salva |
| `DELETE` | [`/api/v1/saved_query/`](#delete-api-v1-saved-query) | Excluir consultas salvas em lote |
| `GET` | [`/api/v1/saved_query/_info`](#get-api-v1-saved-query-info) | Obter metadados sobre este recurso da API |
| `GET` | [`/api/v1/saved_query/distinct/{column_name}`](#get-api-v1-saved-query-distinct-column-name) | Obter valores distintos de um campo |
| `GET` | [`/api/v1/saved_query/export/`](#get-api-v1-saved-query-export) | Baixar várias consultas salvas como arquivos YAML |
| `POST` | [`/api/v1/saved_query/import/`](#post-api-v1-saved-query-import) | Importar consultas salvas com bancos associados |
| `GET` | [`/api/v1/saved_query/related/{column_name}`](#get-api-v1-saved-query-related-column-name) | Obter dados de campos relacionados |
| `GET` | [`/api/v1/saved_query/{pk}`](#get-api-v1-saved-query-pk) | Obter uma consulta salva |
| `PUT` | [`/api/v1/saved_query/{pk}`](#put-api-v1-saved-query-pk) | Atualizar uma consulta salva |
| `DELETE` | [`/api/v1/saved_query/{pk}`](#delete-api-v1-saved-query-pk) | Excluir uma consulta salva |

---

<a id="get-api-v1-query"></a>

## GET /api/v1/query/

**Listar consultas**

<sub>Original: _Get a list of queries_</sub>

Lista consultas; use parâmetros de consulta Rison ou JSON para filtrar, ordenar, paginar e selecionar colunas e metadados específicos.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `q` | query | [`get_list_schema`](schemas.md#get-list-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `count`: number, `description_columns`: object, `ids`: array<string>, `label_columns`: object, `list_columns`: array<string>, `list_title`: string, `order_columns`: array<string>, `result`: array<[`QueryRestApi.get_list`](schemas.md#queryrestapi-get-list)> } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-query-distinct-column-name"></a>

## GET /api/v1/query/distinct/{column_name}

**Obter valores distintos de um campo**

<sub>Original: _Get distinct values from field data_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `column_name` | path | string | sim |  |
| `q` | query | [`get_related_schema`](schemas.md#get-related-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → [`DistincResponseSchema`](schemas.md#distincresponseschema) |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-query-related-column-name"></a>

## GET /api/v1/query/related/{column_name}

**Obter dados de campos relacionados**

<sub>Original: _Get related fields data_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `column_name` | path | string | sim |  |
| `q` | query | [`get_related_schema`](schemas.md#get-related-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → [`RelatedResponseSchema`](schemas.md#relatedresponseschema) |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-query-stop"></a>

## POST /api/v1/query/stop

**Parar manualmente uma consulta pelo client_id**

<sub>Original: _Manually stop a query with client_id_</sub>

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

_Stop query schema_

- `application/json` → [`StopQuerySchema`](schemas.md#stopqueryschema)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) |  |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-query-updated-since"></a>

## GET /api/v1/query/updated_since

**Listar consultas alteradas após last_updated_ms**

<sub>Original: _Get a list of queries that changed after last_updated_ms_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `q` | query | [`queries_get_updated_since_schema`](schemas.md#queries-get-updated-since-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: array<[`QueryRestApi.get`](schemas.md#queryrestapi-get)> } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-query-pk"></a>

## GET /api/v1/query/{pk}

**Obter informações detalhadas de uma consulta**

<sub>Original: _Get query detail information_</sub>

Obtém um item do modelo.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |
| `q` | query | [`get_item_schema`](schemas.md#get-item-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `description_columns`: object, `id`: string, `label_columns`: object, `result`: [`QueryRestApi.get`](schemas.md#queryrestapi-get), `show_columns`: array<string>, `show_title`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-saved-query"></a>

## GET /api/v1/saved_query/

**Listar consultas salvas**

<sub>Original: _Get a list of saved queries_</sub>

Lista consultas salvas; use parâmetros de consulta Rison ou JSON para filtrar, ordenar, paginar e selecionar colunas e metadados específicos.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `q` | query | [`get_list_schema`](schemas.md#get-list-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `count`: number, `description_columns`: object, `ids`: array<string>, `label_columns`: object, `list_columns`: array<string>, `list_title`: string, `order_columns`: array<string>, `result`: array<[`SavedQueryRestApi.get_list`](schemas.md#savedqueryrestapi-get-list)> } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-saved-query"></a>

## POST /api/v1/saved_query/

**Criar uma consulta salva**

<sub>Original: _Create a saved query_</sub>

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

_Model schema_

- `application/json` → [`SavedQueryRestApi.post`](schemas.md#savedqueryrestapi-post)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `201` | Criado | `application/json` → { `id`: string, `result`: [`SavedQueryRestApi.post`](schemas.md#savedqueryrestapi-post) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="delete-api-v1-saved-query"></a>

## DELETE /api/v1/saved_query/

**Excluir consultas salvas em lote**

<sub>Original: _Bulk delete saved queries_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `q` | query | [`get_delete_ids_schema`](schemas.md#get-delete-ids-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-saved-query-info"></a>

## GET /api/v1/saved_query/_info

**Obter metadados sobre este recurso da API**

<sub>Original: _Get metadata information about this API resource_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `q` | query | [`get_info_schema`](schemas.md#get-info-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `add_columns`: object, `edit_columns`: object, `filters`: object, `permissions`: array<string> } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-saved-query-distinct-column-name"></a>

## GET /api/v1/saved_query/distinct/{column_name}

**Obter valores distintos de um campo**

<sub>Original: _Get distinct values from field data_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `column_name` | path | string | sim |  |
| `q` | query | [`get_related_schema`](schemas.md#get-related-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → [`DistincResponseSchema`](schemas.md#distincresponseschema) |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-saved-query-export"></a>

## GET /api/v1/saved_query/export/

**Baixar várias consultas salvas como arquivos YAML**

<sub>Original: _Download multiple saved queries as YAML files_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `q` | query | [`get_export_ids_schema`](schemas.md#get-export-ids-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/zip` → string (binary) |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-saved-query-import"></a>

## POST /api/v1/saved_query/import/

**Importar consultas salvas com bancos associados**

<sub>Original: _Import saved queries with associated databases_</sub>

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

- `multipart/form-data` → { `encrypted_extra_secrets`: string, `formData`: string (binary), `overwrite`: boolean, `passwords`: string, `ssh_tunnel_passwords`: string, `ssh_tunnel_private_key_passwords`: string, `ssh_tunnel_private_keys`: string }

Campos (`multipart/form-data`):

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `encrypted_extra_secrets` | string |  | JSON map of sensitive values for masked_encrypted_extra fields of featured databases. Keys are file paths (e.g., "databases/db.yaml") and values are JSON objects mapping JSONPath expressions to secrets. |
| `formData` | string (binary) |  | upload file (ZIP) |
| `overwrite` | boolean |  | overwrite existing saved queries? |
| `passwords` | string |  | JSON map of passwords for each featured database in the ZIP file. If the ZIP includes a database config in the path `databases/MyDatabase.yaml`, the password should be provided in the following format: `{"databases/MyDatabase.yaml": "my_password"}`. |
| `ssh_tunnel_passwords` | string |  | JSON map of passwords for each ssh_tunnel associated to a featured database in the ZIP file. If the ZIP includes a ssh_tunnel config in the path `databases/MyDatabase.yaml`, the password should be provided in the following format: `{"databases/MyDatabase.yaml": "my_password"}`. |
| `ssh_tunnel_private_key_passwords` | string |  | JSON map of private_key_passwords for each ssh_tunnel associated to a featured database in the ZIP file. If the ZIP includes a ssh_tunnel config in the path `databases/MyDatabase.yaml`, the private_key should be provided in the following format: `{"databases/MyDatabase.yaml": "my_private_key_password"}`. |
| `ssh_tunnel_private_keys` | string |  | JSON map of private_keys for each ssh_tunnel associated to a featured database in the ZIP file. If the ZIP includes a ssh_tunnel config in the path `databases/MyDatabase.yaml`, the private_key should be provided in the following format: `{"databases/MyDatabase.yaml": "my_private_key"}`. |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `message`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-saved-query-related-column-name"></a>

## GET /api/v1/saved_query/related/{column_name}

**Obter dados de campos relacionados**

<sub>Original: _Get related fields data_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `column_name` | path | string | sim |  |
| `q` | query | [`get_related_schema`](schemas.md#get-related-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → [`RelatedResponseSchema`](schemas.md#relatedresponseschema) |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-saved-query-pk"></a>

## GET /api/v1/saved_query/{pk}

**Obter uma consulta salva**

<sub>Original: _Get a saved query_</sub>

Obtém um item do modelo.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |
| `q` | query | [`get_item_schema`](schemas.md#get-item-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `description_columns`: object, `id`: string, `label_columns`: object, `result`: [`SavedQueryRestApi.get`](schemas.md#savedqueryrestapi-get), `show_columns`: array<string>, `show_title`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="put-api-v1-saved-query-pk"></a>

## PUT /api/v1/saved_query/{pk}

**Atualizar uma consulta salva**

<sub>Original: _Update a saved query_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |

**Corpo da requisição** (obrigatório)

_Model schema_

- `application/json` → [`SavedQueryRestApi.put`](schemas.md#savedqueryrestapi-put)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: [`SavedQueryRestApi.put`](schemas.md#savedqueryrestapi-put) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="delete-api-v1-saved-query-pk"></a>

## DELETE /api/v1/saved_query/{pk}

**Excluir uma consulta salva**

<sub>Original: _Delete a saved query_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

