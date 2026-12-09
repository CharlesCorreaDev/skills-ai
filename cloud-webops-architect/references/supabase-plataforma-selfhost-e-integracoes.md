# Supabase: Plataforma, Self-Hosting, Segurança, Observabilidade & Integrações

> **Autor:** Charles Corrêa | **Skill:** `cloud-webops-architect` (`v0.0.5-beta.1`)  
> **Fontes Oficiais:** [Supabase Docs](https://supabase.com/docs) · [Platform](https://supabase.com/docs/guides/platform) · [Integrations](https://supabase.com/docs/guides/integrations) · [Library](https://supabase.com/library) · [Open Source](https://supabase.com/open-source)

---

## 1. Quando Usar Supabase Managed vs. Self-Hosted (Docker)

| Modelo | Onde Roda | Prós | Cuidados Operacionais |
| :--- | :--- | :--- | :--- |
| **Supabase Cloud (Free / Pro)** | Infraestrutura gerenciada AWS pela Supabase | Setup em 2 min, Free Tier (`500 MB` DB, Auth, Storage, Edge Functions), backups e upgrades automáticos | Projeto Free **pausa após ~7 dias sem atividade**; `service_role` nunca deve ir para o browser |
| **Supabase Self-Hosted (Open Source)** | Sua VPS / Cloud / Docker Compose (`supabase/supabase`) | **Zero vendor lock-in**, sem pausa por inatividade, dados 100% no Brasil (LGPD), integração direta com Nginx/Cloudflare Tunnel | Requer gerenciar backups PITR, upgrades do Postgres/Kong/GoTrue/Realtime e ≥ 4–8 GB RAM recomendados |

### Arquitetura Self-Hosted Blindada com `cloudflared` / Nginx
- Suba a stack oficial `docker/docker-compose.yml` do Supabase em rede interna Docker.
- Exponha **apenas o Kong API Gateway** (`:8000`) atrás de Nginx/Caddy ou **`cloudflared` Tunnel** (`api.seudominio.com` -> `http://kong:8000`).
- Proteja o **Supabase Studio** (`studio.seudominio.com`) com **Cloudflare Access** ou VPN (WireGuard/Tailscale) — nunca deixe o Studio aberto sem autenticação extra.

---

## 2. Plataforma, Integrações & Observabilidade

- **Platform & CLI (`supabase`):**
  - Desenvolvimento local idêntico à produção via `supabase start` (Docker).
  - Migrations declarativas (`supabase db diff`, `supabase db push`) integradas ao CI/CD (`git-master`).
  - **Branching:** ambientes isolados por branch de PR para testar alterações de schema antes do merge.
- **Integrations:** conectores oficiais para **Vercel**, **Cloudflare Workers** (via Supavisor `:6543` ou Hyperdrive), **GitHub Actions**, **Drizzle/Prisma**, **Terraform** (`supabase/supabase`), **Wrappers (FDW)** para Stripe, S3, BigQuery, ClickHouse e Airtable.
- **Security & Observability:**
  - **SSL/TLS obrigatório** na string de conexão (`sslmode=require` / `verify-full`), **Network Restrictions** (allowlist de IP quando usar conexão direta), **Vault** (segredos criptografados no Postgres) e **Security Advisor**.
  - **Observability:** painéis integrados de **Query Performance**, **Database Health** (CPU/RAM/IOPS/Connections), **Logs Explorer** (Postgres, Auth, Storage, Edge Functions, PostgREST) e **Log Drains** (Datadog, Grafana Loki, etc.).

---

## 3. SDKs Full-Stack & Ecossistema PHP

- **Frontend / Full-Stack JS:** `@supabase/supabase-js` + `@supabase/ssr` + **Middleware** (refresh automático de tokens JWT em cookies `HttpOnly` no Next.js/SvelteKit).
- **Backend Python:** `supabase` (`supabase-py`) para FastAPI/Django/workers.
- **Backend PHP:**
  - **`rafaelwendel/phpsupabase`** (<https://github.com/rafaelwendel/phpsupabase>) — cliente PHP para Auth, CRUD PostgREST, RPC e Storage.
  - **`GridPHP` Supabase Admin CRUD Builder** (<https://www.gridphp.com/php-supabase-admin-crud-builder/>) — geração rápida de painéis administrativos CRUD em PHP sobre o Postgres do Supabase.
  - **PHP PDO (`pgsql`) direto via Supavisor (`:6543`):** para sistemas PHP/Laravel/FlightPHP de alta performance (use `PDO::ATTR_EMULATE_PREPARES => true` em Transaction Mode).
- **Regras de SQL, RLS e Tuning:** delegue sempre para [`sql-expert`](../../sql-expert/SKILL.md) ([supabase-postgres-sdk-e-php.md](../../sql-expert/references/supabase-postgres-sdk-e-php.md)).
