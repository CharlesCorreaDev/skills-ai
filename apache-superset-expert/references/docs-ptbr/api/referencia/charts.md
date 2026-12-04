# Gráficos (Charts)

> Tag OpenAPI original: `Charts` — 27 endpoint(s).

Criar, ler, atualizar e excluir gráficos (slices) e obter seus dados.

[← Voltar ao índice da API](README.md) · [Autenticação](../autenticacao.md) · [Schemas](schemas.md)

## Resumo

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/chart/`](#get-api-v1-chart) | Listar gráficos |
| `POST` | [`/api/v1/chart/`](#post-api-v1-chart) | Criar um novo gráfico |
| `DELETE` | [`/api/v1/chart/`](#delete-api-v1-chart) | Excluir gráficos em lote (exclusão lógica, recuperável via restore, quando a feature flag SOFT_DELETE está ativa; permanente caso contrário) |
| `GET` | [`/api/v1/chart/_info`](#get-api-v1-chart-info) | Obter metadados sobre este recurso da API |
| `POST` | [`/api/v1/chart/data`](#post-api-v1-chart-data) | Retornar o payload de dados da consulta informada |
| `POST` | [`/api/v1/chart/data/stop`](#post-api-v1-chart-data-stop) | Cancelar uma consulta chart-data em execução |
| `GET` | [`/api/v1/chart/export/`](#get-api-v1-chart-export) | Baixar vários gráficos como arquivos YAML |
| `GET` | [`/api/v1/chart/favorite_status/`](#get-api-v1-chart-favorite-status) | Verificar gráficos favoritados pelo usuário atual |
| `POST` | [`/api/v1/chart/import/`](#post-api-v1-chart-import) | Importar gráfico(s) com datasets e bancos associados |
| `GET` | [`/api/v1/chart/related/{column_name}`](#get-api-v1-chart-related-column-name) | Obter dados de campos relacionados |
| `PUT` | [`/api/v1/chart/warm_up_cache`](#put-api-v1-chart-warm-up-cache) | Aquecer o cache do gráfico |
| `GET` | [`/api/v1/chart/{id_or_uuid}`](#get-api-v1-chart-id-or-uuid) | Obter informações detalhadas de um gráfico |
| `PUT` | [`/api/v1/chart/{pk}`](#put-api-v1-chart-pk) | Atualizar um gráfico |
| `DELETE` | [`/api/v1/chart/{pk}`](#delete-api-v1-chart-pk) | Excluir um gráfico (exclusão lógica, recuperável via restore, quando a feature flag SOFT_DELETE está ativa; permanente caso contrário) |
| `GET` | [`/api/v1/chart/{pk}/cache_screenshot/`](#get-api-v1-chart-pk-cache-screenshot) | Calcular e armazenar em cache uma captura de tela |
| `GET` | [`/api/v1/chart/{pk}/data/`](#get-api-v1-chart-pk-data) | Retornar o payload de dados de um gráfico |
| `GET` | [`/api/v1/chart/{pk}/deck_layers/`](#get-api-v1-chart-pk-deck-layers) | Obter os gráficos de subcamada declarados por um gráfico deck.gl Multiple Layers |
| `POST` | [`/api/v1/chart/{pk}/favorites/`](#post-api-v1-chart-pk-favorites) | Marcar o gráfico como favorito do usuário atual |
| `DELETE` | [`/api/v1/chart/{pk}/favorites/`](#delete-api-v1-chart-pk-favorites) | Remover o gráfico da lista de favoritos do usuário |
| `GET` | [`/api/v1/chart/{pk}/screenshot/{digest}/`](#get-api-v1-chart-pk-screenshot-digest) | Obter do cache uma captura de tela já calculada |
| `GET` | [`/api/v1/chart/{pk}/thumbnail/{digest}/`](#get-api-v1-chart-pk-thumbnail-digest) | Obter a miniatura de um gráfico |
| `GET` | [`/api/v1/chart/{uuid_str}/activity/`](#get-api-v1-chart-uuid-str-activity) | Fluxo de atividades — edições do próprio gráfico + datasets aos quais o gráfico apontava durante a associação |
| `GET` | [`/api/v1/chart/{uuid_str}/versions/`](#get-api-v1-chart-uuid-str-versions) | Retornar o histórico de versões de um gráfico |
| `GET` | [`/api/v1/chart/{uuid_str}/versions/{version_uuid_str}/`](#get-api-v1-chart-uuid-str-versions-version-uuid-str) | Snapshot somente leitura do gráfico em uma versão |
| `POST` | [`/api/v1/chart/{uuid_str}/versions/{version_uuid_str}/restore`](#post-api-v1-chart-uuid-str-versions-version-uuid-str-restore) | Reverter um gráfico para uma versão anterior (não destrutivo) |
| `POST` | [`/api/v1/chart/{uuid}/purge`](#post-api-v1-chart-uuid-purge) | Excluir permanentemente um gráfico excluído logicamente |
| `POST` | [`/api/v1/chart/{uuid}/restore`](#post-api-v1-chart-uuid-restore) | Restaurar um gráfico excluído logicamente |

---

<a id="get-api-v1-chart"></a>

## GET /api/v1/chart/

**Listar gráficos**

<sub>Original: _Get a list of charts_</sub>

Lista gráficos; use parâmetros de consulta Rison ou JSON para filtrar, ordenar, paginar e selecionar colunas e metadados específicos.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `q` | query | [`chart_get_list_schema`](schemas.md#chart-get-list-schema) | não | Rison-encoded list query. viz_type_order may contain up to 256 unique visualization type slugs, each at most 250 characters, in the display-name order to use when sorting by viz_type. |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `count`: integer, `ids`: array<integer>, `result`: array<allOf([`ChartRestApi.get_list`](schemas.md#chartrestapi-get-list), object)> } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-chart"></a>

## POST /api/v1/chart/

**Criar um novo gráfico**

<sub>Original: _Create a new chart_</sub>

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

_Chart schema_

- `application/json` → [`ChartRestApi.post`](schemas.md#chartrestapi-post)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `201` | Criado | `application/json` → { `id`: number, `result`: [`ChartRestApi.post`](schemas.md#chartrestapi-post) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="delete-api-v1-chart"></a>

## DELETE /api/v1/chart/

**Excluir gráficos em lote (exclusão lógica, recuperável via restore, quando a feature flag SOFT_DELETE está ativa; permanente caso contrário)**

<sub>Original: _Bulk delete charts (soft delete, recoverable via restore, when the SOFT_DELETE feature flag is enabled; permanent otherwise)_</sub>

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
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-chart-info"></a>

## GET /api/v1/chart/_info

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

<a id="post-api-v1-chart-data"></a>

## POST /api/v1/chart/data

**Retornar o payload de dados da consulta informada**

<sub>Original: _Return payload data response for the given query_</sub>

Recebe um query context montado no cliente e retorna o payload de dados da consulta.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `download_reason` | query | string | não | Why the data is being downloaded. Required when the REQUIRE_DOWNLOAD_REASON setting is enabled; recorded in the event log. |

**Corpo da requisição** (obrigatório)

_A query context consists of a datasource from which to fetch data and one or many query objects._

- `application/json` → [`ChartDataQueryContextSchema`](schemas.md#chartdataquerycontextschema)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → [`ChartDataResponseSchema`](schemas.md#chartdataresponseschema) |
| `202` | Aceito (processamento assíncrono) | `application/json` → [`ChartDataAsyncResponseSchema`](schemas.md#chartdataasyncresponseschema) |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-chart-data-stop"></a>

## POST /api/v1/chart/data/stop

**Cancelar uma consulta chart-data em execução**

<sub>Original: _Cancel a running chart-data query_</sub>

Cancela a consulta no data warehouse iniciada por uma requisição chart-data com o `client_id` informado, em bancos cujo engine suporta cancelamento. O `client_id` só é resolvido entre as consultas em andamento do próprio usuário, então não pode ser usado para atingir a consulta de outra pessoa.

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

- `application/json` → [`ChartDataStopSchema`](schemas.md#chartdatastopschema)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: object } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-chart-export"></a>

## GET /api/v1/chart/export/

**Baixar vários gráficos como arquivos YAML**

<sub>Original: _Download multiple charts as YAML files_</sub>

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

<a id="get-api-v1-chart-favorite-status"></a>

## GET /api/v1/chart/favorite_status/

**Verificar gráficos favoritados pelo usuário atual**

<sub>Original: _Check favorited charts for current user_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `q` | query | [`get_fav_star_ids_schema`](schemas.md#get-fav-star-ids-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → [`GetFavStarIdsSchema`](schemas.md#getfavstaridsschema) |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-chart-import"></a>

## POST /api/v1/chart/import/

**Importar gráfico(s) com datasets e bancos associados**

<sub>Original: _Import chart(s) with associated datasets and databases_</sub>

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

- `multipart/form-data` → { `encrypted_extra_secrets`: string, `formData`: string (binary), `overwrite`: boolean, `passwords`: string, `ssh_tunnel_passwords`: string, `ssh_tunnel_private_key_passwords`: string, `ssh_tunnel_private_keys`: string }

Campos (`multipart/form-data`):

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `encrypted_extra_secrets` | string |  | JSON map of sensitive values for masked_encrypted_extra fields of featured databases. Keys are file paths (e.g., "databases/db.yaml") and values are JSON objects mapping JSONPath expressions to secrets. |
| `formData` | string (binary) |  | upload file (ZIP) |
| `overwrite` | boolean |  | overwrite existing charts? |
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

<a id="get-api-v1-chart-related-column-name"></a>

## GET /api/v1/chart/related/{column_name}

**Obter dados de campos relacionados**

<sub>Original: _Get related fields data_</sub>

Lista todas as entidades relacionadas possíveis de um gráfico. Use `editors` como parâmetro `column_name`.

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

<a id="put-api-v1-chart-warm-up-cache"></a>

## PUT /api/v1/chart/warm_up_cache

**Aquecer o cache do gráfico**

<sub>Original: _Warm up the cache for the chart_</sub>

Aquece o cache do gráfico. Para slices ocorre um refresh forçado. Os `extra_filters` podem ser obtidos dos registros na coluna `logs.json` (JSON) associados à ação `explore`.

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

_Identifies the chart to warm up cache for, and any additional dashboard or filter context to use._

- `application/json` → [`ChartCacheWarmUpRequestSchema`](schemas.md#chartcachewarmuprequestschema)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → [`ChartCacheWarmUpResponseSchema`](schemas.md#chartcachewarmupresponseschema) |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-chart-id-or-uuid"></a>

## GET /api/v1/chart/{id_or_uuid}

**Obter informações detalhadas de um gráfico**

<sub>Original: _Get a chart detail information_</sub>

Obtém um gráfico.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `id_or_uuid` | path | string | sim | Either the id of the chart, or its uuid |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: [`ChartGetResponseSchema`](schemas.md#chartgetresponseschema) } |
| `302` | Redirecionamento |  |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |

---

<a id="put-api-v1-chart-pk"></a>

## PUT /api/v1/chart/{pk}

**Atualizar um gráfico**

<sub>Original: _Update a chart_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |

**Corpo da requisição** (obrigatório)

_Chart schema_

- `application/json` → [`ChartRestApi.put`](schemas.md#chartrestapi-put)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `id`: number, `new_transaction_id`: integer, `new_version`: integer, `new_version_uuid`: string (uuid), `old_transaction_id`: integer, `old_version`: integer, `old_version_uuid`: string (uuid), `result`: [`ChartRestApi.put`](schemas.md#chartrestapi-put) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="delete-api-v1-chart-pk"></a>

## DELETE /api/v1/chart/{pk}

**Excluir um gráfico (exclusão lógica, recuperável via restore, quando a feature flag SOFT_DELETE está ativa; permanente caso contrário)**

<sub>Original: _Delete a chart (soft delete, recoverable via restore, when the SOFT_DELETE feature flag is enabled; permanent otherwise)_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-chart-pk-cache-screenshot"></a>

## GET /api/v1/chart/{pk}/cache_screenshot/

**Calcular e armazenar em cache uma captura de tela**

<sub>Original: _Compute and cache a screenshot_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |
| `q` | query | [`screenshot_query_schema`](schemas.md#screenshot-query-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → [`ChartCacheScreenshotResponseSchema`](schemas.md#chartcachescreenshotresponseschema) |
| `202` | Aceito (processamento assíncrono) | `application/json` → [`ChartCacheScreenshotResponseSchema`](schemas.md#chartcachescreenshotresponseschema) |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-chart-pk-data"></a>

## GET /api/v1/chart/{pk}/data/

**Retornar o payload de dados de um gráfico**

<sub>Original: _Return payload data response for a chart_</sub>

Recebe o ID de um gráfico e usa o query context armazenado quando o gráfico foi salvo para retornar o payload de dados. Quando `filters_dashboard_id` é informado, o SQL compilado do gráfico inclui os valores padrão dos filtros do dashboard que estão no escopo.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim | The chart ID |
| `format` | query | string | não | The format in which the data should be returned |
| `type` | query | string | não | The type in which the data should be returned |
| `force` | query | boolean | não | Should the queries be forced to load from the source |
| `filters_dashboard_id` | query | integer | não | Dashboard ID whose filter defaults should be applied to the chart's query context. The chart must belong to the specified dashboard. Only in scope filters with static default values are applied; filters that require a database query (I.E. defaultToFirstItem) or have no default are reported in the dashboard_filters response metadata. |
| `download_reason` | query | string | não | Why the data is being downloaded. Required when the REQUIRE_DOWNLOAD_REASON setting is enabled; recorded in the event log. |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → [`ChartDataResponseSchema`](schemas.md#chartdataresponseschema) |
| `202` | Aceito (processamento assíncrono) | `application/json` → [`ChartDataAsyncResponseSchema`](schemas.md#chartdataasyncresponseschema) |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-chart-pk-deck-layers"></a>

## GET /api/v1/chart/{pk}/deck_layers/

**Obter os gráficos de subcamada declarados por um gráfico deck.gl Multiple Layers**

<sub>Original: _Get the sub-layer charts declared by a deck.gl Multiple Layers chart_</sub>

Gráficos Multiple Layers (viz_type "deck_multi") referenciam outros gráficos salvos como camadas via configuração `deck_slices`, mas esses gráficos de camada normalmente não estão em nenhum dashboard próprio; assim, um `GET /api/v1/chart/<id>` por camada pode retornar 404 para um principal (ex.: um convidado embedded) que só tem direito ao contêiner. Este endpoint valida o acesso no gráfico contêiner e resolve as camadas que ele declara, espelhando o acesso que o antigo pipeline explore_json concedia no servidor.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim | The id of the Multiple Layers container chart |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: array<object> } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-chart-pk-favorites"></a>

## POST /api/v1/chart/{pk}/favorites/

**Marcar o gráfico como favorito do usuário atual**

<sub>Original: _Mark the chart as favorite for the current user_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: object } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="delete-api-v1-chart-pk-favorites"></a>

## DELETE /api/v1/chart/{pk}/favorites/

**Remover o gráfico da lista de favoritos do usuário**

<sub>Original: _Remove the chart from the user favorite list_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: object } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-chart-pk-screenshot-digest"></a>

## GET /api/v1/chart/{pk}/screenshot/{digest}/

**Obter do cache uma captura de tela já calculada**

<sub>Original: _Get a computed screenshot from cache_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |
| `digest` | path | string | sim |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `image/*` → string (binary) |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-chart-pk-thumbnail-digest"></a>

## GET /api/v1/chart/{pk}/thumbnail/{digest}/

**Obter a miniatura de um gráfico**

<sub>Original: _Get chart thumbnail_</sub>

Calcula ou obtém do cache a miniatura já calculada do gráfico.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |
| `digest` | path | string | sim | A hex digest that makes this chart unique |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `image/*` → string (binary) |
| `302` | Redirecionamento |  |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-chart-uuid-str-activity"></a>

## GET /api/v1/chart/{uuid_str}/activity/

**Fluxo de atividades — edições do próprio gráfico + datasets aos quais o gráfico apontava durante a associação**

<sub>Original: _Activity stream — chart own edits + datasets the chart pointed at during association_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `uuid_str` | path | string (uuid) | sim | Chart UUID |
| `since` | query | string (date-time) | não |  |
| `until` | query | string (date-time) | não |  |
| `include` | query | string (enum: `self`, `related`, `all`) | não |  |
| `q` | query | string | não | Case-insensitive search over the full history (summary, entity name, kind, path, values) — applied before pagination, so `count` reflects the matches. |
| `page` | query | integer | não |  |
| `page_size` | query | integer | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → [`ActivityResponse`](schemas.md#activityresponse) |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |

---

<a id="get-api-v1-chart-uuid-str-versions"></a>

## GET /api/v1/chart/{uuid_str}/versions/

**Retornar o histórico de versões de um gráfico**

<sub>Original: _Return the version history for a chart_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `uuid_str` | path | string (uuid) | sim | Chart UUID |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `count`: integer, `result`: array<[`VersionListItemSchema`](schemas.md#versionlistitemschema)> } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |

---

<a id="get-api-v1-chart-uuid-str-versions-version-uuid-str"></a>

## GET /api/v1/chart/{uuid_str}/versions/{version_uuid_str}/

**Snapshot somente leitura do gráfico em uma versão**

<sub>Original: _Read-only snapshot of the chart at a given version_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `uuid_str` | path | string (uuid) | sim | Chart UUID |
| `version_uuid_str` | path | string (uuid) | sim | Version UUID as returned by the list endpoint |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: object } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |

---

<a id="post-api-v1-chart-uuid-str-versions-version-uuid-str-restore"></a>

## POST /api/v1/chart/{uuid_str}/versions/{version_uuid_str}/restore

**Reverter um gráfico para uma versão anterior (não destrutivo)**

<sub>Original: _Revert a chart to an earlier version (non-destructive)_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `uuid_str` | path | string (uuid) | sim | Chart UUID |
| `version_uuid_str` | path | string (uuid) | sim | Version UUID as returned by the list-versions endpoint. Stable across retention pruning. |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `message`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |

---

<a id="post-api-v1-chart-uuid-purge"></a>

## POST /api/v1/chart/{uuid}/purge

**Excluir permanentemente um gráfico excluído logicamente**

<sub>Original: _Permanently delete a soft-deleted chart_</sub>

Remove de forma irreversível um gráfico arquivado e seus dependentes. Restrito a proprietários e admins (o mesmo público do restore).

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `uuid` | path | string (uuid) | sim |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-chart-uuid-restore"></a>

## POST /api/v1/chart/{uuid}/restore

**Restaurar um gráfico excluído logicamente**

<sub>Original: _Restore a soft-deleted chart_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `uuid` | path | string (uuid) | sim |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

