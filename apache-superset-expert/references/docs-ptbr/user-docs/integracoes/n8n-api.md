# n8n + API REST do Superset

O n8n conversa com a API do Superset usando o node **HTTP Request**. Esta página mostra como
configurar a autenticação e traz três workflows prontos para importar (pasta [`n8n/`](./n8n/)).

| Workflow | Arquivo | O que faz |
| --- | --- | --- |
| Dados de um gráfico (agendado) | [`superset-api-dados-grafico.json`](./n8n/superset-api-dados-grafico.json) | Todo dia útil às 07h faz login, lê os dados do gráfico e devolve uma linha por item — pronto para enviar a Sheets, e-mail, banco etc. |
| SQL Lab com API key | [`superset-api-sqllab-api-key.json`](./n8n/superset-api-sqllab-api-key.json) | Usa uma credencial *Bearer* com a API key, obtém o token CSRF + cookie e executa SQL |
| Emissor de guest token | [`superset-api-guest-token.json`](./n8n/superset-api-guest-token.json) | Webhook que devolve um guest token (com RLS opcional por filial) para um dashboard incorporado |

Para importar: no n8n, **Workflows → Import from File** (ou cole o JSON no editor) e depois
ajuste as credenciais marcadas como `SUBSTITUA`.

## 1. Pré-requisitos

- O n8n precisa alcançar o Superset pela rede (mesma rede Docker, VPN ou URL pública com HTTPS).
- Um usuário de serviço no Superset com acesso aos dashboards/datasets usados.
- Os workflows leem `SUPERSET_URL`, `SUPERSET_USER` e `SUPERSET_PASSWORD` de **variáveis de
  ambiente** do n8n (`$env`). Em versões recentes o acesso a `$env` nos nodes vem bloqueado; libere com
  `N8N_BLOCK_ENV_ACCESS_IN_NODE=false` ou troque as expressões do node **Config** por valores fixos/
  [Variables](https://docs.n8n.io/code/variables/) do n8n.

## 2. Autenticação no n8n

### Opção A — API key (recomendada)

1. No Superset, habilite `FAB_API_KEY_ENABLED` (config **e** feature flag) e crie a chave em
   **Info → API Keys**.
2. No n8n, crie uma credencial **Bearer Auth** (`httpBearerAuth`) chamada `Superset API key` com
   a chave como token.
3. Nos nodes HTTP Request: **Authentication → Generic Credential Type → Bearer Auth →
   Superset API key**.

Vantagens: nada de login a cada execução, o segredo fica no cofre de credenciais do n8n e a
chave pode ser revogada isoladamente.

### Opção B — Login JWT

Um node HTTP Request antes das chamadas:

| Campo | Valor |
| --- | --- |
| Method | `POST` |
| URL | `{{ $json.base_url }}/api/v1/security/login` |
| Body (JSON) | `{"username": "...", "password": "...", "provider": "db", "refresh": true}` |

Nas chamadas seguintes, adicione o header
`Authorization: Bearer {{ $('Login').item.json.access_token }}`. O token dura ~15 minutos — suficiente
para uma execução; em workflows longos, faça um novo login (ou `POST /api/v1/security/refresh`
com o `refresh_token` como Bearer).

### Requisições que alteram estado (CSRF)

`POST`/`PUT`/`DELETE` (SQL Lab, guest token, importações…) exigem o header `X-CSRFToken` **e o
mesmo cookie `session`** que recebeu o token. No n8n:

1. HTTP Request `GET /api/v1/security/csrf_token/` com **Options → Response → Include Response
   Headers and Status** ligado.
2. Um node Code guarda o token e o cookie:

   ```js
   const r = $input.first().json;
   const raw = r.headers['set-cookie'] ?? [];
   const cookie = (Array.isArray(raw) ? raw : [raw]).map(c => c.split(';')[0]).join('; ');
   return [{ json: { csrf: r.body.result, cookie } }];
   ```

3. Na requisição seguinte, envie os headers `X-CSRFToken: {{ $json.csrf }}`,
   `Cookie: {{ $json.cookie }}` e `Referer: <URL do Superset>`.

> Se o Superset estiver atrás de um proxy HTTPS e o cookie tiver `Secure`, use a URL `https://`
> também no n8n; senão o cookie não volta e o resultado é `400 The CSRF session token is missing`.

## 3. Workflow: dados de um gráfico

```
[Schedule 07h seg-sex] → [Config] → [Login] → [Dados do gráfico] → [Linhas] → (seu destino)
```

- **Config** (Set): `base_url`, `username`, `password`, `chart_id`.
- **Dados do gráfico**: `GET {{base_url}}/api/v1/chart/{{chart_id}}/data/?format=json&force=true`.
  O `force=true` ignora o cache — útil logo após a carga do DW; remova-o para respostas mais rápidas.
- **Linhas** (Code): transforma `result[0].data` em um item por linha:

  ```js
  const rows = $input.first().json.result?.[0]?.data ?? [];
  return rows.map(r => ({ json: r }));
  ```

Destinos comuns depois do node **Linhas**: Google Sheets / Microsoft Excel 365 (append), Postgres
(insert), Send Email / Microsoft Teams (com um node **Aggregate** antes, para mandar uma única
mensagem), ou um node AI para gerar um resumo em texto.

Variações:

- **CSV direto:** troque para `?format=csv` e, em **Options → Response**, use *Response Format:
  File* — o binário pode ir direto para e-mail, SharePoint ou S3.
- **Filtros dinâmicos:** em vez do gráfico salvo, use `POST /api/v1/chart/data` com um
  `query_context` montado no n8n (veja [Receitas §2](../../api/receitas.md)). Esse endpoint
  aceita Bearer sem CSRF.
- **Vários gráficos:** coloque a lista de IDs em um node Code/Set, use **Loop Over Items** e,
  se o Superset for compartilhado, um **Wait** de alguns segundos entre iterações para não
  sobrecarregar o banco.

## 4. Workflow: SQL Lab com API key

```
[Manual] → [Config] → [CSRF] → [Cookie + token] → [Executar SQL] → [Linhas]
```

O node **Executar SQL** faz `POST /api/v1/sqllab/execute/` com
`{"database_id": 1, "sql": "...", "runAsync": false}` e os headers de CSRF. A resposta traz
`columns` e `data`; o node **Linhas** devolve uma linha por item.

Cuidados:

- O usuário da API key precisa da permissão `can_execute_sql_query` em `SQLLab` e acesso ao banco.
- Consultas longas: o SQL Lab síncrono respeita `SQLLAB_TIMEOUT`. Para cargas pesadas, prefira
  `runAsync: true` (com Celery) e consulte `GET /api/v1/query/` em loop com **Wait**.
- Nunca concatene entrada de usuário (ex.: de um webhook) direto no SQL. Prefira datasets com
  filtros, ou valide/escape os valores em um node Code.

## 5. Workflow: emissor de guest token (embedding)

```
POST /webhook/superset-guest-token  {"dashboard_uuid": "...", "email": "...", "filial": "POA"}
   → [Config] → [Login] → [CSRF] → [Cookie + token] → [Guest token] → [Responder] → {"token": "..."}
```

O node **Guest token** monta o corpo:

```json
{
  "user": {"username": "<email>", "first_name": "Convidado", "last_name": "Embed"},
  "resources": [{"type": "dashboard", "id": "<uuid do embed>"}],
  "rls": [{"clause": "filial = 'POA'"}]
}
```

O `id` é o **UUID de embedding** (aba *Embed dashboard* do dashboard), não o ID numérico.
O frontend chama esse webhook e passa o token ao `@superset-ui/embedded-sdk` em `fetchGuestToken`.

**Proteja o webhook:** ele emite acesso a dados. Configure **Authentication → Header Auth** no
node Webhook (ou valide um JWT do seu app), restrinja CORS/origens e derive `filial`/RLS do
usuário autenticado no seu sistema — nunca do corpo enviado pelo navegador sem validação.
Veja [Embedding](../using-superset/embedding.md) para a configuração completa (feature flag
`EMBEDDED_SUPERSET`, `GUEST_ROLE_NAME`, `GUEST_TOKEN_JWT_SECRET`, domínios permitidos).

## 6. Solução de problemas

| Sintoma | Causa provável |
| --- | --- |
| `401 Unauthorized` | Token expirado, API key revogada ou `FAB_API_KEY_ENABLED` desligado |
| `400 The CSRF token is missing` / `session token is missing` | Faltou `X-CSRFToken` ou o header `Cookie` do mesmo `csrf_token` |
| `403 Forbidden` | O usuário não tem a permissão (ex.: `can_grant_guest_token`, `can_execute_sql_query`) |
| `404` em `/api/v1/...` | URL base errada (inclui `/superset`?) ou proxy reescrevendo o caminho |
| HTML em vez de JSON | Você chamou uma rota de UI ou foi redirecionado para `/login/`: confira a URL e o Bearer |
| `422` no guest token | `resources[].id` não é um UUID de embedding válido ou RLS malformada |
