# Conectando à API do Superset com Node.js

[← API](../README.md) · Outras linguagens: [Python](python.md) · [PHP](php.md) · [Go](go.md) · [Rust](rust.md)

## Requisitos

- Node.js 18.14+ (usa `fetch` nativo e `Headers.getSetCookie()`); recomendado Node 20+
- Nenhuma dependência (opcional: `npm i rison` para gerar Rison)

## Configuração

```bash
export SUPERSET_URL="https://superset.suaempresa.com.br"
export SUPERSET_USER="svc_integracao"
export SUPERSET_PASSWORD="********"
# ou: export SUPERSET_API_KEY="sst_..."
```

## O cliente (ES module)

Arquivo: [`codigo/nodejs/superset-client.mjs`](codigo/nodejs/superset-client.mjs)

- `SupersetClient.connect()` faz login (ou usa a API key)
- Cookie jar simples + `X-CSRFToken`/`Referer` automáticos em escritas
- Refresh automático em `401`
- `iterList()` é um *async generator* — use com `for await`

```js
/**
 * Cliente mínimo para a API REST do Apache Superset (Node.js 18+, sem dependências).
 *
 * - Login JWT com refresh automático em 401, ou API key
 * - Cookie de sessão + token CSRF automáticos para POST/PUT/DELETE
 * - Paginação com o parâmetro `q` (JSON aceito pelo Flask-AppBuilder)
 *
 * Uso: SUPERSET_URL=... SUPERSET_USER=... SUPERSET_PASSWORD=... node superset-client.mjs
 */

export class SupersetError extends Error {
  constructor(status, body) {
    super(`HTTP ${status}: ${String(body).slice(0, 500)}`);
    this.status = status;
    this.body = body;
  }
}

export class SupersetClient {
  constructor({ baseUrl, username, password, provider = 'db', apiKey } = {}) {
    this.baseUrl = baseUrl.replace(/\/+$/, '');
    Object.assign(this, { username, password, provider, apiKey });
    this.accessToken = apiKey ?? null;
    this.refreshToken = null;
    this.csrfToken = null;
    this.cookies = new Map(); // cookie jar simples (nome -> valor)
  }

  static async connect(opts) {
    const c = new SupersetClient(opts);
    if (!opts.apiKey) await c.login();
    return c;
  }

  // ---------- cookies ----------
  #storeCookies(res) {
    for (const sc of res.headers.getSetCookie?.() ?? []) {
      const [pair] = sc.split(';');
      const i = pair.indexOf('=');
      this.cookies.set(pair.slice(0, i).trim(), pair.slice(i + 1).trim());
    }
  }
  #cookieHeader() {
    return [...this.cookies].map(([k, v]) => `${k}=${v}`).join('; ');
  }

  // ---------- autenticação ----------
  async login() {
    const res = await fetch(`${this.baseUrl}/api/v1/security/login`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        username: this.username, password: this.password,
        provider: this.provider, refresh: true,
      }),
    });
    if (!res.ok) throw new SupersetError(res.status, await res.text());
    const data = await res.json();
    this.accessToken = data.access_token;
    this.refreshToken = data.refresh_token ?? null;
    this.csrfToken = null;
  }

  async #refresh() {
    if (this.apiKey) return false;
    if (this.refreshToken) {
      const res = await fetch(`${this.baseUrl}/api/v1/security/refresh`, {
        method: 'POST',
        headers: { Authorization: `Bearer ${this.refreshToken}` },
      });
      if (res.ok) {
        this.accessToken = (await res.json()).access_token;
        this.csrfToken = null;
        return true;
      }
    }
    await this.login();
    return true;
  }

  async #ensureCsrf() {
    if (!this.csrfToken) {
      const data = await this.request('GET', '/api/v1/security/csrf_token/');
      this.csrfToken = data.result;
    }
    return this.csrfToken;
  }

  // ---------- requisição genérica ----------
  async request(method, path, { params, json, raw = false, retry = true } = {}) {
    method = method.toUpperCase();
    const url = new URL(this.baseUrl + path);
    for (const [k, v] of Object.entries(params ?? {})) url.searchParams.set(k, v);

    const headers = { Authorization: `Bearer ${this.accessToken}`, Accept: 'application/json' };
    if (['POST', 'PUT', 'PATCH', 'DELETE'].includes(method)) {
      headers['X-CSRFToken'] = await this.#ensureCsrf();
      headers.Referer = this.baseUrl;
    }
    if (json !== undefined) headers['Content-Type'] = 'application/json';
    if (this.cookies.size) headers.Cookie = this.#cookieHeader();

    const res = await fetch(url, {
      method, headers, body: json !== undefined ? JSON.stringify(json) : undefined,
    });
    this.#storeCookies(res);

    if (res.status === 401 && retry && (await this.#refresh())) {
      return this.request(method, path, { params, json, raw, retry: false });
    }
    if (!res.ok) throw new SupersetError(res.status, await res.text());
    if (raw) return Buffer.from(await res.arrayBuffer());
    const text = await res.text();
    return text ? JSON.parse(text) : null;
  }

  // ---------- helpers ----------
  static q(obj) {
    return JSON.stringify(obj); // para Rison use o pacote "rison" (rison.encode(obj))
  }

  async *iterList(resource, { filters, pageSize = 100, ...extra } = {}) {
    for (let page = 0; ; page++) {
      const query = { page, page_size: pageSize, ...extra };
      if (filters) query.filters = filters;
      const data = await this.request('GET', `/api/v1/${resource}/`, {
        params: { q: SupersetClient.q(query) },
      });
      yield* data.result;
      if ((page + 1) * pageSize >= data.count) break;
    }
  }

  chartData(chartId) {
    return this.request('GET', `/api/v1/chart/${chartId}/data/`, { params: { format: 'json' } });
  }

  executeSql(databaseId, sql, { schema, limit = 1000 } = {}) {
    const json = { database_id: databaseId, sql, runAsync: false, queryLimit: limit };
    if (schema) json.schema = schema;
    return this.request('POST', '/api/v1/sqllab/execute/', { json });
  }

  async guestToken(embeddedUuid, rlsClause, username = 'convidado') {
    const json = {
      user: { username, first_name: 'Convidado', last_name: 'Embed' },
      resources: [{ type: 'dashboard', id: embeddedUuid }],
      rls: rlsClause ? [{ clause: rlsClause }] : [],
    };
    return (await this.request('POST', '/api/v1/security/guest_token/', { json })).token;
  }

  exportDashboards(ids) {
    return this.request('GET', '/api/v1/dashboard/export/', {
      params: { q: SupersetClient.q(ids) }, raw: true,
    });
  }
}

// ---------- demonstração ----------
if (import.meta.url === `file://${process.argv[1]}`) {
  const client = await SupersetClient.connect({
    baseUrl: process.env.SUPERSET_URL ?? 'http://localhost:8088',
    username: process.env.SUPERSET_USER ?? 'admin',
    password: process.env.SUPERSET_PASSWORD ?? 'admin',
    apiKey: process.env.SUPERSET_API_KEY || undefined,
  });

  console.log("== Dashboards com 'vendas' no título ==");
  for await (const d of client.iterList('dashboard', {
    filters: [{ col: 'dashboard_title', opr: 'ct', value: 'vendas' }], pageSize: 2,
  })) {
    console.log(`  #${d.id}: ${d.dashboard_title}`);
  }

  console.log('== Dados do gráfico 1 ==');
  console.log(' ', (await client.chartData(1)).result[0].data);

  console.log('== SQL Lab ==');
  console.log(' ', (await client.executeSql(1, 'SELECT 1 AS ok')).data);

  console.log('== Guest token ==');
  console.log(' ', await client.guestToken('00000000-0000-0000-0000-000000000000', 'cliente_id = 123'));
}
```

## Exemplos de uso

```js
import { SupersetClient, SupersetError } from './superset-client.mjs';
import { writeFile, readFile } from 'node:fs/promises';

const sc = await SupersetClient.connect({
  baseUrl: process.env.SUPERSET_URL,
  username: process.env.SUPERSET_USER,
  password: process.env.SUPERSET_PASSWORD,
});

// 1) Dashboards favoritos do usuário (filtro customizado do Superset)
for await (const d of sc.iterList('dashboard', {
  filters: [{ col: 'id', opr: 'dashboard_is_favorite', value: true }],
})) console.log(d.id, d.dashboard_title);

// 2) SQL Lab
const res = await sc.executeSql(1, 'SELECT uf, SUM(valor) total FROM vendas GROUP BY uf', { schema: 'public' });
console.table(res.data);

// 3) Atualizar um dataset (PUT)
await sc.request('PUT', '/api/v1/dataset/42', { json: { description: 'Vendas consolidadas' } });

// 4) Exportar dashboards
await writeFile('dashboards.zip', await sc.exportDashboards([1, 2, 3]));

// 5) Erros
try {
  await sc.request('GET', '/api/v1/chart/999999');
} catch (e) {
  if (e instanceof SupersetError) console.error(e.status, e.body);
}
```

### Endpoint de guest token em um backend Express (embedding)

```js
import express from 'express';
import { SupersetClient } from './superset-client.mjs';

const app = express();
const sc = await SupersetClient.connect({ baseUrl: process.env.SUPERSET_URL, apiKey: process.env.SUPERSET_API_KEY });

app.get('/api/superset/guest-token', async (req, res) => {
  // autentique o SEU usuário aqui e derive a regra de RLS dele
  const clienteId = Number(req.user?.clienteId ?? 0);
  const token = await sc.guestToken(process.env.EMBEDDED_UUID, `cliente_id = ${clienteId}`);
  res.json({ token });
});

app.listen(3000);
```

No frontend:

```js
import { embedDashboard } from '@superset-ui/embedded-sdk';

embedDashboard({
  id: 'UUID-DO-EMBEDDED',
  supersetDomain: 'https://superset.suaempresa.com.br',
  mountPoint: document.getElementById('dashboard'),
  fetchGuestToken: async () => (await (await fetch('/api/superset/guest-token')).json()).token,
  dashboardUiConfig: { hideTitle: true },
});
```

### Upload multipart (importação)

```js
const form = new FormData();
form.append('formData', new Blob([await readFile('dashboards.zip')]), 'dashboards.zip');
form.append('overwrite', 'true');
// use fetch diretamente com Authorization, X-CSRFToken, Referer e Cookie do cliente
```

### TypeScript

O arquivo é JavaScript puro; para TypeScript, renomeie para `.mts` e tipe os retornos (ex.: `request<T>()`), ou gere tipos a partir do OpenAPI com `npx openapi-typescript $SUPERSET_URL/api/v1/_openapi -o superset.d.ts`.

Referência completa: [../referencia/README.md](../referencia/README.md).
