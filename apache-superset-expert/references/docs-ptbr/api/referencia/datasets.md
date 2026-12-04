# Datasets

> Tag OpenAPI original: `Datasets` — 28 endpoint(s).

Gerenciar datasets (tabelas físicas ou virtuais) usados para construir gráficos.

[← Voltar ao índice da API](README.md) · [Autenticação](../autenticacao.md) · [Schemas](schemas.md)

## Resumo

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/dataset/`](#get-api-v1-dataset) | Listar datasets |
| `POST` | [`/api/v1/dataset/`](#post-api-v1-dataset) | Criar um novo dataset |
| `DELETE` | [`/api/v1/dataset/`](#delete-api-v1-dataset) | Excluir datasets em lote (exclusão lógica, recuperável via restore, quando a feature flag SOFT_DELETE está ativa; permanente caso contrário) |
| `GET` | [`/api/v1/dataset/_info`](#get-api-v1-dataset-info) | Obter metadados sobre este recurso da API |
| `GET` | [`/api/v1/dataset/distinct/{column_name}`](#get-api-v1-dataset-distinct-column-name) | Obter valores distintos de um campo |
| `POST` | [`/api/v1/dataset/duplicate`](#post-api-v1-dataset-duplicate) | Duplicar um dataset |
| `GET` | [`/api/v1/dataset/export/`](#get-api-v1-dataset-export) | Baixar vários datasets como arquivos YAML |
| `POST` | [`/api/v1/dataset/get_or_create/`](#post-api-v1-dataset-get-or-create) | Obter uma tabela pelo nome, ou criá-la se não existir |
| `POST` | [`/api/v1/dataset/import/`](#post-api-v1-dataset-import) | Importar dataset(s) com bancos associados |
| `GET` | [`/api/v1/dataset/related/{column_name}`](#get-api-v1-dataset-related-column-name) | Obter dados de campos relacionados |
| `GET` | [`/api/v1/dataset/related_objects/`](#get-api-v1-dataset-related-objects) | Obter gráficos e dashboards associados a vários datasets |
| `PUT` | [`/api/v1/dataset/warm_up_cache`](#put-api-v1-dataset-warm-up-cache) | Aquecer o cache de cada gráfico alimentado pela tabela informada |
| `GET` | [`/api/v1/dataset/{id_or_uuid}`](#get-api-v1-dataset-id-or-uuid) | Obter um dataset |
| `GET` | [`/api/v1/dataset/{id_or_uuid}/related_objects`](#get-api-v1-dataset-id-or-uuid-related-objects) | Obter a contagem de gráficos e dashboards associados a um dataset |
| `PUT` | [`/api/v1/dataset/{pk}`](#put-api-v1-dataset-pk) | Atualizar um dataset |
| `DELETE` | [`/api/v1/dataset/{pk}`](#delete-api-v1-dataset-pk) | Excluir um dataset (exclusão lógica, recuperável via restore, quando a feature flag SOFT_DELETE está ativa; permanente caso contrário) |
| `DELETE` | [`/api/v1/dataset/{pk}/column/{column_id}`](#delete-api-v1-dataset-pk-column-column-id) | Excluir uma coluna de dataset |
| `GET` | [`/api/v1/dataset/{pk}/drill_info/`](#get-api-v1-dataset-pk-drill-info) | Obter informações de drill de um dataset |
| `DELETE` | [`/api/v1/dataset/{pk}/metric/{metric_id}`](#delete-api-v1-dataset-pk-metric-metric-id) | Excluir uma métrica de dataset |
| `POST` | [`/api/v1/dataset/{pk}/partition_mapping/preview/`](#post-api-v1-dataset-pk-partition-mapping-preview) | Pré-visualizar um mapeamento de filtro de partição |
| `PUT` | [`/api/v1/dataset/{pk}/refresh`](#put-api-v1-dataset-pk-refresh) | Atualizar e sincronizar as colunas de um dataset |
| `GET` | [`/api/v1/dataset/{uuid_str}/activity/`](#get-api-v1-dataset-uuid-str-activity) | Obter o fluxo de atividades de um dataset |
| `GET` | [`/api/v1/dataset/{uuid_str}/versions/`](#get-api-v1-dataset-uuid-str-versions) | Retornar o histórico de versões de um dataset |
| `GET` | [`/api/v1/dataset/{uuid_str}/versions/{version_uuid_str}/`](#get-api-v1-dataset-uuid-str-versions-version-uuid-str) | Snapshot somente leitura do dataset em uma versão |
| `POST` | [`/api/v1/dataset/{uuid_str}/versions/{version_uuid_str}/restore`](#post-api-v1-dataset-uuid-str-versions-version-uuid-str-restore) | Reverter um dataset para uma versão anterior (não destrutivo) |
| `POST` | [`/api/v1/dataset/{uuid}/purge`](#post-api-v1-dataset-uuid-purge) | Excluir permanentemente um dataset excluído logicamente |
| `GET` | [`/api/v1/dataset/{uuid}/purge-impact`](#get-api-v1-dataset-uuid-purge-impact) | Pré-visualizar o impacto em dependências de expurgar um dataset arquivado |
| `POST` | [`/api/v1/dataset/{uuid}/restore`](#post-api-v1-dataset-uuid-restore) | Restaurar um dataset excluído logicamente |

---

<a id="get-api-v1-dataset"></a>

## GET /api/v1/dataset/

**Listar datasets**

<sub>Original: _Get a list of datasets_</sub>

Lista datasets; use parâmetros de consulta Rison ou JSON para filtrar, ordenar, paginar e selecionar colunas e metadados específicos.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `q` | query | [`get_list_schema`](schemas.md#get-list-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `count`: number, `description_columns`: object, `ids`: array<string>, `label_columns`: object, `list_columns`: array<string>, `list_title`: string, `order_columns`: array<string>, `result`: array<[`DatasetRestApi.get_list`](schemas.md#datasetrestapi-get-list)> } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-dataset"></a>

## POST /api/v1/dataset/

**Criar um novo dataset**

<sub>Original: _Create a new dataset_</sub>

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

_Dataset schema_

- `application/json` → [`DatasetRestApi.post`](schemas.md#datasetrestapi-post)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `201` | Criado | `application/json` → { `id`: number, `result`: [`DatasetRestApi.post`](schemas.md#datasetrestapi-post) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="delete-api-v1-dataset"></a>

## DELETE /api/v1/dataset/

**Excluir datasets em lote (exclusão lógica, recuperável via restore, quando a feature flag SOFT_DELETE está ativa; permanente caso contrário)**

<sub>Original: _Bulk delete datasets (soft delete, recoverable via restore, when the SOFT_DELETE feature flag is enabled; permanent otherwise)_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `q` | query | [`get_delete_ids_schema`](schemas.md#get-delete-ids-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `message`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-dataset-info"></a>

## GET /api/v1/dataset/_info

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

<a id="get-api-v1-dataset-distinct-column-name"></a>

## GET /api/v1/dataset/distinct/{column_name}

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

<a id="post-api-v1-dataset-duplicate"></a>

## POST /api/v1/dataset/duplicate

**Duplicar um dataset**

<sub>Original: _Duplicate a dataset_</sub>

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

_Dataset schema_

- `application/json` → [`DatasetDuplicateSchema`](schemas.md#datasetduplicateschema)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `201` | Criado | `application/json` → { `id`: number, `result`: [`DatasetDuplicateSchema`](schemas.md#datasetduplicateschema) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-dataset-export"></a>

## GET /api/v1/dataset/export/

**Baixar vários datasets como arquivos YAML**

<sub>Original: _Download multiple datasets as YAML files_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `q` | query | [`get_export_ids_schema`](schemas.md#get-export-ids-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `text/plain` → string |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-dataset-get-or-create"></a>

## POST /api/v1/dataset/get_or_create/

**Obter uma tabela pelo nome, ou criá-la se não existir**

<sub>Original: _Retrieve a table by name, or create it if it does not exist_</sub>

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

- `application/json` → [`GetOrCreateDatasetSchema`](schemas.md#getorcreatedatasetschema)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: object } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-dataset-import"></a>

## POST /api/v1/dataset/import/

**Importar dataset(s) com bancos associados**

<sub>Original: _Import dataset(s) with associated databases_</sub>

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

- `multipart/form-data` → { `encrypted_extra_secrets`: string, `formData`: string (binary), `overwrite`: boolean, `passwords`: string, `ssh_tunnel_passwords`: string, `ssh_tunnel_private_key_passwords`: string, `ssh_tunnel_private_keys`: string, `sync_columns`: boolean, `sync_metrics`: boolean }

Campos (`multipart/form-data`):

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `encrypted_extra_secrets` | string |  | JSON map of sensitive values for masked_encrypted_extra fields of featured databases. Keys are file paths (e.g., "databases/db.yaml") and values are JSON objects mapping JSONPath expressions to secrets. |
| `formData` | string (binary) |  | upload file (ZIP or YAML) |
| `overwrite` | boolean |  | overwrite existing datasets? |
| `passwords` | string |  | JSON map of passwords for each featured database in the ZIP file. If the ZIP includes a database config in the path `databases/MyDatabase.yaml`, the password should be provided in the following format: `{"databases/MyDatabase.yaml": "my_password"}`. |
| `ssh_tunnel_passwords` | string |  | JSON map of passwords for each ssh_tunnel associated to a featured database in the ZIP file. If the ZIP includes a ssh_tunnel config in the path `databases/MyDatabase.yaml`, the password should be provided in the following format: `{"databases/MyDatabase.yaml": "my_password"}`. |
| `ssh_tunnel_private_key_passwords` | string |  | JSON map of private_key_passwords for each ssh_tunnel associated to a featured database in the ZIP file. If the ZIP includes a ssh_tunnel config in the path `databases/MyDatabase.yaml`, the private_key should be provided in the following format: `{"databases/MyDatabase.yaml": "my_private_key_password"}`. |
| `ssh_tunnel_private_keys` | string |  | JSON map of private_keys for each ssh_tunnel associated to a featured database in the ZIP file. If the ZIP includes a ssh_tunnel config in the path `databases/MyDatabase.yaml`, the private_key should be provided in the following format: `{"databases/MyDatabase.yaml": "my_private_key"}`. |
| `sync_columns` | boolean |  | sync columns? |
| `sync_metrics` | boolean |  | sync metrics? |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `message`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-dataset-related-column-name"></a>

## GET /api/v1/dataset/related/{column_name}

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

<a id="get-api-v1-dataset-related-objects"></a>

## GET /api/v1/dataset/related_objects/

**Obter gráficos e dashboards associados a vários datasets**

<sub>Original: _Get charts and dashboards associated to multiple datasets_</sub>

Agrega os gráficos construídos sobre qualquer um dos datasets solicitados e os dashboards que dependem deles, seja por esses gráficos, seja por um filtro nativo ou controle de exibição que aponte para um dataset. Cada gráfico e dashboard aparece uma única vez, mesmo dependendo de vários datasets. Datasets que o usuário não pode ver são ignorados; a resposta só é 404 quando nenhum deles é visível.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `q` | query | [`get_related_objects_ids_schema`](schemas.md#get-related-objects-ids-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → [`DatasetRelatedObjectsResponse`](schemas.md#datasetrelatedobjectsresponse) |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="put-api-v1-dataset-warm-up-cache"></a>

## PUT /api/v1/dataset/warm_up_cache

**Aquecer o cache de cada gráfico alimentado pela tabela informada**

<sub>Original: _Warm up the cache for each chart powered by the given table_</sub>

Aquece o cache da tabela. Para slices ocorre um refresh forçado. Os `extra_filters` podem ser obtidos dos registros na coluna `logs.json` (JSON) associados à ação `explore`.

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

_Identifies the database and table to warm up cache for, and any additional dashboard or filter context to use._

- `application/json` → [`DatasetCacheWarmUpRequestSchema`](schemas.md#datasetcachewarmuprequestschema)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → [`DatasetCacheWarmUpResponseSchema`](schemas.md#datasetcachewarmupresponseschema) |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-dataset-id-or-uuid"></a>

## GET /api/v1/dataset/{id_or_uuid}

**Obter um dataset**

<sub>Original: _Get a dataset_</sub>

Obtém um dataset pelo ID.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `id_or_uuid` | path | string | sim | Either the id of the dataset, or its uuid |
| `q` | query | [`get_item_schema`](schemas.md#get-item-schema) | não |  |
| `include_rendered_sql` | query | boolean | não | Should Jinja macros from sql, metrics and columns be rendered and included in the response |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `id`: string, `result`: [`DatasetRestApi.get`](schemas.md#datasetrestapi-get) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-dataset-id-or-uuid-related-objects"></a>

## GET /api/v1/dataset/{id_or_uuid}/related_objects

**Obter a contagem de gráficos e dashboards associados a um dataset**

<sub>Original: _Get charts and dashboards count associated to a dataset_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `id_or_uuid` | path | string | sim |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → [`DatasetRelatedObjectsResponse`](schemas.md#datasetrelatedobjectsresponse) |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="put-api-v1-dataset-pk"></a>

## PUT /api/v1/dataset/{pk}

**Atualizar um dataset**

<sub>Original: _Update a dataset_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |
| `override_columns` | query | boolean | não |  |
| `If-Match` | header | string | não | Optional optimistic-concurrency guard. Pass the ``ETag`` returned by a prior read of this dataset; the update is rejected with 412 if the dataset has changed since, or with a retryable 409 if a concurrent save won a lock race (see those responses for which action each calls for). |

**Corpo da requisição** (obrigatório)

_Dataset schema_

- `application/json` → [`DatasetRestApi.put`](schemas.md#datasetrestapi-put)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `id`: number, `new_transaction_id`: integer, `new_version`: integer, `new_version_uuid`: string (uuid), `old_transaction_id`: integer, `old_version`: integer, `old_version_uuid`: string (uuid), `result`: [`DatasetRestApi.put`](schemas.md#datasetrestapi-put) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `409` | Conflito | `application/json` → { `message`: string } |
| `412` | The dataset changed since the version identified by the request's ``If-Match`` header; the update was not applied. The token is stale: refetch the entity to pick up the current version before retrying — retrying the same request unchanged will fail again (contrast the retryable 409 above). | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="delete-api-v1-dataset-pk"></a>

## DELETE /api/v1/dataset/{pk}

**Excluir um dataset (exclusão lógica, recuperável via restore, quando a feature flag SOFT_DELETE está ativa; permanente caso contrário)**

<sub>Original: _Delete a dataset (soft delete, recoverable via restore, when the SOFT_DELETE feature flag is enabled; permanent otherwise)_</sub>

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

<a id="delete-api-v1-dataset-pk-column-column-id"></a>

## DELETE /api/v1/dataset/{pk}/column/{column_id}

**Excluir uma coluna de dataset**

<sub>Original: _Delete a dataset column_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim | The dataset pk for this column |
| `column_id` | path | integer | sim | The column id for this dataset |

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

<a id="get-api-v1-dataset-pk-drill-info"></a>

## GET /api/v1/dataset/{pk}/drill_info/

**Obter informações de drill de um dataset**

<sub>Original: _Get dataset drill info_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim | The dataset ID |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: object } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="delete-api-v1-dataset-pk-metric-metric-id"></a>

## DELETE /api/v1/dataset/{pk}/metric/{metric_id}

**Excluir uma métrica de dataset**

<sub>Original: _Delete a dataset metric_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim | The dataset pk for this column |
| `metric_id` | path | integer | sim | The metric id for this dataset |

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

<a id="post-api-v1-dataset-pk-partition-mapping-preview"></a>

## POST /api/v1/dataset/{pk}/partition_mapping/preview/

**Pré-visualizar um mapeamento de filtro de partição**

<sub>Original: _Preview a partition filter mapping_</sub>

Avalia uma transformação de valor de partição sobre valores de amostra e retorna o predicado que seria anexado às consultas. O predicado é montado pelo mesmo código usado no caminho de consulta, então a prévia não diverge do que um gráfico emite. As checagens de parse e de denylist rodam antes de qualquer coisa chegar ao engine, então uma transformação inválida não custa nenhuma consulta.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim | The dataset ID |

**Corpo da requisição** (obrigatório)

- `application/json` → [`PartitionMappingPreviewSchema`](schemas.md#partitionmappingpreviewschema)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: object } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `429` | Muitas requisições | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="put-api-v1-dataset-pk-refresh"></a>

## PUT /api/v1/dataset/{pk}/refresh

**Atualizar e sincronizar as colunas de um dataset**

<sub>Original: _Refresh and update columns of a dataset_</sub>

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

<a id="get-api-v1-dataset-uuid-str-activity"></a>

## GET /api/v1/dataset/{uuid_str}/activity/

**Obter o fluxo de atividades de um dataset**

<sub>Original: _Get a dataset's activity stream_</sub>

Apenas as edições do próprio dataset. Datasets não têm camada transitiva na V2 — edições de gráficos e dashboards que tocam este dataset NÃO aparecem aqui. ``?include=self`` e ``?include=all`` retornam as edições do próprio dataset; ``?include=related`` retorna um fluxo vazio (um dataset não tem entidades relacionadas para expandir).

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `uuid_str` | path | string (uuid) | sim | Dataset UUID |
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

<a id="get-api-v1-dataset-uuid-str-versions"></a>

## GET /api/v1/dataset/{uuid_str}/versions/

**Retornar o histórico de versões de um dataset**

<sub>Original: _Return the version history for a dataset_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `uuid_str` | path | string (uuid) | sim | Dataset UUID |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `count`: integer, `result`: array<[`VersionListItemSchema`](schemas.md#versionlistitemschema)> } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |

---

<a id="get-api-v1-dataset-uuid-str-versions-version-uuid-str"></a>

## GET /api/v1/dataset/{uuid_str}/versions/{version_uuid_str}/

**Snapshot somente leitura do dataset em uma versão**

<sub>Original: _Read-only snapshot of the dataset at a given version_</sub>

Retorna os campos escalares do dataset mais as listas ``columns`` e ``metrics`` reconstruídas como estavam na versão alvo. Não altera o estado atual.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `uuid_str` | path | string (uuid) | sim | Dataset UUID |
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

<a id="post-api-v1-dataset-uuid-str-versions-version-uuid-str-restore"></a>

## POST /api/v1/dataset/{uuid_str}/versions/{version_uuid_str}/restore

**Reverter um dataset para uma versão anterior (não destrutivo)**

<sub>Original: _Revert a dataset to an earlier version (non-destructive)_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `uuid_str` | path | string (uuid) | sim | Dataset UUID |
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

<a id="post-api-v1-dataset-uuid-purge"></a>

## POST /api/v1/dataset/{uuid}/purge

**Excluir permanentemente um dataset excluído logicamente**

<sub>Original: _Permanently delete a soft-deleted dataset_</sub>

Remove de forma irreversível um dataset arquivado e seus dependentes. Restrito a proprietários e admins (o mesmo público do restore).

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `uuid` | path | string (uuid) | sim |  |

**Corpo da requisição** (obrigatório)

_Confirmed dependency impact_

- `application/json` → [`DatasetPurgeRequestSchema`](schemas.md#datasetpurgerequestschema)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `message`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `409` | Conflito | `application/json` → { `impact`: [`DatasetPurgeImpactSchema`](schemas.md#datasetpurgeimpactschema), `message`: string, `reason`: string (enum: `purge_impact_changed`) } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-dataset-uuid-purge-impact"></a>

## GET /api/v1/dataset/{uuid}/purge-impact

**Pré-visualizar o impacto em dependências de expurgar um dataset arquivado**

<sub>Original: _Preview the dependency impact of purging an archived dataset_</sub>

Informa os gráficos e dashboards que dependem de um dataset arquivado, com um token de impacto que deve ser devolvido na requisição de expurgo. Restrito a proprietários e admins (o mesmo público do restore).

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `uuid` | path | string (uuid) | sim |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → [`DatasetPurgeImpactSchema`](schemas.md#datasetpurgeimpactschema) |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-dataset-uuid-restore"></a>

## POST /api/v1/dataset/{uuid}/restore

**Restaurar um dataset excluído logicamente**

<sub>Original: _Restore a soft-deleted dataset_</sub>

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

