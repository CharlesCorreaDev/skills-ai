# Importação/exportação

> Tag OpenAPI original: `Import/export` — 2 endpoint(s).

Importar e exportar ativos do Superset.

[← Voltar ao índice da API](README.md) · [Autenticação](../autenticacao.md) · [Schemas](schemas.md)

## Resumo

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | [`/api/v1/assets/export/`](#get-api-v1-assets-export) | Exportar todos os ativos |
| `POST` | [`/api/v1/assets/import/`](#post-api-v1-assets-import) | Importar vários ativos |

---

<a id="get-api-v1-assets-export"></a>

## GET /api/v1/assets/export/

**Exportar todos os ativos**

<sub>Original: _Export all assets_</sub>

Retorna um ZIP com todos os ativos do Superset (bancos, datasets, gráficos, dashboards, consultas salvas) como arquivos YAML.

**Autenticação:** `api_key`, `jwt`

**Respostas**

| Código | Significado | Conteúdo |
|---|---|---|
| `200` | OK | `application/zip` → string (binary) |
| `401` | Não autenticado | `application/json` → { `message`: string } |
| `404` | Não encontrado | `application/json` → { `message`: string } |
| `500` | Erro interno do servidor | `application/json` → { `message`: string } |

---

<a id="post-api-v1-assets-import"></a>

## POST /api/v1/assets/import/

**Importar vários ativos**

<sub>Original: _Import multiple assets_</sub>

**Autenticação:** `api_key`, `jwt`

**Corpo da requisição** (obrigatório)

- `multipart/form-data` → { `bundle`: string (binary), `encrypted_extra_secrets`: string, `overwrite`: boolean, `passwords`: string, `sparse`: boolean, `ssh_tunnel_passwords`: string, `ssh_tunnel_private_key_passwords`: string, `ssh_tunnel_private_keys`: string }

Campos (`multipart/form-data`):

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `bundle` | string (binary) |  | upload file (ZIP or JSON) |
| `encrypted_extra_secrets` | string |  | JSON map of secret values for masked encrypted_extra fields. Each key is a database file path and the value is a map of JSONPath expressions to secret values. For example: `{"databases/db.yaml": {"$.credentials_info.secret": "foo"}}`. |
| `overwrite` | boolean |  | overwrite existing assets? Defaults to ``true`` for backwards compatibility. When ``false``, the import fails if any of the assets already exist. |
| `passwords` | string |  | JSON map of passwords for each featured database in the ZIP file. If the ZIP includes a database config in the path `databases/MyDatabase.yaml`, the password should be provided in the following format: `{"databases/MyDatabase.yaml": "my_password"}`. |
| `sparse` | boolean |  | allow sparse update of resources |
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

