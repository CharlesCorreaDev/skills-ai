# Changelog

## [0.0.6-beta.1] - 2026-12-10

### Fixed
- Regra **Zero Janelas Novas & Execução Sequencial** (Windows/Linux/macOS) e `headless-shim` (`CREATE_NO_WINDOW`) em scripts Python (#8, #9).

Todas as mudanças notáveis da skill `cloud-webops-architect` serão documentadas neste arquivo seguindo o padrão [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/) e [Semantic Versioning 2.0.0](https://semver.org/lang/pt-BR/).

## [0.0.5-beta.1] - 2026-12-09

### Adicionado
- **Guia Completo Supabase (`references/supabase-plataforma-selfhost-e-integracoes.md`):**
  - Arquitetura **Supabase Managed vs. Self-Hosted (Docker Open Source)** atrás de Nginx/`cloudflared` Tunnel + proteção do Studio com Cloudflare Access.
  - Platform, CLI (`supabase start`/`db diff`/`db push`), Branching, Integrations (Vercel, Cloudflare Workers, Terraform, Wrappers FDW), Security Advisor, Observability (`Logs Explorer`, `Query Performance`) e SDKs full-stack (`@supabase/supabase-js`, `@supabase/ssr` + Middleware, `supabase-py`, **`rafaelwendel/phpsupabase`**, **`GridPHP` Supabase Admin CRUD Builder** e PDO `:6543`).
- Atualização de `SKILL.md`, `README.md`, `README.en.md`, `references/fontes-oficiais-e-matriz-skills.md` e `VERSION` (`0.0.5-beta.1`).

---

## [0.0.4-beta.1] - 2026-12-09

### Adicionado
- **Guia Completo de DNS (`references/dns-arquitetura-resolucao-registros-e-seguranca.md`):**
  - Hierarquia e resolução iterativa/recursiva (Root, TLD, Autoritativo), protocolos UDP/TCP 53, DoT (853) e DoH (443).
  - Guia prático de registros (`A`, `AAAA`, `CNAME`/Flattening, `MX`, `TXT` SPF/DKIM/DMARC, `NS`, `SOA`, `PTR`, `CAA`, `SRV`), estratégia de TTL em migrações zero-downtime, Anycast/GeoDNS/Split-Horizon, **DNSSEC** e troubleshooting com `dig +trace`.
- Atualização de `SKILL.md`, `README.md`, `README.en.md`, `references/fontes-oficiais-e-matriz-skills.md` e `VERSION` (`0.0.4-beta.1`).

---

## [0.0.3-beta.1] - 2026-12-09

### Adicionado
- **Guia Completo Cloudflare (`references/cloudflare-waf-tunnel-workers-r2.md`):**
  - SSL/TLS **`Full (strict)`**, Cloudflare Origin CA, Authenticated Origin Pulls, DNS (`DNSSEC`, `CAA`), WAF Custom Rules, Rate Limiting, Cache Rules, Zero Trust Tunnel (`cloudflared` + Access), Workers/Pages (`wrangler`), **R2** (S3 sem egress), **Hyperdrive**, D1/KV/Queues e Terraform provider.
- **Template `templates/cloudflared-tunnel.yml`:** Ingress multi-serviço seguro (HTTPS, Grafana interno e SSH via Access sem porta pública).
- Atualização de `SKILL.md`, `README.md`, `README.en.md` e `VERSION` (`0.0.3-beta.1`).

---

## [0.0.2-beta.1] - 2026-12-09

### Adicionado
- **Guia Completo de Servidores Web & Proxies (`references/servidores-web-apache-litespeed-nginx-caddy-traefik.md`):**
  - Cobertura de **Apache HTTP Server (`httpd`/`apache2` MPM `event` + `mod_proxy_fcgi` + `HTTP/2`)**, **LiteSpeed Enterprise (`LSWS`) / OpenLiteSpeed (`OLS`, `LSCache`, `lsphp`, HTTP/3 QUIC, WebAdmin `:7080`)**, **Nginx**, **Caddy**, **Traefik**, **HAProxy** e **FrankenPHP**.
- **Template Apache Event Hardened (`templates/apache-event-phpfpm.conf`):** VirtualHost HTTPS/HTTP2 com `mod_proxy_fcgi` para PHP-FPM e headers de segurança.
- **Evolução do `scripts/infra_audit.py`:** Novo grupo `"web_servers"` detectando `nginx`, `apache2`, `httpd`, `caddy`, `traefik`, `haproxy`, `lswsctrl` e `frankenphp`.
- Atualização de `SKILL.md`, `README.md`, `README.en.md`, `references/fontes-oficiais-e-matriz-skills.md` e `VERSION` (`0.0.2-beta.1`).

---

## [0.0.1-beta.1] - 2026-12-09

### Adicionado
- Lançamento inicial em estágio **Beta (`0.0.1-beta.1`)** da suíte **Cloud, WebDev & ServerOps Architect**, autoria de **Charles Corrêa**.
- Topologia com **10 subagentes funcionais** e **5 portões obrigatórios** unificando desenvolvimento Web Full-Stack, administração Multi-Cloud e manutenção/otimização de servidores Linux e redes.
- **6 guias modulares em `references/`** integrando o ecossistema completo de skills (`docker-master`, `kubernetes-master`, `sql-expert`, `php-dev-expert`, `python-dev-expert`, `bootstrap-ux-ui-plus`, `code-mode-builder`, `mcp-builder`, `git-master`, `skill-builder-plus`, `web-navigator-pro`, `website-for-skill`, `website-for-markdown`, `docs-for-markdown`, `docs-for-skill`, `humanizer-plus`, `reverse-engineering-pro`).
- Scripts Python 3.9+ stdlib (`scripts/infra_audit.py` e `scripts/net_tls_probe.py`) e templates de produção (`templates/sysctl-web-tuning.conf`, `templates/nginx-hardened-proxy.conf`).
- Documentação bilíngue (`README.md`, `README.en.md` e `install.md`).
