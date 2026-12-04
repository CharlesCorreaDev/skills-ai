# Camadas de anotação

> Tag OpenAPI original: `Annotation Layers` — 14 endpoint(s).

Gerenciar camadas de anotação e anotações para gráficos.

[← Voltar ao índice da API](README.md) · [Autenticação](../autenticacao.md) · [Schemas](schemas.md)

## Resumo

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/annotation_layer/`](#get-api-v1-annotation-layer) | Listar camadas de anotação |
| `POST` | [`/api/v1/annotation_layer/`](#post-api-v1-annotation-layer) | Criar uma camada de anotação |
| `DELETE` | [`/api/v1/annotation_layer/`](#delete-api-v1-annotation-layer) | Excluir várias camadas de anotação em uma operação em lote |
| `GET` | [`/api/v1/annotation_layer/_info`](#get-api-v1-annotation-layer-info) | Obter metadados sobre este recurso da API |
| `GET` | [`/api/v1/annotation_layer/related/{column_name}`](#get-api-v1-annotation-layer-related-column-name) | Obter dados de campos relacionados |
| `GET` | [`/api/v1/annotation_layer/{pk}`](#get-api-v1-annotation-layer-pk) | Obter uma camada de anotação |
| `PUT` | [`/api/v1/annotation_layer/{pk}`](#put-api-v1-annotation-layer-pk) | Atualizar uma camada de anotação |
| `DELETE` | [`/api/v1/annotation_layer/{pk}`](#delete-api-v1-annotation-layer-pk) | Excluir camada de anotação |
| `GET` | [`/api/v1/annotation_layer/{pk}/annotation/`](#get-api-v1-annotation-layer-pk-annotation) | Listar camadas de anotação |
| `POST` | [`/api/v1/annotation_layer/{pk}/annotation/`](#post-api-v1-annotation-layer-pk-annotation) | Criar uma camada de anotação |
| `DELETE` | [`/api/v1/annotation_layer/{pk}/annotation/`](#delete-api-v1-annotation-layer-pk-annotation) | Excluir camadas de anotação em lote |
| `GET` | [`/api/v1/annotation_layer/{pk}/annotation/{annotation_id}`](#get-api-v1-annotation-layer-pk-annotation-annotation-id) | Obter uma camada de anotação |
| `PUT` | [`/api/v1/annotation_layer/{pk}/annotation/{annotation_id}`](#put-api-v1-annotation-layer-pk-annotation-annotation-id) | Atualizar uma camada de anotação |
| `DELETE` | [`/api/v1/annotation_layer/{pk}/annotation/{annotation_id}`](#delete-api-v1-annotation-layer-pk-annotation-annotation-id) | Excluir camada de anotação |

---

<a id="get-api-v1-annotation-layer"></a>

## GET /api/v1/annotation_layer/

**Listar camadas de anotação**

<sub>Original: _Get a list of annotation layers_</sub>

Lista camadas de anotação; use parâmetros de consulta Rison ou JSON para filtrar, ordenar, paginar e selecionar colunas e metadados específicos.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `q` | query | [`get_list_schema`](schemas.md#get-list-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `count`: number, `description_columns`: object, `ids`: array<string>, `label_columns`: object, `list_columns`: array<string>, `list_title`: string, `order_columns`: array<string>, `result`: array<[`AnnotationLayerRestApi.get_list`](schemas.md#annotationlayerrestapi-get-list)> } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-annotation-layer"></a>

## POST /api/v1/annotation_layer/

**Criar uma camada de anotação**

<sub>Original: _Create an annotation layer_</sub>

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

_Annotation Layer schema_

- `application/json` → [`AnnotationLayerRestApi.post`](schemas.md#annotationlayerrestapi-post)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `201` | Criado | `application/json` → { `id`: number, `result`: [`AnnotationLayerRestApi.post`](schemas.md#annotationlayerrestapi-post) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="delete-api-v1-annotation-layer"></a>

## DELETE /api/v1/annotation_layer/

**Excluir várias camadas de anotação em uma operação em lote**

<sub>Original: _Delete multiple annotation layers in a bulk operation_</sub>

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

<a id="get-api-v1-annotation-layer-info"></a>

## GET /api/v1/annotation_layer/_info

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

<a id="get-api-v1-annotation-layer-related-column-name"></a>

## GET /api/v1/annotation_layer/related/{column_name}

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

<a id="get-api-v1-annotation-layer-pk"></a>

## GET /api/v1/annotation_layer/{pk}

**Obter uma camada de anotação**

<sub>Original: _Get an annotation layer_</sub>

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
| `200` | OK | `application/json` → { `description_columns`: object, `id`: string, `label_columns`: object, `result`: [`AnnotationLayerRestApi.get`](schemas.md#annotationlayerrestapi-get), `show_columns`: array<string>, `show_title`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="put-api-v1-annotation-layer-pk"></a>

## PUT /api/v1/annotation_layer/{pk}

**Atualizar uma camada de anotação**

<sub>Original: _Update an annotation layer_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim | The annotation layer pk for this annotation |

**Corpo da requisição** (obrigatório)

_Annotation schema_

- `application/json` → [`AnnotationLayerRestApi.put`](schemas.md#annotationlayerrestapi-put)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `id`: number, `result`: [`AnnotationLayerRestApi.put`](schemas.md#annotationlayerrestapi-put) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="delete-api-v1-annotation-layer-pk"></a>

## DELETE /api/v1/annotation_layer/{pk}

**Excluir camada de anotação**

<sub>Original: _Delete annotation layer_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim | The annotation layer pk for this annotation |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-annotation-layer-pk-annotation"></a>

## GET /api/v1/annotation_layer/{pk}/annotation/

**Listar camadas de anotação**

<sub>Original: _Get a list of annotation layers_</sub>

Lista camadas de anotação; use parâmetros de consulta Rison ou JSON para filtrar, ordenar, paginar e selecionar colunas e metadados específicos.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim | The annotation layer id for this annotation |
| `q` | query | [`get_list_schema`](schemas.md#get-list-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `count`: number, `ids`: array<string>, `result`: array<[`AnnotationRestApi.get_list`](schemas.md#annotationrestapi-get-list)> } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-annotation-layer-pk-annotation"></a>

## POST /api/v1/annotation_layer/{pk}/annotation/

**Criar uma camada de anotação**

<sub>Original: _Create an annotation layer_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim | The annotation layer pk for this annotation |

**Corpo da requisição** (obrigatório)

_Annotation schema_

- `application/json` → [`AnnotationRestApi.post`](schemas.md#annotationrestapi-post)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `201` | Criado | `application/json` → { `id`: number, `result`: [`AnnotationRestApi.post`](schemas.md#annotationrestapi-post) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="delete-api-v1-annotation-layer-pk-annotation"></a>

## DELETE /api/v1/annotation_layer/{pk}/annotation/

**Excluir camadas de anotação em lote**

<sub>Original: _Bulk delete annotation layers_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim | The annotation layer pk for this annotation |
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

<a id="get-api-v1-annotation-layer-pk-annotation-annotation-id"></a>

## GET /api/v1/annotation_layer/{pk}/annotation/{annotation_id}

**Obter uma camada de anotação**

<sub>Original: _Get an annotation layer_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim | The annotation layer pk for this annotation |
| `annotation_id` | path | integer | sim | The annotation pk |
| `q` | query | [`get_item_schema`](schemas.md#get-item-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `id`: string, `result`: [`AnnotationRestApi.get`](schemas.md#annotationrestapi-get) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="put-api-v1-annotation-layer-pk-annotation-annotation-id"></a>

## PUT /api/v1/annotation_layer/{pk}/annotation/{annotation_id}

**Atualizar uma camada de anotação**

<sub>Original: _Update an annotation layer_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim | The annotation layer pk for this annotation |
| `annotation_id` | path | integer | sim | The annotation pk for this annotation |

**Corpo da requisição** (obrigatório)

_Annotation schema_

- `application/json` → [`AnnotationRestApi.put`](schemas.md#annotationrestapi-put)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `id`: number, `result`: [`AnnotationRestApi.put`](schemas.md#annotationrestapi-put) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="delete-api-v1-annotation-layer-pk-annotation-annotation-id"></a>

## DELETE /api/v1/annotation_layer/{pk}/annotation/{annotation_id}

**Excluir camada de anotação**

<sub>Original: _Delete annotation layer_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim | The annotation layer pk for this annotation |
| `annotation_id` | path | integer | sim | The annotation pk for this annotation |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

