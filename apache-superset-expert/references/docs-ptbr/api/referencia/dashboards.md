# Dashboards

> Tag OpenAPI original: `Dashboards` — 37 endpoint(s).

Criar, ler, atualizar e excluir dashboards; incorporação, favoritos, exportação, versões.

[← Voltar ao índice da API](README.md) · [Autenticação](../autenticacao.md) · [Schemas](schemas.md)

## Resumo

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/dashboard/`](#get-api-v1-dashboard) | Listar dashboards |
| `POST` | [`/api/v1/dashboard/`](#post-api-v1-dashboard) | Criar um novo dashboard |
| `DELETE` | [`/api/v1/dashboard/`](#delete-api-v1-dashboard) | Excluir dashboards em lote (exclusão lógica, recuperável via restore, quando a feature flag SOFT_DELETE está ativa; permanente caso contrário) |
| `GET` | [`/api/v1/dashboard/_info`](#get-api-v1-dashboard-info) | Obter metadados sobre este recurso da API |
| `GET` | [`/api/v1/dashboard/export/`](#get-api-v1-dashboard-export) | Baixar vários dashboards como arquivos YAML |
| `GET` | [`/api/v1/dashboard/export_xlsx/download/{job_id}/`](#get-api-v1-dashboard-export-xlsx-download-job-id) | Baixar uma exportação Excel de dashboard já concluída |
| `GET` | [`/api/v1/dashboard/export_xlsx/status/{job_id}/`](#get-api-v1-dashboard-export-xlsx-status-job-id) | Consultar (polling) o status de um job de exportação Excel de dashboard |
| `GET` | [`/api/v1/dashboard/favorite_status/`](#get-api-v1-dashboard-favorite-status) | Verificar dashboards favoritados pelo usuário atual |
| `POST` | [`/api/v1/dashboard/import/`](#post-api-v1-dashboard-import) | Importar dashboard(s) com gráficos/datasets/bancos associados |
| `GET` | [`/api/v1/dashboard/related/{column_name}`](#get-api-v1-dashboard-related-column-name) | Obter dados de campos relacionados |
| `GET` | [`/api/v1/dashboard/{id_or_slug}`](#get-api-v1-dashboard-id-or-slug) | Obter informações detalhadas de um dashboard |
| `GET` | [`/api/v1/dashboard/{id_or_slug}/charts`](#get-api-v1-dashboard-id-or-slug-charts) | Obter as definições dos gráficos de um dashboard. |
| `POST` | [`/api/v1/dashboard/{id_or_slug}/copy/`](#post-api-v1-dashboard-id-or-slug-copy) | Criar uma cópia de um dashboard existente |
| `GET` | [`/api/v1/dashboard/{id_or_slug}/datasets`](#get-api-v1-dashboard-id-or-slug-datasets) | Obter os datasets de um dashboard |
| `GET` | [`/api/v1/dashboard/{id_or_slug}/embedded`](#get-api-v1-dashboard-id-or-slug-embedded) | Obter a configuração de incorporação (embedded) do dashboard |
| `POST` | [`/api/v1/dashboard/{id_or_slug}/embedded`](#post-api-v1-dashboard-id-or-slug-embedded) | Definir a configuração de incorporação (embedded) de um dashboard |
| `PUT` | [`/api/v1/dashboard/{id_or_slug}/embedded`](#put-api-v1-dashboard-id-or-slug-embedded) | PUT /api/v1/dashboard/{id_or_slug}/embedded |
| `DELETE` | [`/api/v1/dashboard/{id_or_slug}/embedded`](#delete-api-v1-dashboard-id-or-slug-embedded) | Excluir a configuração de incorporação (embedded) de um dashboard |
| `GET` | [`/api/v1/dashboard/{id_or_slug}/tabs`](#get-api-v1-dashboard-id-or-slug-tabs) | Obter as abas de um dashboard |
| `PUT` | [`/api/v1/dashboard/{pk}`](#put-api-v1-dashboard-pk) | Atualizar um dashboard |
| `DELETE` | [`/api/v1/dashboard/{pk}`](#delete-api-v1-dashboard-pk) | Excluir um dashboard (exclusão lógica, recuperável via restore, quando a feature flag SOFT_DELETE está ativa; permanente caso contrário) |
| `POST` | [`/api/v1/dashboard/{pk}/cache_dashboard_screenshot/`](#post-api-v1-dashboard-pk-cache-dashboard-screenshot) | Calcular e armazenar em cache uma captura de tela |
| `PUT` | [`/api/v1/dashboard/{pk}/chart_customizations`](#put-api-v1-dashboard-pk-chart-customizations) | Atualizar a configuração de customizações de gráficos de um dashboard. |
| `PUT` | [`/api/v1/dashboard/{pk}/colors`](#put-api-v1-dashboard-pk-colors) | Atualizar a configuração de cores de um dashboard. |
| `GET` | [`/api/v1/dashboard/{pk}/export_as_example/`](#get-api-v1-dashboard-pk-export-as-example) | Exportar dashboard como pacote de exemplo |
| `POST` | [`/api/v1/dashboard/{pk}/export_xlsx/`](#post-api-v1-dashboard-pk-export-xlsx) | Exportar dados dos gráficos do dashboard para Excel |
| `POST` | [`/api/v1/dashboard/{pk}/favorites/`](#post-api-v1-dashboard-pk-favorites) | Marcar o dashboard como favorito do usuário atual |
| `DELETE` | [`/api/v1/dashboard/{pk}/favorites/`](#delete-api-v1-dashboard-pk-favorites) | Remover o dashboard da lista de favoritos do usuário |
| `PUT` | [`/api/v1/dashboard/{pk}/filters`](#put-api-v1-dashboard-pk-filters) | Atualizar a configuração de filtros nativos de um dashboard. |
| `GET` | [`/api/v1/dashboard/{pk}/screenshot/{digest}/`](#get-api-v1-dashboard-pk-screenshot-digest) | Obter do cache uma captura de tela já calculada |
| `GET` | [`/api/v1/dashboard/{pk}/thumbnail/{digest}/`](#get-api-v1-dashboard-pk-thumbnail-digest) | Obter a miniatura de um dashboard |
| `GET` | [`/api/v1/dashboard/{uuid_str}/activity/`](#get-api-v1-dashboard-uuid-str-activity) | Fluxo de atividades — edições do próprio dashboard + edições transitivas de gráficos no dashboard e de datasets via gráfico, limitadas pelas janelas de associação |
| `GET` | [`/api/v1/dashboard/{uuid_str}/versions/`](#get-api-v1-dashboard-uuid-str-versions) | Retornar o histórico de versões de um dashboard |
| `GET` | [`/api/v1/dashboard/{uuid_str}/versions/{version_uuid_str}/`](#get-api-v1-dashboard-uuid-str-versions-version-uuid-str) | Snapshot somente leitura do dashboard em uma versão |
| `POST` | [`/api/v1/dashboard/{uuid_str}/versions/{version_uuid_str}/restore`](#post-api-v1-dashboard-uuid-str-versions-version-uuid-str-restore) | Reverter um dashboard para uma versão anterior (não destrutivo) |
| `POST` | [`/api/v1/dashboard/{uuid}/purge`](#post-api-v1-dashboard-uuid-purge) | Excluir permanentemente um dashboard excluído logicamente |
| `POST` | [`/api/v1/dashboard/{uuid}/restore`](#post-api-v1-dashboard-uuid-restore) | Restaurar um dashboard excluído logicamente |

---

<a id="get-api-v1-dashboard"></a>

## GET /api/v1/dashboard/

**Listar dashboards**

<sub>Original: _Get a list of dashboards_</sub>

Lista dashboards; use parâmetros de consulta Rison ou JSON para filtrar, ordenar, paginar e selecionar colunas e metadados específicos.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `q` | query | [`get_list_schema`](schemas.md#get-list-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `count`: integer, `ids`: array<integer>, `result`: array<[`DashboardRestApi.get_list`](schemas.md#dashboardrestapi-get-list)> } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-dashboard"></a>

## POST /api/v1/dashboard/

**Criar um novo dashboard**

<sub>Original: _Create a new dashboard_</sub>

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

_Dashboard schema_

- `application/json` → [`DashboardRestApi.post`](schemas.md#dashboardrestapi-post)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `201` | Criado | `application/json` → { `id`: number, `result`: [`DashboardRestApi.post`](schemas.md#dashboardrestapi-post) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="delete-api-v1-dashboard"></a>

## DELETE /api/v1/dashboard/

**Excluir dashboards em lote (exclusão lógica, recuperável via restore, quando a feature flag SOFT_DELETE está ativa; permanente caso contrário)**

<sub>Original: _Bulk delete dashboards (soft delete, recoverable via restore, when the SOFT_DELETE feature flag is enabled; permanent otherwise)_</sub>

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

<a id="get-api-v1-dashboard-info"></a>

## GET /api/v1/dashboard/_info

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

<a id="get-api-v1-dashboard-export"></a>

## GET /api/v1/dashboard/export/

**Baixar vários dashboards como arquivos YAML**

<sub>Original: _Download multiple dashboards as YAML files_</sub>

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
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-dashboard-export-xlsx-download-job-id"></a>

## GET /api/v1/dashboard/export_xlsx/download/{job_id}/

**Baixar uma exportação Excel de dashboard já concluída**

<sub>Original: _Download a completed dashboard Excel export_</sub>

Intencionalmente não exige login: o job_id impossível de adivinhar, enviado por e-mail apenas ao solicitante original (ou entregue à própria sessão via export_xlsx_status), é a credencial. A verificação de acesso ao dashboard já rodou uma vez, quando a exportação foi solicitada (veja security_manager.raise_for_access em export_xlsx). O arquivo trafega pelo Superset usando as credenciais de storage da própria instalação, em vez de redirecionar para uma URL assinada, então funciona com identidades que não conseguem assinar (ex.: workload identity federation) e nunca gera uma URL portadora que o Superset não consiga observar ou revogar.

**Autenticação:** nenhuma (público)

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `job_id` | path | string (uuid) | sim | The job_id from the export_xlsx response |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK |  |
| `410` | Removido (Gone) |  |
| `501` | Não implementado |  |

---

<a id="get-api-v1-dashboard-export-xlsx-status-job-id"></a>

## GET /api/v1/dashboard/export_xlsx/status/{job_id}/

**Consultar (polling) o status de um job de exportação Excel de dashboard**

<sub>Original: _Poll the status of a dashboard Excel export job_</sub>

Para uma sessão sem e-mail para notificação (ex.: sessão embedded/convidado), o frontend consulta este endpoint com o job_id da resposta de export_xlsx em vez de esperar um e-mail. Protegido pelo mesmo @protect() da própria requisição de exportação, ao contrário do download_xlsx sem login (que também precisa funcionar ao ser clicado a partir de um link de e-mail, possivelmente sem sessão ativa).

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `job_id` | path | string (uuid) | sim | The job_id from the export_xlsx response |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK |  |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |

---

<a id="get-api-v1-dashboard-favorite-status"></a>

## GET /api/v1/dashboard/favorite_status/

**Verificar dashboards favoritados pelo usuário atual**

<sub>Original: _Check favorited dashboards for current user_</sub>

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

<a id="post-api-v1-dashboard-import"></a>

## POST /api/v1/dashboard/import/

**Importar dashboard(s) com gráficos/datasets/bancos associados**

<sub>Original: _Import dashboard(s) with associated charts/datasets/databases_</sub>

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

- `multipart/form-data` → { `encrypted_extra_secrets`: string, `formData`: string (binary), `overwrite`: boolean, `overwrite_all`: boolean, `passwords`: string, `ssh_tunnel_passwords`: string, `ssh_tunnel_private_key_passwords`: string, `ssh_tunnel_private_keys`: string }

Campos (`multipart/form-data`):

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `encrypted_extra_secrets` | string |  | JSON map of sensitive values for masked_encrypted_extra fields of featured databases. Keys are file paths (e.g., "databases/db.yaml") and values are JSON objects mapping JSONPath expressions to secrets. |
| `formData` | string (binary) |  | upload file (ZIP or JSON) |
| `overwrite` | boolean |  | overwrite existing dashboards? |
| `overwrite_all` | boolean |  | overwrite all existing assets within the dashboard? |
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

<a id="get-api-v1-dashboard-related-column-name"></a>

## GET /api/v1/dashboard/related/{column_name}

**Obter dados de campos relacionados**

<sub>Original: _Get related fields data_</sub>

Lista todas as entidades relacionadas possíveis de um dashboard.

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

<a id="get-api-v1-dashboard-id-or-slug"></a>

## GET /api/v1/dashboard/{id_or_slug}

**Obter informações detalhadas de um dashboard**

<sub>Original: _Get a dashboard detail information_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `id_or_slug` | path | string | sim | Either the id of the dashboard, or its slug |
| `q` | query | [`get_item_schema`](schemas.md#get-item-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: [`DashboardGetResponseSchema`](schemas.md#dashboardgetresponseschema) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |

---

<a id="get-api-v1-dashboard-id-or-slug-charts"></a>

## GET /api/v1/dashboard/{id_or_slug}/charts

**Obter as definições dos gráficos de um dashboard.**

<sub>Original: _Get a dashboard's chart definitions._</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `id_or_slug` | path | string | sim |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: array<[`ChartEntityResponseSchema`](schemas.md#chartentityresponseschema)> } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |

---

<a id="post-api-v1-dashboard-id-or-slug-copy"></a>

## POST /api/v1/dashboard/{id_or_slug}/copy/

**Criar uma cópia de um dashboard existente**

<sub>Original: _Create a copy of an existing dashboard_</sub>

As configurações são mescladas com as da origem por padrão. Defina replace_metadata como true para usar json_metadata como configuração completa, como em um fork de versão. Configurações específicas de gráficos são podadas e remapeadas em ambos os modos.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `id_or_slug` | path | string | sim | The dashboard id or slug |

**Corpo da requisição** (obrigatório)

- `application/json` → [`DashboardCopySchema`](schemas.md#dashboardcopyschema)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `id`: number, `last_modified_time`: number } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-dashboard-id-or-slug-datasets"></a>

## GET /api/v1/dashboard/{id_or_slug}/datasets

**Obter os datasets de um dashboard**

<sub>Original: _Get dashboard's datasets_</sub>

Retorna a lista de datasets de um dashboard. Cada dataset inclui apenas as informações necessárias para renderizar os gráficos do dashboard.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `id_or_slug` | path | string | sim | Either the id of the dashboard, or its slug |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: array<[`DashboardDatasetSchema`](schemas.md#dashboarddatasetschema)> } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |

---

<a id="get-api-v1-dashboard-id-or-slug-embedded"></a>

## GET /api/v1/dashboard/{id_or_slug}/embedded

**Obter a configuração de incorporação (embedded) do dashboard**

<sub>Original: _Get the dashboard's embedded configuration_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `id_or_slug` | path | string | sim | The dashboard id or slug |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: [`EmbeddedDashboardResponseSchema`](schemas.md#embeddeddashboardresponseschema) } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-dashboard-id-or-slug-embedded"></a>

## POST /api/v1/dashboard/{id_or_slug}/embedded

**Definir a configuração de incorporação (embedded) de um dashboard**

<sub>Original: _Set a dashboard's embedded configuration_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `id_or_slug` | path | string | sim | The dashboard id or slug |

**Corpo da requisição** (obrigatório)

_The embedded configuration to set_

- `application/json` → [`EmbeddedDashboardConfig`](schemas.md#embeddeddashboardconfig)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: [`EmbeddedDashboardResponseSchema`](schemas.md#embeddeddashboardresponseschema) } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="put-api-v1-dashboard-id-or-slug-embedded"></a>

## PUT /api/v1/dashboard/{id_or_slug}/embedded

Define a configuração de incorporação (embedded) de um dashboard.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `id_or_slug` | path | string | sim | The dashboard id or slug |

**Corpo da requisição** (obrigatório)

_The embedded configuration to set_

- `application/json` → [`EmbeddedDashboardConfig`](schemas.md#embeddeddashboardconfig)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: [`EmbeddedDashboardResponseSchema`](schemas.md#embeddeddashboardresponseschema) } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="delete-api-v1-dashboard-id-or-slug-embedded"></a>

## DELETE /api/v1/dashboard/{id_or_slug}/embedded

**Excluir a configuração de incorporação (embedded) de um dashboard**

<sub>Original: _Delete a dashboard's embedded configuration_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `id_or_slug` | path | string | sim | The dashboard id or slug |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-dashboard-id-or-slug-tabs"></a>

## GET /api/v1/dashboard/{id_or_slug}/tabs

**Obter as abas de um dashboard**

<sub>Original: _Get dashboard's tabs_</sub>

Retorna a lista de abas do dashboard e a estrutura em árvore aninhada das abas associadas.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `id_or_slug` | path | string | sim | Either the id of the dashboard, or its slug |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: object } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |

---

<a id="put-api-v1-dashboard-pk"></a>

## PUT /api/v1/dashboard/{pk}

**Atualizar um dashboard**

<sub>Original: _Update a dashboard_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |

**Corpo da requisição** (obrigatório)

_Dashboard schema_

- `application/json` → [`DashboardRestApi.put`](schemas.md#dashboardrestapi-put)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `id`: number, `last_modified_time`: number, `new_transaction_id`: integer, `new_version`: integer, `new_version_uuid`: string (uuid), `old_transaction_id`: integer, `old_version`: integer, `old_version_uuid`: string (uuid), `result`: [`DashboardRestApi.put`](schemas.md#dashboardrestapi-put) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="delete-api-v1-dashboard-pk"></a>

## DELETE /api/v1/dashboard/{pk}

**Excluir um dashboard (exclusão lógica, recuperável via restore, quando a feature flag SOFT_DELETE está ativa; permanente caso contrário)**

<sub>Original: _Delete a dashboard (soft delete, recoverable via restore, when the SOFT_DELETE feature flag is enabled; permanent otherwise)_</sub>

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

<a id="post-api-v1-dashboard-pk-cache-dashboard-screenshot"></a>

## POST /api/v1/dashboard/{pk}/cache_dashboard_screenshot/

**Calcular e armazenar em cache uma captura de tela**

<sub>Original: _Compute and cache a screenshot_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |

**Corpo da requisição**

- `application/json` → [`DashboardScreenshotPostSchema`](schemas.md#dashboardscreenshotpostschema)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → [`DashboardCacheScreenshotResponseSchema`](schemas.md#dashboardcachescreenshotresponseschema) |
| `202` | Aceito (processamento assíncrono) | `application/json` → [`DashboardCacheScreenshotResponseSchema`](schemas.md#dashboardcachescreenshotresponseschema) |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |
| `503` | Serviço indisponível |  |

---

<a id="put-api-v1-dashboard-pk-chart-customizations"></a>

## PUT /api/v1/dashboard/{pk}/chart_customizations

**Atualizar a configuração de customizações de gráficos de um dashboard.**

<sub>Original: _Update chart customizations configuration for a dashboard._</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |

**Corpo da requisição** (obrigatório)

_Chart customizations configuration_

- `application/json` → [`DashboardChartCustomizationsConfigUpdateSchema`](schemas.md#dashboardchartcustomizationsconfigupdateschema)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: array<object> } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="put-api-v1-dashboard-pk-colors"></a>

## PUT /api/v1/dashboard/{pk}/colors

**Atualizar a configuração de cores de um dashboard.**

<sub>Original: _Update colors configuration for a dashboard._</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |
| `mark_updated` | query | boolean | não |  |

**Corpo da requisição** (obrigatório)

_Colors configuration_

- `application/json` → [`DashboardColorsConfigUpdateSchema`](schemas.md#dashboardcolorsconfigupdateschema)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: array<object> } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-dashboard-pk-export-as-example"></a>

## GET /api/v1/dashboard/{pk}/export_as_example/

**Exportar dashboard como pacote de exemplo**

<sub>Original: _Export dashboard as example bundle_</sub>

Exporta um dashboard com seus gráficos e datasets no formato de exemplo usado pelo sistema de carga de exemplos do Superset. A exportação inclui arquivos de dados Parquet e arquivos de configuração YAML. Gráficos e alvos de filtros nativos que usam views semânticas não são suportados.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim | The dashboard id |
| `export_data` | query | boolean | não | Whether to include Parquet data files |
| `sample_rows` | query | integer | não | Limit data export to this many rows per dataset |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/zip` → string (binary) |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) |  |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-dashboard-pk-export-xlsx"></a>

## POST /api/v1/dashboard/{pk}/export_xlsx/

**Exportar dados dos gráficos do dashboard para Excel**

<sub>Original: _Export dashboard chart data to Excel_</sub>

Grava cada gráfico em uma planilha. Com storage de exportação configurado, o trabalho é enfileirado: o solicitante recebe por e-mail um link de download quando tem endereço cadastrado e, em qualquer caso, o job id retornado pode ser consultado em export_xlsx/status/<job_id>/ para ver o status e, quando pronto, o link de download. Sem storage de exportação, as planilhas elegíveis são retornadas na própria resposta.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim | The dashboard id |
| `download_reason` | query | string | não | Why the data is being downloaded. Required when the REQUIRE_DOWNLOAD_REASON setting is enabled; recorded in the event log. |

**Corpo da requisição**

- `application/json` → [`DashboardExportXlsxPostSchema`](schemas.md#dashboardexportxlsxpostschema)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet` → string (binary) |
| `202` | Aceito (processamento assíncrono) | `application/json` → [`DashboardExportXlsxResponseSchema`](schemas.md#dashboardexportxlsxresponseschema) |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-dashboard-pk-favorites"></a>

## POST /api/v1/dashboard/{pk}/favorites/

**Marcar o dashboard como favorito do usuário atual**

<sub>Original: _Mark the dashboard as favorite for the current user_</sub>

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

<a id="delete-api-v1-dashboard-pk-favorites"></a>

## DELETE /api/v1/dashboard/{pk}/favorites/

**Remover o dashboard da lista de favoritos do usuário**

<sub>Original: _Remove the dashboard from the user favorite list_</sub>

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

<a id="put-api-v1-dashboard-pk-filters"></a>

## PUT /api/v1/dashboard/{pk}/filters

**Atualizar a configuração de filtros nativos de um dashboard.**

<sub>Original: _Update native filters configuration for a dashboard._</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |

**Corpo da requisição** (obrigatório)

_Native filters configuration_

- `application/json` → [`DashboardNativeFiltersConfigUpdateSchema`](schemas.md#dashboardnativefiltersconfigupdateschema)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: array<object> } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-dashboard-pk-screenshot-digest"></a>

## GET /api/v1/dashboard/{pk}/screenshot/{digest}/

**Obter do cache uma captura de tela já calculada**

<sub>Original: _Get a computed screenshot from cache_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |
| `digest` | path | string | sim |  |
| `download_format` | query | string (enum: `png`, `pdf`) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `image/*` → string (binary) |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-dashboard-pk-thumbnail-digest"></a>

## GET /api/v1/dashboard/{pk}/thumbnail/{digest}/

**Obter a miniatura de um dashboard**

<sub>Original: _Get dashboard's thumbnail_</sub>

Calcula de forma assíncrona ou obtém do cache a miniatura já calculada do dashboard.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |
| `digest` | path | string | sim | A hex digest that makes this dashboard unique |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `image/*` → string (binary) |
| `202` | Aceito (processamento assíncrono) | `application/json` → { `message`: string } |
| `302` | Redirecionamento |  |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-dashboard-uuid-str-activity"></a>

## GET /api/v1/dashboard/{uuid_str}/activity/

**Fluxo de atividades — edições do próprio dashboard + edições transitivas de gráficos no dashboard e de datasets via gráfico, limitadas pelas janelas de associação**

<sub>Original: _Activity stream — dashboard own edits + transitive chart-on-dashboard and dataset-via-chart edits, time-bounded by association windows_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `uuid_str` | path | string (uuid) | sim | Dashboard UUID |
| `since` | query | string (date-time) | não | Lower bound on issued_at (ISO 8601, UTC) |
| `until` | query | string (date-time) | não | Upper bound on issued_at (ISO 8601, UTC) |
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

<a id="get-api-v1-dashboard-uuid-str-versions"></a>

## GET /api/v1/dashboard/{uuid_str}/versions/

**Retornar o histórico de versões de um dashboard**

<sub>Original: _Return the version history for a dashboard_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `uuid_str` | path | string (uuid) | sim | Dashboard UUID |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `count`: integer, `result`: array<[`VersionListItemSchema`](schemas.md#versionlistitemschema)> } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |

---

<a id="get-api-v1-dashboard-uuid-str-versions-version-uuid-str"></a>

## GET /api/v1/dashboard/{uuid_str}/versions/{version_uuid_str}/

**Snapshot somente leitura do dashboard em uma versão**

<sub>Original: _Read-only snapshot of the dashboard at a given version_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `uuid_str` | path | string (uuid) | sim | Dashboard UUID |
| `version_uuid_str` | path | string (uuid) | sim | Version UUID as returned by the list endpoint |
| `include_restore_impact` | query | boolean | não | Include the current count of charts a restore would detach |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: object } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |

---

<a id="post-api-v1-dashboard-uuid-str-versions-version-uuid-str-restore"></a>

## POST /api/v1/dashboard/{uuid_str}/versions/{version_uuid_str}/restore

**Reverter um dashboard para uma versão anterior (não destrutivo)**

<sub>Original: _Revert a dashboard to an earlier version (non-destructive)_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `uuid_str` | path | string (uuid) | sim | Dashboard UUID |
| `version_uuid_str` | path | string (uuid) | sim | Version UUID as returned by the list-versions endpoint. Stable across retention pruning. |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `message`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `409` | Conflito | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |

---

<a id="post-api-v1-dashboard-uuid-purge"></a>

## POST /api/v1/dashboard/{uuid}/purge

**Excluir permanentemente um dashboard excluído logicamente**

<sub>Original: _Permanently delete a soft-deleted dashboard_</sub>

Remove de forma irreversível um dashboard arquivado e seus dependentes. Restrito a proprietários e admins (o mesmo público do restore).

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

<a id="post-api-v1-dashboard-uuid-restore"></a>

## POST /api/v1/dashboard/{uuid}/restore

**Restaurar um dashboard excluído logicamente**

<sub>Original: _Restore a soft-deleted dashboard_</sub>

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

