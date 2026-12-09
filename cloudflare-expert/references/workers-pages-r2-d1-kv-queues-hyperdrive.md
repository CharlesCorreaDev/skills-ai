# Workers, Pages, R2, D1, KV, Queues & Hyperdrive

> **Autor:** Charles Corrêa | **Skill:** `cloudflare-expert` (`v0.0.1-beta.1`)

Guia da Developer Platform da Cloudflare usando **`wrangler` CLI** e bindings declarativos em [templates/wrangler.toml](../templates/wrangler.toml).

---

## 1. Limites da Developer Platform (Free vs. Workers Paid `$5/mês`)

| Serviço | Workers Free (`$0`) | Workers Paid (`$5/mês` base + uso) |
| :--- | :--- | :--- |
| **Workers** | 100.000 req/dia, 10 ms CPU/req | 10M req incluídas (`$0.30`/M extra), até 30s HTTP / 5m Cron CPU |
| **Cloudflare Pages** | Sites/banda ilimitados, 500 builds/mês | 5.000 builds/mês + concorrência maior |
| **R2 Object Storage** | 10 GB/mês, 1M Class A, 10M Class B, **`$0` egress** | `$0.015/GB-mês`, **`$0` egress** |
| **D1 (SQLite Edge)** | 5 GB, 5M reads/dia, 100k writes/dia | 25B reads + 50M writes incluídos |
| **Workers KV** | 1 GB, 100k reads/dia, 1k writes/dia | 10M reads + 1M writes incluídos |
| **Queues** | Não disponível no Free | Incluído no Workers Paid (`$0.40`/M operações) |
| **Hyperdrive** | Requer Workers Paid | Connection pooling PostgreSQL/MySQL na borda sem custo extra além do plano Paid |
| **Durable Objects** | Não disponível para produção no Free | Estado fortemente consistente + WebSockets hibernados |

---

## 2. Cloudflare Pages vs. Workers with Static Assets

> [!NOTE]
> A Cloudflare recomenda **Workers with Static Assets** (`assets = { directory = "./dist" }` no `wrangler.toml`) para novos projetos full-stack, mantendo **Cloudflare Pages** totalmente suportado para sites estáticos, Jamstack e deploys diretos via Git.

### Deploy Rápido com `wrangler`
```bash
# Instalar Wrangler localmente no projeto (recomendado) ou global
npm install -D wrangler

# Login OAuth interativo
npx wrangler login

# Dev local com bindings reais/emulados (D1, R2, KV)
npx wrangler dev

# Deploy Workers
npx wrangler deploy

# Deploy Pages
npx wrangler pages deploy ./dist --project-name=meu-site
```

---

## 3. Bindings Essenciais no `wrangler.toml`

### R2 (Compatível com S3, Zero Egress)
- Ideal para uploads, PDFs, imagens públicas, backups e artefatos estáticos.
- Configure **Public Access / Custom Domain** (`assets.seudominio.com`) para servir direto pela CDN sem passar por CPU de Worker.
- Use **Presigned URLs** (via SDK `@aws-sdk/client-s3` apontando para `https://<ACCOUNT_ID>.r2.cloudflarestorage.com`) para uploads diretos do browser sem sobrecarregar seu backend.

### D1 (SQLite Distribuído)
```bash
npx wrangler d1 create app-db
npx wrangler d1 migrations apply app-db --local
npx wrangler d1 migrations apply app-db --remote
```
- Sempre use **prepared statements** (`.bind(...)`) para evitar SQL Injection.
- Prefira consultas indexadas e paginadas (`LIMIT/OFFSET` ou keyset) para respeitar o limite de `rows read` no Free Tier.

### Workers KV (Leitura ultra-rápida, consistência eventual)
- Excelente para: **feature flags, redirects dinâmicos, cache de configurações, tokens públicos**.
- **Nunca** use KV como banco transacional ou contador com escrita concorrente alta (KV tem propagação eventual de ~60s entre regiões). Para consistência forte, use **D1** ou **Durable Objects**.

### Hyperdrive (PostgreSQL / MySQL existente)
- Mantém pool de conexões quente próximo ao seu banco (RDS, Supabase, Neon, VPS Postgres) evitando o custo de handshake TCP+TLS a cada invocação de Worker.

---

## 4. Segurança em Workers & Secrets

- **Nunca** coloque chaves de API ou tokens no `wrangler.toml` (`[vars]` é apenas para variáveis não sensíveis!).
- Armazene segredos com:
  ```bash
  npx wrangler secret put DATABASE_URL
  npx wrangler secret put WEBHOOK_SECRET
  ```
- Em ambiente local, use `.dev.vars` (adicionado ao `.gitignore`).
- Defina `compatibility_date` recente no `wrangler.toml` e `nodejs_compat` apenas quando precisar de APIs Node.js.
