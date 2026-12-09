# Supabase: PostgreSQL, Segurança (RLS), Observabilidade, SDKs & Ecossistema PHP

> **Autor:** Charles Corrêa | **Skill:** `sql-expert` (`v0.0.10-beta.1`)  
> **Fontes Oficiais:** [Supabase Docs](https://supabase.com/docs) · [Database Overview](https://supabase.com/docs/guides/database/overview) · [Security](https://supabase.com/docs/guides/security) · [Observability](https://supabase.com/docs/guides/observability) · [Open Source](https://supabase.com/open-source)

---

## 1. Arquitetura de Banco de Dados no Supabase

O coração do Supabase é um **PostgreSQL completo e dedicado** (com extensões como `pgvector`, `pg_cron`, `pg_stat_statements`, `pg_net`, `postgis`, `uuid-ossp`), combinado com:
- **PostgREST:** gera API REST automática sobre schemas expostos (`public` por padrão).
- **Supavisor (Connection Pooler):**
  - **Transaction Mode (porta `6543`):** ideal para **Serverless / Edge / PHP-FPM** com muitas conexões curtas (não suporta `PREPARE` de sessão ou `LISTEN/NOTIFY` persistente; em PHP PDO, configure `PDO::ATTR_EMULATE_PREPARES => true` se usar transaction pooler).
  - **Session Mode / Direct Connection (porta `5432`):** ideal para migrations (`supabase db push`), Prisma/Doctrine CLI e conexões persistentes IPv6/IPv4 via Supavisor Session.
- **Realtime:** CDC (*Logical Replication*) sobre PostgreSQL para Broadcast, Presence e Postgres Changes.

---

## 2. Segurança & Row Level Security (RLS) — Regras Invioláveis

> [!CAUTION]
> **Nunca exponha tabelas no schema `public` sem RLS habilitado!** Sem RLS, qualquer cliente com a `anon` key pública pode ler ou alterar registros via API REST (PostgREST).

1. **Habilite RLS em toda tabela exposta:**
   ```sql
   ALTER TABLE public.pedidos ENABLE ROW LEVEL SECURITY;

   CREATE POLICY "usuario_ve_proprios_pedidos"
   ON public.pedidos
   FOR SELECT
   TO authenticated
   USING ((SELECT auth.uid()) = user_id);
   ```
   *(Dica de performance: encapsular `auth.uid()` em `(SELECT auth.uid())` permite ao planejador PostgreSQL cachear o resultado por statement em vez de reavaliar por linha!)*
2. **Separação estrita de chaves:**
   - `anon` / `publishable` key: segura para frontend/browser quando **RLS está ativo**.
   - `service_role` / `secret` key: **ignora RLS** (`bypassrls`); use **exclusivamente no backend** (PHP, Python, Node SSR, Edge Functions) e nunca em código cliente.
3. **Database Security Advisors & Observability:**
   - Monitore **Security Advisor** (tabelas sem RLS, `SECURITY DEFINER` views sem `search_path` fixo, funções com `SET search_path = ''`).
   - Use **Observability** (`Query Performance` / `pg_stat_statements`, `Index Advisor`, logs de API, Auth, Postgres e Realtime).

---

## 3. Referência de SDKs, API, CLI, Server & Middleware

| Camada / Linguagem | Pacote / Ferramenta | Uso Recomendado |
| :--- | :--- | :--- |
| **JavaScript / TypeScript** | `@supabase/supabase-js` | Queries PostgREST, Auth, Storage, Realtime e RPC (`supabase.rpc(...)`) |
| **SSR & Middleware (Next.js / SvelteKit / Remix)** | `@supabase/ssr` | Gerenciamento seguro de sessão em **Cookies HTTP** (`createServerClient` + `updateSession` no Middleware) |
| **Python** | `supabase` (`supabase-py`) | Scripts, FastAPI/Django, ETL e automações backend |
| **REST & Management API** | PostgREST (`/rest/v1/`) + Management API (`/v1/`) | Integrações agnósticas via HTTP com `apikey` + `Authorization: Bearer <JWT>` |
| **CLI** | `supabase` (`npx supabase` / Homebrew / Scoop) | `supabase init`, `supabase start` (stack local Docker), `supabase db diff`, `supabase db push`, `supabase gen types typescript` |

---

## 4. Ecossistema PHP com Supabase

### Opção A — `rafaelwendel/phpsupabase` (Cliente PHP via REST/Auth API)
- **Repositório:** <https://github.com/rafaelwendel/phpsupabase> · **Artigo:** [phpsupabase (Rafael Wendel)](https://www.rafaelwendel.com/2021/12/phpsupabase-um-cliente-php-para-o-supabase/)
- Instalação via Composer:
  ```bash
  composer require rafaelwendel/phpsupabase
  ```
- Permite consumir autenticação (`GoTrue`), CRUD em tabelas (`PostgREST`), filtros, RPC e Storage diretamente por PHP usando a `API URL` e `API Key` (`anon` com JWT do usuário ou `service_role` no backend).

### Opção B — `GridPHP` Supabase Admin CRUD Builder
- **Referência:** <https://www.gridphp.com/php-supabase-admin-crud-builder/>
- Útil para gerar painéis administrativos CRUD em PHP conectados diretamente ao banco PostgreSQL do Supabase (com paginação, filtros, upload e exportação).

### Opção C — PHP PDO PostgreSQL Direto (Máxima Performance SQL)
Para queries complexas, transações ACID, `JOIN`s e relatórios em PHP sem depender de REST:
```php
$dsn = sprintf(
    'pgsql:host=%s;port=%d;dbname=%s;sslmode=require',
    getenv('SUPABASE_DB_HOST'), // aws-0-<region>.pooler.supabase.com
    6543,                        // Supavisor Transaction Pooler
    'postgres'
);
$pdo = new PDO($dsn, getenv('SUPABASE_DB_USER'), getenv('SUPABASE_DB_PASS'), [
    PDO::ATTR_ERRMODE            => PDO::ERRMODE_EXCEPTION,
    PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
    PDO::ATTR_EMULATE_PREPARES   => true, // Obrigatório em Transaction Mode (6543)
]);
```
