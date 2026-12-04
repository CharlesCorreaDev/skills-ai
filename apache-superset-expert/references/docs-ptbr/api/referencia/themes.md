# Temas

> Tag OpenAPI original: `Themes` — 15 endpoint(s).

Gerenciar temas de UI para customizar a aparência do Superset.

[← Voltar ao índice da API](README.md) · [Autenticação](../autenticacao.md) · [Schemas](schemas.md)

## Resumo

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/theme/`](#get-api-v1-theme) | Listar temas |
| `POST` | [`/api/v1/theme/`](#post-api-v1-theme) | Criar um tema |
| `DELETE` | [`/api/v1/theme/`](#delete-api-v1-theme) | Excluir temas em lote |
| `GET` | [`/api/v1/theme/_info`](#get-api-v1-theme-info) | Obter metadados sobre este recurso da API |
| `GET` | [`/api/v1/theme/export/`](#get-api-v1-theme-export) | Baixar vários temas como arquivos YAML |
| `POST` | [`/api/v1/theme/import/`](#post-api-v1-theme-import) | Importar temas a partir de um arquivo ZIP |
| `GET` | [`/api/v1/theme/related/{column_name}`](#get-api-v1-theme-related-column-name) | Obter dados de campos relacionados |
| `GET` | [`/api/v1/theme/system`](#get-api-v1-theme-system) | Obter os temas padrão e escuro resolvidos do sistema |
| `DELETE` | [`/api/v1/theme/unset_system_dark`](#delete-api-v1-theme-unset-system-dark) | Remover o tema escuro do sistema |
| `DELETE` | [`/api/v1/theme/unset_system_default`](#delete-api-v1-theme-unset-system-default) | Remover o tema padrão do sistema |
| `GET` | [`/api/v1/theme/{pk}`](#get-api-v1-theme-pk) | Obter um tema |
| `PUT` | [`/api/v1/theme/{pk}`](#put-api-v1-theme-pk) | Atualizar um tema |
| `DELETE` | [`/api/v1/theme/{pk}`](#delete-api-v1-theme-pk) | Excluir um tema |
| `PUT` | [`/api/v1/theme/{pk}/set_system_dark`](#put-api-v1-theme-pk-set-system-dark) | Definir um tema como tema escuro do sistema |
| `PUT` | [`/api/v1/theme/{pk}/set_system_default`](#put-api-v1-theme-pk-set-system-default) | Definir um tema como tema padrão do sistema |

---

<a id="get-api-v1-theme"></a>

## GET /api/v1/theme/

**Listar temas**

<sub>Original: _Get a list of themes_</sub>

Lista temas; use parâmetros de consulta Rison ou JSON para filtrar, ordenar, paginar e selecionar colunas e metadados específicos.

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `q` | query | [`get_list_schema`](schemas.md#get-list-schema) | não |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `count`: number, `description_columns`: object, `ids`: array<string>, `label_columns`: object, `list_columns`: array<string>, `list_title`: string, `order_columns`: array<string>, `result`: array<[`ThemeRestApi.get_list`](schemas.md#themerestapi-get-list)> } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-theme"></a>

## POST /api/v1/theme/

**Criar um tema**

<sub>Original: _Create a theme_</sub>

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

_Theme schema_

- `application/json` → [`ThemeRestApi.post`](schemas.md#themerestapi-post)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `201` | Criado | `application/json` → { `id`: number, `result`: [`ThemeRestApi.post`](schemas.md#themerestapi-post) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="delete-api-v1-theme"></a>

## DELETE /api/v1/theme/

**Excluir temas em lote**

<sub>Original: _Bulk delete themes_</sub>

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

<a id="get-api-v1-theme-info"></a>

## GET /api/v1/theme/_info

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

<a id="get-api-v1-theme-export"></a>

## GET /api/v1/theme/export/

**Baixar vários temas como arquivos YAML**

<sub>Original: _Download multiple themes as YAML files_</sub>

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
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-theme-import"></a>

## POST /api/v1/theme/import/

**Importar temas a partir de um arquivo ZIP**

<sub>Original: _Import themes from a ZIP file_</sub>

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

- `multipart/form-data` → { `formData`: string (binary), `overwrite`: string }

Campos (`multipart/form-data`):

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `formData` | string (binary) |  |  |
| `overwrite` | string |  |  |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `message`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-theme-related-column-name"></a>

## GET /api/v1/theme/related/{column_name}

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

<a id="get-api-v1-theme-system"></a>

## GET /api/v1/theme/system

**Obter os temas padrão e escuro resolvidos do sistema**

<sub>Original: _Get the resolved system default and dark themes_</sub>

Retorna o mesmo payload de tema processado que vem embutido no bootstrap da página: os temas padrão e escuro resolvidos do sistema, o modo padrão e a flag de administração de temas na UI. O cliente usa isso para aplicar mudanças do tema do sistema ao vivo, sem recarregar a página, mantendo o resultado idêntico ao de um reload.

**Autenticação:** `api_key`, `jwt`

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: object } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="delete-api-v1-theme-unset-system-dark"></a>

## DELETE /api/v1/theme/unset_system_dark

**Remover o tema escuro do sistema**

<sub>Original: _Clear the system dark theme_</sub>

**Autenticação:** `api_key`, `jwt`

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="delete-api-v1-theme-unset-system-default"></a>

## DELETE /api/v1/theme/unset_system_default

**Remover o tema padrão do sistema**

<sub>Original: _Clear the system default theme_</sub>

**Autenticação:** `api_key`, `jwt`

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `result`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="get-api-v1-theme-pk"></a>

## GET /api/v1/theme/{pk}

**Obter um tema**

<sub>Original: _Get a theme_</sub>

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
| `200` | OK | `application/json` → { `description_columns`: object, `id`: string, `label_columns`: object, `result`: [`ThemeRestApi.get`](schemas.md#themerestapi-get), `show_columns`: array<string>, `show_title`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="put-api-v1-theme-pk"></a>

## PUT /api/v1/theme/{pk}

**Atualizar um tema**

<sub>Original: _Update a theme_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim |  |

**Corpo da requisição** (obrigatório)

_Theme schema_

- `application/json` → [`ThemeRestApi.put`](schemas.md#themerestapi-put)

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `id`: number, `result`: [`ThemeRestApi.put`](schemas.md#themerestapi-put) } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="delete-api-v1-theme-pk"></a>

## DELETE /api/v1/theme/{pk}

**Excluir um tema**

<sub>Original: _Delete a theme_</sub>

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

<a id="put-api-v1-theme-pk-set-system-dark"></a>

## PUT /api/v1/theme/{pk}/set_system_dark

**Definir um tema como tema escuro do sistema**

<sub>Original: _Set a theme as the system dark theme_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim | The theme id |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `id`: integer, `result`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="put-api-v1-theme-pk-set-system-default"></a>

## PUT /api/v1/theme/{pk}/set_system_default

**Definir um tema como tema padrão do sistema**

<sub>Original: _Set a theme as the system default theme_</sub>

**Autenticação:** `api_key`, `jwt`

**Parâmetros**

| Nome | Em | Tipo | Obrigatório | Descrição |
|---|---|---|---|---|
| `pk` | path | integer | sim | The theme id |

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/json` → { `id`: integer, `result`: string } |
| `400` | Requisição inválida | `application/json` → { `message`: string } |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `403` | Proibido (sem permissão) | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `422` | Entidade não processável (validação) | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

