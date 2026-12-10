# Changelog 📜⚡

All notable changes to the **Skills AI** repository will be documented in this file.  
*Todas as alterações notáveis no repositório **Skills AI** serão documentadas neste arquivo.*

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [1.64.1] - 2026-12-10

### Fixed
- **Regra Zero Janelas Novas & Execução Sequencial (#8, #9):** aplicada em todas as 34 skills (`SKILL.md`) para Windows, Linux e macOS, com `headless-shim` (`CREATE_NO_WINDOW = 0x08000000` no Windows) nos 73 scripts Python que usam `subprocess`.
- **`dexter-architect` (`v0.1.1-beta`):** `dexter_sync.py` agora injeta `NODE_OPTIONS` e `GOMAXPROCS` no `env` dos subprocessos em `cmd_install_companions` respeitando o teto de 35%.
- **`second-brain-plus`:** isolamento de `.env`/`.sync_state` por projeto, deduplicação no Notion e fallback de Python no Windows (#7).
- **CI/CD:** merge dos PRs `#2` e `#3` do Dependabot (`actions/setup-node` e `actions/checkout` para `v7`).

## [1.64.0] - 2026-12-10

### Added
- **Nova Skill `dexter-architect` (`v0.1.0-beta`):**
  - Orquestrador Mestre de Agentes e Subagentes de IA com personalidade metódica Dexter Morgan (calmo, objetivo, cirúrgico e sem rastros), 7 subagentes especializados em `agents/`, memória episódica atômica (`scripts/dexter_memory.py` + MCP) para sucessos e erros (causa-raiz + solução), instalador global (`scripts/dexter_sync.py`) para `CharlesCorreaDev/skills-ai` e companheiras, auto-update + auto-issue (`scripts/skill_maintenance.py`), Servidor MCP TypeScript (Code Mode) e teto dinâmico de 35% CPU & RAM.
- **Cross-pollination em `mcp-builder` e `code-mode-builder`:**
  - Adicionado o Portão #9 integrando o protocolo Dexter (*No-Trace* e registro de erros em memória episódica).

## [1.63.0] - 2026-12-10

### Added
- **Atualização de `sql-expert` (`v0.0.11-beta.1`):**
  - Adicionado guia legado completo de **Firebird 1.5–2.5** (`sql-expert/references/firebird-25-e-legado.md`) cobrindo `FIRST/SKIP`, `ROWS`, `GEN_ID`, `EXECUTE BLOCK`, `IN AUTONOMOUS TRANSACTION`, `MON$`/`RDB$`, ODS `11.2`, `Dialect 1` vs `Dialect 3` e armadilhas de migração para 3.0–5.0.

## [1.62.0] - 2026-12-10

### Added
- **Nova Skill `ssh-master` (`v0.1.0-beta`):**
  - Guia completo de OpenSSH (`ssh`, `sshd`, `ssh-keygen`, `ssh-agent`, `ssh-add`, `ssh-keyscan`, `scp`, `sftp`, `internal-sftp` Chroot), hardening, túneis (`-L/-R/-D`, `ProxyJump`), Cloudflare Zero Trust Tunnel (`cloudflared` + Coolify), 15+ provedores Cloud/VPS/Dedicados (OCI, Hostinger, AWS, GCP, Azure, Alibaba, DigitalOcean, Hetzner, OVHcloud, Linode, Vultr, Contabo, Magalu Cloud, IBM Cloud, Bare Metal IPMI/iDRAC/iLO), desenvolvimento de clientes SSH/SFTP em PHP, Python, Go e Rust, e Servidor MCP TypeScript (Code Mode + Gate Pattern estrito com 13 ferramentas).
- **Auto-atualização (`skill_maintenance.py`) em todas as skills:**
  - Propagação obrigatória em `skill-builder-plus`, `mcp-builder` e `code-mode-builder`, e implantação nas 31 skills que ainda não possuíam o script de checagem e atualização automática com confirmação do usuário.

### Security
- **Auditoria `/code-review` e Blindagem de Scripts/MCPs:**
  - `rcs-manager` (`v1.0.1` / atualização RBM v1 + `files` + `agentEvents` + `X-Goog-Signature` HMAC-SHA512 + correções nos 9 exemplos de linguagem).
  - `sms-legal` (`v1.2.1`): redação de token em erros/exceções e validação estrita de JSON-RPC e HTTPS.
  - `reverse-engineering-pro`, `git-master`, `mcp-builder`, `second-brain-plus`, `web-navigator-pro`, `cloudflare-expert`, `apache-superset-expert` e `skill-builder-plus`: prevenção contra vazamento de `.env`/chaves privadas, SSRF, path traversal, SAST bypass e injeção em configurações MCP.

## [1.61.0] - 2026-12-10

### Added
- **Nova Skill `bitwarden-manager` (`v1.0.0`):**
  - Suíte completa para Bitwarden Password Manager (`bw` CLI, Vault Management API `bw serve`), Public API (`/public/*` OAuth2) e Secrets Manager (`bws` CLI, `@bitwarden/sdk-napi`, Python SDK, GitHub Actions, GitLab CI/CD), com Servidor MCP TypeScript próprio (Code Mode + Gate Pattern: redação por padrão, confirmação explícita em escrita/exclusão e sanitização ANSI/C1).
- **Nova Skill `rcs-manager` (`v1.0.0`):**
  - Suíte completa para RCS Business Messaging (Google RBM API v1, Business Communications Management API, Jibe Cloud/Hub para operadoras, Partner Design Toolkit, custos *Non-Conversational* vs *Conversational 24h*, aparelhos Android/iOS 18+, blueprint de Painel Admin, Servidor MCP TypeScript com 14 ferramentas e exemplos revisados em 9 linguagens: PHP, Python, Go, Rust, Node.js, JS, cURL, C# e Delphi).
- **Atualização de `sms-legal` (`v1.2.0`):**
  - Adicionada base completa dos 67 DDDs oficiais da ANATEL (com UF e cidades atendidas), tabela de DDIs internacionais (ITU-T E.164) e validador CLI determinístico (`scripts/validate_phone.mjs`).
- **Atualização de `skill-builder-plus`, `mcp-builder` e `code-mode-builder`:**
  - Propagação automática da regra de teto de **35% de CPU & RAM** em toda nova skill, servidor MCP, scaffold e código gerado.

## [1.60.0] - 2026-12-09

### Added
- **Atualização de `skill-builder-plus` (`v1.6.0-beta`) e `mcp-builder` (`v0.7.0-beta`):**
  - Adicionados guias de publicação open-source para a comunidade (`skill-builder-plus/references/publicacao-opensource-skills-sh.md` e `mcp-builder/references/publicacao-opensource-mcp-e-skills.md`), baseados no guia oficial Vercel Agent Skills (`npx skills init/add/use/find/update`, `skills-lock.json`, indexação automática no `skills.sh`, além de publicação `npm`/`uvx`/GHCR/MCP Registry).

## [1.59.0] - 2026-12-09

### Added
- **Atualização de `master-of-foundryvtt` (`v0.27.0-beta`) e `master-of-gravewright` (`v0.9.0-beta`):**
  - Adicionados guias bilíngues (`PT-BR` e `EN`) com comparativo completo de **14 soluções de Tunnels, VPNs Mesh e LAN Virtual para RPGistas** (Tailscale, ZeroTier, Playit.gg, Cloudflare Tunnels, Radmin VPN, Hamachi, Lanemu P2P, SoftEther, NeoRouter, Freelan, NetOverNet, Wippien, além de avisos sobre ProtonVPN/PlanetVPN/GameRanger) e instruções específicas de rede/HTTPS/CSRF para **Foundry VTT** e **Gravewright VTT**.

## [1.58.0] - 2026-12-09

### Added
- **Atualização de `master-of-foundryvtt` (`v0.26.0-beta`) e `master-of-gravewright` (`v0.8.0-beta`):**
  - Adicionados tutoriais bilíngues (`PT-BR` e `EN`) integrados à `cloudflare-expert` para hospedar **Foundry VTT** e **Gravewright VTT** atrás da **Cloudflare Free (`$0/mês`)** via `cloudflared` Tunnel (subdomínio próprio gratuito ou Quick Tunnel `*.trycloudflare.com`, zero portas abertas, configurações `options.json` / Django `CSRF_TRUSTED_ORIGINS` + `SECURE_PROXY_SSL_HEADER`, WebSockets `wss://`, Cache Bypass, `Rocket Loader = OFF`, Cloudflare R2 e Access).

## [1.57.0] - 2026-12-09

### Added
- **Atualização das Skills `sql-expert` (`v0.0.10-beta.1`) e `cloud-webops-architect` (`v0.0.5-beta.1`) — Ecossistema Supabase:**
  - Adicionados os guias `sql-expert/references/supabase-postgres-sdk-e-php.md` e `cloud-webops-architect/references/supabase-plataforma-selfhost-e-integracoes.md` cobrindo Supabase Managed vs. Self-Hosted (Docker Open Source), PostgreSQL/PostgREST/Supavisor (`6543`/`5432`), RLS (`(SELECT auth.uid())`, `anon` vs. `service_role`), Security Advisor, Observability, Platform/Integrations/CLI, SDKs (`@supabase/supabase-js`, `@supabase/ssr` + Middleware, `supabase-py`) e ecossistema PHP (**`rafaelwendel/phpsupabase`**, **`GridPHP` Supabase Admin CRUD Builder** e PDO `pgsql`).

## [1.56.0] - 2026-12-09

### Added
- **Atualização da Skill `sql-expert` (`v0.0.9-beta.1`):**
  - Adicionado guia `references/cassandra-cql-e-aws-free-databases.md` cobrindo **Apache Cassandra (CQL)** (`NetworkTopologyStrategy`, `LOCAL_QUORUM`, modelagem Query-First com Partition Key + Clustering Columns + bucketing, SAI 5.0+, TTL, LWT e anti-patterns), **AWS Free Tier Databases** (`DynamoDB` Always Free, `RDS` 12 meses, `ElastiCache`, Free Trials e checklist anti-fatura) e **ferramentas/bancos online gratuitos** (Supabase, Neon, Cloudflare D1, Turso, TiDB Cloud, MongoDB Atlas M0, Upstash, OCI/GCP/Azure Always Free e playgrounds SQL).

## [1.55.0] - 2026-12-09

### Added
- **Atualização da Skill `cloudflare-expert` (`v0.0.3-beta.1`):**
  - Adicionado passo a passo em `references/guia-deploy-gratuito-site-sistema-e-jogo.md` para hospedar **sistemas privados com domínio personalizado e banco de dados** (painéis administrativos, financeiro, gestão de usuários) gratuitamente (`$0/mês`) com `cloudflared` Tunnel, Cloudflare Access (até 50 usuários), Cache Bypass, validação JWT `Cf-Access-Jwt-Assertion` e `cloudflared access tcp` para acesso seguro de DBA ao banco.

## [1.54.0] - 2026-12-09

### Added
- **Atualização da Skill `cloudflare-expert` (`v0.0.2-beta.1`):**
  - Adicionado guia prático `references/guia-deploy-gratuito-site-sistema-e-jogo.md` com matriz de decisão e passo a passo gratuito (`$0/mês`) para subir **sites**, **sistemas web/APIs** (100% serverless ou via `cloudflared` Tunnel) e **jogos** (HTML5/WebGL/Godot/Unity com `COOP`/`COEP` e R2 para assets `> 25 MiB`, turnos, WebSockets `wss://` e servidores dedicados TCP/UDP).

## [1.53.0] - 2026-12-09

### Added
- **`cloudflare-expert` (`v0.0.1-beta.1`)**: Nova skill especialista em **Cloudflare** (`developers.cloudflare.com`), com foco prioritário em maximizar o **Plano Gratuito (`$0/mês`)** sem cobranças inesperadas:
  - 10 subagentes especializados e 5 gates obrigatórios cobrindo DNS/DNSSEC, DDoS unmetered, SSL/TLS `Full (Strict)` + Origin CA (15 anos), 5 Custom WAF Rules + 1 Rate Limit Rule, Cache Rules, Zero Trust (`cloudflared` Tunnel ilimitado, Access até 50 usuários, WARP), Developer Platform (Workers 100k/dia, Pages ilimitado, R2 10 GB zero egress, D1 5 GB, KV 1 GB, Queues/Hyperdrive), Turnstile, Email Routing, Images/Stream e Terraform/API Tokens.
  - Utilitário `scripts/cf_doctor.py` para diagnóstico DNS/HTTP/TLS/Cloudflare Edge e templates `wrangler.toml` + `cloudflared-config.yml`.
- **Root Catalog (`README.md`)**: Registrada a skill `cloudflare-expert` (`0.0.1-beta.1`) nas tabelas EN e PT-BR.

## [1.52.0] - 2026-12-09

### Added
- **Atualização da Skill `cloud-webops-architect` (`v0.0.4-beta.1`):**
  - Adicionado guia completo de **DNS** (`references/dns-arquitetura-resolucao-registros-e-seguranca.md`: hierarquia Root/TLD/Autoritativo, resolução iterativa vs. recursiva, DoT/DoH, registros `A`/`AAAA`/`CNAME` Flattening/`MX`/`TXT`/`SOA`/`PTR`/`CAA`/`SRV`, redução de TTL em migrações, Anycast/GeoDNS/Split-Horizon, DNSSEC e `dig +trace`).

---

## [1.51.0] - 2026-12-09

### Added
- **Atualização da Skill `cloud-webops-architect` (`v0.0.3-beta.1`):**
  - Adicionado guia completo **Cloudflare** (`references/cloudflare-waf-tunnel-workers-r2.md`: SSL `Full (strict)`, Origin CA, WAF/Rate Limit, Cache Rules, Zero Trust Tunnel `cloudflared` + Access, Workers/Pages, R2 S3 sem egress, Hyperdrive, D1/KV/Queues) e template `templates/cloudflared-tunnel.yml`.

---

## [1.50.0] - 2026-12-09

### Added
- **Atualização da Skill `cloud-webops-architect` (`v0.0.2-beta.1`):**
  - Adicionado guia completo de **Servidores Web & Proxies** (`references/servidores-web-apache-litespeed-nginx-caddy-traefik.md`: Apache MPM `event`, LiteSpeed/OpenLiteSpeed + `LSCache` + HTTP/3, Nginx, Caddy, Traefik, HAProxy e FrankenPHP), template `templates/apache-event-phpfpm.conf` e detecção `"web_servers"` em `scripts/infra_audit.py`.

---

## [1.49.0] - 2026-12-09

### Added
- **New Beta Skill (`cloud-webops-architect` v0.0.1-beta.1):** Unified Full-Stack WebDev Orchestrator, Multi-Cloud Administrator, and Linux Server & Cloud Network Optimization suite authored by **Charles Corrêa**, featuring:
  - 10 functional subagents and 5 mandatory gates connecting 17 ecosystem skills (`docker-master`, `kubernetes-master`, `sql-expert`, `php-dev-expert`, `python-dev-expert`, `bootstrap-ux-ui-plus`, `git-master`, `mcp-builder`, `code-mode-builder`, `web-navigator-pro`, `website-for-*`, `docs-for-*`, `humanizer-plus`, `reverse-engineering-pro`, `skill-builder-plus`).
  - 6 modular guides covering WebDev full-stack pipeline, Multi-Cloud & IaC (Terraform/OpenTofu/Ansible/FinOps), Linux kernel/web tuning (`sysctl` BBR, PHP-FPM, Nginx), Cloud Networking/Cloudflare WAF/Tunnel/WireGuard/Tailscale/TLS, SRE observability & DR.
  - Deterministic Python CLI tools (`scripts/infra_audit.py`, `scripts/net_tls_probe.py`) and production templates (`templates/sysctl-web-tuning.conf`, `templates/nginx-hardened-proxy.conf`).

---

## [1.48.0] - 2026-12-09

### Added
- **New Beta Skill (`kubernetes-master` v0.0.1-beta.1):** Multi-Cloud & Local Kubernetes Specialist authored by **Charles Corrêa**, featuring:
  - 9 functional subagents and 5 mandatory safety/architecture gates (Day-0 vs Day-1, Context Pinning, Read-Only MCP First, Hardening YAML and Zero Secrets).
  - 7 modular guides covering Kubernetes Core, GKE (Autopilot, Dataplane V2, Fleet Management, Config Sync, Policy Controller, Multi-Cloud AWS), Azure AKS, AWS EKS/EKS Distro, Oracle OKE, Red Hat OpenShift 4.20, DigitalOcean DOKS, Akamai LKE, Magalu Cloud MKS, Hostinger K3s/Kind, eBPF/Gateway API, StatefulSets/Operators, FinOps, and curated Kubernetes MCP Servers + Code Mode integration.
  - Deterministic Python CLI tools (`scripts/k8s_doctor.py`, `scripts/k8s_manifest_auditor.py`) and hardened templates (`templates/deployment-hardened.yaml`, `templates/mcp-kubernetes-config.json`).

---

## [1.47.0] - 2026-12-09

### Added / Updated
- **Atualização da Skill `docker-master` (`v0.7.0-beta`):** Adicionado suporte a **Magalu Cloud (MKS — Managed Kubernetes Service, `mgc` CLI, Container Registry, Block/Object Storage)** e boas práticas para **bancos SQL no Kubernetes** (`StatefulSet`, PVCs `Retain`, Operators) em [`docker-master/docs/kubernetes/kubernetes-local-and-cloud-guide.md`](docker-master/docs/kubernetes/kubernetes-local-and-cloud-guide.md).
- **Atualização da Skill `sql-expert` (`v0.0.8-beta.1`):** Adicionado guia de **Magalu Cloud DBaaS (MySQL/PostgreSQL, Object Storage S3, VPC/Turia IAM, `mgc dbaas`) & Bancos SQL no Kubernetes** ([`sql-expert/references/magalu-cloud-dbaas-e-kubernetes-sql.md`](sql-expert/references/magalu-cloud-dbaas-e-kubernetes-sql.md)).

---

## [1.46.0] - 2026-12-09

### Added
- **Atualização da Skill `sql-expert` (`v0.0.7-beta.1`):**
  - Adicionado guia de **LGPD (Brasil), Privacidade Mundial (GDPR/CCPA) & Prevenção de Vazamentos ("O Que NÃO Fazer")** (`sql-expert/references/privacidade-lgpd-global-e-prevencao-vazamentos.md`).
  - Adicionado guia de **Arquitetura de Banco, Backups (3-2-1/PITR), Events/Jobs, Migrations, Triggers & Replicação/HA** (`sql-expert/references/arquitetura-automacao-backups-triggers-replicacao.md`).

---

## [1.45.0] - 2026-12-09

### Added
- **Atualização da Skill `sql-expert` (`v0.0.6-beta.1`):**
  - Adicionado **Subagente 9 — Especialista em Segurança & Compliance SQL** e guia dedicado [`sql-expert/references/seguranca-e-compliance-sql.md`](sql-expert/references/seguranca-e-compliance-sql.md) (SQL Injection, menor privilégio `ROLE`s, RLS multi-tenant, TLS `verify-full`, mascaramento LGPD e auditoria).

---

## [1.44.0] - 2026-12-09

### Added
- **Atualização da Skill `sql-expert` (`v0.0.5-beta.1`):**
  - Adicionado **Subagente 8 — Especialista em Otimização, Tuning & Escalabilidade** e guia dedicado [`sql-expert/references/otimizacao-e-escalabilidade.md`](sql-expert/references/otimizacao-e-escalabilidade.md) (planos de execução multi-SGBD, `PgBouncer`/`ProxySQL`, particionamento declarativo, *read replicas*, *sharding*, contenção/deadlocks/HOT updates e proteção contra *cache stampede*).

---

## [1.64.1] - 2026-12-10

### Fixed
- **Regra Zero Janelas Novas & Execução Sequencial (#8, #9):** aplicada em todas as 34 skills (`SKILL.md`) para Windows, Linux e macOS, com `headless-shim` (`CREATE_NO_WINDOW = 0x08000000` no Windows) nos 73 scripts Python que usam `subprocess`.
- **`dexter-architect` (`v0.1.1-beta`):** `dexter_sync.py` agora injeta `NODE_OPTIONS` e `GOMAXPROCS` no `env` dos subprocessos em `cmd_install_companions` respeitando o teto de 35%.
- **`second-brain-plus`:** isolamento de `.env`/`.sync_state` por projeto, deduplicação no Notion e fallback de Python no Windows (#7).
- **CI/CD:** merge dos PRs `#2` e `#3` do Dependabot (`actions/setup-node` e `actions/checkout` para `v7`).

## [1.64.0] - 2026-12-10

### Added
- **Nova Skill `dexter-architect` (`v0.1.0-beta`):**
  - Orquestrador Mestre de Agentes e Subagentes de IA com personalidade metódica Dexter Morgan (calmo, objetivo, cirúrgico e sem rastros), 7 subagentes especializados em `agents/`, memória episódica atômica (`scripts/dexter_memory.py` + MCP) para sucessos e erros (causa-raiz + solução), instalador global (`scripts/dexter_sync.py`) para `CharlesCorreaDev/skills-ai` e companheiras, auto-update + auto-issue (`scripts/skill_maintenance.py`), Servidor MCP TypeScript (Code Mode) e teto dinâmico de 35% CPU & RAM.
- **Cross-pollination em `mcp-builder` e `code-mode-builder`:**
  - Adicionado o Portão #9 integrando o protocolo Dexter (*No-Trace* e registro de erros em memória episódica).

## [1.63.0] - 2026-12-10

### Added
- **Atualização de `sql-expert` (`v0.0.11-beta.1`):**
  - Adicionado guia legado completo de **Firebird 1.5–2.5** (`sql-expert/references/firebird-25-e-legado.md`) cobrindo `FIRST/SKIP`, `ROWS`, `GEN_ID`, `EXECUTE BLOCK`, `IN AUTONOMOUS TRANSACTION`, `MON$`/`RDB$`, ODS `11.2`, `Dialect 1` vs `Dialect 3` e armadilhas de migração para 3.0–5.0.

## [1.62.0] - 2026-12-10

### Added
- **Nova Skill `ssh-master` (`v0.1.0-beta`):**
  - Guia completo de OpenSSH (`ssh`, `sshd`, `ssh-keygen`, `ssh-agent`, `ssh-add`, `ssh-keyscan`, `scp`, `sftp`, `internal-sftp` Chroot), hardening, túneis (`-L/-R/-D`, `ProxyJump`), Cloudflare Zero Trust Tunnel (`cloudflared` + Coolify), 15+ provedores Cloud/VPS/Dedicados (OCI, Hostinger, AWS, GCP, Azure, Alibaba, DigitalOcean, Hetzner, OVHcloud, Linode, Vultr, Contabo, Magalu Cloud, IBM Cloud, Bare Metal IPMI/iDRAC/iLO), desenvolvimento de clientes SSH/SFTP em PHP, Python, Go e Rust, e Servidor MCP TypeScript (Code Mode + Gate Pattern estrito com 13 ferramentas).
- **Auto-atualização (`skill_maintenance.py`) em todas as skills:**
  - Propagação obrigatória em `skill-builder-plus`, `mcp-builder` e `code-mode-builder`, e implantação nas 31 skills que ainda não possuíam o script de checagem e atualização automática com confirmação do usuário.

### Security
- **Auditoria `/code-review` e Blindagem de Scripts/MCPs:**
  - `rcs-manager` (`v1.0.1` / atualização RBM v1 + `files` + `agentEvents` + `X-Goog-Signature` HMAC-SHA512 + correções nos 9 exemplos de linguagem).
  - `sms-legal` (`v1.2.1`): redação de token em erros/exceções e validação estrita de JSON-RPC e HTTPS.
  - `reverse-engineering-pro`, `git-master`, `mcp-builder`, `second-brain-plus`, `web-navigator-pro`, `cloudflare-expert`, `apache-superset-expert` e `skill-builder-plus`: prevenção contra vazamento de `.env`/chaves privadas, SSRF, path traversal, SAST bypass e injeção em configurações MCP.

## [1.61.0] - 2026-12-10

### Added
- **Nova Skill `bitwarden-manager` (`v1.0.0`):**
  - Suíte completa para Bitwarden Password Manager (`bw` CLI, Vault Management API `bw serve`), Public API (`/public/*` OAuth2) e Secrets Manager (`bws` CLI, `@bitwarden/sdk-napi`, Python SDK, GitHub Actions, GitLab CI/CD), com Servidor MCP TypeScript próprio (Code Mode + Gate Pattern: redação por padrão, confirmação explícita em escrita/exclusão e sanitização ANSI/C1).
- **Nova Skill `rcs-manager` (`v1.0.0`):**
  - Suíte completa para RCS Business Messaging (Google RBM API v1, Business Communications Management API, Jibe Cloud/Hub para operadoras, Partner Design Toolkit, custos *Non-Conversational* vs *Conversational 24h*, aparelhos Android/iOS 18+, blueprint de Painel Admin, Servidor MCP TypeScript com 14 ferramentas e exemplos revisados em 9 linguagens: PHP, Python, Go, Rust, Node.js, JS, cURL, C# e Delphi).
- **Atualização de `sms-legal` (`v1.2.0`):**
  - Adicionada base completa dos 67 DDDs oficiais da ANATEL (com UF e cidades atendidas), tabela de DDIs internacionais (ITU-T E.164) e validador CLI determinístico (`scripts/validate_phone.mjs`).
- **Atualização de `skill-builder-plus`, `mcp-builder` e `code-mode-builder`:**
  - Propagação automática da regra de teto de **35% de CPU & RAM** em toda nova skill, servidor MCP, scaffold e código gerado.

## [1.60.0] - 2026-12-09

### Added
- **Atualização de `skill-builder-plus` (`v1.6.0-beta`) e `mcp-builder` (`v0.7.0-beta`):**
  - Adicionados guias de publicação open-source para a comunidade (`skill-builder-plus/references/publicacao-opensource-skills-sh.md` e `mcp-builder/references/publicacao-opensource-mcp-e-skills.md`), baseados no guia oficial Vercel Agent Skills (`npx skills init/add/use/find/update`, `skills-lock.json`, indexação automática no `skills.sh`, além de publicação `npm`/`uvx`/GHCR/MCP Registry).

## [1.59.0] - 2026-12-09

### Added
- **Atualização de `master-of-foundryvtt` (`v0.27.0-beta`) e `master-of-gravewright` (`v0.9.0-beta`):**
  - Adicionados guias bilíngues (`PT-BR` e `EN`) com comparativo completo de **14 soluções de Tunnels, VPNs Mesh e LAN Virtual para RPGistas** (Tailscale, ZeroTier, Playit.gg, Cloudflare Tunnels, Radmin VPN, Hamachi, Lanemu P2P, SoftEther, NeoRouter, Freelan, NetOverNet, Wippien, além de avisos sobre ProtonVPN/PlanetVPN/GameRanger) e instruções específicas de rede/HTTPS/CSRF para **Foundry VTT** e **Gravewright VTT**.

## [1.58.0] - 2026-12-09

### Added
- **Atualização de `master-of-foundryvtt` (`v0.26.0-beta`) e `master-of-gravewright` (`v0.8.0-beta`):**
  - Adicionados tutoriais bilíngues (`PT-BR` e `EN`) integrados à `cloudflare-expert` para hospedar **Foundry VTT** e **Gravewright VTT** atrás da **Cloudflare Free (`$0/mês`)** via `cloudflared` Tunnel (subdomínio próprio gratuito ou Quick Tunnel `*.trycloudflare.com`, zero portas abertas, configurações `options.json` / Django `CSRF_TRUSTED_ORIGINS` + `SECURE_PROXY_SSL_HEADER`, WebSockets `wss://`, Cache Bypass, `Rocket Loader = OFF`, Cloudflare R2 e Access).

## [1.57.0] - 2026-12-09

### Added
- **Atualização das Skills `sql-expert` (`v0.0.10-beta.1`) e `cloud-webops-architect` (`v0.0.5-beta.1`) — Ecossistema Supabase:**
  - Adicionados os guias `sql-expert/references/supabase-postgres-sdk-e-php.md` e `cloud-webops-architect/references/supabase-plataforma-selfhost-e-integracoes.md` cobrindo Supabase Managed vs. Self-Hosted (Docker Open Source), PostgreSQL/PostgREST/Supavisor (`6543`/`5432`), RLS (`(SELECT auth.uid())`, `anon` vs. `service_role`), Security Advisor, Observability, Platform/Integrations/CLI, SDKs (`@supabase/supabase-js`, `@supabase/ssr` + Middleware, `supabase-py`) e ecossistema PHP (**`rafaelwendel/phpsupabase`**, **`GridPHP` Supabase Admin CRUD Builder** e PDO `pgsql`).

## [1.56.0] - 2026-12-09

### Added
- **Atualização da Skill `sql-expert` (`v0.0.9-beta.1`):**
  - Adicionado guia `references/cassandra-cql-e-aws-free-databases.md` cobrindo **Apache Cassandra (CQL)** (`NetworkTopologyStrategy`, `LOCAL_QUORUM`, modelagem Query-First com Partition Key + Clustering Columns + bucketing, SAI 5.0+, TTL, LWT e anti-patterns), **AWS Free Tier Databases** (`DynamoDB` Always Free, `RDS` 12 meses, `ElastiCache`, Free Trials e checklist anti-fatura) e **ferramentas/bancos online gratuitos** (Supabase, Neon, Cloudflare D1, Turso, TiDB Cloud, MongoDB Atlas M0, Upstash, OCI/GCP/Azure Always Free e playgrounds SQL).

## [1.55.0] - 2026-12-09

### Added
- **Atualização da Skill `cloudflare-expert` (`v0.0.3-beta.1`):**
  - Adicionado passo a passo em `references/guia-deploy-gratuito-site-sistema-e-jogo.md` para hospedar **sistemas privados com domínio personalizado e banco de dados** (painéis administrativos, financeiro, gestão de usuários) gratuitamente (`$0/mês`) com `cloudflared` Tunnel, Cloudflare Access (até 50 usuários), Cache Bypass, validação JWT `Cf-Access-Jwt-Assertion` e `cloudflared access tcp` para acesso seguro de DBA ao banco.

## [1.54.0] - 2026-12-09

### Added
- **Atualização da Skill `cloudflare-expert` (`v0.0.2-beta.1`):**
  - Adicionado guia prático `references/guia-deploy-gratuito-site-sistema-e-jogo.md` com matriz de decisão e passo a passo gratuito (`$0/mês`) para subir **sites**, **sistemas web/APIs** (100% serverless ou via `cloudflared` Tunnel) e **jogos** (HTML5/WebGL/Godot/Unity com `COOP`/`COEP` e R2 para assets `> 25 MiB`, turnos, WebSockets `wss://` e servidores dedicados TCP/UDP).

## [1.53.0] - 2026-12-09

### Added
- **`cloudflare-expert` (`v0.0.1-beta.1`)**: Nova skill especialista em **Cloudflare** (`developers.cloudflare.com`), com foco prioritário em maximizar o **Plano Gratuito (`$0/mês`)** sem cobranças inesperadas:
  - 10 subagentes especializados e 5 gates obrigatórios cobrindo DNS/DNSSEC, DDoS unmetered, SSL/TLS `Full (Strict)` + Origin CA (15 anos), 5 Custom WAF Rules + 1 Rate Limit Rule, Cache Rules, Zero Trust (`cloudflared` Tunnel ilimitado, Access até 50 usuários, WARP), Developer Platform (Workers 100k/dia, Pages ilimitado, R2 10 GB zero egress, D1 5 GB, KV 1 GB, Queues/Hyperdrive), Turnstile, Email Routing, Images/Stream e Terraform/API Tokens.
  - Utilitário `scripts/cf_doctor.py` para diagnóstico DNS/HTTP/TLS/Cloudflare Edge e templates `wrangler.toml` + `cloudflared-config.yml`.
- **Root Catalog (`README.md`)**: Registrada a skill `cloudflare-expert` (`0.0.1-beta.1`) nas tabelas EN e PT-BR.

## [1.52.0] - 2026-12-09

### Added
- **Atualização da Skill `cloud-webops-architect` (`v0.0.4-beta.1`):**
  - Adicionado guia completo de **DNS** (`references/dns-arquitetura-resolucao-registros-e-seguranca.md`: hierarquia Root/TLD/Autoritativo, resolução iterativa vs. recursiva, DoT/DoH, registros `A`/`AAAA`/`CNAME` Flattening/`MX`/`TXT`/`SOA`/`PTR`/`CAA`/`SRV`, redução de TTL em migrações, Anycast/GeoDNS/Split-Horizon, DNSSEC e `dig +trace`).

---

## [1.51.0] - 2026-12-09

### Added
- **Atualização da Skill `cloud-webops-architect` (`v0.0.3-beta.1`):**
  - Adicionado guia completo **Cloudflare** (`references/cloudflare-waf-tunnel-workers-r2.md`: SSL `Full (strict)`, Origin CA, WAF/Rate Limit, Cache Rules, Zero Trust Tunnel `cloudflared` + Access, Workers/Pages, R2 S3 sem egress, Hyperdrive, D1/KV/Queues) e template `templates/cloudflared-tunnel.yml`.

---

## [1.50.0] - 2026-12-09

### Added
- **Atualização da Skill `cloud-webops-architect` (`v0.0.2-beta.1`):**
  - Adicionado guia completo de **Servidores Web & Proxies** (`references/servidores-web-apache-litespeed-nginx-caddy-traefik.md`: Apache MPM `event`, LiteSpeed/OpenLiteSpeed + `LSCache` + HTTP/3, Nginx, Caddy, Traefik, HAProxy e FrankenPHP), template `templates/apache-event-phpfpm.conf` e detecção `"web_servers"` em `scripts/infra_audit.py`.

---

## [1.49.0] - 2026-12-09

### Added
- **New Beta Skill (`cloud-webops-architect` v0.0.1-beta.1):** Unified Full-Stack WebDev Orchestrator, Multi-Cloud Administrator, and Linux Server & Cloud Network Optimization suite authored by **Charles Corrêa**, featuring:
  - 10 functional subagents and 5 mandatory gates connecting 17 ecosystem skills (`docker-master`, `kubernetes-master`, `sql-expert`, `php-dev-expert`, `python-dev-expert`, `bootstrap-ux-ui-plus`, `git-master`, `mcp-builder`, `code-mode-builder`, `web-navigator-pro`, `website-for-*`, `docs-for-*`, `humanizer-plus`, `reverse-engineering-pro`, `skill-builder-plus`).
  - 6 modular guides covering WebDev full-stack pipeline, Multi-Cloud & IaC (Terraform/OpenTofu/Ansible/FinOps), Linux kernel/web tuning (`sysctl` BBR, PHP-FPM, Nginx), Cloud Networking/Cloudflare WAF/Tunnel/WireGuard/Tailscale/TLS, SRE observability & DR.
  - Deterministic Python CLI tools (`scripts/infra_audit.py`, `scripts/net_tls_probe.py`) and production templates (`templates/sysctl-web-tuning.conf`, `templates/nginx-hardened-proxy.conf`).

---

## [1.48.0] - 2026-12-09

### Added
- **New Beta Skill (`kubernetes-master` v0.0.1-beta.1):** Multi-Cloud & Local Kubernetes Specialist authored by **Charles Corrêa**, featuring:
  - 9 functional subagents and 5 mandatory safety/architecture gates (Day-0 vs Day-1, Context Pinning, Read-Only MCP First, Hardening YAML and Zero Secrets).
  - 7 modular guides covering Kubernetes Core, GKE (Autopilot, Dataplane V2, Fleet Management, Config Sync, Policy Controller, Multi-Cloud AWS), Azure AKS, AWS EKS/EKS Distro, Oracle OKE, Red Hat OpenShift 4.20, DigitalOcean DOKS, Akamai LKE, Magalu Cloud MKS, Hostinger K3s/Kind, eBPF/Gateway API, StatefulSets/Operators, FinOps, and curated Kubernetes MCP Servers + Code Mode integration.
  - Deterministic Python CLI tools (`scripts/k8s_doctor.py`, `scripts/k8s_manifest_auditor.py`) and hardened templates (`templates/deployment-hardened.yaml`, `templates/mcp-kubernetes-config.json`).

---

## [1.47.0] - 2026-12-09

### Added / Updated
- **Atualização da Skill `docker-master` (`v0.7.0-beta`):** Adicionado suporte a **Magalu Cloud (MKS — Managed Kubernetes Service, `mgc` CLI, Container Registry, Block/Object Storage)** e boas práticas para **bancos SQL no Kubernetes** (`StatefulSet`, PVCs `Retain`, Operators) em [`docker-master/docs/kubernetes/kubernetes-local-and-cloud-guide.md`](docker-master/docs/kubernetes/kubernetes-local-and-cloud-guide.md).
- **Atualização da Skill `sql-expert` (`v0.0.8-beta.1`):** Adicionado guia de **Magalu Cloud DBaaS (MySQL/PostgreSQL, Object Storage S3, VPC/Turia IAM, `mgc dbaas`) & Bancos SQL no Kubernetes** ([`sql-expert/references/magalu-cloud-dbaas-e-kubernetes-sql.md`](sql-expert/references/magalu-cloud-dbaas-e-kubernetes-sql.md)).

---

## [1.46.0] - 2026-12-09

### Added
- **Atualização da Skill `sql-expert` (`v0.0.7-beta.1`):**
  - Adicionado guia de **LGPD (Brasil), Privacidade Mundial (GDPR/CCPA) & Prevenção de Vazamentos ("O Que NÃO Fazer")** (`sql-expert/references/privacidade-lgpd-global-e-prevencao-vazamentos.md`).
  - Adicionado guia de **Arquitetura de Banco, Backups (3-2-1/PITR), Events/Jobs, Migrations, Triggers & Replicação/HA** (`sql-expert/references/arquitetura-automacao-backups-triggers-replicacao.md`).

---

## [1.45.0] - 2026-12-09

### Added
- **Atualização da Skill `sql-expert` (`v0.0.6-beta.1`):**
  - Adicionado **Subagente 9 — Especialista em Segurança & Compliance SQL** e guia dedicado [`sql-expert/references/seguranca-e-compliance-sql.md`](sql-expert/references/seguranca-e-compliance-sql.md) (SQL Injection, menor privilégio `ROLE`s, RLS multi-tenant, TLS `verify-full`, mascaramento LGPD e auditoria).

---

## [1.44.0] - 2026-12-09

### Added
- **Atualização da Skill `sql-expert` (`v0.0.5-beta.1`):**
  - Adicionado **Subagente 8 — Especialista em Otimização, Tuning & Escalabilidade** e guia dedicado [`sql-expert/references/otimizacao-e-escalabilidade.md`](sql-expert/references/otimizacao-e-escalabilidade.md) (planos de execução multi-SGBD, `PgBouncer`/`ProxySQL`, particionamento declarativo, *read replicas*, *sharding*, contenção/deadlocks/HOT updates e proteção contra *cache stampede*).

---

## [1.43.0] - 2026-12-09

### Added
- **Atualização da Skill `sql-expert` (`v0.0.4-beta.1`):**
  - Adicionado guia de **Drivers de Banco, Conexões Seguras & DTOs** (`sql-expert/references/drivers-conectores-e-dto.md`: PHP PDO, Python PEP 0249, Go `database/sql`, .NET ADO.NET, Java & Apps Script JDBC, Ruby on Rails Active Record e DTOs imutáveis).

---

## [1.42.0] - 2026-12-09

### Added
- **Atualização da Skill `sql-expert` (`v0.0.3-beta.1`):**
  - Adicionado guia de **Operações DBA, Auditoria Estruturada, Migrações Zero-Downtime & Teradata** (`sql-expert/references/dba-operacoes-e-migracoes-zero-downtime.md`).
  - Adicionado guia de **Servidores MCP de Banco de Dados, Analytics Tracking & Data Reports** (`sql-expert/references/mcps-db-agentes-e-analytics-reports.md`: padrões Read-Only/AST/Tier-Gated, catálogo DBA MCPs, eventos de analytics, storytelling de relatórios executivos e QA multi-agente).

---

## [1.41.0] - 2026-12-09

### Added
- **Atualização da Skill `sql-expert` (`v0.0.2-beta.1`):**
  - Adicionado guia de **Ferramentas de BI & Camada Semântica** (`sql-expert/references/bi-e-camada-semantica.md`: Apache Superset, Metabase, Power BI, Looker/Looker Studio, Grafana, Redash, Tableau, dbt e modelagem Star Schema).
  - Adicionado guia de **Bibliotecas de Dados & ETL** (`sql-expert/references/bibliotecas-dados-e-flow-php.md`: Flow PHP `flow-php/flow` com adaptadores PostgreSQL/Doctrine/Parquet, DuckDB, Polars, SQLGlot, OpenSpout e Drizzle/Kysely).

---

## [1.40.0] - 2026-12-09

### Added / Updated
- **New Beta Skill (`sql-expert` v0.0.1-beta.1):** Database-agnostic Universal SQL Specialist authored by **Charles Corrêa**, covering ANSI SQL, Firebird 3.0–5.0 (+ Firebird → PostgreSQL migration pitfalls), PostgreSQL 15–19, MySQL, MariaDB, SQL Server 15–17/Azure SQL, Oracle 19c+, SQLite 3.47+, IBM DB2, Altibase, ClickHouse, Google BigQuery, Apache Spark SQL, Apache Doris, Apache Drill, Apache Calcite/Avatica, SQL ↔ MongoDB/Redis equivalents, 9 modular reference guides, safe SQL templates, and deterministic Python CLI scripts (`scripts/sql_linter.py`, `scripts/sql_translator.py`).
- **Atualização da Skill `escritor-pro` (`v1.5.1`):** Adicionada a skill companheira `escrita-em-linguagem-simples-pt-br` (`anatelgovbr/ai-skills`) às dependências oficiais.

---

## [1.39.0] - 2026-12-01

### Added / Changed
- **Atualização da Skill `docker-master` (`v0.6.0-beta`):**
  - Novo guia dedicado [`docker-master/docs/kiri/kiri-forge.md`](docker-master/docs/kiri/kiri-forge.md) documentando o **Kiri Forge (`kfg` v0.1.3)** em contraste claro com o **Kiri (`kiri` v0.3.0)** (runtime vs. motor de build sem daemon em Rust, cache granular por arquivo + *layer splicing*, parser selado, estágios paralelos, benchmarks reais vs. BuildKit, uso standalone, `kfg worker`, crate `kiri_forge` e `libracoder/kiri-forge-action@v1`).
  - Atualização completa de [`docker-master/docs/kiri/README.md`](docker-master/docs/kiri/README.md), `commands-and-api-integration.md`, `runtimes-and-alternatives.md`, `docs/building-and-publishing-images.md`, `cheatsheet.md` e `glossary.md` contra `runkiri.com` (`v0.3.0`, 30/11/2026): daemon único Rust via `clone3`, DNS `.kiri.localhost`, `Kiri Share` (`runkiri.cloud`), `kiri-lite` no Linux, `.msi` no Windows/WSL 2, breaking changes e correções de segurança da v0.3.0.
  - Evolução de `docker-master/scripts/check_env.py` para detectar `kfg` (`kiri_forge_cli`) e versões `kiri`/`kfg`.

---

## [1.38.0] - 2026-12-01

### Added
- **New Beta Skill (`web-navigator-pro` v0.1.0-beta):** Resilient multi-layer fallback browser automation, form filling, scraping, and authenticated session orchestration suite authored by **Charles Corrêa**, featuring:
  - Cross-platform automatic installer (**Windows, macOS, and Linux**) via `scripts/install.py`, `install.ps1`, `install.cmd`, `install.sh`, `install.command`, and `install.md` to provision browser CLIs/programs (`agent-browser`, `@playwright/cli`, `firecrawl-cli`, `crawl4ai`, `playwright` + Chromium), local/global/upstream skills, and safe backup-merged MCP server configurations (`@playwright/mcp`, `chrome-devtools-mcp`, `browsermcp`, optional `stagehand`).
  - Pre-task `grill-me` interview gate (`https://www.aihero.dev/skills-grill-me`) and strict Human-in-the-Loop Pause & Resume checkpoint (`BLOCKED_HUMAN_REQUIRED`, exit code `42`) with zero automated anti-bot/CAPTCHA bypass.
  - Deterministic Python CLI scripts (`scripts/check_engines.py`, `scripts/cascade_runner.py`), production templates (`templates/mcp-browsers-config.json`, `templates/docker-compose.browsers.yml`), and 7 modular reference guides.
  - Bidirectional ecosystem integration with `website-for-markdown`, `website-for-skill`, `docs-for-markdown`, `docs-for-skill`, `humanizer-plus`, `mcp-builder`, and `code-mode-builder`.

---

## [1.37.0] - 2026-12-01

### Added / Adicionado
- **Atualização da Skill `pagamentos-br-pro` (`v0.2.0-beta`):**
  - Expansão para **10 Subagentes Funcionais** cobrindo Intermediadores, Adquirentes, Gateways, Carteiras Digitais, Infoprodutos e Cross-Border (41 provedores catalogados em `references/catalogo-intermediadores-gateways-e-infoprodutos.md`).
  - Guias arquiteturais de credenciais, Checkout Transparente (PCI-DSS SAQ-A), WhiteLabel (KYC/KYB), Carrinho/Frete/Faturas, Antifraude/3DS 2.0, Split de Pagamento em centavos inteiros/basis points e Pipeline de Retorno Automático por Webhooks + Polling (`references/intermediadores-credenciais-e-modelos.md`, `references/antifraude-split-e-retorno-automatico.md`).
  - Schemas DDL (`schemas/gateway-webhooks-e-split.sql`), catálogo JSON `1.1.0` com eventos canônicos de gateways e exemplos poliglotas de HMAC-SHA256, Split em centavos e tradutor de webhooks em Python, PHP, Node.js, Rust e Go (`references/exemplos-webhooks-e-split-poliglota.md`).

---

## [1.36.0] - 2026-12-01

### Added / Adicionado
- **Lançamento Oficial da Skill `pagamentos-br-pro` (`v0.1.0-beta`):**
  - Topologia de 8 subagentes funcionais para o ecossistema bancário brasileiro estritamente conforme normas vigentes em 2025/2026.
  - Auditoria completa de vigência dos 34 repositórios e portais oficiais BACEN/FEBRABAN (`references/auditoria-repositorios-e-fontes.md`), descartando falsos-positivos, arquivados e legados pré-2025.
  - Cobertura normativa de **CNAB 240** (FEBRABAN v11.0 de 11/09/2026 e v10.11 — Cobrança `P/Q/R/S/T/U/Y` e Pagamentos `A/B/J/J-52/O/N` com fim do DOC), **CNAB 400** e matriz de 14+ bancos brasileiros, **Boletos / ITF-25 / Linha Digitável** (Fator de Vencimento pós-22/02/2025 ciclo `1000..9999` e **CNPJ Alfanumérico IN RFB 2.229/2024**), **Pix BACEN v2.10/v2.11** (com Pix Automático, Split Tributário, BR Code EMV/CRC16-CCITT e API DICT) e **Extratos FEBRABAN (Segmento E)**.
  - Camada declarativa de conciliação e tradução de ocorrências/rejeições (`schemas/cnab-ocorrencias-motivos.sql`, `schemas/catalogo-canonico-eventos.json`) e exemplos idiomáticos em **Python, PHP, Node.js, Rust e Go** (`references/exemplos-poliglotas.md`).

---

## [1.35.0] - 2026-12-01

### Added / Adicionado
- **Atualização da Skill `docker-master` (`v0.5.0-beta`):**
  - Adicionado módulo técnico completo de **WSL / WSL 2 no Windows** ([`docker-master/docs/wsl/README.md`](docker-master/docs/wsl/README.md) e [`docker-master/docs/wsl/distros-tools-and-advanced.md`](docker-master/docs/wsl/distros-tools-and-advanced.md)) cobrindo arquitetura open source (19/05/2025), comparativo WSL 1 vs WSL 2, instalação (Windows 10/11, manual e Windows Server), referência da CLI `wsl.exe`, `.wslconfig` (`networkingMode=mirrored`, `dnsTunneling`, `autoMemoryReclaim`, `sparseVhd`), `/etc/wsl.conf` (`systemd=true`), runtimes (Kiri, Docker Engine nativo, Podman, GPU/CUDA), distros (Ubuntu `cloud-init`/Pro, Debian, Kali Win-KeX), `wslu`, `wsl --mount`/`usbipd-win`, Firewall/`portproxy`, compactação de `ext4.vhdx` e fixes pós-import.
  - Catálogo oficial de links Microsoft Learn (`aka.ms/wsldocs` + PDF offline PT-BR), distros, comunidade (`wsl.dev`, Gists, artigos técnicos), GitHub e vídeos em [`docker-master/docs/wsl/references-and-links.md`](docker-master/docs/wsl/references-and-links.md).
  - Templates prontos em [`docker-master/templates/wsl/`](docker-master/templates/wsl/.wslconfig.example) e evolução de `docker-master/scripts/check_env.py` com inspeção real de WSL (`--json`, `WSL_UTF8=1`, parsing PT-BR/EN e verificação de `.wslconfig`).

---

## [1.34.0] - 2026-12-01

### Added / Adicionado
- **Lançamento Oficial da Skill `git-master` (v0.1.0-beta):**
  - Especialista em Git local e remoto com 13 agentes especializados (Helena, Rafael, Beatriz, Lucas, Marina, Eduardo, Camila, Henrique, Isabela, Gabriel, Sofia, Thiago e Letícia).
  - Fluxo completo de **SDD/SSD** (`specs/<id>-<slug>/`, Whitelist via hook/CI), **SemVer 2.0.0**, **handoff** com snapshot Git e regras/automação de **PR/MR** (`pr_helper.py`).
  - **6 servidores MCP** stdio em Python (stdlib) para GitHub, GitLab, Bitbucket, Codeberg, Gitea e Forgejo, além de modelos de CI, release por tag SemVer e segurança (ClamAV, Gitleaks, Semgrep).
  - Otimização autônoma de performance e higiene (`git_perf.py`: FSMonitor, `feature.manyFiles`, `untrackedCache`, `commitGraph`, `.gitattributes`, LFS, anti-leak) e auditoria de segurança (`security_scan.py`).
  - Verificação semanal de atualizações (`update_check.py`) e abertura automática de issues de casos não tratados (`report_issue.py`) direcionada ao repositório do criador.

---

## [1.33.0] - 2026-11-14

### Added / Adicionado
- **Lançamento Oficial da Skill `escritor-pro` (v0.1.0-beta.1):**
  - Criação da suíte definitiva e referência arquitetural de escrita criativa, worldbuilding progressivo, storytelling de dados, copywriting e revisão gramatical normativa PT-BR.
  - **Arquitetura de 8 Sub-agentes Virtuais Especializados:** Showrunner / Orquestrador Mestre, Worldbuilder 6 Camadas, Dramaturgo de Cenas, Prosador Literário, Consultor de RPG / Mesa, Copywriter Estratégico, Filólogo Normativo (MEC/ABL/VOLP) e Auditor de Continuidade & Anti-Slop.
  - **Worldbuilding em 6 Camadas Progressivas (Macro Top-Down a Micro Bottom-Up):**
    - Camada 1: O DNA do Mundo (Premissa, Metafísica & Leis de Sanderson sobre custos de poder).
    - Camada 2: O Divino, o Oculto e o Folclore (Mitos, Superstições Locais & Tabus).
    - Camada 3: Geografia, Ecologia e Recursos Escassos (O Palco Físico e Motivos de Guerras).
    - Camada 4: História Viva, Cicatrizes e Guerras Recentes (O Passado que Sangra no Presente).
    - Camada 5: Geopolítica, Facções e Economia (A Tríade das Facções: Desejo, Temor e Recurso).
    - Camada 6: O Nível da Rua (Bairros, Arquitetura, Cheiros e Boatos de Esquina).
  - **Regra do Iceberg Narrativo (10/90) & Filtro Sensorial Obrigatório (Regra 3+1):**
    - Modo Semente em 5 perguntas cirúrgicas e expansão *Just-in-Time*.
    - Toda cena obrigatoriamente inclui 3 estímulos sensoriais (visão, som, tato/olfato) e 1 tensão social ou econômica ativa.
  - **Núcleo Canônico Único e Três Lentes de Saída (Single Source of Truth):**
    - Lente A: Modo Literário (`--modo livro`) com foco em subtexto e *show, don't tell*, sem metalinguagem de regras.
    - Lente B: Modo Campanha / RPG (`--modo rpg`) com 3 rumores (2V, 1F), relógios de perigo, ganchos e blocos compatíveis com Foundry VTT.
    - Lente C: Modo Híbrido / Transmídia (`--modo ambos`) combinando prosa read-aloud com apêndice técnico recolhido.
  - **Gramática Normativa e Correção Estrita (MEC / ABL / VOLP):**
    - Princípio do Zero Achismo fundamentado no VOLP, Novo Acordo Ortográfico e mestres filológicos.
    - Pontuação canônica de diálogos com travessão verdadeiro `—` (`\u2014`), diferenciação estrita entre verbos *dicendi* e de ação.
    - Manual de vozes regionais das 5 macrorregiões brasileiras sem estereótipos ou caricaturas.
  - **Copywriting, Headlines e Matriz 1 para 7:**
    - Frameworks AIDA, PAS, BAB, 4Ps, QUEST e Star-Story-Solution.
    - Fórmula dos 4Us para manchetes e Logline de alta tração em 25 palavras.
    - Repropósito multicanal: de 1 capítulo a 7 formatos de conteúdo.
  - **Ferramental Python Integrado:**
    - `analisador_estilo.py`: verificação de travessões, AI slop, clichês e densidade sensorial.
    - `consulta_lexico.py`: consulta de regência verbal canônica, ortografia oficial e dicionários abertos.
    - `validador_biblia.py`: validação estrutural de arquivos de lore canônicos em Markdown.
  - **Integração Ecossistêmica:**
    - Suporte nativo a `grill-me`, `not-today-adhd`, `second-brain-plus`, `book-formatter`, `humanizer-plus` e `image-to-prompt`.
  - **Homologação:** Aprovada com nota máxima `[EXCELLENT]` no script de auditoria de conformidade de skills.

---

## [1.32.0] - 2026-11-13

### Added / Adicionado
- **Lançamento Oficial da Skill `second-brain-plus` (v0.1.0-beta):**
  - Criação da suíte definitiva de memória persistente, gestão de contexto e Segundo Cérebro para Agentes de IA.
  - Sincronização bidirecional em tempo real entre a **Notion API** (SSOT em nuvem colaborativa) e o **Cofre Local Markdown** (`.second-brain/`) estruturado no Método P.A.R.A. 2.0.
  - **Motor de Sincronização Automática em Tempo Real (`auto_sync.py`):**
    - Suporte a modo `--now` (disparo pontual automático pelo agente) e modo `--watch` (monitor contínuo em segundo plano).
    - Orquestração simultânea de 3 pilares: Notion API, `claude-mem` e `graphify`.
  - **Interface Unificada de Comandos de Barra (`cli.py`):**
    - `/second-brain install`: Assistente de configuração inicial e scaffolding de bancos no Notion.
    - `/second-brain save memory <texto>`: Gravação imediata de fatos, decisões ou regras com auto-sincronização.
    - `/second-brain adr <título>`: Criação de Architecture Decision Records formais anti-alucinação.
    - `/second-brain sync`: Sincronização forçada sob demanda.
    - `/second-brain status`: Painel de métricas do cofre, nós do grafo e conexão da API.
    - `/second-brain tdah` / `/second-brain focus`: Ativação do modo de baixa carga cognitiva (Orbit OS / Brain Reset OS) integrado com `not-today-adhd`.
  - **Ecossistema Completo de Memória & Contexto:**
    - Integração de `claude-mem` (sessões episódicas), `graphify` (Grafo de Conhecimento), `caveman` (dialeto ASD-STE100, -70% tokens), `headroom` (otimizador de janela de contexto), `context7` (documentações em tempo real Upstash), `grill-me` (ciclo "Grill-then-Persist"), `karpathy-guidelines` (4 leis de engenharia) e `impeccable` (design craft).
  - **Documentação e Código 100% Bilíngues (Português PT-BR e Inglês EN).**
  - **Instalação Global e Local:**
    - Registrada globalmente em `~/.gemini/config/skills/second-brain-plus` e localmente em `.agents/skills/second-brain-plus` via Directory Junctions.
  - **Aprovada com Nota Máxima `[EXCELLENT]`** no auditor de conformidade de skills.

---

## [1.31.0] - 2026-11-13

### Changed / Alterado
- **Atualização Semântica de Versões (SemVer Bumps) e Changelogs em 8 Skills:**
  - `bootstrap-ux-ui-plus` bumped de `0.6.0-beta` para `0.7.0-beta` (integração mandatória de `modern-web-guidance legacy-scan` e WebMCP).
  - `master-of-foundryvtt` bumped de `0.21.0-beta` para `0.22.0-beta` (auditoria automatizada web e WebMCP para interfaces Canvas e ApplicationV2).
  - `master-of-gravewright` bumped de `0.4.0-beta` para `0.5.0-beta` (auditoria de runtime ES Module e WebMCP para superfícies reativas e formulários).
  - `code-mode-builder` bumped de `0.1.0-beta` para `0.2.0-beta` (padrões de WebMCP no navegador acoplados a sandboxes Code Mode).
  - `mcp-builder` bumped de `0.3.0-beta` para `0.4.0-beta` (arquitetura híbrida MCP + WebMCP com `agentic-forms` e `agentic-javascript-tools`).
  - `php-dev-expert` bumped de `0.9.0-beta` para `0.10.0-beta` (varredura de views e templates Blade/Twig legados via `legacy-scan`).
  - `python-dev-expert` bumped de `0.4.0-beta` para `0.5.0-beta` (varredura de templates Django/Jinja2 e WebMCP).
  - `book-formatter` bumped de `0.17.0-beta` para `0.18.0-beta` (tipografia web moderna, escala fluida e validação de layouts HTML exportados).
- **Sincronização Completa de Tabelas do README Raiz e Distribuição Global:**
  - Atualizadas as tabelas de versões do ecossistema em inglês e português no `README.md` raiz.
  - Sincronização dos pacotes atualizados para os 7 diretórios globais de agentes de IA (`~/.gemini/config/skills/`, `~/.claude/skills/`, `~/.codex/skills/`, `~/.cursor/skills/`, `~/.copilot/skills/`, `~/.opencode/skills/`, `~/.agents/skills/`) e para o repositório de desenvolvimento do Gravewright.

---

## [1.30.0] - 2026-11-13

### Added / Adicionado
- **Expansão de Padrões Canônicos W3Schools e Microinterações em `bootstrap-ux-ui-plus` (v0.6.0-beta):**
  - **Manual Mestre de HTML5 & CSS3 Moderno (`standards/html5-css3-master-manual.md`):** Síntese técnica profunda das especificações W3C/WHATWG e da documentação clássica do W3Schools HTML & CSS (árvore AOM, meta tags vitais, guia mestre de formulários com 14 tipos de inputs, validação acessível, tabelas de dados de alta densidade e CSS3 com Cascade Layers, Container Queries e seletores `:is()`, `:where()`, `:has()`).
  - **Efeitos Mandatórios de Transição, Hover, Active e Focus:** Diretriz obrigatória para que nenhum componente de interface pareça estático ou sem vida. Padrões de Underline Sweep, Botão Glow/Shimmer com reflexo deslizante de luz, Card 3D Tilt com elevação orgânica, Image Zoom Reveal, anel de foco acessível duplo (`:focus-visible`) e feedback tátil de clique (`:active`).
  - **Benchmarks de Bibliotecas de Animação e Motion:** Integração de referências canônicas para Anime.js, Motion.dev, PureCSS-Animations, CodePen Hover Collections (pens de Morgan Carbon Fourteen `mOxYjY` e Nathan Long `MwOpxj`) e Prismic CSS Hover Effects Guide.
  - **Acervos e Comunidades do Frontend Brasileiro:** Inclusão de **Recursos Frontend por Yuri Mutti** e **Guia do Frontend Brasil** como fontes canônicas de consulta e inspiração em `references/ui-inspiration-and-pattern-libraries.md`.
  - **Templates Mazer e AdminKit Enriquecidos:** Injeção das classes de microinterações táteis, efeito glow, elevação em hover e desativação em `prefers-reduced-motion` em `templates/admin-dashboard-template.html` e `templates/adminkit-dashboard-template.html`.
- **Adoção Global de `GoogleChrome/modern-web-guidance` em 8 Skills do Ecossistema:**
  - Instalação global do pacote CLI (`npm install -g modern-web-guidance`) e distribuição da skill oficial para todos os ambientes de agentes de IA (`~/.gemini/config/skills/`, `~/.claude/skills/`, `~/.codex/skills/`, `~/.cursor/skills/`, `~/.copilot/skills/`, `~/.opencode/skills/`, `~/.agents/skills/`).
  - Integração mandatória em `master-of-foundryvtt`, `master-of-gravewright`, `bootstrap-ux-ui-plus`, `code-mode-builder`, `php-dev-expert`, `python-dev-expert`, `mcp-builder` e `book-formatter` para auditorias automatizadas com `modern-web-guidance legacy-scan <path>`, adoção de WebMCP (`agentic-forms` e `agentic-javascript-tools`) e erradicação de padrões web obsoletos.

---

## [1.29.0] - 2026-11-13

### Added / Adicionado
- **Lançamento Oficial da Skill `code-mode-builder` (v0.1.0-beta):**
  - Criação da suíte de arquitetura para **Code Mode** (*Programmatic Tool Calling & CodeAct*) baseada nos estudos de Anthropic, Cloudflare, UTCP, Apple e Thoughtworks.
  - Implementação de padrões de Gateway MCP com apenas 2 ferramentas (`search` + `execute`), reduzindo o consumo de tokens de contexto em até 95%.
  - Padrões de sandbox seguro em Node.js (V8 VM), Python, Rust (Rhai) e QuickJS WASM com isolamento estrito de credenciais via *The Gate Pattern*.
  - Ferramental integrado: script de diagnóstico de ambiente de runtimes (`check_codemode_env.py`) e gerador de gateways (`scaffold_code_mode.py`).
- **Suporte Nativo a Code Mode nos Servidores MCP do Ecossistema:**
  - `master-of-foundryvtt` (v0.21.0-beta): adicionada a ferramenta `code_mode` no `foundry_mcp_server.js` permitindo a agentes de IA criar mundos, atores, itens e cenas em 1 único turno via script V8.
  - `master-of-gravewright` (v0.4.0-beta): adicionada a ferramenta `code_mode` no `gravewright_mcp_server.py` com namespace `gw.*` em Python sandbox.
  - `mcp-builder` (v0.3.0-beta): diretrizes e templates para criação de servidores MCP baseados em Code Mode e padronização de `isError: true`.
- **Gestão Segura de Banco de Dados SQLite em `master-of-gravewright`:**
  - Implementado o utilitário `scripts/manage_sqlite.py` para inspeção de esquemas das 85 tabelas do Gravewright, consultas somente-leitura e backups pontuais pré-mutação.
  - Diretrizes obrigatórias de autorização expressa do usuário no chat antes de qualquer operação destrutiva ou alteração de dados.
- **Blindagem Contra Tool Poisoning e Protocolo Agent Postmortem em `docs-for-skill` (v0.4.0-beta):**
  - Incorporadas as recomendações do OWASP MCP Top 10 e do estudo da Snyk sobre ferramentas e descrições não confiáveis.
  - Protocolo de postmortem em `memory/learnings.md` para evitar reincidência de erros.

---

## [1.28.0] - 2026-11-13

### Fixed / Corrigido
- **`master-of-gravewright` (v0.4.0-beta) — Resolução Completa da Issue #6 (Feedback Oficial do Autor do Gravewright):**
  - **Schema Oficial de Manifest (`contracts/schemas/manifest.json`):** Ajustado para Draft 2020-12 com `additionalProperties: false`. Removidos campos inexistentes (`title`, `compatibility`, `scripts`, `styles`, `django_app`). Adicionados campos obrigatórios `name`, `sdk` (com `requires` e `tested`) e `entry` (obrigatório para client e proibido em Django).
  - **Regex e Sanitização de Identificador:** Validação de `id` via regex `^[a-z][a-z0-9]*(?:[.-][a-z0-9]+)+$` e sanitização automática (`autor.modulo`).
  - **Ciclo de Vida do Runtime JS:** `main.js` agora exporta como ES Module default `{ start, register, stop }` com carregamento de estilo isolado via `styles.use("styles.css")` e registro de superfícies reativas (`actor.directory`, `actor.sheet`, etc.) com descarte por `signal`.
  - **Extensões Django Desacopladas:** Scaffold com `django.apps`, `AppConfig.ready()`, `services.py`, `models.py` e `migrations/` sem tocar no core do Gravewright e com registro público de regras via `api.systems.register_api`.
  - **Empacotamento ZIP e Git (`docs/git-guide.md`):** Arquivos na raiz do ZIP, `LICENSE.txt` com extensão suportada, e exclusão de dotfiles e pastas ocultas.
  - **Servidor MCP Nativo (`mcp/gravewright_mcp_server.py`):** Validação com JSON Schema 2020-12, busca em `data/media/modules/packages/` ou `GRAVEWRIGHT_MODULES_ROOT`, IDs canônicos no catálogo do marketplace (`gravewright-3d-dice` e `gravewright.5e-srd`), e mitigação contra path traversal.
  - **Banco de Dados SQLite Exclusivo (`docs/database-guide.md`):** Removidas menções incorretas a PostgreSQL/`DATABASE_URL`; documentação de SQLite em `data/gravewright.sqlite3` com transações `IMMEDIATE`.
  - **Engenharia Reversa Cross-VTT (`docs/reverse-engineering-cross-vtt.md`):** Orientações para empacotar sistemas de regras em extensões instaladas em vez de editar o core do Gravewright.
  - **Stack Atualizada e Aviso de Licença Upstream:** Python 3.14+, Django 6.1, Datastar e PixiJS. Documentado [`docs/NOTICE.md`](master-of-gravewright/docs/NOTICE.md) com atribuição legal ao Gravewright (GPL-3.0-only).

---

## [1.27.0] - 2026-11-12

### Added / Adicionado
- **Lançamento do `bootstrap-ux-ui-plus` v0.5.0-beta:**
  - **Clone do Mazer com Documentação Viva (`templates/admin-dashboard-template.html`):** Arquitetura `#app > #sidebar + #main` com exemplos práticos e documentação em HTML de grids, breakpoints, formulários acessíveis, floating labels, validação WCAG, botões semânticos, badges, modais com focus trapping, toasts e painel de inclusão TEA/TDAH.
  - **Template Canônico do AdminKit (`templates/adminkit-dashboard-template.html`):** Estrutura `.wrapper > nav.sidebar + div.main` com design minimalista, topbar flexível e cards com elevação sutil.
  - **Fundamentos Canônicos de UI Design (`fundamentals/ui-design-core-principles.md`):** Os 6 princípios canônicos do UI Design (Clareza, Consistência, Hierarquia Visual, Eficiência, Tolerância a Erros e Ritmo Base 4/8px) e regras contra AI slop visual.
  - **Human Interface Guidelines (HIG) Comparadas (`standards/human-interface-guidelines-and-design-systems.md`):** Apple HIG (Deferência, Clareza, Profundidade, cantos orgânicos, vidro fosco), Microsoft Fluent UI, GNOME e KDE.
  - **Repositórios de Inspiração e Ferramentas (`references/ui-inspiration-and-pattern-libraries.md`):** Mapeamento de UI Patterns, UI Design Daily, UI Skills, Figma UI Kits, Awwwards, Dribbble, Uizard, Pixso, Canva e Maze.
  - **Bilinguismo Completo (PT-BR / EN):** Tradução e estruturação bilíngue em todos os guias mestres e templates.

---

## [1.26.0] - 2026-11-12

### Added / Adicionado
- **Expansão de UX/UI, Psicologia das Cores & Ergonomia Sensorial em Todo o Ecossistema:**
  - **ootstrap-ux-ui-plus (0.4.0-beta):**
    - Integração dos Fundamentos Canônicos de UX Design & Negócios com a Colmeia de 7 Facetas de Peter Morville, Duplo Diamante e métricas de CRO com redução de atrito (Mandaê, Figma, EBAC, Alura, Adobe Express, Catarinas, Tuia).
    - Módulo de Acessibilidade no Espectro Autista (TEA) com a Matriz dos 7 Vetores da Dissertação de Mestrado UFPE (2025) por Lucas Silva e mitigação de sobrecarga sensorial (*Interference Journal*, *Brasil UX Design*, *Ladies That UX BR*).
    - Módulo de Ergonomia Cognitiva para TDAH (*Fast Company*, *Revista Projética / UEL*, *Homem Máquina*, *DIO.me*).
    - Compêndio de Psicologia das Cores (Eva Heller, Goethe, Lüscher), Neuromarketing, Regra 60-30-10, Design Informado Culturalmente e modelos técnicos Hex, RGB, HSL, CMYK, XYZ, Yxy e LAB (*Muzli*, *Buzzvel*, *Toptal*, *ESPM*, *Supercharge*, *TerraLab*).
    - Catálogo de componentes acessíveis, padrões de animação GPU em CSS3, e guia mestre de JavaScript Moderno, jQuery 3.7+ e jQuery UI 1.14+.
  - **master-of-foundryvtt (0.20.0-beta):**
    - Criação do Guia de Ergonomia Sensorial e Acessibilidade Cognitiva em Foundry VTT (guides/sensory-and-cognitive-accessibility.md) aplicando os 7 Vetores da UFPE para fichas e janelas ApplicationV2.
    - Padrões de conforto sonoro (eliminação de autoplay, sons suaves de dados), modo de conforto sensorial em SCSS com fontes clinicamente testadas (Atkinson Hyperlegible, Lexend) e diálogo de confirmação em ações destrutivas.
  - **
ot-today-adhd (1.2.0-beta):**
    - Ingestão das diretrizes de TEA e redução de sobrecarga sensorial, linguagem puramente literal (sem metáforas abstratas), pareamento obrigatório de ícone + texto e largura ergonômica de leitura de 45 a 65 caracteres por linha (
eferences/cognitive-formatting.md).
  - **ook-formatter (0.17.0-beta):**
    - Diretrizes de diagramação editorial inclusiva para TDAH com leitura biônica e caixas de destaque (
eurodiversity/adhd-editorial-layout-guide.md).
    - Teoria das cores aplicada a livros de RPG por gênero e prevenção de halação visual (design-systems/color-theory-and-rpg-layouts.md).
  - **docker-master (0.4.0-beta):**
    - Suporte a múltiplos runtimes de contêineres: Docker Engine, Kiri (gerenciador Rust leve) e Podman rootless nativo.
    - Otimização de performance com .wslconfig e tuning de I/O em Windows/Linux.
    - Guia mestre de orquestração Kubernetes Multi-Cloud (AWS EKS, GCP GKE, Azure AKS, Oracle OKE e DigitalOcean DOKS).
    - Ferramental companheiro expandido: Lazydocker, Trivy, Hadolint, SlimToolkit e Testcontainers.

---

## [1.25.0] - 2026-11-10

### Added / Adicionado
- **Engenharia Reversa Cross-VTT & Adaptação de Módulos no `master-of-gravewright` (`v0.3.0-beta`):**
  - Integração do protocolo de engenharia reversa via `rea-agents` para desconstruir sistemas, módulos e mecânicas do Foundry VTT, Roll20 e Fantasy Grounds e adaptá-los com precisão para os domínios nativos do Gravewright VTT (`actors`, `items`, `tokens`, `combat`, `services.py` e WebSockets).
  - Criação do [Guia de Engenharia Reversa e Adaptação Cross-VTT](master-of-gravewright/docs/reverse-engineering-cross-vtt.md) com matriz de equivalência Foundry ➔ Gravewright e 4 fases de desconstrução ancoradas nas regras oficiais de Porte Ético.

---

## [1.24.0] - 2026-11-10

### Added / Adicionado
- **Servidor MCP Nativo & Skills para Git, SQLite e PostgreSQL no `master-of-gravewright` (`v0.2.0-beta`):**
  - **Servidor MCP Nativo (`master-of-gravewright-mcp`):** Implementado servidor stdio JSON-RPC 2.0 em Python zero-dependency (`master-of-gravewright/mcp/gravewright_mcp_server.py`) expondo 6 ferramentas para o agente de IA interagir com projetos Gravewright em tempo real.
  - **Skills de Banco de Dados (`microsoft/postgres-skills`):** Integração com SQLite local e PostgreSQL para ambientes de produção com Django ORM e WebSockets (`docs/database-guide.md`).
  - **Skills de Controle de Versão (Git & GitHub):** Padronização de repositórios, `.gitignore`, tags SemVer e empacotamento de extensões para o Marketplace (`docs/git-guide.md`).

---

## [1.23.0] - 2026-11-10

### Added / Adicionado
- **Nova Skill Oficial: `master-of-gravewright` (`v0.1.0-beta`):**
  - Engenharia reversa completa do **[Gravewright VTT](https://gravewright.com/)** (`Gravewright/gravewright`), o Virtual Tabletop open-source brasileiro desenvolvido em Python 3.12+, Astral `uv`, Django 5.x/6.x, Jinja2 e Django Channels (WebSockets).
  - **Diagnóstico de Ambiente & Scaffolder (`scripts/setup_dev_env.py`):** Script em Python com comentários e saídas bilíngues (EN e pt-BR) que avalia os requisitos do sistema (Python, uv, Git) e cria módulos de navegador (`browser-module`) ou extensões de servidor (`django-app-module`) com `manifest.json` canônico.
  - **Acervo Offline Bilíngue Completo (`docs/en/` e `docs/pt-BR/`):** 50 guias técnicos cobrindo arquitetura, code map, APIs, módulos, frontend, campaign management, clocks, clues, mindmaps, map builder, PDF system, universal VTT (UVTT), runners e ethical porting.
  - **Integração Mandatória com Skills Parceiras:** Pareamento obrigatório com `python-dev-expert` para o backend Django, `bootstrap-ux-ui-plus` para ergonomia e acessibilidade de UI, e a dupla `cloudflare/security-audit-skill` & `NVIDIA/auto-ontology`.

---

## [1.22.0] - 2026-11-09

### Added / Adicionado
- **Integração Mandatória do Foundry Next Factory (FNF) no `master-of-foundryvtt` (`v0.19.0-beta`):**
  - Adoção oficial do [Foundry Next Factory](https://github.com/CharlesCorreaDev/fvtt-modules-plus/tree/main/foundry-next-factory) (`CharlesCorreaDev/fvtt-modules-plus/foundry-next-factory`) como motor de scaffolding e CLI para criação de novos módulos e sistemas de RPG do zero para Foundry VTT v13, v14.369 Stable e v15+.
  - Suporte nativo aos presets `vite-ts-appv2` (Vite 6+, TypeScript estrito, `ApplicationV2`, `HandlebarsApplicationMixin` e `TypeDataModel`) e `vanilla-esm` (Zero-build, JavaScript ESModules direto com isolamento de CSS).

---

## [1.21.0] - 2026-11-09

### Added / Adicionado
- **Blindagem Universal de Segurança (Cloudflare Security Audit) & Anti-Alucinação Numérica (NVIDIA Auto-Ontology):**
  - **Todas as 16 Skills:** Incorporadas diretrizes obrigatórias de auditoria em 6 fases com `cloudflare/security-audit-skill` e proibição absoluta de invenção de números inexistentes com `NVIDIA/auto-ontology` (`docs-for-skill/security-audit-and-auto-ontology.md`). Em skills de desenvolvimento, sempre que algo for criado ou alterado, a IA deve rodar análise e auto-reparar qualquer falha ou vazamento de dados.
- **Python Developer Expert (`v0.4.0-beta`):**
  - Adoção oficial do **Ruff (Astral)** como linter e formatador de código ultrarrápido em Rust (`docs.astral.sh/ruff`), substituindo Flake8, Black, isort e pyupgrade (`python-dev-expert/ruff-guide.md`).
- **Master of Foundry VTT (`v0.18.0-beta`):**
  - Guia mestre completo de Deploy e Instalação do Foundry VTT 24/7 em Nuvens e VPS (`master-of-foundryvtt/cloud-deployment-guide.md`): Oracle Cloud (Always Free ARM Ampere 24GB), AWS (EC2), Google Cloud (GCP via `github.com/google/skills`), Microsoft Azure e Hostinger VPS (KVM Linux), com reverse proxy Caddy (SSL automático HTTPS) e PM2.
- **Atualização SemVer em Lote de Todas as Skills:**
  - `book-formatter`: `0.16.0-beta`
  - `bootstrap-ux-ui-plus`: `0.3.0-beta`
  - `docker-master`: `0.3.0-beta`
  - `docs-for-markdown`: `0.3.0-beta`
  - `docs-for-skill`: `0.3.0-beta`
  - `humanizer-plus`: `1.3.0`
  - `image-to-prompt`: `0.3.0-beta`
  - `master-of-foundryvtt`: `0.18.0-beta`
  - `mcp-builder`: `0.2.0-beta`
  - `not-today-adhd`: `0.2.0-beta`
  - `php-dev-expert`: `0.9.0-beta`
  - `python-dev-expert`: `0.4.0-beta`
  - `sms-legal`: `1.1.0`
  - `video-to-md`: `0.3.0-beta`
  - `website-for-markdown`: `0.4.0-beta`
  - `website-for-skill`: `0.4.0-beta`

---

## [1.20.0] - 2026-11-09

### Added / Adicionado
- **Integração de IA Generativa, RAG & Agentes com LLPhant no `php-dev-expert` (`v0.8.0-beta`):**
  - Incorporação do framework SOTA [LLPhant](https://github.com/theodo-group/LLPhant) (`theodo-group/llphant`) — o "LangChain do ecossistema PHP".
  - **Pipelines RAG:** Leitura de arquivos (`FileDataReader`), chunking inteligente (`DocumentSplitter`), geração de embeddings vetoriais (OpenAI, Mistral, Ollama) e armazenamento vetorial com PostgreSQL (`pgvector` via Doctrine), Redis, Qdrant, Chroma, ElasticSearch e Memory.
  - **Agentes com Function Calling (Tools):** Execução orientada a reflexão de métodos PHP nativos (`FunctionBuilder`) para acionar APIs e tarefas de negócio a partir do modelo de linguagem.
  - **Guardrails & Segurança de Prompt:** Detecção e bloqueio de Prompt Injections com `ClassifierPromptInjectionQueryTransformer` e suporte a fluxos Human-in-the-Loop.
  - **Guia Mestre & Documentação Offline:** Adicionados [`php-dev-expert/php-docs/llphant-framework-guide.md`](php-dev-expert/php-docs/llphant-framework-guide.md) e acervo de documentação offline oficial do LLPhant em Markdown em [`php-dev-expert/php-docs/llphant/`](php-dev-expert/php-docs/llphant/).

---

## [1.19.0] - 2026-11-09

### Added / Adicionado
- **Atualização SemVer em Lote das Skills do Ecossistema:**
  - **`python-dev-expert` (`v0.3.0-beta`):** Documentação offline completa em Markdown do Python (pt-br 3.15, 550+ arquivos) e Django (6.1, 680+ arquivos) com índices mestres para economia extrema de tokens; blindagem contra CVEs recentes (2024–2026); mandato de `PDF Oxide` em 1º Lugar; integração oficial Django + `bootstrap-ux-ui-plus`; e padrões de engenharia SOTA (TDD, Systematic Debugging, `structlog`, `pydantic-settings`, Trail of Bits e novo `README.md`).
  - **`php-dev-expert` (`v0.7.0-beta`):** Mandato de prioridade absoluta para `PDF Oxide` (`oxide/pdf-oxide` via FFI); mandato de instalação e uso da skill companheira `bootstrap-ux-ui-plus`; tríade Impeccable Design, Systematic Debugging e Trail of Bits Security; e novo `README.md` bilíngue oficial.
  - **`bootstrap-ux-ui-plus` (`v0.2.0-beta`):** Integração com `whaleyxbt/claude-motion` para animações fluidas aceleradas por GPU; tríade Impeccable Design (anti-slop visual de Paul Bakaus), Systematic Debugging e segurança Trail of Bits; e compatibilidade multiplataforma.
  - **`master-of-foundryvtt` (`v0.17.0-beta`):** Integração do `pdf-oxide` em 1º Lugar para ingestão de PDFs de RPG sem travar o event loop do Node.js; motion design para sheets com `Claude-Motion`; e tríade canônica Impeccable, Debugging e Trail of Bits.
  - **`book-formatter` (`v0.15.0-beta`):** Elevação do `PDF Oxide` (`pdf_oxide`) ao topo da matriz como motor primário mandatório em 1º Lugar para diagramação e extração de layouts de PDFs (~0.8ms); diretrizes Impeccable contra quebras artificiais de layout; e protocolo de depuração sistemática.
- **Tríade Canônica de Engenharia & Design (`docs-for-skill/impeccable-debugging-security-trinity.md`):**
  - Módulo compartilhado para o ecossistema cobrindo Impeccable Design (anti-slop visual), Depuração Sistemática em 4 etapas e Padrões de Segurança Trail of Bits (SAST e OWASP Top 10).

---

## [1.18.0] - 2026-11-08

### Added / Adicionado
- **Nova Skill Oficial: `bootstrap-ux-ui-plus` (v0.1.0-beta):**
  - **Engenharia Cognitiva de Usabilidade & 18 Leis do UX:**
    - Mapeamento direto de todas as 18 Leis Canônicas do UX (Hick, Fitts, Jakob, Proximidade, Semelhança, Região Comum, Conectividade Uniforme, Miller, Doherty <400ms, Von Restorff, Posição Serial, Pico-Fim, Zeigarnik, Prägnanz, Tesler, Postel, Parkinson, Navalha de Occam & Pareto 80/20) em classes e componentes do Bootstrap (v5.3 & v6.0).
  - **10 Heurísticas de Jakob Nielsen:**
    - Diretrizes de visibilidade de status, saídas de emergência (Undo), consistência semântica e prevenção ativa de erros.
  - **Acessibilidade WCAG 2.2 AA, AccessLint e Inclusão para Daltonismo:**
    - Manual técnico completo (`accessibility/visual-accessibility-colorblindness.md`) com suporte a Protanopia, Deuteranopia, Tritanopia e Acromatopsia. Proibição da cor como único comunicador de status, contraste legal conforme a LBI (Lei 13.146/2015 Art. 63), eMAG e ABNT NBR 17225.
  - **Paleta Padrão Calibrada (#90271) & Tipografia Oficial Google Sans:**
    - Paleta padrão de azuis corporativos de alto contraste (`#869dcc`, `#5772ac`, `#3b5998`, `#224389`, `#14306b`) com consulta proativa ao usuário caso deseje customizar. Tipografia oficial com `Google Sans Flex` (títulos), `Google Sans` (texto) e `Google Sans Code` (monospace).
  - **Mandato de Temas: TEMA CLARO PADRÃO (Light Theme Default):**
    - Padrão estrito de Tema Claro (`data-bs-theme="light"`) para arquiteturas Mazer, AdminKit e interfaces geradas; tema escuro / noturno estritamente opt-in sob pedido explícito do usuário com calibração refinada de luminância.
  - **Verificador de Atualizações & Sincronização com Portão de Permissão (`scripts/check_updates.mjs`):**
    - Monitoramento contínuo de versões upstream do Bootstrap (NPM registry) e comparação de versão do repositório remoto GitHub com a instalação local do computador do usuário, exigindo autorização expressa antes de sobrescrever arquivos.
  - **Template Responsivo de Dashboard Administrativo (`templates/admin-dashboard-template.html`):**
    - Painel corporativo completo em HTML5 com Sidebar sanfonada, Topbar com busca e ações táteis (44px+), cards de métricas (Chunking), tabela com status inclusivo para daltônicos (cor + ícone + texto) e alternador de tema claro/noturno e filtros de acessibilidade visual.
  - **Motor CLI de Auditoria (`scripts/audit_ux_bootstrap.mjs`):**
    - Linter automatizado para validar acessibilidade e UX em arquivos HTML, PHP, JSX e templates.
  - **Padrões Canônicos de Dashboards Mazer & AdminKit:**
    - Arquitetura de referência espelhada em [zuramai/mazer](https://github.com/zuramai/mazer) e [adminkit/adminkit](https://github.com/adminkit/adminkit) com Vanilla ES6 e zero dependência de jQuery.
  - **Padrões Multi-Framework:**
    - Arquitetura de componentes para HTML, PHP (Blade/Twig), Node.js, React (Next.js/TSX), Python (Django/Jinja2) e Java.
  - **Documentação Bilíngue Completa:**
    - `SKILL.md`, `README.md`, `VERSION` (0.1.0-beta), `CHANGELOG.md`, `cheatsheet.md`, `patterns.md` e `glossary.md`.

---

## [1.17.0] - 2026-11-08

### Added / Adicionado
- **master-of-foundryvtt (v0.16.0-beta):**
  - **Engenharia Reversa SDD com Reversa (Sandeco):** Integração do framework Reversa ([sandeco.github.io/reversa/pt/](https://sandeco.github.io/reversa/pt/)) para dissecação e especificação formal de sistemas legados de Foundry VTT para migrações v14.
  - **GitLab & Git Repository Diagrammer (`scripts/generate_repo_diagram.mjs`):** Ferramenta CLI híbrida com suporte a GitLab REST API e shallow clone fallback para mapear e gerar diagramas Mermaid.js e relatórios de camadas arquiteturais de repositórios remotos (testado com `peginc/swade`).
  - **GitLab MCP Server Integration:** Documentação de integração com o servidor MCP oficial do GitLab ([docs.gitlab.com/user/model_context_protocol/mcp_server/](https://docs.gitlab.com/user/model_context_protocol/mcp_server/)).
  - **README Bilíngue Completo:** Guia estruturado em Inglês e Português da skill.

---

## [1.16.0] - 2026-11-04

### Added / Adicionado
- **Nova Skill Oficial: `mcp-builder` (v0.1.0-beta):**
  - **Arquiteto & Gerador Universal de Servidores MCP:**
    - Suporte nativo a **PHP 8.4+** (`adapters/Php84Adapter.php`), **Python 3.12+** (`adapters/python_adapter.py`) e **Node.js 22+ ESM** (`adapters/node_adapter.mjs`) operando via JSON-RPC 2.0 stdio com zero dependências externas.
  - **Security Shield (Blindagem Contra Ataques & Anti-Prompt Injection):**
    - Módulo `security/prompt_shield.py` com detecção heurística de jailbreaks, quarentena de credenciais/segredos e análise estática SAST (proteção contra SQLi, XSS, Path Traversal, SSRF e Command Injection).
  - **Resiliência Fail-Safe & Auto Issue Reporter:**
    - Módulo `scripts/issue_reporter.py` para reporte amigável de falhas ao usuário e abertura automática de Issues estruturadas com diagnóstico higienizado no repositório GitHub (`CharlesCorreaDev/skills-ai`).
  - **Self-Updater & Monitor de Atualizações:**
    - Módulo `scripts/check_updates.py` para consulta de novas versões no GitHub Releases.
  - **Configurador de MCPs Externos:**
    - Módulo `scripts/configure_external_mcp.py` para injeção automática de configurações no Antigravity IDE, Claude Desktop e Cursor.
  - **Documentação e Guias Técnicos:**
    - `SKILL.md`, `README.md`, `VERSION` (0.1.0-beta), `CHANGELOG.md`, `cheatsheet.md`, `patterns.md` e `glossary.md`.
- **Nova Skill Oficial: `sms-legal` (v1.0.0):**
  - **Servidor MCP Nativo Unificado (`sms-legal/mcp/`):**
    - Implementação nativa em Node.js (`sms_legal_mcp_server.js`) via JSON-RPC 2.0 stdio (sem dependências externas).
    - Implementação nativa alternativa em Python 3 (`sms_legal_mcp_server.py`) com módulo nativo `urllib`.
    - 9 ferramentas MCP nativas: `sms_enviar_texto`, `sms_enviar_lote`, `sms_agendar`, `sms_consultar_status`, `sms_consultar_creditos`, `sms_consultar_respostas`, `sms_consultar_numero`, `sms_enviar_voz` e `sms_enviar_audio`.
    - Manual completo de integração (`mcp/README.md`) para Antigravity IDE, Claude Desktop, Cursor e outros clientes MCP.
  - **SDKs Multilinguagem Nativos (`sms-legal/integrations/`):**
    - SDK em **PHP** (`SmsLegalClient.php`): compatível com PHP 7.4 a 8.5+, cURL nativo e tipagem estrita.
    - SDK em **Python** (`sms_legal_client.py`): compatível com Python 3.8+, sem bibliotecas externas.
    - SDK em **Node.js** (`sms_legal_client.js`): cliente assíncrono modular com Promises.
  - **Documentação Arquitetural e de Integração:**
    - `cheatsheet.md`: Tabela rápida de endpoints, parâmetros e códigos de erro de `000` a `011`.
    - `patterns.md`: Padrões de arquitetura (BFF, filas de mensageria assíncronas, proteção contra bloqueio por links e particionamento de lotes).
    - `glossary.md`: Glossário técnico com termos e definições do SMS Gateway.
    - `README.md`, `VERSION` (1.0.0) e `CHANGELOG.md` dedicados.

---

## [1.15.0] - 2026-11-03

### Added / Adicionado
- **Motor Universal de Layout e Tradução de PDFs (`book-formatter`):**
  - Adicionado script multiplataforma `universal_pdf_layout_translator.py` para processar e traduzir qualquer PDF em alta fidelidade.
  - Adicionado utilitário multiplataforma `patch_save.py` para salvamento seguro e resiliente de PDFs contra bloqueios de arquivos.
- **Documentação Offline PHP Completa (`php-dev-expert`):**
  - Adicionada documentação oficial completa em arquivo único `php-bigxhtml.html` (~68 MB) para consulta local de alta velocidade offline.

### Fixed / Corrigido
- **Fidelidade Tipográfica e Grid de Colunas (`book-formatter`):**
  - Correção de sobreposição de textos e invasão de colunas no lote de teste de Savage Worlds: Necessary Evil Invasão.
  - Migração de todas as rotinas para o padrão moderno `import pymupdf as fitz`.
  - Remoção de fluxos de texto `BT...ET` diretamente do content stream vetorial para 100% de preservação de texturas e relâmpagos.

---

## [1.14.0] - 2026-11-03

### Added / Adicionado
- **Requisitos Mandatórios Globais e Locais do Ecossistema: GitHub CLI (`gh`) & Tríade de Skills:**
  - **GitHub CLI (`gh`) & Autenticação Obrigatória:** Padronização em todas as skills para exigir e forçar a verificação do `gh` instalado e conectado (`gh auth login`), facilitando clonagem fluida, atualização de forks e submissão formal de issues e novos glossários via CLI.
  - **Tríade Obrigatória de Skills Companheiras (Disponíveis Globalmente e no Projeto do Usuário):**
    - Todas as skills criadas no repositório operam em conjunto com:
      1. **`andrej-karpathy-skills`** (`https://github.com/multica-ai/andrej-karpathy-skills`): Engenharia de software enxuta, código cirúrgico e ausência de suposições cegas.
      2. **`grill-me`** (`https://github.com/mattpocock/skills/tree/main/skills/productivity/grill-me`): Entrevista profunda com o usuário/autor para travar requisitos e eliminar ambiguidades antes da execução.
      3. **`skills-code-review`** (`https://www.aihero.dev/skills-code-review`): Revisão automatizada de código e auditoria rigorosa de qualidade antes de qualquer entrega.
    - Disponibilidade obrigatória em escopo global (`~/.gemini/config/skills/`, `~/.claude/skills/`) e no projeto local (`.agents/skills/`, `.claude/skills/`).
- **video-to-md (v0.2.0-beta):**
  - Expansão multiplataforma: YouTube, Vimeo (oEmbed + v2 API) e Twitch (VODs e Clipes via `yt-dlp`).
  - Fallback por Áudio via IA (`--fallback-audio`) com suporte a Whisper e WhisperX (`--whisper-model`).
  - Ajuste de `--delay-ms` para 15.000 ms (15s) padrão para mitigar bloqueios de rate limit do YouTube.
- **book-formatter (v0.14.0-beta):**
  - **Protocolo de Testes e Amostragem em Lotes de 5 Páginas:** Fixado o padrão de **5 páginas** (`--max-pages 5`) para todas as rodadas de teste e validação de diagramação e tradução antes da execução de lotes maiores.
  - **Comparativos Visuais Lado a Lado Obrigatórios:** Geração obrigatória de imagens lado a lado comparando original em inglês vs traduzido em português para checagem de entrelinhas (*leading* de 12.0 pt) e fontes originais (`PopulationZeroBB`, `Palatino Linotype`).
  - **Deduplicação de Camadas e Des-hifenização:** Remoção automática de textos duplicados por *drop-shadow* de PDF e reunião de palavras translineadas em margens de coluna.
  - **Motor Universal de Conversão (`batch_convert_to_md_jsonl.py`):** Suporte genérico para qualquer pasta ou arquivo PDF com saída em `.md`, `.txt` e `.jsonl` para IA.
- **book-formatter (v0.13.0-beta):**
  - **Segmentação de Regras para IA, RAG e MCP:** Script `scripts/export_rules_for_ai.py` que fragmenta livros em datasets JSONL para RAG, datasets para fine-tuning e arquivos por categorias (`combat.md`, `spells.md`, etc.) para uso em ferramentas de MCP servers.
  - **Comunicação de Novos Glossários Formalizada via GitHub Issue:** Notificação ao usuário e proposta de inclusão no repositório oficial obrigatoriamente submetidas via issue.
  - **Manutenção e Atualização Contínua de Dependências:** `scripts/check_env.py --upgrade` para atualização automática de pacotes Python da skill.
  - **Aprendizado Contínuo & Criação Automática de Glossários:** Ao ler qualquer livro de sistema de RPG, o vocabulário mecânico é extraído e gravado na pasta `glossarys/` e na memória.
  - **Monitor de Versão e Atualização Automática:** Script `scripts/check_update.py` para detecção de novas versões publicadas no repositório remoto e atualização automática (`--upgrade`).
  - **Integração de Motores SOTA de IA e Utilitários de PDF:** Inclusão de Docling (IBM/DS4SD), Marker (Datalab), Unstructured, Nougat (Meta AI), Stirling-PDF, Nano-PDF e auditoria RAG inspirada em PDFtoGPT e AI-powered-PDF-agent.
  - **Diretrizes Rigorosas do Tradutor Profissional de Livros de RPG:** 5 mandamentos obrigatórios de fidelidade de tradução, preservação estrita da página original (sem recriar do zero), inviolabilidade numérica (`1d8` e `+2`), checklist de controle de qualidade e formato de entrega.
  - **Protocolo Code Mode, Grill-Me & Andrej Karpathy Skills:** Obrigatório executar tarefas de diagramação em etapas via Code Mode; instalação e uso compulsório das skills `mattpocock/grill-me` (entrevista profunda com o autor antes de executar) e `multica-ai/andrej-karpathy-skills` (engenharia mínima, sem suposições e com validação contínua).

---

## [1.13.0] - 2026-10-29

### Added / Adicionado
- **book-formatter (v0.8.0-beta):** nova skill de formatação e diagramação de livros de RPG.
  - **Instalação de ferramentas de leitura:** PDF com/sem OCR, TXT, DOCX, DOC, CSV/TSV, XLSX/XLS, HTML, EPUB e imagens com OCR, com matriz de formatos e engines de extração.
  - **Artefatos de entrega:** arquivo `.txt` com os textos, `.md` (Markdown) e `.pdf` devidamente diagramado/formatado (fiel ao original: imagens, colunas, fontes, títulos, recuos, parágrafos e número de páginas).
  - **Fluxo de diagramação:** 8 fases (Analisar PDF → Descobrir/Usar Fontes → Extrair Texto → Ensinar Vocabulário RPG → Traduzir em Lotes → Verificar Tradução → Diagramar → Auditar Final) baseado na metodologia de tradução/diagramação com IA paga (ChatGPT + plugin Adobe WORK).
  - **Scripts:** `scripts/check_env.py` (verificação de ambiente multiplataforma) e `scripts/convert_to_txt_md.py` (conversão para TXT/Markdown).
  - **Glossário:** `glossarys/glossary.md` com dicionário inicial de termos de RPG e gamers (futuros dicionários em breve).
  - **Glossário Sci-Fi (v0.2.0-beta):** Adicionado `glossarys/glossary-scifi.md` com termos de ficção científica, ciberpunk, space opera, militar, science fantasy e psionics, ampliando o dicionário de RPG e gamers da skill.
  - **Glossário de Terror (v0.3.0-beta):** Adicionado `glossarys/glossary-horror.md` com termos de terror cósmico, Lovecraft, survival horror, gothic horror e psionics, ampliando a coleção de dicionários da skill.
  - **Glossário Savage Worlds (v0.4.0-beta):** Adicionado `glossarys/glossary-savage-worlds.md` com termos do **Savage Worlds Adventure Edition (SWADE)** (conceitos, traits, perícias, combate, edges e cenários).
  - **Glossário Year Zero (v0.5.0-beta):** Adicionado `glossarys/glossary-year-zero.md` com termos do **Year Zero Engine (YZE)** (Forbidden Lands, Vaesen, Alien, Blade Runner, Twilight 2000, Mutant, The Walking Dead, Tales from the Loop, Electric State, etc.).
  - **Glossário do Mundo das Trevas (v0.6.0-beta):** Adicionado `glossarys/glossary-world-of-darkness.md` com glossário exclusivo do **Mundo das Trevas (World of Darkness)**, cobrindo **todas as suas franquias**.
  - **Nova Capacidade (v0.7.0-beta):** Criação de **Formulários e Fichas de RPG em PDF preenchíveis** (toolchain `fpdf2`/`reportlab`/`pdfcpu` e inspeção `pypdf`/`pdfplumber`).
  - **Glossário Pathfinder 2e (v0.8.0-beta):** Adicionado `glossarys/glossary-pathfinder-2e.md` com glossário de **Pathfinder 2ª Edição (PF2e)** (Classes, Feats/Dotações, Salvamentos, Ações, Condições, Mecânicas).

---

## [1.12.0] - 2026-10-28

### Added / Adicionado
- **youtube-to-md (v0.1.0-beta):** nova skill que converte vídeos soltos e playlists do YouTube em Markdown (metadados, descrição, capítulos e transcrição com timestamps clicáveis), com `_INDEX.md`, `manifest.json` e `_ALL.md` opcional. Ver [`youtube-to-md/SKILL.md`](youtube-to-md/SKILL.md).
- **master-of-foundryvtt (v0.16.0-beta):**

  - **Perfilador de Hardware (CPU, RAM e GPU/VRAM) & Governador Adaptativo Anti-Travamento (`scripts/hardware_governor.py`, `scripts/hardware_governor.mjs`, `scripts/check_env.py`, `scripts/convert_media.js`, `mcp/foundry_mcp_server.js`, `mcp/foundry_mcp_server.py` e Mandato 24 no `SKILL.md`):**
    - Verifica automaticamente o processador (`modelo da CPU` e `núcleos lógicos`), memória RAM (`Total`, `Livre`, `% em uso`) e GPU/VRAM (`VRAM Total`, `VRAM Livre` e se a GPU é integrada compartilhando RAM do sistema ou dedicada via `nvidia-smi`, Registro do Windows `HardwareInformation.qwMemorySize` e `lspci`).
    - Calcula o orçamento seguro (`max_workers`, `ffmpeg_threads`, `sharp_concurrency`, `batch_size`, `batch_delay_ms`) e aplica prioridade baixa no SO (`BELOW_NORMAL_PRIORITY_CLASS` / `nice(10)`) + guardião de RAM em tempo real para jamais travar a máquina operante.
    - Calcula o orçamento de VRAM do Canvas WebGL/PixiJS do Foundry VTT (`foundry_vram_canvas_budget`: resolução máxima de mapa `4096x4096` / `8192x8192` / `16384x16384`, limite de tiles WebM animados e qualidade WebP).
- **website-for-markdown (v0.3.0-beta):**
  - **Motor Nativo de Crawling Recursivo Local (`scripts/scrape_to_md.py`):** Varredura recursiva em largura (BFS) sem depender de API externa, trava automática de escopo por prefixo de URL (`get_scope_prefix`), modo HTTP multi-thread rápido (`--fast` / `--workers`) com fallback Playwright, limpeza cirúrgica de DOM (`#layout-content`, `article`, `main`), reescrita de links internos (`.php`/`.html` para `.md`), filtros regex (`--include`/`--exclude`), *resume cache* e geração de `_INDEX.md` + `crawl_manifest.json`.
  - **Perfilador Automático de Hardware & Controle Eco de CPU/RAM (`detect_hardware_budget`):** Detecta modelo do processador, núcleos lógicos, RAM total e RAM livre da máquina operante antes de iniciar, define prioridade baixa no SO (`BELOW_NORMAL_PRIORITY_CLASS` / `nice(10)`), limita threads de forma conservadora (~15-20% da CPU), faz streaming em micro-lotes a partir do disco e pausa com `gc.collect()` caso a RAM ultrapasse 78%.
- **website-for-skill (v0.3.0-beta):**
  - **Orquestração de Portais Multipágina e Preservação de Links (`Scripts/build_skill.py`):** Repasse completo de parâmetros de crawling (`--crawl`, `--fast`, `--max-pages`, `--max-depth`, `--include`, `--exclude`, `--from-dir`, `--delay-ms`, `--max-ram-percent`), preservação dos nomes semânticos em `chapters/` para manter links internos funcionais, geração de `chapters/_INDEX.md` em streaming de baixo uso de memória (evitando colisão com `index.md` no Windows) e agrupamento inteligente por categoria no `SKILL.md`.
- **php-dev-expert (v0.6.0-beta):**
  - **Documentação de POO em PHP em [`php-dev-expert/OOP/`](php-dev-expert/OOP/README.md)** (4 módulos + índice, cobrindo as aulas `#01` a `#15` da playlist, com extensão para PHP 8.x).
  - **Acervo Completo de 31 Plataformas de CMS, LMS, E-Commerce, Helpdesk, Faturamento, Redes Sociais, Analytics e Ferramentas em PHP em [`php-dev-expert/cms/`](php-dev-expert/cms/README.md) (`2.501 páginas`):** [`wordpress`](php-dev-expert/cms/wordpress/_INDEX.md) (452 págs), [`joomla`](php-dev-expert/cms/joomla/_INDEX.md) (322 págs), [`craftcms`](php-dev-expert/cms/craftcms/_INDEX.md) (249 págs), [`octobercms`](php-dev-expert/cms/octobercms/_INDEX.md) (155 págs), [`blesta`](php-dev-expert/cms/blesta/_INDEX.md) (100 págs), [`matomo`](php-dev-expert/cms/matomo/_INDEX.md) (96 págs), [`opencart`](php-dev-expert/cms/opencart/_INDEX.md) (90 págs), [`ossn`](php-dev-expert/cms/ossn/_INDEX.md) (66 págs), [`invoiceninja`](php-dev-expert/cms/invoiceninja/_INDEX.md) (62 págs), [`invoiceplane`](php-dev-expert/cms/invoiceplane/_INDEX.md) (61 págs), [`livehelperchat`](php-dev-expert/cms/livehelperchat/_INDEX.md) (61 págs), [`zenbership`](php-dev-expert/cms/zenbership/_INDEX.md) (61 págs), [`elgg`](php-dev-expert/cms/elgg/_INDEX.md) (60 págs), [`formalms`](php-dev-expert/cms/formalms/_INDEX.md) (60 págs), [`moodle`](php-dev-expert/cms/moodle/_INDEX.md) (60 págs), [`humhub`](php-dev-expert/cms/humhub/_INDEX.md) (54 págs), [`mywebsql`](php-dev-expert/cms/mywebsql/_INDEX.md) (51 págs), [`htmlpurifier`](php-dev-expert/cms/htmlpurifier/_INDEX.md) (50 págs), [`openwebanalytics`](php-dev-expert/cms/openwebanalytics/_INDEX.md) (50 págs), [`oscommerce`](php-dev-expert/cms/oscommerce/_INDEX.md) (50 págs), [`freescout`](php-dev-expert/cms/freescout/_INDEX.md) (49 págs), [`phpmyadmin`](php-dev-expert/cms/phpmyadmin/_INDEX.md) (48 págs), [`eventschedule`](php-dev-expert/cms/eventschedule/_INDEX.md) (41 págs), [`maianmedia`](php-dev-expert/cms/maianmedia/_INDEX.md) (40 págs), [`roundcube`](php-dev-expert/cms/roundcube/_INDEX.md) (39 págs), [`subrion`](php-dev-expert/cms/subrion/_INDEX.md) (24 págs), [`jcow`](php-dev-expert/cms/jcow/_INDEX.md) (15 págs), [`afterlogic`](php-dev-expert/cms/afterlogic/_INDEX.md) (13 págs), [`mibew`](php-dev-expert/cms/mibew/_INDEX.md) (10 págs), [`kohana`](php-dev-expert/cms/kohana/_INDEX.md) (8 págs) e [`x2crm`](php-dev-expert/cms/x2crm/_INDEX.md) (4 págs).
  - **Documentação Conceitual, Histórica e Comparativa de Frameworks PHP em [`php-dev-expert/frameworks/doc/`](php-dev-expert/frameworks/doc/README.md)** + **10 Frameworks PHP Documentados Localmente em Markdown** ([`laravel`](php-dev-expert/frameworks/laravel/_INDEX.md), [`symfony`](php-dev-expert/frameworks/symfony/_INDEX.md), [`yii`](php-dev-expert/frameworks/yii/_INDEX.md), [`spiral`](php-dev-expert/frameworks/spiral/SKILL.md), [`codeigniter`](php-dev-expert/frameworks/codeigniter/_INDEX.md), [`fuelphp`](php-dev-expert/frameworks/fuelphp/_INDEX.md), [`slim`](php-dev-expert/frameworks/slim/_INDEX.md), [`flightphp`](php-dev-expert/frameworks/flightphp/_INDEX.md), [`fatfree`](php-dev-expert/frameworks/fatfree/_INDEX.md) e [`web-framework`](php-dev-expert/frameworks/web-framework/_INDEX.md)).
  - **Documentação Oficial Completa de 6 Servidores Web em [`php-dev-expert/servers/`](php-dev-expert/servers/):** [`caddy-web-server`](php-dev-expert/servers/caddy-web-server/_INDEX.md), [`apache-server/2.4`](php-dev-expert/servers/apache-server/2.4/_INDEX.md), [`apache-server/2.2`](php-dev-expert/servers/apache-server/2.2/_INDEX.md), [`lightspeed-server`](php-dev-expert/servers/lightspeed-server/_INDEX.md), [`nginx-server`](php-dev-expert/servers/nginx-server/_INDEX.md) e [`iis-server`](php-dev-expert/servers/iis-server/_INDEX.md).
  - **Documentação Oficial do Bootstrap por Versão em [`php-dev-expert/bootstrap/`](php-dev-expert/bootstrap/README.md):** [`3.4`](php-dev-expert/bootstrap/3.4/_INDEX.md) (27 págs), [`4.6`](php-dev-expert/bootstrap/4.6/_INDEX.md) (106 págs), [`5.3`](php-dev-expert/bootstrap/5.3/_INDEX.md) (162 págs) e [`6.0`](php-dev-expert/bootstrap/6.0/_INDEX.md) (182 págs).
  - **Documentação Modular Completa de Arquitetura PHP MVC em [`php-dev-expert/MVC/`](php-dev-expert/MVC/README.md):**
    - 6 guias interligados cobrindo Front Controller (`public/index.php`), Nginx/Apache rewrite, Composer PSR-4, Container DI com Auto-Wiring, Router + Middlewares, Controllers enxutos, objetos `Request`/`Response`, DTOs, Single-Action Controllers (`__invoke` / ADR), camada Model dividida em Entidades/Enums + Services + Repositories com PDO seguro (anti-SQLi e transações), camada View com Layouts + anti-XSS + `CsrfMiddleware` + APIs JSON, evolução sintática do PHP 7.4 ao PHP 8.5 (`readonly class`, Property Hooks, Asymmetric Visibility, Pipe Operator `|>`), comparativo Laravel/Symfony/FlightPHP/Slim, Anti-Patterns e testes unitários com PHPUnit.
  - **Segurança Crítica & Mitigação PHP2Shell (`CVE-2026-109618` e `CVE-2026-109619`) em [`php-dev-expert/security-cves.md`](php-dev-expert/security-cves.md):**
    - Análise de causa raiz no Zend Engine: corrupção de memória por `longjmp()` (`zend_bailout`) em erros Out-Of-Memory com estruturas parcialmente inicializadas (`CVE-2026-109618`) e *Use-After-Free* (UAF) por estado global obsoleto (`session.upload_progress`) em workers persistentes (`CVE-2026-109619`).
    - Contexto de descoberta (agosto de 2026) pelas equipes da Calif e Wiz em parceria com a OpenAI (*Patch the Planet*), utilizando auditoria assistida por IA.
    - Diretrizes de prevenção para **PHP 8.2+** (`>= 8.2.35`, `>= 8.3.36`, `>= 8.4.27`, `>= 8.5.12` e contenção sem atualização imediata), blindagem em camadas para **PHP 8.1 ou menor** sem possibilidade de atualização de versão (backports LTS, `session.upload_progress.enabled = 0` no `php.ini` global, `php_admin_flag` no PHP-FPM, controle de limites multipart/memória e bloqueio no Nginx/WAF) e **protocolos específicos para servidores Docker com PHP** (`docker-compose.yml` sem rebuild, `Dockerfile`, cgroups e hotfix zero-downtime via `USR2`/`USR1`).
  - **Base Completa do Manual Oficial do PHP (`pt_BR`) em [`php-dev-expert/php-docs/`](php-dev-expert/php-docs/_INDEX.md):** 11.838 páginas oficiais convertidas para Markdown com links internos preservados (`.md`), `_INDEX.md` categorizado e `crawl_manifest.json`.

---

## [1.11.0] - 2026-10-27

### Added / Adicionado
- **master-of-foundryvtt (v0.15.0-beta):**
  - **Diagnóstico & Resiliência na Foundry Package Release API (`guides/publishing-packages.md`):**
    - Protocolo de captura explícita de status HTTP e resposta do servidor para a API oficial do Foundry VTT (`https://foundryvtt.com/_api/packages/release_version/`).
    - Proibição do uso de `curl -s` isolado para eliminar falsos positivos (exit code 0 em HTTP 400, 401 e 429).
    - Exemplos com `curl -w "\nHTTP_STATUS:%{http_code}" -s -S` e verificação estrita de HTTP 200.
    - Notificação com `::warning::` em vez de skip silencioso caso `FOUNDRY_RELEASE_TOKEN_*` ou `FOUNDRY_API_TOKEN` estejam ausentes nos Secrets.
  - **Atualização do Workflow Template (`templates/github/workflows/release.yml`):**
    - Suporte padronizado para secrets de release com tratamento de erro e status HTTP transparente.

---

## [1.10.0] - 2026-10-27

### Added / Adicionado
- **master-of-foundryvtt (v0.14.0-beta):**
  - **Mandato 22 (Protocolo Interativo de Release, Versionamento & Publicação):** Sempre que o desenvolvimento de um módulo ou sistema do Foundry VTT for concluído e aprovado pelo desenvolvedor, o agente obrigatoriamente questiona de forma interativa sobre o incremento de versão semântica (Patch, Minor ou Major), geração de commit e tag Git, publicação da GitHub Release com assets compactados (`module.zip`/`system.zip`) e disparo de atualização oficial no diretório do Foundry VTT via API de Release.
  - **Mandato 23 (Protocolo de Wiki Técnica & Documentação Minuciosa):** Mandato inegociável de criar ou atualizar `WIKI.md` (ou diretório `wiki/`) com manuais minuciosos de uso para Mestres e Jogadores, referência completa de APIs/métodos expostos com JSDoc e exemplos de macro, catálogo de hooks, arquitetura de DataModels (`TypeDataModel`) e troubleshooting.
  - **Novo Guia Técnico:** Adicionado [`master-of-foundryvtt/guides/wiki-and-release-lifecycle.md`](master-of-foundryvtt/guides/wiki-and-release-lifecycle.md).

---

## [1.9.0] - 2026-10-25

### Added / Adicionado
- **master-of-foundryvtt (v0.12.0-beta):**
  - **Servidor MCP Nativo Oficial Unificado (`master-of-foundryvtt-mcp`):** Controle completo e auto-suficiente de Foundry VTT em Node.js (atores, itens, cenas, tabelas, macros, compêndios, baralhos de cartas, playlists e journals/handouts). Módulos de terceiros (`ninjos`, `laurigates`, `adambdooley`) foram descontinuados/removidos.
  - **Engenharia Reversa Estática & Remota (Git):** Ferramenta `reverse_engineer_target` com clonagem e análise de código de módulos e sistemas desinstalados do GitHub (ex: JB2A, Sequencer, Item Piles) e inspeção do Core.
  - **Inspeção de Topologia (SO, Nuvem e Docker):** Detecção de Windows/macOS/Linux, instâncias locais, The Forge, Molten, containers Docker e recomendação oficial de VPS Hostinger especializada com 20% de desconto.
  - **Mandatos de Qualidade:**
    - Mandato 18: Verificação, teste de sintaxe (`node -c`) e revisão obrigatória antes de qualquer entrega.
    - Mandato 19: UI com Bootstrap prefixado (`.yze-btn-primary`, `.yze-card`), paleta padrão de 9 tons e bibliotecas de ícones aprovadas (Game-Icons.net, RPG Awesome, Font Awesome, Bootstrap Icons, Get Social).
    - Mandato 20: Modelagem estatística e probabilidade de dados com AnyDice antes da conversão para a classe `Roll`.
    - Comentários de código estritamente bilíngues (Inglês e Português).
- **Atualização de Versão das Skills (v0.2.0-beta & v1.1.0):**
  - Atualizadas para `v0.2.0-beta`: `docker-master`, `docs-for-markdown`, `docs-for-skill`, `image-to-prompt`, `php-dev-expert`, `python-dev-expert`, `website-for-markdown`, `website-for-skill`.
  - Atualizada para `v1.1.0`: `humanizer-plus`.
  - Adicionado a todas as skills o Protocolo de Feedback Proativo com abertura autônoma de Issues no GitHub (`gh issue create`), protocolo de verificação e revisão mandatória, e comentários de código bilíngues.

---

## [1.8.0] - 2026-10-25

### Added / Adicionado
- **Nova Skill: `humanizer-plus` (v1.0.0):**
  - Skill universal de humanização e desmarcação de IA para qualquer arquivo ou código (purga de ZWSP, normalização tipográfica, remoção de comentários óbvios, purga de metadados em mídias com ExifTool, e reescrita natural sem vícios de LLM).
  - Vigilância contínua com atualização de regras a partir do upstream `blader/humanizer`.
- **master-of-foundryvtt (v0.11.0-beta):**
  - **Mandato Obrigatório 14 (Humanização, Código Limpo & Anti-Detecção):**
    - Protocolo de saneamento de marcas determinísticas (remoção de zero-width codepoints `U+200B`, `U+FEFF`, normalização de aspas tipográficas e limpeza de metadados geradores).
    - Diretrizes de código JavaScript idiomático e conciso para macros e módulos (early returns, sem comentários didáticos óbvios, sem cabeçalhos de IA).
    - Eliminação de vícios narrativos de IA (slop de RPG) em diários e compêndios de itens/atores com injeção de voz natural de narrador.
  - **Otimização e Conversão de Mídias (Mandato 15 & Guia Técnico):**
    - Conversão automática para `.webp` (95% de qualidade, preservando SVG) e `.webm` (VP9/Opus, 95% de qualidade para animações e áudio).
    - Guia técnico completo em `guides/media-optimization-and-conversion.md` e script `scripts/convert_media.js`.
  - **Guia Completo de Publicação de Pacotes no Foundry VTT:**
    - Documentação completa em `guides/publishing-packages.md` cobrindo empacotamento, GitHub Actions / CI-CD, submissão ao diretório oficial e boas práticas de distribuição.
  - **Bases de Conhecimento Especializadas Ingeridas:**
    - **Savage Worlds (SWADE):** Artigos do Mestre Charles Corrêa (`rpg.charlescorrea.com.br`), prompts de IA (`RPGPlus`), cenários da Odyssey Publicações e catálogo oficial Pinnacle Entertainment Group (PEGinc).
    - **D&D 5e:** D&D 5e SRD API (`docs.dnd5eapi.co`), ecossistema 5eTools e suíte Plutonium / TheGiddyLimit.
    - **Pathfinder 2e:** Archives of Nethys (`2e.aonprd.com`), PF2 SRD PT-BR e d20PFSRD.
    - **Year Zero Engine & Free League:** YZE SRD oficial, análise editorial Odyssey Pub, VTT hub e catálogo completo de jogos (Alien, Blade Runner, Vaesen, Twilight: 2000, Forbidden Lands, Coriolis, Mutant, The Walking Dead, Tales from the Loop, Electric State, The One Ring, Symbaroum, Pirate Borg, Outgunned, Dragonbane, Mörk Borg, Cy_Borg).
    - **Daggerheart:** SRD oficial, licença DPCGL 2.0 e Homebrew Kit oficial da Darrington Press.
  - **Scripts Utilitários Adicionados:**
    - `scripts/sanitize_content.py` e `scripts/sanitize_content.js` para saneamento e humanização em lote.
    - `scripts/convert_media.js` para otimização de mídias com 95% de qualidade.

---

## [1.7.0] - 2026-10-24

### Added / Adicionado
- **master-of-foundryvtt (v0.10.0-beta):**
  - **Protocolo Obrigatório 13: Code Mode & Sandbox Orchestration (CodeAct):**
    - Adotado o paradigma estrito de Code-as-Action para Foundry VTT, economizando tokens contextuais através de filtragem e processamento em memória via scripts em sandbox (Node.js/Python).
    - Validação sintática e de lógica antes da entrega de qualquer macro, função ou patch.
    - Operações programáticas em lote via MCP (`master-of-foundryvtt-mcp`, `ninjos-foundry-mcp`).
    - Consulta contínua à documentação oficial (`kb/`, `versions/`) e inspeção em tempo real com ferramentas de engenharia reversa do REA (`rea-agents`).
  - **Guia Operacional Bilíngue:**
    - Adicionado [guides/code-mode-sandbox-orchestration.md](master-of-foundryvtt/guides/code-mode-sandbox-orchestration.md).
  - **Verificação Semanal de Atualizações & Auto-Update:**
    - Script [`scripts/check_skill_updates.py`](master-of-foundryvtt/scripts/check_skill_updates.py) e Mandato 12 atualizado para checar novas versões semanalmente, notificar o desenvolvedor e executar a atualização automaticamente.

---

## [1.6.0] - 2026-10-23

### Added / Adicionado
- **Governança de Versão por Skill (`VERSION` & SemVer):**
  - Implementado arquivo `VERSION` obrigatório em todas as skills do repositório (`master-of-foundryvtt`, `docker-master`, `php-dev-expert`, `python-dev-expert`, `image-to-prompt`, `docs-for-markdown`, `docs-for-skill`, `website-for-markdown`, `website-for-skill`).
  - Estabelecido que todas as skills iniciam seu ciclo com versionamento explícito e sufixo de maturidade **Beta** (ex: `0.9.0-beta` para `master-of-foundryvtt` e `0.1.0-beta` para as demais).
  - Diretiva mandatória nos `SKILL.md` para que agentes e usuários leiam o arquivo `VERSION` para identificar a versão ativa e avisar o operador sobre novidades e atualizações.
- **Changelogs Dedicados por Skill (`<skill>/CHANGELOG.md`):**
  - Cada skill do repositório passa a ter seu próprio arquivo `CHANGELOG.md` detalhado, permitindo rastreamento granular do ciclo de vida sem inflar o histórico de outras skills.
  - Histórico do `master-of-foundryvtt` detalhado desde a sua criação, cobrindo motores de RPG do Tio Nitro, engenharia reversa do v14, REA, servidor MCP nativo e banco de 100+ sistemas.
- **Padronização de Git Tags por Skill:**
  - Definida convenção de tags no formato `<nome-da-skill>-v<versao>` (ex: `master-of-foundryvtt-v0.9.0-beta`), além das tags globais de repositório (`v1.6.0`).
- **Detecção de Instalação Existente e Alerta de Sobrescrita Consciente (Mandato 11):**
  - Protocolo para verificar se a skill já está presente no projeto local ou globalmente (`~/.gemini/config/skills/`, `~/.claude/skills/`, `~/.agents/skills/`), emitindo alerta transparente antes de atualizar/reinstalar e preservando memórias locais (`memory/`).
- **Motores de Regras do Tio Nitro (`systems/07-generic-and-rules-light.md`):**
  - Ingestão completa das mecânicas, regras e arquitetura de dados dos sistemas de Nitro: **3d6World**, **2d6World**, **Pocket 2d6World**, **2d10Solo** e **2d6Solo**.
- **Compêndio de 60 Engines de RPG para Engenharia Reversa (`kb/09-rpg-engines-and-mechanics.md`):**
  - Guia aprofundado com matriz técnica cobrindo 60 motores de RPG (resolução de dados, esquemas de dados, hooks e padrões de implementação no Foundry VTT).
- **Engenharia Reversa Completa do Core v14.369 (`kb/08-core-reverse-engineering-v14.md`):**
  - Mapeamento detalhado dos pacotes internos do Foundry v14 (`@foundryvtt/foundryvtt`, `@foundryvtt/commons`, ESM, DataModels, ApplicationV2).
- **Suporte a Engenharia Reversa com REA (`guides/reverse-engineering.md`):**
  - Integração com `rea-agents` (REA MCP/CLI), setup de ambiente automatizado (`scripts/setup_dev_env.py`) e diretório de memórias locais persistentes (`memory/learnings.md`).
- **Hierarquia e Protocolo de Ícones Padrão (Mandato 9):**
  - Prioridade mandatória para ícones core do Foundry (`icons/...`), ícones dedicados de sistemas e fallback seguro para SVGs padrão (`icons/svg/...`).
- **Integração no README Geral:**
  - Tabela bilíngue de skills no `README.md` atualizada com colunas dedicadas para Versão, Status (Beta) e links diretos para a documentação e para o `CHANGELOG.md` de cada skill.

### Changed / Alterado
- **Remoção de Travas de Engenharia Reversa:** Atualização das diretrizes para encorajar análise e inspeção de código e APIs do core e de sistemas para maior precisão no desenvolvimento.
- **Configuração do Workspace:** Inclusão de novos atalhos e padronização de configurações no ambiente.

---

## [1.5.0] - 2026-10-18

### Added / Adicionado
- **Servidor MCP Nativo (`master-of-foundryvtt-mcp`):**
  - Implementado servidor MCP autônomo e sem dependências externas em Node.js (`mcp/foundry_mcp_server.js`) e Python (`mcp/foundry_mcp_server.py`).
  - Suporte completo a geração e manipulação de: Atores, Itens, Cenas (paredes, iluminação, portas), Combates, Playlists de som, Baralhos de cartas e Compêndios.
  - Conexão e sincronização direta com instâncias ativas do Foundry VTT e mundos locais.
  - Manual passo a passo de instalação para Antigravity IDE, Claude Desktop, Claude Code e Cursor (`mcp/INSTALLATION.md`).
- **Guia de Armadilhas Automáticas & Gatilhos (`guides/automated-traps-and-triggers.md`):**
  - Documentação de integração bilíngue para o motor de efeitos visuais **Sequencer** e o motor de gatilhos em tiles **Monk's Active Tile Triggers (MATT)**.
  - Mapeamento de dependências e pacotes recomendados (`JB2A`, `Item Piles`, `Automated Animations`, `Token Magic FX`).
- **Mandato 8 para Agentes de IA:**
  - Protocolo obrigatório de esclarecimento interativo, ingestão de livros/manuais e escopo transparente antes da criação de qualquer recurso de jogo.
- **Expansão do Catálogo para +100 Sistemas de RPG:**
  - Adição de novos sistemas: Cosmere RPG, Mörk Borg, Cy_Borg, Star Wars FFG, Star Trek Adventures, Traveller, Starfinder, Achtung! Cthulhu 2d20, Crônicas RPG, Sword World 2.5, Shinobigami, Wilderfeast, Mythic GME e HERO System.
- **Suporte Oficial à Loja do Foundry VTT:**
  - Diretriz e ferramentas para pesquisa de conteúdo comercial e módulos licenciados (`https://www.foundryvtt.store/search?q=...`).

### Changed / Alterado
- **Assinatura e Atribuição:** Atualizada a assinatura nos metadados de geração para *"Master of Foundry VTT MCP by Mestre Charles Corrêa - rpg.charlescorrea.com.br"*.
- **Compatibilidade v14:** Ajustada tipagem de resultados de tabelas roláveis (`RollTable`) para formato string `text` em conformidade com o DataModel do Foundry v12–v14.
- **Configuração Git:** Criação do `.gitignore` para preservar a pasta local `.agents/`.

---

## [1.4.0] - 2026-09-10

### Added / Adicionado
- **Skill `php-dev-expert`:** Especialista Sênior em PHP (7.4 a 8.5), focada em arquitetura moderna, design patterns (MVC, ADR), segurança e integração com frameworks (Laravel/Symfony). Implementada regra crítica para detecção proativa da versão do PHP.
- **Skill `python-dev-expert`:** Especialista em Python (3.x a 3.16), focada em tipagem avançada, Web (Django 6.1/FastAPI), Scripting e Data Science. Conta com automação inteligente para validar a versão do Python instalada no host.
- **Skill `docker-master`:** Especialista DevOps em orquestração Docker, multi-stage builds e ambientes rootless. Destaque para adaptação dinâmica do Docker Compose (V2) e detecção invisível do Sistema Operacional (Windows/Mac/Linux) para bind mounts perfeitos. Adicionado mapeamento do ecossistema Cloud (Hub, Scout, Build).

---

## [1.3.1] - 2026-09-09

### Added / Adicionado
- **Guia de Ferramentas CLI (`guides/cli-tools.md`):** Documentação completa do `@foundryvtt/foundryvtt-cli` (`fvtt`) e `fvtt-world-cli` para desempacotar (`unpack`) e empacotar (`pack`) compêndios binários em fontes YAML/JSON para controle de versão no Git e CI/CD.
- **Diagnóstico no `check_env.py`:** Verificação automática de instalação de ferramentas de linha de comando (`fvtt` e `fvtt-world-cli`).
- **Nomenclatura Localizada de Sistemas:** Inclusão do título oficial em português para **Perigos & Princesas (*Perils & Princesses*)**.

### Fixed / Corrigido
- **Diagrama Mermaid em `cli-tools.md`:** Corrigida sintaxe de arestas com aspas explícitas para compatibilidade total com o parser Mermaid 11.15+.
- **Classificação de Daggerheart:** Reclassificado com precisão para a categoria de **Fantasia Heroica & Duality Dice System (2d12 Hope & Fear)**, esclarecendo que não utiliza o motor Powered by the Apocalypse (PbtA).
- **Simetria Bilíngue:** Sincronização 100% espelhada entre as seções em inglês e português do `SKILL.md` e `systems/README.md`.

---

## [1.3.0] - 2026-09-09

### Added / Adicionado
- **Integração com Servidores MCP (`mcp/README.md`):**
  - Suporte e templates de configuração para `ninjos-foundry-mcp`, `foundryvtt-mcp` e `adambdooley/foundry-vtt-mcp`.
  - Protocolo de intervenção do desenvolvedor e solicitação de credenciais (`User Data Path`, URL/porta, admin key, mundo ativo).
- **Base de Conhecimento de +60 Sistemas de RPG (`systems/`):**
  - Guias detalhados por categoria: D20/Fantasia Heroica, Storyteller/Mundo das Trevas, Investigação/Horror Cósmico, Year Zero Engine, Sci-Fi/Cyberpunk, Narrativos/PbtA/FitD e Genéricos/Regras Customizadas.
  - Links oficiais de repositórios, ganchos (`Hooks`), armadilhas de migração e modelos de dados.
- **Diretriz de Descoberta Dinâmica de Sistemas:**
  - Protocolo obrigatório para agentes de IA buscarem sistemas não catalogados no diretório oficial [https://foundryvtt.com/packages/systems](https://foundryvtt.com/packages/systems).
- **Guias da API do Foundry VTT v8 até v14 (`versions/`):**
  - Documentação limpa e estruturada sem artefatos de concatenação da navegação JSDoc.
- **Base de Conhecimento Operacional do Foundry (`kb/`):**
  - Capítulos 01 a 06 cobrindo Hospedagem, Iluminação/Visão, Atores/Tokens, Rolagens, WebRTC e Compêndios.
- **Rotina de Atualização Mensal (`scripts/update_foundry_docs.py`):**
  - Script automatizado e instruções para agendamento periódico via `/schedule`.

---

## [1.2.0] - 2026-09-09

### Added / Adicionado
- **Skill `image-to-prompt`:**
  - Skill de engenharia reversa visual de imagens para prompts detalhados bilíngues (EN / PT-BR) otimizados para geradores de imagem como Sora, Midjourney, Nano Banana, DALL-E 3 e Stable Diffusion.
- **Estrutura Inicial de `master-of-foundryvtt`:**
  - Criação da pasta da skill com os cinco mandatos iniciais para agentes de IA por Charles Corrêa.

---

## [1.1.0] - 2026-09-09

### Added / Adicionado
- **Protocolo de Auto-Correção e Recuperação Autônoma:**
  - Diretriz global nos `README.md` e `SKILL.md` exigindo que o agente diagnostique falhas, execute correções iterativas e solicite permissão formal para instalação de pacotes extras.
- **Skills de Documentação & Web:**
  - `docs-for-markdown`: Pipeline para converter qualquer documento em Markdown estruturado.
  - `docs-for-skill`: Pipeline para transformar manuais de regras e APIs em skills prontas para agentes.
  - `website-for-markdown`: Extração limpa de conteúdo web para markdown sem ruídos.
  - `website-for-skill`: Raspagem e conversão de portais completos em skills modulares.

---

## [1.0.0] - 2026-09-09

### Added / Adicionado
- Lançamento inicial do repositório **Skills AI** por Charles Corrêa.
- Arquitetura de micro-unidades de conhecimento com `SKILL.md`, `cheatsheet.md`, `glossary.md` e `patterns.md`.
- Suporte a multi-agentes: Antigravity IDE, Claude Code, GitHub Copilot CLI, Hermes Agent, Gemini, Orca, Kilo, NVIDIA e Ollama.
