# Autenticação na API do Superset

[← API](README.md)

O Superset aceita três formas de credencial na API REST. Todas são enviadas no header `Authorization: Bearer <token>`.

| Método | Quando usar | Duração | Esquema OpenAPI |
|---|---|---|---|
| **JWT (login/senha)** | Scripts, integrações com usuário de serviço | Curta (access) + refresh | `jwt` / `jwt_refresh` |
| **API key** | CI/CD, contas de serviço, MCP, integrações sem login interativo | Longa (até ser revogada) | `api_key` |
| **Guest token** | Dashboards incorporados (embedded) em outra aplicação | Curta | — (usado pelo SDK de embedding) |

---

## 1. JWT: login e refresh

### Login

`POST /api/v1/security/login`

| Campo | Tipo | Descrição |
|---|---|---|
| `username` | string | Usuário |
| `password` | string | Senha |
| `provider` | `db` \| `ldap` | Provedor de autenticação (`db` = banco interno do Superset) |
| `refresh` | boolean | Se `true`, também devolve um `refresh_token` |

```bash
curl -s -X POST "$SUPERSET_URL/api/v1/security/login" \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"admin","provider":"db","refresh":true}'
```

Resposta `200`:

```json
{ "access_token": "eyJ0eXAi...", "refresh_token": "eyJ0eXAi..." }
```

> O login por `/api/v1/security/login` só funciona com `AUTH_DB` ou `AUTH_LDAP`. Se a sua instância usa OAuth/SSO (Azure AD, Google, Keycloak…), crie um **usuário de serviço local** ou use **API keys**.

### Refresh

`POST /api/v1/security/refresh` — envie o **refresh token** no header (não o access token):

```bash
curl -s -X POST "$SUPERSET_URL/api/v1/security/refresh" \
  -H "Authorization: Bearer $REFRESH_TOKEN"
# => { "access_token": "eyJ0eXAi..." }
```

O tempo de vida padrão do access token vem do Flask-JWT-Extended (`JWT_ACCESS_TOKEN_EXPIRES`, 15 minutos por padrão). Estratégia recomendada no cliente: ao receber `401`, chamar `/security/refresh` uma vez e repetir a requisição; se falhar de novo, fazer login novamente.

---

## 2. Token CSRF (requisições que alteram estado)

O Superset usa Flask-WTF com proteção CSRF. Dependendo da configuração (`WTF_CSRF_ENABLED`, `WTF_CSRF_EXEMPT_LIST`), endpoints `POST`/`PUT`/`DELETE` podem responder `400 The CSRF token is missing` mesmo com JWT válido. A forma robusta de lidar com isso:

1. Manter um **cookie jar** (a sessão) durante todo o uso do cliente.
2. Chamar `GET /api/v1/security/csrf_token/` com o Bearer token → `{"result": "<csrf>"}`. Essa chamada também grava o cookie `session`.
3. Nas requisições de escrita, enviar:
   - `X-CSRFToken: <csrf>`
   - `Referer: <SUPERSET_URL>` (exigido quando o Superset está atrás de HTTPS)
   - os cookies recebidos.

```bash
CSRF=$(curl -s -c cookies.txt -H "Authorization: Bearer $TOKEN" \
  "$SUPERSET_URL/api/v1/security/csrf_token/" | jq -r .result)

curl -s -b cookies.txt -X POST "$SUPERSET_URL/api/v1/sqllab/execute/" \
  -H "Authorization: Bearer $TOKEN" \
  -H "X-CSRFToken: $CSRF" -H "Referer: $SUPERSET_URL" \
  -H "Content-Type: application/json" \
  -d '{"database_id":1,"sql":"SELECT 1 AS ok","runAsync":false}'
```

Todos os exemplos de cliente desta documentação ([Python](exemplos/python.md), [PHP](exemplos/php.md), [Node.js](exemplos/nodejs.md), [Go](exemplos/go.md), [Rust](exemplos/rust.md)) já fazem isso automaticamente.

---

## 3. API keys (tokens de longa duração)

O Superset suporta API keys de longa duração para contas de serviço, pipelines de CI/CD e integrações programáticas (incluindo clientes MCP).

### Habilitar

Desabilitado por padrão. No `superset_config.py`:

```python
FAB_API_KEY_ENABLED = True

FEATURE_FLAGS = {
    "FAB_API_KEY_ENABLED": True,
}
```

A configuração registra o blueprint `ApiKeyApi` no backend; a feature flag controla se a interface de gerenciamento de chaves aparece para o usuário.

### Criar uma chave

1. Menu do usuário (canto superior direito) → **Info**
2. Expanda a seção **API Keys**
3. Clique em **+ API Key**
4. Informe um nome e, opcionalmente, escopos de recurso
5. Copie o token gerado — **ele só é exibido uma vez**

Somente usuários com as permissões `can_read` e `can_write` em `ApiKey` (concedidas por padrão a Admins) podem gerenciar API keys.

### Usar

```
Authorization: Bearer <sua-api-key>
```

Funciona em todos os endpoints REST e no servidor MCP. A requisição é executada com as permissões do usuário que criou a chave. Com API key não é preciso login nem refresh — mas o tratamento de CSRF descrito acima continua valendo para escritas.

### Escopos

A criação pode restringir a chave a ações de recurso como `superset:dashboard:read` ou `superset:chart:write`. Um escopo é uma **restrição adicional**: nunca concede permissão que o usuário criador não tenha via RBAC. Escopos de escrita também cobrem atualização e exclusão; `superset:sqllab:write` cobre execução de SQL. `GET /api/v1/me/api_key_scopes/` lista os escopos que o usuário atual pode emitir.

Chaves sem escopo mantêm o comportamento legado (só RBAC). As restrições de escopo são aplicadas pelo servidor MCP; as rotas REST comuns continuam aplicando apenas as checagens RBAC do Superset.

> ⚠️ Guarde API keys com segurança (cofre de segredos, variáveis de ambiente do CI). Quem tiver a chave age em nome do usuário. Revogue imediatamente uma chave comprometida, excluindo-a na seção **API Keys** da página de informações do usuário.

---

## 4. Guest token (dashboards incorporados)

Para incorporar um dashboard em outra aplicação (com `EMBEDDED_SUPERSET` ativo e o dashboard configurado em `POST /api/v1/dashboard/{id}/embedded`), o **seu backend** pede um guest token e o entrega ao frontend, que o usa via SDK `@superset-ui/embedded-sdk`.

`POST /api/v1/security/guest_token/` (autenticado com JWT ou API key de um usuário com permissão `can_grant_guest_token`):

```json
{
  "user": { "username": "portal_cliente_123", "first_name": "Portal", "last_name": "Cliente" },
  "resources": [ { "type": "dashboard", "id": "UUID-DO-EMBEDDED" } ],
  "rls": [ { "clause": "cliente_id = 123" } ],
  "datasets": null
}
```

| Campo | Descrição |
|---|---|
| `resources` | Lista de recursos liberados. `type` = `dashboard`, `id` = **UUID da configuração embedded** (não o ID numérico do dashboard) |
| `rls` | Regras de segurança em nível de linha aplicadas ao convidado. `clause` é SQL; `dataset` (opcional) restringe a regra a um dataset |
| `user` | Identidade exibida/registrada para o convidado |
| `datasets` | (Opcional) lista de IDs de datasets permitidos; omitido = todos os datasets do dashboard |

Resposta: `{"token": "..."}`.

> **Nunca** gere guest tokens no navegador: as credenciais do usuário de serviço ficariam expostas. Gere no backend e repasse apenas o token.

---

## 5. Erros comuns

| Sintoma | Causa provável | Solução |
|---|---|---|
| `401 {"msg": "Token has expired"}` | Access token expirado | Chamar `/security/refresh` ou refazer login |
| `401 Not authorized` no login | Usuário/senha errados ou `provider` incorreto | Conferir `provider` (`db` vs `ldap`) |
| `400 The CSRF token is missing` | Escrita sem CSRF | Seguir a seção 2 (cookie + `X-CSRFToken` + `Referer`) |
| `400 The referrer header is missing` | HTTPS com CSRF estrito | Enviar `Referer: <SUPERSET_URL>` |
| `403 Forbidden` | Usuário sem a permissão necessária | Ajustar papéis (ex.: `can_read on Dashboard`, `can_execute_sql_query on SQLLab`) |
| `422` | Payload inválido / Rison malformado | Ver [rison-filtros-paginacao.md](rison-filtros-paginacao.md) |
