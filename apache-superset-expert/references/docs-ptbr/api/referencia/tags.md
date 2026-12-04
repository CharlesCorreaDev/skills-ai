# Tags

> Tag OpenAPI original: `Tags` — 15 endpoint(s).

Organizar ativos com tags.

[← Voltar ao índice da API](README.md) · [Autenticação](../autenticacao.md) · [Schemas](schemas.md)

## Resumo

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/tag/`](#get-api-v1-tag) | Listar tags |
| `POST` | [`/api/v1/tag/`](#post-api-v1-tag) | Criar uma tag |
| `DELETE` | [`/api/v1/tag/`](#delete-api-v1-tag) | Excluir tags em lote |
| `GET` | [`/api/v1/tag/_info`](#get-api-v1-tag-info) | Obter metadados sobre os endpoints da API de tags |
| `POST` | [`/api/v1/tag/bulk_create`](#post-api-v1-tag-bulk-create) | Criar tags e objetos marcados em lote |
| `GET` | [`/api/v1/tag/favorite_status/`](#get-api-v1-tag-favorite-status) | GET /api/v1/tag/favorite_status/ |
| `GET` | [`/api/v1/tag/get_objects/`](#get-api-v1-tag-get-objects) | Obter todos os objetos associados a uma tag |
| `GET` | [`/api/v1/tag/related/{column_name}`](#get-api-v1-tag-related-column-name) | Obter dados de campos relacionados |
| `POST` | [`/api/v1/tag/{object_type}/{object_id}/`](#post-api-v1-tag-object-type-object-id) | Adicionar tags a um objeto |
| `DELETE` | [`/api/v1/tag/{object_type}/{object_id}/{tag}/`](#delete-api-v1-tag-object-type-object-id-tag) | Excluir um objeto marcado |
| `GET` | [`/api/v1/tag/{pk}`](#get-api-v1-tag-pk) | Obter informações detalhadas de uma tag |
| `PUT` | [`/api/v1/tag/{pk}`](#put-api-v1-tag-pk) | Atualizar uma tag |
| `DELETE` | [`/api/v1/tag/{pk}`](#delete-api-v1-tag-pk) | Excluir uma tag |
| `POST` | [`/api/v1/tag/{pk}/favorites/`](#post-api-v1-tag-pk-favorites) | POST /api/v1/tag/{pk}/favorites/ |
| `DELETE` | [`/api/v1/tag/{pk}/favorites/`](#delete-api-v1-tag-pk-favorites) | DELETE /api/v1/tag/{pk}/favorites/ |

---

<a id="get-api-v1-tag"></a>

## GET /api/v1/tag/

**Listar tags**

<sub>Original: _Get a list of tags_</sub>

Lista tags; use parâmetros de consulta Rison ou JSON para filtrar, ordenar, paginar e selecionar colunas e metadados específicos.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `q` | query | [`get_list_schema`](schemas.md#get-list-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `count`: number, `description_columns`: object, `ids`: array<string>, `label_columns`: object, `list_columns`: array<string>, `list_title`: string, `order_columns`: array<string>, `result`: array<[`TagRestApi.get_list`](schemas.md#tagrestapi-get-list)> } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-tag"></a>

## POST /api/v1/tag/

**Criar uma tag**

<sub>Original: _Create a tag_</sub>

Cria uma nova tag.

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

_Tag schema_

- `application/json` → [`TagRestApi.post`](schemas.md#tagrestapi-post)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `201` | Criado | `application/json` → { `id`: number, `result`: [`TagRestApi.post`](schemas.md#tagrestapi-post) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="delete-api-v1-tag"></a>

## DELETE /api/v1/tag/

**Excluir tags em lote**

<sub>Original: _Bulk delete tags_</sub>

Exclui tags em lote. Isso remove todos os objetos marcados com essas tags.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `q` | query | [`delete_tags_schema`](schemas.md#delete-tags-schema) | não |  |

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

<a id="get-api-v1-tag-info"></a>

## GET /api/v1/tag/_info

**Obter metadados sobre os endpoints da API de tags**

<sub>Original: _Get metadata information about tag API endpoints_</sub>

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

<a id="post-api-v1-tag-bulk-create"></a>

## POST /api/v1/tag/bulk_create

**Criar tags e objetos marcados em lote**

<sub>Original: _Bulk create tags and tagged objects_</sub>

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

_Tag schema_

- `application/json` → [`TagPostBulkSchema`](schemas.md#tagpostbulkschema)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → [`TagPostBulkResponseSchema`](schemas.md#tagpostbulkresponseschema) |
| `302` | Redirecionamento |  |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-tag-favorite-status"></a>

## GET /api/v1/tag/favorite_status/

Obtém as tags favoritadas pelo usuário atual.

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

<a id="get-api-v1-tag-get-objects"></a>

## GET /api/v1/tag/get_objects/

**Obter todos os objetos associados a uma tag**

<sub>Original: _Get all objects associated with a tag_</sub>

Obtém todos os objetos associados a uma tag. Se tagIds for informado, tags é ignorado.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `tagIds` | query | array<integer> | não |  |
| `tags` | query | array<string> | não |  |
| `types` | query | array<string> | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: array<[`TaggedObjectEntityResponseSchema`](schemas.md#taggedobjectentityresponseschema)> } |
| `302` | Redirecionamento |  |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-tag-related-column-name"></a>

## GET /api/v1/tag/related/{column_name}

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

<a id="post-api-v1-tag-object-type-object-id"></a>

## POST /api/v1/tag/{object_type}/{object_id}/

**Adicionar tags a um objeto**

<sub>Original: _Add tags to an object_</sub>

Adiciona tags a um objeto. Cria tags novas caso ainda não existam.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `object_type` | path | integer | sim |  |
| `object_id` | path | integer | sim |  |

**Corpo da requisição** (obrigatório)

_Tag schema_

- `application/json` → { `tags`: array<string> }

Campos (`application/json`):

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `tags` | array<string> |  | list of tag names to add to object |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `201` | Criado |  |
| `302` | Redirecionamento |  |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="delete-api-v1-tag-object-type-object-id-tag"></a>

## DELETE /api/v1/tag/{object_type}/{object_id}/{tag}/

**Excluir um objeto marcado**

<sub>Original: _Delete a tagged object_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `tag` | path | string | sim |  |
| `object_type` | path | integer | sim |  |
| `object_id` | path | integer | sim |  |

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

<a id="get-api-v1-tag-pk"></a>

## GET /api/v1/tag/{pk}

**Obter informações detalhadas de uma tag**

<sub>Original: _Get a tag detail information_</sub>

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
| `200` | OK | `application/json` → { `description_columns`: object, `id`: string, `label_columns`: object, `result`: [`TagRestApi.get`](schemas.md#tagrestapi-get), `show_columns`: array<string>, `show_title`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="put-api-v1-tag-pk"></a>

## PUT /api/v1/tag/{pk}

**Atualizar uma tag**

<sub>Original: _Update a tag_</sub>

Altera uma tag.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |

**Corpo da requisição** (obrigatório)

_Chart schema_

- `application/json` → [`TagRestApi.put`](schemas.md#tagrestapi-put)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `id`: number, `result`: [`TagRestApi.put`](schemas.md#tagrestapi-put) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="delete-api-v1-tag-pk"></a>

## DELETE /api/v1/tag/{pk}

**Excluir uma tag**

<sub>Original: _Delete a tag_</sub>

Exclui uma tag pelo id. Isso remove todos os objetos marcados com essa tag.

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

<a id="post-api-v1-tag-pk-favorites"></a>

## POST /api/v1/tag/{pk}/favorites/

Marca a tag como favorita do usuário atual.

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
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="delete-api-v1-tag-pk-favorites"></a>

## DELETE /api/v1/tag/{pk}/favorites/

Remove a tag da lista de favoritos do usuário.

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
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

