# Referência da API REST — índice

Gerada a partir da especificação OpenAPI oficial do Apache Superset (`docs/static/resources/openapi.json`, branch `master`). Total: **365 operações** em **42 grupos**.

- Base: `https://SEU_SUPERSET/api/v1/...`
- Autenticação: veja [../autenticacao.md](../autenticacao.md)
- Paginação/filtros com Rison: veja [../rison-filtros-paginacao.md](../rison-filtros-paginacao.md)
- Modelos de dados (schemas): [schemas.md](schemas.md)

> Os resumos foram traduzidos; nomes de campos, caminhos e schemas são mantidos em inglês porque são literais da API.

## Recursos principais

### [Dashboards](dashboards.md) — 37 endpoints

Criar, ler, atualizar e excluir dashboards; incorporação, favoritos, exportação, versões.

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/dashboard/`](dashboards.md#get-api-v1-dashboard) | Listar dashboards |
| `POST` | [`/api/v1/dashboard/`](dashboards.md#post-api-v1-dashboard) | Criar um novo dashboard |
| `DELETE` | [`/api/v1/dashboard/`](dashboards.md#delete-api-v1-dashboard) | Excluir dashboards em lote (exclusão lógica, recuperável via restore, quando a feature flag SOFT_DELETE está ativa; permanente caso contrário) |
| `GET` | [`/api/v1/dashboard/_info`](dashboards.md#get-api-v1-dashboard-info) | Obter metadados sobre este recurso da API |
| `GET` | [`/api/v1/dashboard/export/`](dashboards.md#get-api-v1-dashboard-export) | Baixar vários dashboards como arquivos YAML |
| `GET` | [`/api/v1/dashboard/export_xlsx/download/{job_id}/`](dashboards.md#get-api-v1-dashboard-export-xlsx-download-job-id) | Baixar uma exportação Excel de dashboard já concluída |
| `GET` | [`/api/v1/dashboard/export_xlsx/status/{job_id}/`](dashboards.md#get-api-v1-dashboard-export-xlsx-status-job-id) | Consultar (polling) o status de um job de exportação Excel de dashboard |
| `GET` | [`/api/v1/dashboard/favorite_status/`](dashboards.md#get-api-v1-dashboard-favorite-status) | Verificar dashboards favoritados pelo usuário atual |
| `POST` | [`/api/v1/dashboard/import/`](dashboards.md#post-api-v1-dashboard-import) | Importar dashboard(s) com gráficos/datasets/bancos associados |
| `GET` | [`/api/v1/dashboard/related/{column_name}`](dashboards.md#get-api-v1-dashboard-related-column-name) | Obter dados de campos relacionados |
| `GET` | [`/api/v1/dashboard/{id_or_slug}`](dashboards.md#get-api-v1-dashboard-id-or-slug) | Obter informações detalhadas de um dashboard |
| `GET` | [`/api/v1/dashboard/{id_or_slug}/charts`](dashboards.md#get-api-v1-dashboard-id-or-slug-charts) | Obter as definições dos gráficos de um dashboard. |
| `POST` | [`/api/v1/dashboard/{id_or_slug}/copy/`](dashboards.md#post-api-v1-dashboard-id-or-slug-copy) | Criar uma cópia de um dashboard existente |
| `GET` | [`/api/v1/dashboard/{id_or_slug}/datasets`](dashboards.md#get-api-v1-dashboard-id-or-slug-datasets) | Obter os datasets de um dashboard |
| `GET` | [`/api/v1/dashboard/{id_or_slug}/embedded`](dashboards.md#get-api-v1-dashboard-id-or-slug-embedded) | Obter a configuração de incorporação (embedded) do dashboard |
| `POST` | [`/api/v1/dashboard/{id_or_slug}/embedded`](dashboards.md#post-api-v1-dashboard-id-or-slug-embedded) | Definir a configuração de incorporação (embedded) de um dashboard |
| `PUT` | [`/api/v1/dashboard/{id_or_slug}/embedded`](dashboards.md#put-api-v1-dashboard-id-or-slug-embedded) | PUT /api/v1/dashboard/{id_or_slug}/embedded |
| `DELETE` | [`/api/v1/dashboard/{id_or_slug}/embedded`](dashboards.md#delete-api-v1-dashboard-id-or-slug-embedded) | Excluir a configuração de incorporação (embedded) de um dashboard |
| `GET` | [`/api/v1/dashboard/{id_or_slug}/tabs`](dashboards.md#get-api-v1-dashboard-id-or-slug-tabs) | Obter as abas de um dashboard |
| `PUT` | [`/api/v1/dashboard/{pk}`](dashboards.md#put-api-v1-dashboard-pk) | Atualizar um dashboard |
| `DELETE` | [`/api/v1/dashboard/{pk}`](dashboards.md#delete-api-v1-dashboard-pk) | Excluir um dashboard (exclusão lógica, recuperável via restore, quando a feature flag SOFT_DELETE está ativa; permanente caso contrário) |
| `POST` | [`/api/v1/dashboard/{pk}/cache_dashboard_screenshot/`](dashboards.md#post-api-v1-dashboard-pk-cache-dashboard-screenshot) | Calcular e armazenar em cache uma captura de tela |
| `PUT` | [`/api/v1/dashboard/{pk}/chart_customizations`](dashboards.md#put-api-v1-dashboard-pk-chart-customizations) | Atualizar a configuração de customizações de gráficos de um dashboard. |
| `PUT` | [`/api/v1/dashboard/{pk}/colors`](dashboards.md#put-api-v1-dashboard-pk-colors) | Atualizar a configuração de cores de um dashboard. |
| `GET` | [`/api/v1/dashboard/{pk}/export_as_example/`](dashboards.md#get-api-v1-dashboard-pk-export-as-example) | Exportar dashboard como pacote de exemplo |
| `POST` | [`/api/v1/dashboard/{pk}/export_xlsx/`](dashboards.md#post-api-v1-dashboard-pk-export-xlsx) | Exportar dados dos gráficos do dashboard para Excel |
| `POST` | [`/api/v1/dashboard/{pk}/favorites/`](dashboards.md#post-api-v1-dashboard-pk-favorites) | Marcar o dashboard como favorito do usuário atual |
| `DELETE` | [`/api/v1/dashboard/{pk}/favorites/`](dashboards.md#delete-api-v1-dashboard-pk-favorites) | Remover o dashboard da lista de favoritos do usuário |
| `PUT` | [`/api/v1/dashboard/{pk}/filters`](dashboards.md#put-api-v1-dashboard-pk-filters) | Atualizar a configuração de filtros nativos de um dashboard. |
| `GET` | [`/api/v1/dashboard/{pk}/screenshot/{digest}/`](dashboards.md#get-api-v1-dashboard-pk-screenshot-digest) | Obter do cache uma captura de tela já calculada |
| `GET` | [`/api/v1/dashboard/{pk}/thumbnail/{digest}/`](dashboards.md#get-api-v1-dashboard-pk-thumbnail-digest) | Obter a miniatura de um dashboard |
| `GET` | [`/api/v1/dashboard/{uuid_str}/activity/`](dashboards.md#get-api-v1-dashboard-uuid-str-activity) | Fluxo de atividades — edições do próprio dashboard + edições transitivas de gráficos no dashboard e de datasets via gráfico, limitadas pelas janelas de associação |
| `GET` | [`/api/v1/dashboard/{uuid_str}/versions/`](dashboards.md#get-api-v1-dashboard-uuid-str-versions) | Retornar o histórico de versões de um dashboard |
| `GET` | [`/api/v1/dashboard/{uuid_str}/versions/{version_uuid_str}/`](dashboards.md#get-api-v1-dashboard-uuid-str-versions-version-uuid-str) | Snapshot somente leitura do dashboard em uma versão |
| `POST` | [`/api/v1/dashboard/{uuid_str}/versions/{version_uuid_str}/restore`](dashboards.md#post-api-v1-dashboard-uuid-str-versions-version-uuid-str-restore) | Reverter um dashboard para uma versão anterior (não destrutivo) |
| `POST` | [`/api/v1/dashboard/{uuid}/purge`](dashboards.md#post-api-v1-dashboard-uuid-purge) | Excluir permanentemente um dashboard excluído logicamente |
| `POST` | [`/api/v1/dashboard/{uuid}/restore`](dashboards.md#post-api-v1-dashboard-uuid-restore) | Restaurar um dashboard excluído logicamente |

### [Gráficos (Charts)](charts.md) — 27 endpoints

Criar, ler, atualizar e excluir gráficos (slices) e obter seus dados.

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/chart/`](charts.md#get-api-v1-chart) | Listar gráficos |
| `POST` | [`/api/v1/chart/`](charts.md#post-api-v1-chart) | Criar um novo gráfico |
| `DELETE` | [`/api/v1/chart/`](charts.md#delete-api-v1-chart) | Excluir gráficos em lote (exclusão lógica, recuperável via restore, quando a feature flag SOFT_DELETE está ativa; permanente caso contrário) |
| `GET` | [`/api/v1/chart/_info`](charts.md#get-api-v1-chart-info) | Obter metadados sobre este recurso da API |
| `POST` | [`/api/v1/chart/data`](charts.md#post-api-v1-chart-data) | Retornar o payload de dados da consulta informada |
| `POST` | [`/api/v1/chart/data/stop`](charts.md#post-api-v1-chart-data-stop) | Cancelar uma consulta chart-data em execução |
| `GET` | [`/api/v1/chart/export/`](charts.md#get-api-v1-chart-export) | Baixar vários gráficos como arquivos YAML |
| `GET` | [`/api/v1/chart/favorite_status/`](charts.md#get-api-v1-chart-favorite-status) | Verificar gráficos favoritados pelo usuário atual |
| `POST` | [`/api/v1/chart/import/`](charts.md#post-api-v1-chart-import) | Importar gráfico(s) com datasets e bancos associados |
| `GET` | [`/api/v1/chart/related/{column_name}`](charts.md#get-api-v1-chart-related-column-name) | Obter dados de campos relacionados |
| `PUT` | [`/api/v1/chart/warm_up_cache`](charts.md#put-api-v1-chart-warm-up-cache) | Aquecer o cache do gráfico |
| `GET` | [`/api/v1/chart/{id_or_uuid}`](charts.md#get-api-v1-chart-id-or-uuid) | Obter informações detalhadas de um gráfico |
| `PUT` | [`/api/v1/chart/{pk}`](charts.md#put-api-v1-chart-pk) | Atualizar um gráfico |
| `DELETE` | [`/api/v1/chart/{pk}`](charts.md#delete-api-v1-chart-pk) | Excluir um gráfico (exclusão lógica, recuperável via restore, quando a feature flag SOFT_DELETE está ativa; permanente caso contrário) |
| `GET` | [`/api/v1/chart/{pk}/cache_screenshot/`](charts.md#get-api-v1-chart-pk-cache-screenshot) | Calcular e armazenar em cache uma captura de tela |
| `GET` | [`/api/v1/chart/{pk}/data/`](charts.md#get-api-v1-chart-pk-data) | Retornar o payload de dados de um gráfico |
| `GET` | [`/api/v1/chart/{pk}/deck_layers/`](charts.md#get-api-v1-chart-pk-deck-layers) | Obter os gráficos de subcamada declarados por um gráfico deck.gl Multiple Layers |
| `POST` | [`/api/v1/chart/{pk}/favorites/`](charts.md#post-api-v1-chart-pk-favorites) | Marcar o gráfico como favorito do usuário atual |
| `DELETE` | [`/api/v1/chart/{pk}/favorites/`](charts.md#delete-api-v1-chart-pk-favorites) | Remover o gráfico da lista de favoritos do usuário |
| `GET` | [`/api/v1/chart/{pk}/screenshot/{digest}/`](charts.md#get-api-v1-chart-pk-screenshot-digest) | Obter do cache uma captura de tela já calculada |
| `GET` | [`/api/v1/chart/{pk}/thumbnail/{digest}/`](charts.md#get-api-v1-chart-pk-thumbnail-digest) | Obter a miniatura de um gráfico |
| `GET` | [`/api/v1/chart/{uuid_str}/activity/`](charts.md#get-api-v1-chart-uuid-str-activity) | Fluxo de atividades — edições do próprio gráfico + datasets aos quais o gráfico apontava durante a associação |
| `GET` | [`/api/v1/chart/{uuid_str}/versions/`](charts.md#get-api-v1-chart-uuid-str-versions) | Retornar o histórico de versões de um gráfico |
| `GET` | [`/api/v1/chart/{uuid_str}/versions/{version_uuid_str}/`](charts.md#get-api-v1-chart-uuid-str-versions-version-uuid-str) | Snapshot somente leitura do gráfico em uma versão |
| `POST` | [`/api/v1/chart/{uuid_str}/versions/{version_uuid_str}/restore`](charts.md#post-api-v1-chart-uuid-str-versions-version-uuid-str-restore) | Reverter um gráfico para uma versão anterior (não destrutivo) |
| `POST` | [`/api/v1/chart/{uuid}/purge`](charts.md#post-api-v1-chart-uuid-purge) | Excluir permanentemente um gráfico excluído logicamente |
| `POST` | [`/api/v1/chart/{uuid}/restore`](charts.md#post-api-v1-chart-uuid-restore) | Restaurar um gráfico excluído logicamente |

### [Datasets](datasets.md) — 28 endpoints

Gerenciar datasets (tabelas físicas ou virtuais) usados para construir gráficos.

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/dataset/`](datasets.md#get-api-v1-dataset) | Listar datasets |
| `POST` | [`/api/v1/dataset/`](datasets.md#post-api-v1-dataset) | Criar um novo dataset |
| `DELETE` | [`/api/v1/dataset/`](datasets.md#delete-api-v1-dataset) | Excluir datasets em lote (exclusão lógica, recuperável via restore, quando a feature flag SOFT_DELETE está ativa; permanente caso contrário) |
| `GET` | [`/api/v1/dataset/_info`](datasets.md#get-api-v1-dataset-info) | Obter metadados sobre este recurso da API |
| `GET` | [`/api/v1/dataset/distinct/{column_name}`](datasets.md#get-api-v1-dataset-distinct-column-name) | Obter valores distintos de um campo |
| `POST` | [`/api/v1/dataset/duplicate`](datasets.md#post-api-v1-dataset-duplicate) | Duplicar um dataset |
| `GET` | [`/api/v1/dataset/export/`](datasets.md#get-api-v1-dataset-export) | Baixar vários datasets como arquivos YAML |
| `POST` | [`/api/v1/dataset/get_or_create/`](datasets.md#post-api-v1-dataset-get-or-create) | Obter uma tabela pelo nome, ou criá-la se não existir |
| `POST` | [`/api/v1/dataset/import/`](datasets.md#post-api-v1-dataset-import) | Importar dataset(s) com bancos associados |
| `GET` | [`/api/v1/dataset/related/{column_name}`](datasets.md#get-api-v1-dataset-related-column-name) | Obter dados de campos relacionados |
| `GET` | [`/api/v1/dataset/related_objects/`](datasets.md#get-api-v1-dataset-related-objects) | Obter gráficos e dashboards associados a vários datasets |
| `PUT` | [`/api/v1/dataset/warm_up_cache`](datasets.md#put-api-v1-dataset-warm-up-cache) | Aquecer o cache de cada gráfico alimentado pela tabela informada |
| `GET` | [`/api/v1/dataset/{id_or_uuid}`](datasets.md#get-api-v1-dataset-id-or-uuid) | Obter um dataset |
| `GET` | [`/api/v1/dataset/{id_or_uuid}/related_objects`](datasets.md#get-api-v1-dataset-id-or-uuid-related-objects) | Obter a contagem de gráficos e dashboards associados a um dataset |
| `PUT` | [`/api/v1/dataset/{pk}`](datasets.md#put-api-v1-dataset-pk) | Atualizar um dataset |
| `DELETE` | [`/api/v1/dataset/{pk}`](datasets.md#delete-api-v1-dataset-pk) | Excluir um dataset (exclusão lógica, recuperável via restore, quando a feature flag SOFT_DELETE está ativa; permanente caso contrário) |
| `DELETE` | [`/api/v1/dataset/{pk}/column/{column_id}`](datasets.md#delete-api-v1-dataset-pk-column-column-id) | Excluir uma coluna de dataset |
| `GET` | [`/api/v1/dataset/{pk}/drill_info/`](datasets.md#get-api-v1-dataset-pk-drill-info) | Obter informações de drill de um dataset |
| `DELETE` | [`/api/v1/dataset/{pk}/metric/{metric_id}`](datasets.md#delete-api-v1-dataset-pk-metric-metric-id) | Excluir uma métrica de dataset |
| `POST` | [`/api/v1/dataset/{pk}/partition_mapping/preview/`](datasets.md#post-api-v1-dataset-pk-partition-mapping-preview) | Pré-visualizar um mapeamento de filtro de partição |
| `PUT` | [`/api/v1/dataset/{pk}/refresh`](datasets.md#put-api-v1-dataset-pk-refresh) | Atualizar e sincronizar as colunas de um dataset |
| `GET` | [`/api/v1/dataset/{uuid_str}/activity/`](datasets.md#get-api-v1-dataset-uuid-str-activity) | Obter o fluxo de atividades de um dataset |
| `GET` | [`/api/v1/dataset/{uuid_str}/versions/`](datasets.md#get-api-v1-dataset-uuid-str-versions) | Retornar o histórico de versões de um dataset |
| `GET` | [`/api/v1/dataset/{uuid_str}/versions/{version_uuid_str}/`](datasets.md#get-api-v1-dataset-uuid-str-versions-version-uuid-str) | Snapshot somente leitura do dataset em uma versão |
| `POST` | [`/api/v1/dataset/{uuid_str}/versions/{version_uuid_str}/restore`](datasets.md#post-api-v1-dataset-uuid-str-versions-version-uuid-str-restore) | Reverter um dataset para uma versão anterior (não destrutivo) |
| `POST` | [`/api/v1/dataset/{uuid}/purge`](datasets.md#post-api-v1-dataset-uuid-purge) | Excluir permanentemente um dataset excluído logicamente |
| `GET` | [`/api/v1/dataset/{uuid}/purge-impact`](datasets.md#get-api-v1-dataset-uuid-purge-impact) | Pré-visualizar o impacto em dependências de expurgar um dataset arquivado |
| `POST` | [`/api/v1/dataset/{uuid}/restore`](datasets.md#post-api-v1-dataset-uuid-restore) | Restaurar um dataset excluído logicamente |

### [Bancos de dados (Database)](database.md) — 34 endpoints

Gerenciar conexões de banco de dados e seus metadados.

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/database/`](database.md#get-api-v1-database) | Listar bancos de dados |
| `POST` | [`/api/v1/database/`](database.md#post-api-v1-database) | Criar um novo banco de dados |
| `GET` | [`/api/v1/database/_info`](database.md#get-api-v1-database-info) | Obter metadados sobre este recurso da API |
| `GET` | [`/api/v1/database/available/`](database.md#get-api-v1-database-available) | Obter os nomes dos bancos de dados atualmente disponíveis |
| `GET` | [`/api/v1/database/export/`](database.md#get-api-v1-database-export) | Baixar banco(s) de dados e dataset(s) associados como arquivo zip |
| `POST` | [`/api/v1/database/import/`](database.md#post-api-v1-database-import) | Importar banco(s) de dados com datasets associados |
| `GET` | [`/api/v1/database/oauth2/`](database.md#get-api-v1-database-oauth2) | Receber tokens de acesso pessoais do OAuth2 |
| `GET` | [`/api/v1/database/related/{column_name}`](database.md#get-api-v1-database-related-column-name) | Obter dados de campos relacionados |
| `POST` | [`/api/v1/database/test_connection/`](database.md#post-api-v1-database-test-connection) | Testar uma conexão de banco de dados |
| `POST` | [`/api/v1/database/upload_metadata/`](database.md#post-api-v1-database-upload-metadata) | Enviar um arquivo e retornar seus metadados |
| `POST` | [`/api/v1/database/validate_parameters/`](database.md#post-api-v1-database-validate-parameters) | Validar parâmetros de conexão de banco |
| `GET` | [`/api/v1/database/{pk}`](database.md#get-api-v1-database-pk) | Obter um banco de dados |
| `PUT` | [`/api/v1/database/{pk}`](database.md#put-api-v1-database-pk) | Alterar um banco de dados |
| `DELETE` | [`/api/v1/database/{pk}`](database.md#delete-api-v1-database-pk) | Excluir um banco de dados |
| `GET` | [`/api/v1/database/{pk}/catalogs/`](database.md#get-api-v1-database-pk-catalogs) | Obter todos os catálogos de um banco de dados |
| `GET` | [`/api/v1/database/{pk}/connection`](database.md#get-api-v1-database-pk-connection) | Obter as informações de conexão de um banco de dados |
| `GET` | [`/api/v1/database/{pk}/encrypted_extra_hints/`](database.md#get-api-v1-database-pk-encrypted-extra-hints) | Obter dicas para os campos mascarados do encrypted extra de um banco |
| `GET` | [`/api/v1/database/{pk}/function_names/`](database.md#get-api-v1-database-pk-function-names) | Obter os nomes de funções suportadas por um banco de dados |
| `GET` | [`/api/v1/database/{pk}/oauth2_tokens/`](database.md#get-api-v1-database-pk-oauth2-tokens) | Listar metadados de credenciais OAuth2 de um banco de dados |
| `POST` | [`/api/v1/database/{pk}/oauth2_tokens/all/`](database.md#post-api-v1-database-pk-oauth2-tokens-all) | Excluir todos os tokens OAuth2 de acesso e de refresh de uma conexão de banco. |
| `POST` | [`/api/v1/database/{pk}/oauth2_tokens/delete/`](database.md#post-api-v1-database-pk-oauth2-tokens-delete) | Excluir os tokens OAuth2 de acesso e de refresh de uma conexão de banco. |
| `GET` | [`/api/v1/database/{pk}/related_objects/`](database.md#get-api-v1-database-pk-related-objects) | Obter a contagem de gráficos e dashboards associados a um banco de dados |
| `GET` | [`/api/v1/database/{pk}/schemas/`](database.md#get-api-v1-database-pk-schemas) | Obter todos os schemas de um banco de dados |
| `GET` | [`/api/v1/database/{pk}/schemas_access_for_file_upload/`](database.md#get-api-v1-database-pk-schemas-access-for-file-upload) | Lista de schemas do banco onde é permitido fazer upload |
| `GET` | [`/api/v1/database/{pk}/select_star/{table_name}/`](database.md#get-api-v1-database-pk-select-star-table-name) | Obter o SELECT * de uma tabela do banco |
| `GET` | [`/api/v1/database/{pk}/select_star/{table_name}/{schema_name}/`](database.md#get-api-v1-database-pk-select-star-table-name-schema-name) | Obter o SELECT * de uma tabela do banco |
| `POST` | [`/api/v1/database/{pk}/sync_permissions/`](database.md#post-api-v1-database-pk-sync-permissions) | Ressincronizar todas as permissões de uma conexão de banco |
| `GET` | [`/api/v1/database/{pk}/table/{table_name}/{schema_name}/`](database.md#get-api-v1-database-pk-table-table-name-schema-name) | Obter metadados de uma tabela do banco |
| `GET` | [`/api/v1/database/{pk}/table_extra/{table_name}/{schema_name}/`](database.md#get-api-v1-database-pk-table-extra-table-name-schema-name) | Obter metadados extras de tabela |
| `GET` | [`/api/v1/database/{pk}/table_metadata/`](database.md#get-api-v1-database-pk-table-metadata) | Obter metadados de tabela |
| `GET` | [`/api/v1/database/{pk}/table_metadata/extra/`](database.md#get-api-v1-database-pk-table-metadata-extra) | Obter metadados extras de tabela |
| `GET` | [`/api/v1/database/{pk}/tables/`](database.md#get-api-v1-database-pk-tables) | Listar tabelas de um banco de dados |
| `POST` | [`/api/v1/database/{pk}/upload/`](database.md#post-api-v1-database-pk-upload) | Enviar um arquivo para uma tabela do banco |
| `POST` | [`/api/v1/database/{pk}/validate_sql/`](database.md#post-api-v1-database-pk-validate-sql) | Validar SQL arbitrário |

### [Canvases](canvases.md) — 22 endpoints

Canvases (nova superfície de layout) com rascunhos, operações, undo/redo e versões.

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/canvas/`](canvases.md#get-api-v1-canvas) | GET /api/v1/canvas/ |
| `POST` | [`/api/v1/canvas/`](canvases.md#post-api-v1-canvas) | Criar um canvas |
| `DELETE` | [`/api/v1/canvas/`](canvases.md#delete-api-v1-canvas) | Excluir canvases |
| `GET` | [`/api/v1/canvas/_info`](canvases.md#get-api-v1-canvas-info) | GET /api/v1/canvas/_info |
| `GET` | [`/api/v1/canvas/draft`](canvases.md#get-api-v1-canvas-draft) | Obter um rascunho de canvas |
| `PATCH` | [`/api/v1/canvas/draft`](canvases.md#patch-api-v1-canvas-draft) | Aplicar operações a um rascunho de canvas |
| `DELETE` | [`/api/v1/canvas/draft`](canvases.md#delete-api-v1-canvas-draft) | Excluir um rascunho de canvas |
| `POST` | [`/api/v1/canvas/draft/commit`](canvases.md#post-api-v1-canvas-draft-commit) | Efetivar (commit) um rascunho de canvas |
| `POST` | [`/api/v1/canvas/draft/redo`](canvases.md#post-api-v1-canvas-draft-redo) | Refazer a última alteração desfeita em um rascunho de canvas |
| `POST` | [`/api/v1/canvas/draft/undo`](canvases.md#post-api-v1-canvas-draft-undo) | Desfazer a última alteração em um rascunho de canvas |
| `GET` | [`/api/v1/canvas/related/{column_name}`](canvases.md#get-api-v1-canvas-related-column-name) | Obter dados de campos relacionados |
| `GET` | [`/api/v1/canvas/schema`](canvases.md#get-api-v1-canvas-schema) | Obter o schema de definição do canvas e o comportamento dos widgets |
| `GET` | [`/api/v1/canvas/{id_or_uuid}/definition`](canvases.md#get-api-v1-canvas-id-or-uuid-definition) | Obter a definição de um canvas |
| `GET` | [`/api/v1/canvas/{id_or_uuid}/definition/changes`](canvases.md#get-api-v1-canvas-id-or-uuid-definition-changes) | Obter as alterações da definição de um canvas desde uma revisão |
| `POST` | [`/api/v1/canvas/{id_or_uuid}/draft`](canvases.md#post-api-v1-canvas-id-or-uuid-draft) | Iniciar um rascunho privado de um canvas |
| `POST` | [`/api/v1/canvas/{id_or_uuid}/placement/{placement_id}/data`](canvases.md#post-api-v1-canvas-id-or-uuid-placement-placement-id-data) | Obter os dados de um placement |
| `GET` | [`/api/v1/canvas/{pk}`](canvases.md#get-api-v1-canvas-pk) | GET /api/v1/canvas/{pk} |
| `PUT` | [`/api/v1/canvas/{pk}`](canvases.md#put-api-v1-canvas-pk) | Atualizar título, descrição e compartilhamento de um canvas |
| `DELETE` | [`/api/v1/canvas/{pk}`](canvases.md#delete-api-v1-canvas-pk) | Excluir um canvas |
| `GET` | [`/api/v1/canvas/{uuid_str}/versions/`](canvases.md#get-api-v1-canvas-uuid-str-versions) | Listar as versões salvas de um canvas |
| `GET` | [`/api/v1/canvas/{uuid_str}/versions/{version_uuid_str}/`](canvases.md#get-api-v1-canvas-uuid-str-versions-version-uuid-str) | Snapshot somente leitura de um canvas em uma versão |
| `POST` | [`/api/v1/canvas/{uuid_str}/versions/{version_uuid_str}/restore`](canvases.md#post-api-v1-canvas-uuid-str-versions-version-uuid-str-restore) | Tornar uma versão anterior a mais recente do canvas |

### [Widgets](widgets.md) — 7 endpoints

Widgets reutilizáveis posicionados em canvases.

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/widget/`](widgets.md#get-api-v1-widget) | Listar widgets |
| `POST` | [`/api/v1/widget/`](widgets.md#post-api-v1-widget) | Criar um widget |
| `GET` | [`/api/v1/widget/_info`](widgets.md#get-api-v1-widget-info) | Obter metadados sobre este recurso da API |
| `GET` | [`/api/v1/widget/related/{column_name}`](widgets.md#get-api-v1-widget-related-column-name) | Obter dados de campos relacionados |
| `GET` | [`/api/v1/widget/{widget_uuid}`](widgets.md#get-api-v1-widget-widget-uuid) | Obter um widget |
| `PUT` | [`/api/v1/widget/{widget_uuid}`](widgets.md#put-api-v1-widget-widget-uuid) | Atualizar um widget |
| `DELETE` | [`/api/v1/widget/{widget_uuid}`](widgets.md#delete-api-v1-widget-widget-uuid) | Excluir um widget |

## Exploração de dados

### [Explore](explore.md) — 1 endpoints

Endpoints de exploração de gráficos e consulta de dados.

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/explore/`](explore.md#get-api-v1-explore) | Reunir as informações do Explore em um único endpoint |

### [SQL Lab](sql-lab.md) — 7 endpoints

Executar consultas SQL e gerenciar sessões do SQL Lab.

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/sqllab/`](sql-lab.md#get-api-v1-sqllab) | Obter os dados de bootstrap da página do SQL Lab |
| `POST` | [`/api/v1/sqllab/estimate/`](sql-lab.md#post-api-v1-sqllab-estimate) | Estimar o custo de execução da consulta SQL |
| `POST` | [`/api/v1/sqllab/execute/`](sql-lab.md#post-api-v1-sqllab-execute) | Executar uma consulta SQL |
| `GET` | [`/api/v1/sqllab/export/{client_id}/`](sql-lab.md#get-api-v1-sqllab-export-client-id) | Exportar os resultados da consulta SQL para CSV |
| `POST` | [`/api/v1/sqllab/export_streaming/`](sql-lab.md#post-api-v1-sqllab-export-streaming) | Exportar resultados de consulta SQL para CSV com streaming |
| `POST` | [`/api/v1/sqllab/format_sql/`](sql-lab.md#post-api-v1-sqllab-format-sql) | Formatar código SQL |
| `GET` | [`/api/v1/sqllab/results/`](sql-lab.md#get-api-v1-sqllab-results) | Obter o resultado da execução de uma consulta SQL |

### [Consultas (Queries)](queries.md) — 17 endpoints

Ver e gerenciar o histórico de consultas do SQL Lab e as consultas salvas.

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/query/`](queries.md#get-api-v1-query) | Listar consultas |
| `GET` | [`/api/v1/query/distinct/{column_name}`](queries.md#get-api-v1-query-distinct-column-name) | Obter valores distintos de um campo |
| `GET` | [`/api/v1/query/related/{column_name}`](queries.md#get-api-v1-query-related-column-name) | Obter dados de campos relacionados |
| `POST` | [`/api/v1/query/stop`](queries.md#post-api-v1-query-stop) | Parar manualmente uma consulta pelo client_id |
| `GET` | [`/api/v1/query/updated_since`](queries.md#get-api-v1-query-updated-since) | Listar consultas alteradas após last_updated_ms |
| `GET` | [`/api/v1/query/{pk}`](queries.md#get-api-v1-query-pk) | Obter informações detalhadas de uma consulta |
| `GET` | [`/api/v1/saved_query/`](queries.md#get-api-v1-saved-query) | Listar consultas salvas |
| `POST` | [`/api/v1/saved_query/`](queries.md#post-api-v1-saved-query) | Criar uma consulta salva |
| `DELETE` | [`/api/v1/saved_query/`](queries.md#delete-api-v1-saved-query) | Excluir consultas salvas em lote |
| `GET` | [`/api/v1/saved_query/_info`](queries.md#get-api-v1-saved-query-info) | Obter metadados sobre este recurso da API |
| `GET` | [`/api/v1/saved_query/distinct/{column_name}`](queries.md#get-api-v1-saved-query-distinct-column-name) | Obter valores distintos de um campo |
| `GET` | [`/api/v1/saved_query/export/`](queries.md#get-api-v1-saved-query-export) | Baixar várias consultas salvas como arquivos YAML |
| `POST` | [`/api/v1/saved_query/import/`](queries.md#post-api-v1-saved-query-import) | Importar consultas salvas com bancos associados |
| `GET` | [`/api/v1/saved_query/related/{column_name}`](queries.md#get-api-v1-saved-query-related-column-name) | Obter dados de campos relacionados |
| `GET` | [`/api/v1/saved_query/{pk}`](queries.md#get-api-v1-saved-query-pk) | Obter uma consulta salva |
| `PUT` | [`/api/v1/saved_query/{pk}`](queries.md#put-api-v1-saved-query-pk) | Atualizar uma consulta salva |
| `DELETE` | [`/api/v1/saved_query/{pk}`](queries.md#delete-api-v1-saved-query-pk) | Excluir uma consulta salva |

### [Fontes de dados (Datasources)](datasources.md) — 6 endpoints

Consultar metadados e valores de colunas de fontes de dados.

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/datasource/`](datasources.md#get-api-v1-datasource) | Listar datasets e views semânticas combinados |
| `GET` | [`/api/v1/datasource/{datasource_type}/{datasource_id}`](datasources.md#get-api-v1-datasource-datasource-type-datasource-id) | Obter metadados e capacidades de uma fonte de dados |
| `GET` | [`/api/v1/datasource/{datasource_type}/{datasource_id}/column/{column_name}/values/`](datasources.md#get-api-v1-datasource-datasource-type-datasource-id-column-column-name-values) | Obter os valores possíveis de uma coluna da fonte de dados |
| `POST` | [`/api/v1/datasource/{datasource_type}/{datasource_id}/compatible`](datasources.md#post-api-v1-datasource-datasource-type-datasource-id-compatible) | Obter métricas e dimensões compatíveis |
| `POST` | [`/api/v1/datasource/{datasource_type}/{datasource_id}/query`](datasources.md#post-api-v1-datasource-datasource-type-datasource-id-query) | Consultar uma fonte de dados por suas definições semânticas |
| `POST` | [`/api/v1/datasource/{datasource_type}/{datasource_id}/validate_expression/`](datasources.md#post-api-v1-datasource-datasource-type-datasource-id-validate-expression) | Validar uma expressão SQL contra uma fonte de dados |

### [Advanced Data Types](advanced-data-type.md) — 2 endpoints

Operações e conversões de tipos de dados avançados.

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/advanced_data_type/convert`](advanced-data-type.md#get-api-v1-advanced-data-type-convert) | Retornar um AdvancedDataTypeResponse |
| `GET` | [`/api/v1/advanced_data_type/types`](advanced-data-type.md#get-api-v1-advanced-data-type-types) | Retornar a lista de advanced data types disponíveis |

### [Camadas semânticas](semantic-layers.md) — 11 endpoints

Gerenciar camadas semânticas externas (provedores de métricas).

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/semantic_layer/`](semantic-layers.md#get-api-v1-semantic-layer) | Listar todas as camadas semânticas |
| `POST` | [`/api/v1/semantic_layer/`](semantic-layers.md#post-api-v1-semantic-layer) | Criar uma camada semântica |
| `GET` | [`/api/v1/semantic_layer/connections/`](semantic-layers.md#get-api-v1-semantic-layer-connections) | Listar bancos de dados e camadas semânticas combinados |
| `POST` | [`/api/v1/semantic_layer/schema/configuration`](semantic-layers.md#post-api-v1-semantic-layer-schema-configuration) | Obter o schema de configuração de um tipo de camada semântica |
| `GET` | [`/api/v1/semantic_layer/types`](semantic-layers.md#get-api-v1-semantic-layer-types) | Listar os tipos de camada semântica disponíveis |
| `GET` | [`/api/v1/semantic_layer/{uuid}`](semantic-layers.md#get-api-v1-semantic-layer-uuid) | Obter uma camada semântica pelo UUID |
| `PUT` | [`/api/v1/semantic_layer/{uuid}`](semantic-layers.md#put-api-v1-semantic-layer-uuid) | Atualizar uma camada semântica |
| `DELETE` | [`/api/v1/semantic_layer/{uuid}`](semantic-layers.md#delete-api-v1-semantic-layer-uuid) | Excluir uma camada semântica |
| `POST` | [`/api/v1/semantic_layer/{uuid}/clear_cache`](semantic-layers.md#post-api-v1-semantic-layer-uuid-clear-cache) | Limpar o cache de uma camada semântica |
| `POST` | [`/api/v1/semantic_layer/{uuid}/schema/runtime`](semantic-layers.md#post-api-v1-semantic-layer-uuid-schema-runtime) | Obter o schema de runtime de uma camada semântica |
| `POST` | [`/api/v1/semantic_layer/{uuid}/views`](semantic-layers.md#post-api-v1-semantic-layer-uuid-views) | Listar as views disponíveis em uma camada semântica |

### [Views semânticas](semanticviewrestapi.md) — 5 endpoints

Gerenciar views semânticas expostas por uma camada semântica.

| Método | Caminho | Descrição |
|---|---|---|
| `POST` | [`/api/v1/semantic_view/`](semanticviewrestapi.md#post-api-v1-semantic-view) | Criar views semânticas |
| `DELETE` | [`/api/v1/semantic_view/`](semanticviewrestapi.md#delete-api-v1-semantic-view) | Excluir views semânticas em lote |
| `PUT` | [`/api/v1/semantic_view/{pk}`](semanticviewrestapi.md#put-api-v1-semantic-view-pk) | Atualizar uma view semântica |
| `DELETE` | [`/api/v1/semantic_view/{pk}`](semanticviewrestapi.md#delete-api-v1-semantic-view-pk) | Excluir uma view semântica |
| `GET` | [`/api/v1/semantic_view/{pk}/structure`](semanticviewrestapi.md#get-api-v1-semantic-view-pk-structure) | Obter a estrutura de uma view semântica |

## Organização e customização

### [Tags](tags.md) — 15 endpoints

Organizar ativos com tags.

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/tag/`](tags.md#get-api-v1-tag) | Listar tags |
| `POST` | [`/api/v1/tag/`](tags.md#post-api-v1-tag) | Criar uma tag |
| `DELETE` | [`/api/v1/tag/`](tags.md#delete-api-v1-tag) | Excluir tags em lote |
| `GET` | [`/api/v1/tag/_info`](tags.md#get-api-v1-tag-info) | Obter metadados sobre os endpoints da API de tags |
| `POST` | [`/api/v1/tag/bulk_create`](tags.md#post-api-v1-tag-bulk-create) | Criar tags e objetos marcados em lote |
| `GET` | [`/api/v1/tag/favorite_status/`](tags.md#get-api-v1-tag-favorite-status) | GET /api/v1/tag/favorite_status/ |
| `GET` | [`/api/v1/tag/get_objects/`](tags.md#get-api-v1-tag-get-objects) | Obter todos os objetos associados a uma tag |
| `GET` | [`/api/v1/tag/related/{column_name}`](tags.md#get-api-v1-tag-related-column-name) | Obter dados de campos relacionados |
| `POST` | [`/api/v1/tag/{object_type}/{object_id}/`](tags.md#post-api-v1-tag-object-type-object-id) | Adicionar tags a um objeto |
| `DELETE` | [`/api/v1/tag/{object_type}/{object_id}/{tag}/`](tags.md#delete-api-v1-tag-object-type-object-id-tag) | Excluir um objeto marcado |
| `GET` | [`/api/v1/tag/{pk}`](tags.md#get-api-v1-tag-pk) | Obter informações detalhadas de uma tag |
| `PUT` | [`/api/v1/tag/{pk}`](tags.md#put-api-v1-tag-pk) | Atualizar uma tag |
| `DELETE` | [`/api/v1/tag/{pk}`](tags.md#delete-api-v1-tag-pk) | Excluir uma tag |
| `POST` | [`/api/v1/tag/{pk}/favorites/`](tags.md#post-api-v1-tag-pk-favorites) | POST /api/v1/tag/{pk}/favorites/ |
| `DELETE` | [`/api/v1/tag/{pk}/favorites/`](tags.md#delete-api-v1-tag-pk-favorites) | DELETE /api/v1/tag/{pk}/favorites/ |

### [Camadas de anotação](annotation-layers.md) — 14 endpoints

Gerenciar camadas de anotação e anotações para gráficos.

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/annotation_layer/`](annotation-layers.md#get-api-v1-annotation-layer) | Listar camadas de anotação |
| `POST` | [`/api/v1/annotation_layer/`](annotation-layers.md#post-api-v1-annotation-layer) | Criar uma camada de anotação |
| `DELETE` | [`/api/v1/annotation_layer/`](annotation-layers.md#delete-api-v1-annotation-layer) | Excluir várias camadas de anotação em uma operação em lote |
| `GET` | [`/api/v1/annotation_layer/_info`](annotation-layers.md#get-api-v1-annotation-layer-info) | Obter metadados sobre este recurso da API |
| `GET` | [`/api/v1/annotation_layer/related/{column_name}`](annotation-layers.md#get-api-v1-annotation-layer-related-column-name) | Obter dados de campos relacionados |
| `GET` | [`/api/v1/annotation_layer/{pk}`](annotation-layers.md#get-api-v1-annotation-layer-pk) | Obter uma camada de anotação |
| `PUT` | [`/api/v1/annotation_layer/{pk}`](annotation-layers.md#put-api-v1-annotation-layer-pk) | Atualizar uma camada de anotação |
| `DELETE` | [`/api/v1/annotation_layer/{pk}`](annotation-layers.md#delete-api-v1-annotation-layer-pk) | Excluir camada de anotação |
| `GET` | [`/api/v1/annotation_layer/{pk}/annotation/`](annotation-layers.md#get-api-v1-annotation-layer-pk-annotation) | Listar camadas de anotação |
| `POST` | [`/api/v1/annotation_layer/{pk}/annotation/`](annotation-layers.md#post-api-v1-annotation-layer-pk-annotation) | Criar uma camada de anotação |
| `DELETE` | [`/api/v1/annotation_layer/{pk}/annotation/`](annotation-layers.md#delete-api-v1-annotation-layer-pk-annotation) | Excluir camadas de anotação em lote |
| `GET` | [`/api/v1/annotation_layer/{pk}/annotation/{annotation_id}`](annotation-layers.md#get-api-v1-annotation-layer-pk-annotation-annotation-id) | Obter uma camada de anotação |
| `PUT` | [`/api/v1/annotation_layer/{pk}/annotation/{annotation_id}`](annotation-layers.md#put-api-v1-annotation-layer-pk-annotation-annotation-id) | Atualizar uma camada de anotação |
| `DELETE` | [`/api/v1/annotation_layer/{pk}/annotation/{annotation_id}`](annotation-layers.md#delete-api-v1-annotation-layer-pk-annotation-annotation-id) | Excluir camada de anotação |

### [Templates CSS](css-templates.md) — 8 endpoints

Gerenciar templates CSS para estilizar dashboards.

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/css_template/`](css-templates.md#get-api-v1-css-template) | Listar templates CSS |
| `POST` | [`/api/v1/css_template/`](css-templates.md#post-api-v1-css-template) | Criar um template CSS |
| `DELETE` | [`/api/v1/css_template/`](css-templates.md#delete-api-v1-css-template) | Excluir templates CSS em lote |
| `GET` | [`/api/v1/css_template/_info`](css-templates.md#get-api-v1-css-template-info) | Obter metadados sobre este recurso da API |
| `GET` | [`/api/v1/css_template/related/{column_name}`](css-templates.md#get-api-v1-css-template-related-column-name) | Obter dados de campos relacionados |
| `GET` | [`/api/v1/css_template/{pk}`](css-templates.md#get-api-v1-css-template-pk) | Obter um template CSS |
| `PUT` | [`/api/v1/css_template/{pk}`](css-templates.md#put-api-v1-css-template-pk) | Atualizar um template CSS |
| `DELETE` | [`/api/v1/css_template/{pk}`](css-templates.md#delete-api-v1-css-template-pk) | Excluir um template CSS |

### [Temas](themes.md) — 15 endpoints

Gerenciar temas de UI para customizar a aparência do Superset.

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/theme/`](themes.md#get-api-v1-theme) | Listar temas |
| `POST` | [`/api/v1/theme/`](themes.md#post-api-v1-theme) | Criar um tema |
| `DELETE` | [`/api/v1/theme/`](themes.md#delete-api-v1-theme) | Excluir temas em lote |
| `GET` | [`/api/v1/theme/_info`](themes.md#get-api-v1-theme-info) | Obter metadados sobre este recurso da API |
| `GET` | [`/api/v1/theme/export/`](themes.md#get-api-v1-theme-export) | Baixar vários temas como arquivos YAML |
| `POST` | [`/api/v1/theme/import/`](themes.md#post-api-v1-theme-import) | Importar temas a partir de um arquivo ZIP |
| `GET` | [`/api/v1/theme/related/{column_name}`](themes.md#get-api-v1-theme-related-column-name) | Obter dados de campos relacionados |
| `GET` | [`/api/v1/theme/system`](themes.md#get-api-v1-theme-system) | Obter os temas padrão e escuro resolvidos do sistema |
| `DELETE` | [`/api/v1/theme/unset_system_dark`](themes.md#delete-api-v1-theme-unset-system-dark) | Remover o tema escuro do sistema |
| `DELETE` | [`/api/v1/theme/unset_system_default`](themes.md#delete-api-v1-theme-unset-system-default) | Remover o tema padrão do sistema |
| `GET` | [`/api/v1/theme/{pk}`](themes.md#get-api-v1-theme-pk) | Obter um tema |
| `PUT` | [`/api/v1/theme/{pk}`](themes.md#put-api-v1-theme-pk) | Atualizar um tema |
| `DELETE` | [`/api/v1/theme/{pk}`](themes.md#delete-api-v1-theme-pk) | Excluir um tema |
| `PUT` | [`/api/v1/theme/{pk}/set_system_dark`](themes.md#put-api-v1-theme-pk-set-system-dark) | Definir um tema como tema escuro do sistema |
| `PUT` | [`/api/v1/theme/{pk}/set_system_default`](themes.md#put-api-v1-theme-pk-set-system-default) | Definir um tema como tema padrão do sistema |

### [Controles de dashboard (experimental)](dashboard-controls-experimental.md) — 4 endpoints

Schemas e validação de controles de widgets/dashboard.

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/widgets/type/{widget_type}/control-schema`](dashboard-controls-experimental.md#get-api-v1-widgets-type-widget-type-control-schema) | Obter o schema base de controles de um tipo de widget |
| `POST` | [`/api/v1/widgets/type/{widget_type}/control-schema`](dashboard-controls-experimental.md#post-api-v1-widgets-type-widget-type-control-schema) | Obter o schema de controles enriquecido (ou as subárvores solicitadas) |
| `POST` | [`/api/v1/widgets/type/{widget_type}/validate`](dashboard-controls-experimental.md#post-api-v1-widgets-type-widget-type-validate) | Validar valores de controles de um tipo de widget |
| `GET` | [`/api/v1/widgets/types`](dashboard-controls-experimental.md#get-api-v1-widgets-types) | Listar tipos de widget que possuem painel de controles orientado a schema |

## Compartilhamento e incorporação

### [Link permanente de dashboard](dashboard-permanent-link.md) — 2 endpoints

Links permanentes para estados de dashboards.

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/dashboard/permalink/{key}`](dashboard-permanent-link.md#get-api-v1-dashboard-permalink-key) | Obter o estado do link permanente de um dashboard |
| `POST` | [`/api/v1/dashboard/{pk}/permalink`](dashboard-permanent-link.md#post-api-v1-dashboard-pk-permalink) | Criar um novo link permanente de dashboard |

### [Link permanente do Explore](explore-permanent-link.md) — 2 endpoints

Links permanentes para estados de exploração de gráficos.

| Método | Caminho | Descrição |
|---|---|---|
| `POST` | [`/api/v1/explore/permalink`](explore-permanent-link.md#post-api-v1-explore-permalink) | Criar um novo link permanente |
| `GET` | [`/api/v1/explore/permalink/{key}`](explore-permanent-link.md#get-api-v1-explore-permalink-key) | Obter o estado do link permanente de um gráfico |

### [Link permanente do SQL Lab](sql-lab-permanent-link.md) — 2 endpoints

Links permanentes para estados do SQL Lab.

| Método | Caminho | Descrição |
|---|---|---|
| `POST` | [`/api/v1/sqllab/permalink`](sql-lab-permanent-link.md#post-api-v1-sqllab-permalink) | Criar um novo link permanente |
| `GET` | [`/api/v1/sqllab/permalink/{key}`](sql-lab-permanent-link.md#get-api-v1-sqllab-permalink-key) | Obter o estado do link permanente do editor do SQL Lab. |

### [Dashboard incorporado (Embedded)](embedded-dashboard.md) — 1 endpoints

Configuração de dashboards incorporados.

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/embedded_dashboard/{uuid}`](embedded-dashboard.md#get-api-v1-embedded-dashboard-uuid) | Obter um log de agendamento de relatório |

### [Estado de filtros do dashboard](dashboard-filter-state.md) — 4 endpoints

Gerenciar o estado temporário de filtros de dashboards.

| Método | Caminho | Descrição |
|---|---|---|
| `POST` | [`/api/v1/dashboard/{pk}/filter_state`](dashboard-filter-state.md#post-api-v1-dashboard-pk-filter-state) | Criar o estado de filtro de um dashboard |
| `GET` | [`/api/v1/dashboard/{pk}/filter_state/{key}`](dashboard-filter-state.md#get-api-v1-dashboard-pk-filter-state-key) | Obter um valor de estado de filtro de um dashboard |
| `PUT` | [`/api/v1/dashboard/{pk}/filter_state/{key}`](dashboard-filter-state.md#put-api-v1-dashboard-pk-filter-state-key) | Atualizar um valor de estado de filtro de um dashboard |
| `DELETE` | [`/api/v1/dashboard/{pk}/filter_state/{key}`](dashboard-filter-state.md#delete-api-v1-dashboard-pk-filter-state-key) | Excluir um valor de estado de filtro de um dashboard |

### [Form data do Explore](explore-form-data.md) — 4 endpoints

Gerenciar form data temporário da exploração de gráficos.

| Método | Caminho | Descrição |
|---|---|---|
| `POST` | [`/api/v1/explore/form_data`](explore-form-data.md#post-api-v1-explore-form-data) | Criar um novo form_data |
| `GET` | [`/api/v1/explore/form_data/{key}`](explore-form-data.md#get-api-v1-explore-form-data-key) | Obter um form_data |
| `PUT` | [`/api/v1/explore/form_data/{key}`](explore-form-data.md#put-api-v1-explore-form-data-key) | Atualizar um form_data existente |
| `DELETE` | [`/api/v1/explore/form_data/{key}`](explore-form-data.md#delete-api-v1-explore-form-data-key) | Excluir um form_data |

## Agendamentos e alertas

### [Agendamentos de relatório](report-schedules.md) — 16 endpoints

Configurar relatórios e alertas agendados.

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/report/`](report-schedules.md#get-api-v1-report) | Listar agendamentos de relatório |
| `POST` | [`/api/v1/report/`](report-schedules.md#post-api-v1-report) | Criar um agendamento de relatório |
| `DELETE` | [`/api/v1/report/`](report-schedules.md#delete-api-v1-report) | Excluir agendamentos de relatório em lote |
| `GET` | [`/api/v1/report/_info`](report-schedules.md#get-api-v1-report-info) | Obter metadados sobre este recurso da API |
| `GET` | [`/api/v1/report/configuration/`](report-schedules.md#get-api-v1-report-configuration) | Obter a configuração global de Alertas e Relatórios |
| `PUT` | [`/api/v1/report/configuration/`](report-schedules.md#put-api-v1-report-configuration) | Atualizar a configuração global de Alertas e Relatórios |
| `GET` | [`/api/v1/report/related/{column_name}`](report-schedules.md#get-api-v1-report-related-column-name) | Obter dados de campos relacionados |
| `GET` | [`/api/v1/report/slack_channels/`](report-schedules.md#get-api-v1-report-slack-channels) | Obter canais do Slack |
| `POST` | [`/api/v1/report/subscribe`](report-schedules.md#post-api-v1-report-subscribe) | Assinar o relatório de um gráfico ou dashboard |
| `GET` | [`/api/v1/report/teams_destinations/`](report-schedules.md#get-api-v1-report-teams-destinations) | Listar destinos de alerta do Teams aprovados |
| `GET` | [`/api/v1/report/{pk}`](report-schedules.md#get-api-v1-report-pk) | Obter um agendamento de relatório |
| `PUT` | [`/api/v1/report/{pk}`](report-schedules.md#put-api-v1-report-pk) | Atualizar um agendamento de relatório |
| `DELETE` | [`/api/v1/report/{pk}`](report-schedules.md#delete-api-v1-report-pk) | Excluir um agendamento de relatório |
| `POST` | [`/api/v1/report/{pk}/execute`](report-schedules.md#post-api-v1-report-pk-execute) | Executar um agendamento de relatório imediatamente |
| `GET` | [`/api/v1/report/{pk}/log/`](report-schedules.md#get-api-v1-report-pk-log) | Listar logs de agendamentos de relatório |
| `GET` | [`/api/v1/report/{pk}/log/{log_id}`](report-schedules.md#get-api-v1-report-pk-log-log-id) | Obter um log de agendamento de relatório |

## Segurança e controle de acesso

### [Segurança — Autenticação](security.md) — 6 endpoints

Login, refresh de token, CSRF, guest token e recuperação de senha.

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/security/csrf_token/`](security.md#get-api-v1-security-csrf-token) | Obter o token CSRF |
| `POST` | [`/api/v1/security/guest_token/`](security.md#post-api-v1-security-guest-token) | Obter um guest token (token de convidado) |
| `POST` | [`/api/v1/security/login`](security.md#post-api-v1-security-login) | POST /api/v1/security/login |
| `POST` | [`/api/v1/security/password_recovery/`](security.md#post-api-v1-security-password-recovery) | Solicitar um link de redefinição de senha |
| `POST` | [`/api/v1/security/password_recovery/reset/`](security.md#post-api-v1-security-password-recovery-reset) | Redefinir uma senha com um token de recuperação |
| `POST` | [`/api/v1/security/refresh`](security.md#post-api-v1-security-refresh) | POST /api/v1/security/refresh |

### [Segurança — Papéis (Roles)](security-roles.md) — 11 endpoints

Gerenciar papéis de segurança e suas permissões.

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/security/roles/`](security-roles.md#get-api-v1-security-roles) | GET /api/v1/security/roles/ |
| `POST` | [`/api/v1/security/roles/`](security-roles.md#post-api-v1-security-roles) | POST /api/v1/security/roles/ |
| `GET` | [`/api/v1/security/roles/_info`](security-roles.md#get-api-v1-security-roles-info) | GET /api/v1/security/roles/_info |
| `GET` | [`/api/v1/security/roles/search/`](security-roles.md#get-api-v1-security-roles-search) | Listar papéis (roles) |
| `GET` | [`/api/v1/security/roles/{pk}`](security-roles.md#get-api-v1-security-roles-pk) | GET /api/v1/security/roles/{pk} |
| `PUT` | [`/api/v1/security/roles/{pk}`](security-roles.md#put-api-v1-security-roles-pk) | PUT /api/v1/security/roles/{pk} |
| `DELETE` | [`/api/v1/security/roles/{pk}`](security-roles.md#delete-api-v1-security-roles-pk) | DELETE /api/v1/security/roles/{pk} |
| `PUT` | [`/api/v1/security/roles/{role_id}/groups`](security-roles.md#put-api-v1-security-roles-role-id-groups) | PUT /api/v1/security/roles/{role_id}/groups |
| `POST` | [`/api/v1/security/roles/{role_id}/permissions`](security-roles.md#post-api-v1-security-roles-role-id-permissions) | POST /api/v1/security/roles/{role_id}/permissions |
| `GET` | [`/api/v1/security/roles/{role_id}/permissions/`](security-roles.md#get-api-v1-security-roles-role-id-permissions) | GET /api/v1/security/roles/{role_id}/permissions/ |
| `PUT` | [`/api/v1/security/roles/{role_id}/users`](security-roles.md#put-api-v1-security-roles-role-id-users) | PUT /api/v1/security/roles/{role_id}/users |

### [Segurança — Usuários](security-users.md) — 7 endpoints

Gerenciar contas de usuário.

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/security/users/`](security-users.md#get-api-v1-security-users) | GET /api/v1/security/users/ |
| `POST` | [`/api/v1/security/users/`](security-users.md#post-api-v1-security-users) | POST /api/v1/security/users/ |
| `GET` | [`/api/v1/security/users/_info`](security-users.md#get-api-v1-security-users-info) | GET /api/v1/security/users/_info |
| `GET` | [`/api/v1/security/users/{pk}`](security-users.md#get-api-v1-security-users-pk) | GET /api/v1/security/users/{pk} |
| `PUT` | [`/api/v1/security/users/{pk}`](security-users.md#put-api-v1-security-users-pk) | PUT /api/v1/security/users/{pk} |
| `DELETE` | [`/api/v1/security/users/{pk}`](security-users.md#delete-api-v1-security-users-pk) | DELETE /api/v1/security/users/{pk} |
| `DELETE` | [`/api/v1/security/users/{pk}/sessions`](security-users.md#delete-api-v1-security-users-pk-sessions) | DELETE /api/v1/security/users/{pk}/sessions |

### [Segurança — Grupos](security-groups.md) — 6 endpoints

Gerenciar grupos de usuários.

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/security/groups/`](security-groups.md#get-api-v1-security-groups) | GET /api/v1/security/groups/ |
| `POST` | [`/api/v1/security/groups/`](security-groups.md#post-api-v1-security-groups) | POST /api/v1/security/groups/ |
| `GET` | [`/api/v1/security/groups/_info`](security-groups.md#get-api-v1-security-groups-info) | GET /api/v1/security/groups/_info |
| `GET` | [`/api/v1/security/groups/{pk}`](security-groups.md#get-api-v1-security-groups-pk) | GET /api/v1/security/groups/{pk} |
| `PUT` | [`/api/v1/security/groups/{pk}`](security-groups.md#put-api-v1-security-groups-pk) | PUT /api/v1/security/groups/{pk} |
| `DELETE` | [`/api/v1/security/groups/{pk}`](security-groups.md#delete-api-v1-security-groups-pk) | DELETE /api/v1/security/groups/{pk} |

### [Segurança — Permissões](security-permissions.md) — 3 endpoints

Ver as permissões disponíveis.

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/security/permissions/`](security-permissions.md#get-api-v1-security-permissions) | GET /api/v1/security/permissions/ |
| `GET` | [`/api/v1/security/permissions/_info`](security-permissions.md#get-api-v1-security-permissions-info) | GET /api/v1/security/permissions/_info |
| `GET` | [`/api/v1/security/permissions/{pk}`](security-permissions.md#get-api-v1-security-permissions-pk) | GET /api/v1/security/permissions/{pk} |

### [Segurança — Recursos (View Menus)](security-resources-view-menus.md) — 6 endpoints

Gerenciar recursos de segurança (view menus).

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/security/resources/`](security-resources-view-menus.md#get-api-v1-security-resources) | GET /api/v1/security/resources/ |
| `POST` | [`/api/v1/security/resources/`](security-resources-view-menus.md#post-api-v1-security-resources) | POST /api/v1/security/resources/ |
| `GET` | [`/api/v1/security/resources/_info`](security-resources-view-menus.md#get-api-v1-security-resources-info) | GET /api/v1/security/resources/_info |
| `GET` | [`/api/v1/security/resources/{pk}`](security-resources-view-menus.md#get-api-v1-security-resources-pk) | GET /api/v1/security/resources/{pk} |
| `PUT` | [`/api/v1/security/resources/{pk}`](security-resources-view-menus.md#put-api-v1-security-resources-pk) | PUT /api/v1/security/resources/{pk} |
| `DELETE` | [`/api/v1/security/resources/{pk}`](security-resources-view-menus.md#delete-api-v1-security-resources-pk) | DELETE /api/v1/security/resources/{pk} |

### [Segurança — Permissões sobre recursos](security-permissions-on-resources-view-menus.md) — 6 endpoints

Mapeamentos permissão × recurso (view menus).

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/security/permissions-resources/`](security-permissions-on-resources-view-menus.md#get-api-v1-security-permissions-resources) | GET /api/v1/security/permissions-resources/ |
| `POST` | [`/api/v1/security/permissions-resources/`](security-permissions-on-resources-view-menus.md#post-api-v1-security-permissions-resources) | POST /api/v1/security/permissions-resources/ |
| `GET` | [`/api/v1/security/permissions-resources/_info`](security-permissions-on-resources-view-menus.md#get-api-v1-security-permissions-resources-info) | GET /api/v1/security/permissions-resources/_info |
| `GET` | [`/api/v1/security/permissions-resources/{pk}`](security-permissions-on-resources-view-menus.md#get-api-v1-security-permissions-resources-pk) | GET /api/v1/security/permissions-resources/{pk} |
| `PUT` | [`/api/v1/security/permissions-resources/{pk}`](security-permissions-on-resources-view-menus.md#put-api-v1-security-permissions-resources-pk) | PUT /api/v1/security/permissions-resources/{pk} |
| `DELETE` | [`/api/v1/security/permissions-resources/{pk}`](security-permissions-on-resources-view-menus.md#delete-api-v1-security-permissions-resources-pk) | DELETE /api/v1/security/permissions-resources/{pk} |

### [Segurança — Subjects](security-subjects.md) — 3 endpoints

Diretório de Subjects (usuários, papéis e grupos unificados) usados em editores/visualizadores.

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/security/subject/`](security-subjects.md#get-api-v1-security-subject) | Listar Subjects |
| `GET` | [`/api/v1/security/subject/_info`](security-subjects.md#get-api-v1-security-subject-info) | Obter metadados sobre este recurso da API |
| `GET` | [`/api/v1/security/subject/{pk}`](security-subjects.md#get-api-v1-security-subject-pk) | Obter um Subject |

### [Segurança em nível de linha (RLS)](row-level-security.md) — 8 endpoints

Gerenciar regras de RLS para controle de acesso aos dados.

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/rowlevelsecurity/`](row-level-security.md#get-api-v1-rowlevelsecurity) | Listar regras de RLS |
| `POST` | [`/api/v1/rowlevelsecurity/`](row-level-security.md#post-api-v1-rowlevelsecurity) | Criar uma nova regra de RLS |
| `DELETE` | [`/api/v1/rowlevelsecurity/`](row-level-security.md#delete-api-v1-rowlevelsecurity) | Excluir regras de RLS em lote |
| `GET` | [`/api/v1/rowlevelsecurity/_info`](row-level-security.md#get-api-v1-rowlevelsecurity-info) | Obter metadados sobre este recurso da API |
| `GET` | [`/api/v1/rowlevelsecurity/related/{column_name}`](row-level-security.md#get-api-v1-rowlevelsecurity-related-column-name) | Obter dados de campos relacionados |
| `GET` | [`/api/v1/rowlevelsecurity/{pk}`](row-level-security.md#get-api-v1-rowlevelsecurity-pk) | Obter uma regra de RLS |
| `PUT` | [`/api/v1/rowlevelsecurity/{pk}`](row-level-security.md#put-api-v1-rowlevelsecurity-pk) | Atualizar uma regra de RLS |
| `DELETE` | [`/api/v1/rowlevelsecurity/{pk}`](row-level-security.md#delete-api-v1-rowlevelsecurity-pk) | Excluir uma regra de RLS |

### [Registros de usuários](userregistrationsrestapi.md) — 4 endpoints

Solicitações de autorregistro de usuários.

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/security/user_registrations/`](userregistrationsrestapi.md#get-api-v1-security-user-registrations) | GET /api/v1/security/user_registrations/ |
| `GET` | [`/api/v1/security/user_registrations/_info`](userregistrationsrestapi.md#get-api-v1-security-user-registrations-info) | GET /api/v1/security/user_registrations/_info |
| `GET` | [`/api/v1/security/user_registrations/{pk}`](userregistrationsrestapi.md#get-api-v1-security-user-registrations-pk) | GET /api/v1/security/user_registrations/{pk} |
| `DELETE` | [`/api/v1/security/user_registrations/{pk}`](userregistrationsrestapi.md#delete-api-v1-security-user-registrations-pk) | DELETE /api/v1/security/user_registrations/{pk} |

## Importação/exportação e administração

### [Importação/exportação](import-export.md) — 2 endpoints

Importar e exportar ativos do Superset.

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/assets/export/`](import-export.md#get-api-v1-assets-export) | Exportar todos os ativos |
| `POST` | [`/api/v1/assets/import/`](import-export.md#post-api-v1-assets-import) | Importar vários ativos |

### [Cache (CacheRestApi)](cacherestapi.md) — 1 endpoints

Gerenciamento e invalidação de cache.

| Método | Caminho | Descrição |
|---|---|---|
| `POST` | [`/api/v1/cachekey/invalidate`](cacherestapi.md#post-api-v1-cachekey-invalidate) | Invalidar registros de cache e remover os registros do banco |

### [Logs (LogRestApi)](logrestapi.md) — 4 endpoints

Acessar logs de auditoria e histórico de atividades.

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/log/`](logrestapi.md#get-api-v1-log) | Listar logs |
| `POST` | [`/api/v1/log/`](logrestapi.md#post-api-v1-log) | POST /api/v1/log/ |
| `GET` | [`/api/v1/log/recent_activity/`](logrestapi.md#get-api-v1-log-recent-activity) | Obter dados de atividade recente de um usuário |
| `GET` | [`/api/v1/log/{pk}`](logrestapi.md#get-api-v1-log-pk) | Obter informações detalhadas de um log |

## Usuário e sistema

### [Usuário atual](current-user.md) — 4 endpoints

Informações sobre o usuário autenticado.

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/me/`](current-user.md#get-api-v1-me) | Obter o objeto do usuário |
| `PUT` | [`/api/v1/me/`](current-user.md#put-api-v1-me) | Atualizar o usuário atual |
| `GET` | [`/api/v1/me/api_key_scopes/`](current-user.md#get-api-v1-me-api-key-scopes) | Obter os escopos de API key que o próprio usuário pode emitir |
| `GET` | [`/api/v1/me/roles/`](current-user.md#get-api-v1-me-roles) | Obter os papéis (roles) do usuário |

### [Usuário](user.md) — 1 endpoints

Perfil e preferências do usuário.

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/user/{user_id}/avatar.png`](user.md#get-api-v1-user-user-id-avatar-png) | Obter o avatar do usuário |

### [Menu](menu.md) — 1 endpoints

Estrutura de menu do Superset.

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/menu/`](menu.md#get-api-v1-menu) | GET /api/v1/menu/ |

### [Domínios disponíveis](available-domains.md) — 1 endpoints

Domínios disponíveis para a instância (domain sharding).

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/available_domains/`](available-domains.md#get-api-v1-available-domains) | Obter todos os domínios disponíveis |

