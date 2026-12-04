# Agendamentos de relatório

> Tag OpenAPI original: `Report Schedules` — 16 endpoint(s).

Configurar relatórios e alertas agendados.

[← Voltar ao índice da API](README.md) · [Autenticação](../autenticacao.md) · [Schemas](schemas.md)

## Resumo

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/report/`](#get-api-v1-report) | Listar agendamentos de relatório |
| `POST` | [`/api/v1/report/`](#post-api-v1-report) | Criar um agendamento de relatório |
| `DELETE` | [`/api/v1/report/`](#delete-api-v1-report) | Excluir agendamentos de relatório em lote |
| `GET` | [`/api/v1/report/_info`](#get-api-v1-report-info) | Obter metadados sobre este recurso da API |
| `GET` | [`/api/v1/report/configuration/`](#get-api-v1-report-configuration) | Obter a configuração global de Alertas e Relatórios |
| `PUT` | [`/api/v1/report/configuration/`](#put-api-v1-report-configuration) | Atualizar a configuração global de Alertas e Relatórios |
| `GET` | [`/api/v1/report/related/{column_name}`](#get-api-v1-report-related-column-name) | Obter dados de campos relacionados |
| `GET` | [`/api/v1/report/slack_channels/`](#get-api-v1-report-slack-channels) | Obter canais do Slack |
| `POST` | [`/api/v1/report/subscribe`](#post-api-v1-report-subscribe) | Assinar o relatório de um gráfico ou dashboard |
| `GET` | [`/api/v1/report/teams_destinations/`](#get-api-v1-report-teams-destinations) | Listar destinos de alerta do Teams aprovados |
| `GET` | [`/api/v1/report/{pk}`](#get-api-v1-report-pk) | Obter um agendamento de relatório |
| `PUT` | [`/api/v1/report/{pk}`](#put-api-v1-report-pk) | Atualizar um agendamento de relatório |
| `DELETE` | [`/api/v1/report/{pk}`](#delete-api-v1-report-pk) | Excluir um agendamento de relatório |
| `POST` | [`/api/v1/report/{pk}/execute`](#post-api-v1-report-pk-execute) | Executar um agendamento de relatório imediatamente |
| `GET` | [`/api/v1/report/{pk}/log/`](#get-api-v1-report-pk-log) | Listar logs de agendamentos de relatório |
| `GET` | [`/api/v1/report/{pk}/log/{log_id}`](#get-api-v1-report-pk-log-log-id) | Obter um log de agendamento de relatório |

---

<a id="get-api-v1-report"></a>

## GET /api/v1/report/

**Listar agendamentos de relatório**

<sub>Original: _Get a list of report schedules_</sub>

Lista agendamentos de relatório; use parâmetros de consulta Rison ou JSON para filtrar, ordenar, paginar e selecionar colunas e metadados específicos.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `q` | query | [`get_list_schema`](schemas.md#get-list-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `count`: number, `description_columns`: object, `ids`: array<string>, `label_columns`: object, `list_columns`: array<string>, `list_title`: string, `order_columns`: array<string>, `result`: array<[`ReportScheduleRestApi.get_list`](schemas.md#reportschedulerestapi-get-list)> } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-report"></a>

## POST /api/v1/report/

**Criar um agendamento de relatório**

<sub>Original: _Create a report schedule_</sub>

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

_Report Schedule schema_

- `application/json` → [`ReportScheduleRestApi.post`](schemas.md#reportschedulerestapi-post)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `201` | Criado | `application/json` → { `id`: number, `result`: [`ReportScheduleRestApi.post`](schemas.md#reportschedulerestapi-post) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="delete-api-v1-report"></a>

## DELETE /api/v1/report/

**Excluir agendamentos de relatório em lote**

<sub>Original: _Bulk delete report schedules_</sub>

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

<a id="get-api-v1-report-info"></a>

## GET /api/v1/report/_info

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

<a id="get-api-v1-report-configuration"></a>

## GET /api/v1/report/configuration/

**Obter a configuração global de Alertas e Relatórios**

<sub>Original: _Get the global Alerts & Reports configuration_</sub>

Retorna o valor vigente de cada configuração: o valor armazenado quando um admin salvou um, caso contrário o fallback da configuração legada da aplicação ou da feature flag.

**Autenticação:** `api_key`, `jwt`

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `default_executor`: string, `result`: [`ReportConfigurationSchema`](schemas.md#reportconfigurationschema) } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="put-api-v1-report-configuration"></a>

## PUT /api/v1/report/configuration/

**Atualizar a configuração global de Alertas e Relatórios**

<sub>Original: _Update the global Alerts & Reports configuration_</sub>

Somente admin. Campos ausentes mantêm o valor e ``null`` limpa um campo sem restaurar o fallback legado. Restrições de destinatários e intervalos mínimos são validados contra os alertas/relatórios existentes. Se houver conflito, a configuração não é salva e os agendamentos impactados são retornados.

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

_Alerts & Reports configuration_

- `application/json` → [`ReportConfigurationSchema`](schemas.md#reportconfigurationschema)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: [`ReportConfigurationSchema`](schemas.md#reportconfigurationschema) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `impacted_schedules`: array<[`ReportConfigImpactedSchema`](schemas.md#reportconfigimpactedschema)>, `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-report-related-column-name"></a>

## GET /api/v1/report/related/{column_name}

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

<a id="get-api-v1-report-slack-channels"></a>

## GET /api/v1/report/slack_channels/

**Obter canais do Slack**

<sub>Original: _Get slack channels_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `q` | query | [`get_slack_channels_schema`](schemas.md#get-slack-channels-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: array<object> } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-report-subscribe"></a>

## POST /api/v1/report/subscribe

**Assinar o relatório de um gráfico ou dashboard**

<sub>Original: _Subscribe to a chart or dashboard report_</sub>

Cria um agendamento de relatório vinculado ao e-mail do usuário autenticado. ``creation_method`` é derivado no servidor a partir do payload (chart → charts, dashboard → dashboards). ``recipients`` não é aceito e é sempre definido como o e-mail do solicitante.

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

_Report schedule subscription schema_

- `application/json` → [`ReportScheduleRestApi.post`](schemas.md#reportschedulerestapi-post)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `201` | Criado | `application/json` → { `id`: number, `result`: [`ReportScheduleRestApi.post`](schemas.md#reportschedulerestapi-post) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-report-teams-destinations"></a>

## GET /api/v1/report/teams_destinations/

**Listar destinos de alerta do Teams aprovados**

<sub>Original: _List approved Teams alert destinations_</sub>

**Autenticação:** `api_key`, `jwt`

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: array<object> } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |

---

<a id="get-api-v1-report-pk"></a>

## GET /api/v1/report/{pk}

**Obter um agendamento de relatório**

<sub>Original: _Get a report schedule_</sub>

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
| `200` | OK | `application/json` → { `description_columns`: object, `id`: string, `label_columns`: object, `result`: [`ReportScheduleRestApi.get`](schemas.md#reportschedulerestapi-get), `show_columns`: array<string>, `show_title`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="put-api-v1-report-pk"></a>

## PUT /api/v1/report/{pk}

**Atualizar um agendamento de relatório**

<sub>Original: _Update a report schedule_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim | The Report Schedule pk |

**Corpo da requisição** (obrigatório)

_Report Schedule schema_

- `application/json` → [`ReportScheduleRestApi.put`](schemas.md#reportschedulerestapi-put)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `id`: number, `result`: [`ReportScheduleRestApi.put`](schemas.md#reportschedulerestapi-put) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="delete-api-v1-report-pk"></a>

## DELETE /api/v1/report/{pk}

**Excluir um agendamento de relatório**

<sub>Original: _Delete a report schedule_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim | The report schedule pk |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-report-pk-execute"></a>

## POST /api/v1/report/{pk}/execute

**Executar um agendamento de relatório imediatamente**

<sub>Original: _Execute a report schedule immediately_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim | The report schedule pk |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `execution_id`: string, `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |
| `503` | Serviço indisponível |  |

---

<a id="get-api-v1-report-pk-log"></a>

## GET /api/v1/report/{pk}/log/

**Listar logs de agendamentos de relatório**

<sub>Original: _Get a list of report schedule logs_</sub>

Lista logs de agendamentos de relatório; use parâmetros de consulta Rison ou JSON para filtrar, ordenar, paginar e selecionar colunas e metadados específicos.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim | The report schedule id for these logs |
| `q` | query | [`get_list_schema`](schemas.md#get-list-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `count`: number, `ids`: array<string>, `result`: array<[`ReportExecutionLogRestApi.get_list`](schemas.md#reportexecutionlogrestapi-get-list)> } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-report-pk-log-log-id"></a>

## GET /api/v1/report/{pk}/log/{log_id}

**Obter um log de agendamento de relatório**

<sub>Original: _Get a report schedule log_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim | The report schedule pk for log |
| `log_id` | path | integer | sim | The log pk |
| `q` | query | [`get_item_schema`](schemas.md#get-item-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `id`: string, `result`: [`ReportExecutionLogRestApi.get`](schemas.md#reportexecutionlogrestapi-get) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

