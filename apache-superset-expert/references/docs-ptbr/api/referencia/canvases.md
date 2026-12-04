# Canvases

> Tag OpenAPI original: `Canvases` — 22 endpoint(s).

Canvases (nova superfície de layout) com rascunhos, operações, undo/redo e versões.

[← Voltar ao índice da API](README.md) · [Autenticação](../autenticacao.md) · [Schemas](schemas.md)

## Resumo

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/canvas/`](#get-api-v1-canvas) | GET /api/v1/canvas/ |
| `POST` | [`/api/v1/canvas/`](#post-api-v1-canvas) | Criar um canvas |
| `DELETE` | [`/api/v1/canvas/`](#delete-api-v1-canvas) | Excluir canvases |
| `GET` | [`/api/v1/canvas/_info`](#get-api-v1-canvas-info) | GET /api/v1/canvas/_info |
| `GET` | [`/api/v1/canvas/draft`](#get-api-v1-canvas-draft) | Obter um rascunho de canvas |
| `PATCH` | [`/api/v1/canvas/draft`](#patch-api-v1-canvas-draft) | Aplicar operações a um rascunho de canvas |
| `DELETE` | [`/api/v1/canvas/draft`](#delete-api-v1-canvas-draft) | Excluir um rascunho de canvas |
| `POST` | [`/api/v1/canvas/draft/commit`](#post-api-v1-canvas-draft-commit) | Efetivar (commit) um rascunho de canvas |
| `POST` | [`/api/v1/canvas/draft/redo`](#post-api-v1-canvas-draft-redo) | Refazer a última alteração desfeita em um rascunho de canvas |
| `POST` | [`/api/v1/canvas/draft/undo`](#post-api-v1-canvas-draft-undo) | Desfazer a última alteração em um rascunho de canvas |
| `GET` | [`/api/v1/canvas/related/{column_name}`](#get-api-v1-canvas-related-column-name) | Obter dados de campos relacionados |
| `GET` | [`/api/v1/canvas/schema`](#get-api-v1-canvas-schema) | Obter o schema de definição do canvas e o comportamento dos widgets |
| `GET` | [`/api/v1/canvas/{id_or_uuid}/definition`](#get-api-v1-canvas-id-or-uuid-definition) | Obter a definição de um canvas |
| `GET` | [`/api/v1/canvas/{id_or_uuid}/definition/changes`](#get-api-v1-canvas-id-or-uuid-definition-changes) | Obter as alterações da definição de um canvas desde uma revisão |
| `POST` | [`/api/v1/canvas/{id_or_uuid}/draft`](#post-api-v1-canvas-id-or-uuid-draft) | Iniciar um rascunho privado de um canvas |
| `POST` | [`/api/v1/canvas/{id_or_uuid}/placement/{placement_id}/data`](#post-api-v1-canvas-id-or-uuid-placement-placement-id-data) | Obter os dados de um placement |
| `GET` | [`/api/v1/canvas/{pk}`](#get-api-v1-canvas-pk) | GET /api/v1/canvas/{pk} |
| `PUT` | [`/api/v1/canvas/{pk}`](#put-api-v1-canvas-pk) | Atualizar título, descrição e compartilhamento de um canvas |
| `DELETE` | [`/api/v1/canvas/{pk}`](#delete-api-v1-canvas-pk) | Excluir um canvas |
| `GET` | [`/api/v1/canvas/{uuid_str}/versions/`](#get-api-v1-canvas-uuid-str-versions) | Listar as versões salvas de um canvas |
| `GET` | [`/api/v1/canvas/{uuid_str}/versions/{version_uuid_str}/`](#get-api-v1-canvas-uuid-str-versions-version-uuid-str) | Snapshot somente leitura de um canvas em uma versão |
| `POST` | [`/api/v1/canvas/{uuid_str}/versions/{version_uuid_str}/restore`](#post-api-v1-canvas-uuid-str-versions-version-uuid-str-restore) | Tornar uma versão anterior a mais recente do canvas |

---

<a id="get-api-v1-canvas"></a>

## GET /api/v1/canvas/

Obtém uma lista de itens do modelo.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `q` | query | [`get_list_schema`](schemas.md#get-list-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `count`: number, `description_columns`: object, `ids`: array<string>, `label_columns`: object, `list_columns`: array<string>, `list_title`: string, `order_columns`: array<string>, `result`: array<[`CanvasRestApi.get_list`](schemas.md#canvasrestapi-get-list)> } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-canvas"></a>

## POST /api/v1/canvas/

**Criar um canvas**

<sub>Original: _Create a canvas_</sub>

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

- `application/json` → [`CanvasRestApi.post`](schemas.md#canvasrestapi-post)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `201` | Criado | `application/json` → { `id`: number, `uuid`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |

---

<a id="delete-api-v1-canvas"></a>

## DELETE /api/v1/canvas/

**Excluir canvases**

<sub>Original: _Delete canvases_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `q` | query | [`get_delete_ids_schema`](schemas.md#get-delete-ids-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK |  |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |

---

<a id="get-api-v1-canvas-info"></a>

## GET /api/v1/canvas/_info

Obtém metadados sobre este recurso da API.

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

<a id="get-api-v1-canvas-draft"></a>

## GET /api/v1/canvas/draft

**Obter um rascunho de canvas**

<sub>Original: _Get a canvas draft_</sub>

**Autenticação:** `api_key`, `jwt`

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK |  |
| `404` | Não encontrado | `application/json` → { `message`: string } |

---

<a id="patch-api-v1-canvas-draft"></a>

## PATCH /api/v1/canvas/draft

**Aplicar operações a um rascunho de canvas**

<sub>Original: _Apply operations to a canvas draft_</sub>

Operações sobre a definição do canvas, validadas por completo e aplicadas somente ao rascunho; o canvas só muda quando o rascunho é efetivado. `revision` deve ser a revisão atual do rascunho.

**Autenticação:** `api_key`, `jwt`

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK |  |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `409` | Conflito |  |
| `422` | Entidade não processável (validação) |  |

---

<a id="delete-api-v1-canvas-draft"></a>

## DELETE /api/v1/canvas/draft

**Excluir um rascunho de canvas**

<sub>Original: _Delete a canvas draft_</sub>

**Autenticação:** `api_key`, `jwt`

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK |  |
| `404` | Não encontrado | `application/json` → { `message`: string } |

---

<a id="post-api-v1-canvas-draft-commit"></a>

## POST /api/v1/canvas/draft/commit

**Efetivar (commit) um rascunho de canvas**

<sub>Original: _Commit a canvas draft_</sub>

Reaplica as operações do rascunho sobre o canvas e exclui o rascunho. Rejeitado com 409 se a revisão do rascunho estiver desatualizada, ou se o canvas (ou um widget alterado pelo rascunho) foi salvo depois que o rascunho começou. Um rascunho vazio é fechado sem escrita e retorna a revisão publicada observada pelo comando.

**Autenticação:** `api_key`, `jwt`

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK |  |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `409` | Conflito |  |
| `422` | Entidade não processável (validação) |  |

---

<a id="post-api-v1-canvas-draft-redo"></a>

## POST /api/v1/canvas/draft/redo

**Refazer a última alteração desfeita em um rascunho de canvas**

<sub>Original: _Redo the last undone change to a canvas draft_</sub>

Reaplica a requisição que o último undo removeu. Qualquer alteração nova no rascunho descarta o que foi desfeito, então isto não faz nada depois que o rascunho seguiu outro caminho.

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

- `application/json` → { `revision`: integer }

Campos (`application/json`):

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `revision` | integer | sim |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK |  |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `409` | Conflito |  |

---

<a id="post-api-v1-canvas-draft-undo"></a>

## POST /api/v1/canvas/draft/undo

**Desfazer a última alteração em um rascunho de canvas**

<sub>Original: _Undo the last change to a canvas draft_</sub>

Remove do rascunho as operações da requisição mais recente e o reconstrói a partir das demais, uma requisição por vez. Uma requisição que só alterou props de um widget conta como um passo como qualquer outro. Não faz nada quando não há o que desfazer. Rejeitado com 409 se o rascunho avançou, ou se o canvas mudou desde que o rascunho começou (uma reconstrução não consegue reaplicar nesse caso).

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

- `application/json` → { `revision`: integer }

Campos (`application/json`):

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `revision` | integer | sim |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK |  |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `409` | Conflito |  |

---

<a id="get-api-v1-canvas-related-column-name"></a>

## GET /api/v1/canvas/related/{column_name}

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

<a id="get-api-v1-canvas-schema"></a>

## GET /api/v1/canvas/schema

**Obter o schema de definição do canvas e o comportamento dos widgets**

<sub>Original: _Get the canvas definition schema and widget behavior_</sub>

JSON Schemas da definição, de suas operações e do posicionamento em grade, além de como cada widget registrado participa de um canvas: aninhamento, layout dos filhos e papéis de filtro. O schema de props de um widget é servido pela API de widgets.

**Autenticação:** `api_key`, `jwt`

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK |  |
| `401` | Não autenticado | `application/json` → { `message`: string } |

---

<a id="get-api-v1-canvas-id-or-uuid-definition"></a>

## GET /api/v1/canvas/{id_or_uuid}/definition

**Obter a definição de um canvas**

<sub>Original: _Get a canvas' definition_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `id_or_uuid` | path | string | sim |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: object } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |

---

<a id="get-api-v1-canvas-id-or-uuid-definition-changes"></a>

## GET /api/v1/canvas/{id_or_uuid}/definition/changes

**Obter as alterações da definição de um canvas desde uma revisão**

<sub>Original: _Get a canvas' definition changes since a revision_</sub>

Retorna todas as operações aplicadas após `since`, agrupadas por revisão. Responde 409 com `stale` quando `since` é anterior ao log de operações retido; o cliente deve recarregar a definição inteira.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `id_or_uuid` | path | string | sim |  |
| `since` | query | integer | sim |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK |  |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `409` | Conflito |  |

---

<a id="post-api-v1-canvas-id-or-uuid-draft"></a>

## POST /api/v1/canvas/{id_or_uuid}/draft

**Iniciar um rascunho privado de um canvas**

<sub>Original: _Start a private draft of a canvas_</sub>

Copia a definição atual do canvas para um rascunho visível apenas para quem o chamou. Envie o token retornado no header `X-Canvas-Draft` para ler, alterar, efetivar ou excluir o rascunho; ele nunca vai na URL.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `id_or_uuid` | path | string | sim |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `201` | Criado |  |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |

---

<a id="post-api-v1-canvas-id-or-uuid-placement-placement-id-data"></a>

## POST /api/v1/canvas/{id_or_uuid}/placement/{placement_id}/data

**Obter os dados de um placement**

<sub>Original: _Get a placement's data_</sub>

Executa a consulta descrita no `dataBinding` armazenado do placement, como o usuário chamador, restringida por `runtime_filters` no dataset do binding. Com o header `X-Canvas-Draft`, lê o placement do rascunho do chamador; com `X-Canvas-Version`, daquela versão (que só os editores podem ler). Cada dataset inclui a consulta executada quando o chamador tem permissão para ver consultas.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `id_or_uuid` | path | string | sim |  |
| `placement_id` | path | string | sim |  |

**Corpo da requisição**

- `application/json` → { `runtime_filters`: array<oneOf(object, object)> }

Campos (`application/json`):

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `runtime_filters` | array<oneOf(object, object)> |  |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: object } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |

---

<a id="get-api-v1-canvas-pk"></a>

## GET /api/v1/canvas/{pk}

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
| `200` | OK | `application/json` → { `description_columns`: object, `id`: string, `label_columns`: object, `result`: [`CanvasRestApi.get`](schemas.md#canvasrestapi-get), `show_columns`: array<string>, `show_title`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="put-api-v1-canvas-pk"></a>

## PUT /api/v1/canvas/{pk}

**Atualizar título, descrição e compartilhamento de um canvas**

<sub>Original: _Update a canvas' title, description and sharing_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |

**Corpo da requisição** (obrigatório)

- `application/json` → [`CanvasRestApi.put`](schemas.md#canvasrestapi-put)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK |  |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |

---

<a id="delete-api-v1-canvas-pk"></a>

## DELETE /api/v1/canvas/{pk}

**Excluir um canvas**

<sub>Original: _Delete a canvas_</sub>

Exclui o canvas e seu log de operações. Os widgets posicionados nele são entidades separadas e não são excluídos.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK |  |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |

---

<a id="get-api-v1-canvas-uuid-str-versions"></a>

## GET /api/v1/canvas/{uuid_str}/versions/

**Listar as versões salvas de um canvas**

<sub>Original: _List the saved versions of a canvas_</sub>

Todo salvamento do canvas (commit de rascunho, atualização de metadados ou restauração) é uma versão. Somente os editores do canvas podem lê-las.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `uuid_str` | path | string (uuid) | sim | Canvas UUID |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `count`: integer, `result`: array<[`VersionListItemSchema`](schemas.md#versionlistitemschema)> } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |

---

<a id="get-api-v1-canvas-uuid-str-versions-version-uuid-str"></a>

## GET /api/v1/canvas/{uuid_str}/versions/{version_uuid_str}/

**Snapshot somente leitura de um canvas em uma versão**

<sub>Original: _Read-only snapshot of a canvas at a given version_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `uuid_str` | path | string (uuid) | sim | Canvas UUID |
| `version_uuid_str` | path | string (uuid) | sim | Version UUID as returned by the list endpoint |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: object } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |

---

<a id="post-api-v1-canvas-uuid-str-versions-version-uuid-str-restore"></a>

## POST /api/v1/canvas/{uuid_str}/versions/{version_uuid_str}/restore

**Tornar uma versão anterior a mais recente do canvas**

<sub>Original: _Make an earlier version the canvas' latest one_</sub>

A restauração é um novo salvamento, então nenhum histórico é perdido. Placements de widgets excluídos desde aquela versão, ou que o chamador não pode posicionar, ficam de fora e são listados em `skippedPlacements`. Rascunhos abertos do canvas não podem mais ser efetivados.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `uuid_str` | path | string (uuid) | sim | Canvas UUID |
| `version_uuid_str` | path | string (uuid) | sim | Version UUID as returned by the list endpoint |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: object } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |

