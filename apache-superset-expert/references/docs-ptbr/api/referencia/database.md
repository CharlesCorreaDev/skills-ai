# Bancos de dados (Database)

> Tag OpenAPI original: `Database` — 34 endpoint(s).

Gerenciar conexões de banco de dados e seus metadados.

[← Voltar ao índice da API](README.md) · [Autenticação](../autenticacao.md) · [Schemas](schemas.md)

## Resumo

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/database/`](#get-api-v1-database) | Listar bancos de dados |
| `POST` | [`/api/v1/database/`](#post-api-v1-database) | Criar um novo banco de dados |
| `GET` | [`/api/v1/database/_info`](#get-api-v1-database-info) | Obter metadados sobre este recurso da API |
| `GET` | [`/api/v1/database/available/`](#get-api-v1-database-available) | Obter os nomes dos bancos de dados atualmente disponíveis |
| `GET` | [`/api/v1/database/export/`](#get-api-v1-database-export) | Baixar banco(s) de dados e dataset(s) associados como arquivo zip |
| `POST` | [`/api/v1/database/import/`](#post-api-v1-database-import) | Importar banco(s) de dados com datasets associados |
| `GET` | [`/api/v1/database/oauth2/`](#get-api-v1-database-oauth2) | Receber tokens de acesso pessoais do OAuth2 |
| `GET` | [`/api/v1/database/related/{column_name}`](#get-api-v1-database-related-column-name) | Obter dados de campos relacionados |
| `POST` | [`/api/v1/database/test_connection/`](#post-api-v1-database-test-connection) | Testar uma conexão de banco de dados |
| `POST` | [`/api/v1/database/upload_metadata/`](#post-api-v1-database-upload-metadata) | Enviar um arquivo e retornar seus metadados |
| `POST` | [`/api/v1/database/validate_parameters/`](#post-api-v1-database-validate-parameters) | Validar parâmetros de conexão de banco |
| `GET` | [`/api/v1/database/{pk}`](#get-api-v1-database-pk) | Obter um banco de dados |
| `PUT` | [`/api/v1/database/{pk}`](#put-api-v1-database-pk) | Alterar um banco de dados |
| `DELETE` | [`/api/v1/database/{pk}`](#delete-api-v1-database-pk) | Excluir um banco de dados |
| `GET` | [`/api/v1/database/{pk}/catalogs/`](#get-api-v1-database-pk-catalogs) | Obter todos os catálogos de um banco de dados |
| `GET` | [`/api/v1/database/{pk}/connection`](#get-api-v1-database-pk-connection) | Obter as informações de conexão de um banco de dados |
| `GET` | [`/api/v1/database/{pk}/encrypted_extra_hints/`](#get-api-v1-database-pk-encrypted-extra-hints) | Obter dicas para os campos mascarados do encrypted extra de um banco |
| `GET` | [`/api/v1/database/{pk}/function_names/`](#get-api-v1-database-pk-function-names) | Obter os nomes de funções suportadas por um banco de dados |
| `GET` | [`/api/v1/database/{pk}/oauth2_tokens/`](#get-api-v1-database-pk-oauth2-tokens) | Listar metadados de credenciais OAuth2 de um banco de dados |
| `POST` | [`/api/v1/database/{pk}/oauth2_tokens/all/`](#post-api-v1-database-pk-oauth2-tokens-all) | Excluir todos os tokens OAuth2 de acesso e de refresh de uma conexão de banco. |
| `POST` | [`/api/v1/database/{pk}/oauth2_tokens/delete/`](#post-api-v1-database-pk-oauth2-tokens-delete) | Excluir os tokens OAuth2 de acesso e de refresh de uma conexão de banco. |
| `GET` | [`/api/v1/database/{pk}/related_objects/`](#get-api-v1-database-pk-related-objects) | Obter a contagem de gráficos e dashboards associados a um banco de dados |
| `GET` | [`/api/v1/database/{pk}/schemas/`](#get-api-v1-database-pk-schemas) | Obter todos os schemas de um banco de dados |
| `GET` | [`/api/v1/database/{pk}/schemas_access_for_file_upload/`](#get-api-v1-database-pk-schemas-access-for-file-upload) | Lista de schemas do banco onde é permitido fazer upload |
| `GET` | [`/api/v1/database/{pk}/select_star/{table_name}/`](#get-api-v1-database-pk-select-star-table-name) | Obter o SELECT * de uma tabela do banco |
| `GET` | [`/api/v1/database/{pk}/select_star/{table_name}/{schema_name}/`](#get-api-v1-database-pk-select-star-table-name-schema-name) | Obter o SELECT * de uma tabela do banco |
| `POST` | [`/api/v1/database/{pk}/sync_permissions/`](#post-api-v1-database-pk-sync-permissions) | Ressincronizar todas as permissões de uma conexão de banco |
| `GET` | [`/api/v1/database/{pk}/table/{table_name}/{schema_name}/`](#get-api-v1-database-pk-table-table-name-schema-name) | Obter metadados de uma tabela do banco |
| `GET` | [`/api/v1/database/{pk}/table_extra/{table_name}/{schema_name}/`](#get-api-v1-database-pk-table-extra-table-name-schema-name) | Obter metadados extras de tabela |
| `GET` | [`/api/v1/database/{pk}/table_metadata/`](#get-api-v1-database-pk-table-metadata) | Obter metadados de tabela |
| `GET` | [`/api/v1/database/{pk}/table_metadata/extra/`](#get-api-v1-database-pk-table-metadata-extra) | Obter metadados extras de tabela |
| `GET` | [`/api/v1/database/{pk}/tables/`](#get-api-v1-database-pk-tables) | Listar tabelas de um banco de dados |
| `POST` | [`/api/v1/database/{pk}/upload/`](#post-api-v1-database-pk-upload) | Enviar um arquivo para uma tabela do banco |
| `POST` | [`/api/v1/database/{pk}/validate_sql/`](#post-api-v1-database-pk-validate-sql) | Validar SQL arbitrário |

---

<a id="get-api-v1-database"></a>

## GET /api/v1/database/

**Listar bancos de dados**

<sub>Original: _Get a list of databases_</sub>

Lista bancos de dados; use parâmetros de consulta Rison ou JSON para filtrar, ordenar, paginar e selecionar colunas e metadados específicos.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `q` | query | [`get_list_schema`](schemas.md#get-list-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `count`: number, `description_columns`: object, `ids`: array<string>, `label_columns`: object, `list_columns`: array<string>, `list_title`: string, `order_columns`: array<string>, `result`: array<[`DatabaseRestApi.get_list`](schemas.md#databaserestapi-get-list)> } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-database"></a>

## POST /api/v1/database/

**Criar um novo banco de dados**

<sub>Original: _Create a new database_</sub>

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

_Database schema_

- `application/json` → [`DatabaseRestApi.post`](schemas.md#databaserestapi-post)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `201` | Criado | `application/json` → { `id`: number, `result`: [`DatabaseRestApi.post`](schemas.md#databaserestapi-post) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-database-info"></a>

## GET /api/v1/database/_info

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

<a id="get-api-v1-database-available"></a>

## GET /api/v1/database/available/

**Obter os nomes dos bancos de dados atualmente disponíveis**

<sub>Original: _Get names of databases currently available_</sub>

**Autenticação:** `api_key`, `jwt`

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → array<object> |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-database-export"></a>

## GET /api/v1/database/export/

**Baixar banco(s) de dados e dataset(s) associados como arquivo zip**

<sub>Original: _Download database(s) and associated dataset(s) as a zip file_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `q` | query | [`get_export_ids_schema`](schemas.md#get-export-ids-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/zip` → string (binary) |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-database-import"></a>

## POST /api/v1/database/import/

**Importar banco(s) de dados com datasets associados**

<sub>Original: _Import database(s) with associated datasets_</sub>

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

- `multipart/form-data` → { `encrypted_extra_secrets`: string, `formData`: string (binary), `overwrite`: boolean, `passwords`: string, `ssh_tunnel_passwords`: string, `ssh_tunnel_private_key_passwords`: string, `ssh_tunnel_private_keys`: string }

Campos (`multipart/form-data`):

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `encrypted_extra_secrets` | string |  | JSON map of sensitive values for masked_encrypted_extra fields. Keys are file paths (e.g., "databases/db.yaml") and values are JSON objects mapping JSONPath expressions to secrets. (e.g., `{"databases/MyDatabase.yaml": {"$.credentials_info.private_key": "actual_key"}}`). |
| `formData` | string (binary) |  | upload file (ZIP) |
| `overwrite` | boolean |  | overwrite existing databases? |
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

<a id="get-api-v1-database-oauth2"></a>

## GET /api/v1/database/oauth2/

**Receber tokens de acesso pessoais do OAuth2**

<sub>Original: _Receive personal access tokens from OAuth2_</sub>

Recebe e armazena tokens de acesso pessoais do OAuth para autorização no nível do usuário.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `state` | query | string | não |  |
| `code` | query | string | não |  |
| `scope` | query | string | não |  |
| `error` | query | string | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `text/html` → string |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-database-related-column-name"></a>

## GET /api/v1/database/related/{column_name}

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

<a id="post-api-v1-database-test-connection"></a>

## POST /api/v1/database/test_connection/

**Testar uma conexão de banco de dados**

<sub>Original: _Test a database connection_</sub>

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

_Database schema_

- `application/json` → [`DatabaseTestConnectionSchema`](schemas.md#databasetestconnectionschema)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `message`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-database-upload-metadata"></a>

## POST /api/v1/database/upload_metadata/

**Enviar um arquivo e retornar seus metadados**

<sub>Original: _Upload a file and returns file metadata_</sub>

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

- `multipart/form-data` → [`UploadFileMetadataPostSchema`](schemas.md#uploadfilemetadatapostschema)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: [`UploadFileMetadata`](schemas.md#uploadfilemetadata) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `413` | Payload muito grande | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-database-validate-parameters"></a>

## POST /api/v1/database/validate_parameters/

**Validar parâmetros de conexão de banco**

<sub>Original: _Validate database connection parameters_</sub>

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

_DB-specific parameters_

- `application/json` → [`DatabaseValidateParametersSchema`](schemas.md#databasevalidateparametersschema)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `message`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-database-pk"></a>

## GET /api/v1/database/{pk}

**Obter um banco de dados**

<sub>Original: _Get a database_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim | The database id |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → object |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="put-api-v1-database-pk"></a>

## PUT /api/v1/database/{pk}

**Alterar um banco de dados**

<sub>Original: _Change a database_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |

**Corpo da requisição** (obrigatório)

_Database schema_

- `application/json` → [`DatabaseRestApi.put`](schemas.md#databaserestapi-put)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `id`: number, `result`: [`DatabaseRestApi.put`](schemas.md#databaserestapi-put) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="delete-api-v1-database-pk"></a>

## DELETE /api/v1/database/{pk}

**Excluir um banco de dados**

<sub>Original: _Delete a database_</sub>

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

<a id="get-api-v1-database-pk-catalogs"></a>

## GET /api/v1/database/{pk}/catalogs/

**Obter todos os catálogos de um banco de dados**

<sub>Original: _Get all catalogs from a database_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim | The database id |
| `q` | query | [`database_catalogs_query_schema`](schemas.md#database-catalogs-query-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → [`CatalogsResponseSchema`](schemas.md#catalogsresponseschema) |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-database-pk-connection"></a>

## GET /api/v1/database/{pk}/connection

**Obter as informações de conexão de um banco de dados**

<sub>Original: _Get a database connection info_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim | The database id |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → [`DatabaseConnectionSchema`](schemas.md#databaseconnectionschema) |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-database-pk-encrypted-extra-hints"></a>

## GET /api/v1/database/{pk}/encrypted_extra_hints/

**Obter dicas para os campos mascarados do encrypted extra de um banco**

<sub>Original: _Get hints for the masked fields of a database's encrypted extra_</sub>

Retorna o rótulo e os últimos caracteres de cada campo sensível do encrypted extra do banco, para que um segredo armazenado possa ser diferenciado de outro sem ser revelado. Um JWT também recebe a expiração declarada em seu claim `exp` (não verificado). A quantidade de caracteres é definida por `ENCRYPTED_EXTRA_HINT_CHARS`; a lista vem vazia quando o valor é 0 ou menor.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim | The database id |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → [`EncryptedExtraHintsResponseSchema`](schemas.md#encryptedextrahintsresponseschema) |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-database-pk-function-names"></a>

## GET /api/v1/database/{pk}/function_names/

**Obter os nomes de funções suportadas por um banco de dados**

<sub>Original: _Get function names supported by a database_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → [`DatabaseFunctionNamesResponse`](schemas.md#databasefunctionnamesresponse) |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-database-pk-oauth2-tokens"></a>

## GET /api/v1/database/{pk}/oauth2_tokens/

**Listar metadados de credenciais OAuth2 de um banco de dados**

<sub>Original: _List OAuth2 credential metadata for a database_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |
| `q` | query | [`get_list_schema`](schemas.md#get-list-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `count`: integer, `ids`: array<integer>, `result`: array<[`DatabaseOAuth2TokensRestApi.get_list`](schemas.md#databaseoauth2tokensrestapi-get-list)> } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-database-pk-oauth2-tokens-all"></a>

## POST /api/v1/database/{pk}/oauth2_tokens/all/

**Excluir todos os tokens OAuth2 de acesso e de refresh de uma conexão de banco.**

<sub>Original: _Delete all OAuth2 access and refresh tokens  for a DB connection._</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK |  |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |

---

<a id="post-api-v1-database-pk-oauth2-tokens-delete"></a>

## POST /api/v1/database/{pk}/oauth2_tokens/delete/

**Excluir os tokens OAuth2 de acesso e de refresh de uma conexão de banco.**

<sub>Original: _Delete OAuth2 access and refresh tokens for a DB connection._</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |

**Corpo da requisição** (obrigatório)

- `application/json` → [`DatabaseOAuth2TokensDeleteSchema`](schemas.md#databaseoauth2tokensdeleteschema)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK |  |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |

---

<a id="get-api-v1-database-pk-related-objects"></a>

## GET /api/v1/database/{pk}/related_objects/

**Obter a contagem de gráficos e dashboards associados a um banco de dados**

<sub>Original: _Get charts and dashboards count associated to a database_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → [`DatabaseRelatedObjectsResponse`](schemas.md#databaserelatedobjectsresponse) |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-database-pk-schemas"></a>

## GET /api/v1/database/{pk}/schemas/

**Obter todos os schemas de um banco de dados**

<sub>Original: _Get all schemas from a database_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim | The database id |
| `q` | query | [`database_schemas_query_schema`](schemas.md#database-schemas-query-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → [`SchemasResponseSchema`](schemas.md#schemasresponseschema) |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-database-pk-schemas-access-for-file-upload"></a>

## GET /api/v1/database/{pk}/schemas_access_for_file_upload/

**Lista de schemas do banco onde é permitido fazer upload**

<sub>Original: _The list of the database schemas where to upload information_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → [`DatabaseSchemaAccessForFileUploadResponse`](schemas.md#databaseschemaaccessforfileuploadresponse) |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-database-pk-select-star-table-name"></a>

## GET /api/v1/database/{pk}/select_star/{table_name}/

**Obter o SELECT * de uma tabela do banco**

<sub>Original: _Get database select star for table_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim | The database id |
| `table_name` | path | string | sim | Table name |
| `schema_name` | path | string | sim | Table schema |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → [`SelectStarResponseSchema`](schemas.md#selectstarresponseschema) |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-database-pk-select-star-table-name-schema-name"></a>

## GET /api/v1/database/{pk}/select_star/{table_name}/{schema_name}/

**Obter o SELECT * de uma tabela do banco**

<sub>Original: _Get database select star for table_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim | The database id |
| `table_name` | path | string | sim | Table name |
| `schema_name` | path | string | sim | Table schema |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → [`SelectStarResponseSchema`](schemas.md#selectstarresponseschema) |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-database-pk-sync-permissions"></a>

## POST /api/v1/database/{pk}/sync_permissions/

**Ressincronizar todas as permissões de uma conexão de banco**

<sub>Original: _Re-sync all permissions for a database connection_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim | The database connection ID |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `message`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-database-pk-table-table-name-schema-name"></a>

## GET /api/v1/database/{pk}/table/{table_name}/{schema_name}/

**Obter metadados de uma tabela do banco**

<sub>Original: _Get database table metadata_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim | The database id |
| `table_name` | path | string | sim | Table name |
| `schema_name` | path | string | sim | Table schema |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → [`TableMetadataResponseSchema`](schemas.md#tablemetadataresponseschema) |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-database-pk-table-extra-table-name-schema-name"></a>

## GET /api/v1/database/{pk}/table_extra/{table_name}/{schema_name}/

**Obter metadados extras de tabela**

<sub>Original: _Get table extra metadata_</sub>

A resposta depende da engine spec de cada banco, normalmente focada em partições.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim | The database id |
| `table_name` | path | string | sim | Table name |
| `schema_name` | path | string | sim | Table schema |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → [`TableExtraMetadataResponseSchema`](schemas.md#tableextrametadataresponseschema) |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-database-pk-table-metadata"></a>

## GET /api/v1/database/{pk}/table_metadata/

**Obter metadados de tabela**

<sub>Original: _Get table metadata_</sub>

Metadados associados à tabela (colunas, índices etc.).

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim | The database id |
| `name` | query | string | sim | Table name |
| `schema` | query | string | não | Optional table schema, if not passed default schema will be used |
| `catalog` | query | string | não | Optional table catalog, if not passed default catalog will be used |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → [`TableExtraMetadataResponseSchema`](schemas.md#tableextrametadataresponseschema) |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-database-pk-table-metadata-extra"></a>

## GET /api/v1/database/{pk}/table_metadata/extra/

**Obter metadados extras de tabela**

<sub>Original: _Get table extra metadata_</sub>

Metadados extras associados à tabela (partições, descrição etc.).

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim | The database id |
| `name` | query | string | sim | Table name |
| `schema` | query | string | não | Optional table schema, if not passed the schema configured in the database will be used |
| `catalog` | query | string | não | Optional table catalog, if not passed the catalog configured in the database will be used |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → [`TableExtraMetadataResponseSchema`](schemas.md#tableextrametadataresponseschema) |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-database-pk-tables"></a>

## GET /api/v1/database/{pk}/tables/

**Listar tabelas de um banco de dados**

<sub>Original: _Get a list of tables for given database_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim | The database id |
| `q` | query | [`database_tables_query_schema`](schemas.md#database-tables-query-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `count`: integer, `result`: array<[`DatabaseTablesResponse`](schemas.md#databasetablesresponse)> } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-database-pk-upload"></a>

## POST /api/v1/database/{pk}/upload/

**Enviar um arquivo para uma tabela do banco**

<sub>Original: _Upload a file to a database table_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |

**Corpo da requisição** (obrigatório)

- `multipart/form-data` → [`UploadPostSchema`](schemas.md#uploadpostschema)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `201` | Criado | `application/json` → { `message`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `413` | Payload muito grande | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-database-pk-validate-sql"></a>

## POST /api/v1/database/{pk}/validate_sql/

**Validar SQL arbitrário**

<sub>Original: _Validate arbitrary SQL_</sub>

Valida se um SQL arbitrário é aceitável para o banco informado.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |

**Corpo da requisição** (obrigatório)

_Validate SQL request_

- `application/json` → [`ValidateSQLRequest`](schemas.md#validatesqlrequest)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: array<[`ValidateSQLResponse`](schemas.md#validatesqlresponse)> } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

