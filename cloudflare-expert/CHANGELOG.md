# Changelog

## [0.0.4-beta.1] - 2026-12-10

### Fixed
- Regra **Zero Janelas Novas & Execução Sequencial** (Windows/Linux/macOS) e `headless-shim` (`CREATE_NO_WINDOW`) em scripts Python (#8, #9).

Todas as mudanças notáveis da skill `cloudflare-expert` serão documentadas neste arquivo seguindo o padrão [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/) e [Semantic Versioning 2.0.0](https://semver.org/lang/pt-BR/).

## [0.0.3-beta.1] - 2026-12-09

### Adicionado
- Passo a passo completo em [`references/guia-deploy-gratuito-site-sistema-e-jogo.md`](references/guia-deploy-gratuito-site-sistema-e-jogo.md) para publicar **sistemas privados com domínio personalizado e banco de dados** (painéis admin, financeiro, gestão de usuários) gratuitamente (`$0/mês`) usando `cloudflared` Tunnel / Custom Domains, Cloudflare Access (até 50 usuários), Cache Bypass obrigatório, validação `Cf-Access-Jwt-Assertion` e acesso DBA via `cloudflared access tcp`.

## [0.0.2-beta.1] - 2026-12-09

### Adicionado
- Novo guia prático [`references/guia-deploy-gratuito-site-sistema-e-jogo.md`](references/guia-deploy-gratuito-site-sistema-e-jogo.md) detalhando exatamente quais serviços gratuitos da Cloudflare usar (e limitações reais) para publicar:
  - **Sites estáticos/SPAs:** Pages + DNS + Universal SSL + Turnstile + Email Routing + R2 para assets `> 25 MiB`.
  - **Sistemas Web / APIs / SaaS:** arquitetura 100% serverless (Pages + Workers + D1 + R2 + KV + Access) e arquitetura híbrida zero-portas (`cloudflared` Tunnel + VPS/Docker + R2 + WAF + Cache Bypass).
  - **Jogos:** HTML5/WebGL/Godot/Unity no Pages + R2 (`COOP`/`COEP` para `SharedArrayBuffer` e workaround do limite de 25 MiB), multiplayer por turnos (Workers + D1), WebSockets gratuitos (`wss://` via Proxy/Tunnel vs. Durable Objects pagos) e servidores dedicados TCP/UDP (`cloudflared access tcp` vs. `DNS Only` para tráfego do jogo + Proxy para site/loja).

## [0.0.1-beta.1] - 2026-12-09

### Adicionado
- Lançamento inicial em estágio **Beta (`0.0.1-beta.1`)** da suíte **Cloudflare Expert**, autoria de **Charles Corrêa**.
- Topologia com **10 subagentes funcionais** e **5 portões obrigatórios** (`Full (strict)`, Free-Tier First, Scoped API Tokens, Origem Zero-Trust/`cloudflared` e Dry-Run prévio).
- **6 guias modulares (`references/`)** cobrindo todos os serviços da Cloudflare com destaque para o **Plano Gratuito**:
  - DNS, SSL/TLS, Origin CA, Authenticated Origin Pulls, WAF, Rate Limiting, DDoS, Cache Rules & Tiered Cache.
  - Zero Trust Tunnel (`cloudflared`), Access (até 50 usuários grátis), WARP & Gateway.
  - Workers, Pages, R2 (10 GB S3 sem egress), D1, KV, Queues, Durable Objects & Hyperdrive.
  - Workers AI, Vectorize, AI Gateway, Images, Stream, Turnstile & Email Routing.
  - Terraform (`cloudflare/cloudflare`), Scoped API Tokens e integração com o ecossistema.
- Script CLI `scripts/cf_doctor.py` e templates (`templates/wrangler.toml`, `templates/cloudflared-config.yml`).
- Documentação bilíngue (`README.md`, `README.en.md`, `install.md`).
