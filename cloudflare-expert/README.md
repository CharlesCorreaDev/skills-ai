# 🟠 Cloudflare Expert (`v0.0.3-beta.1`)

> **Idioma / Language:** 🇧🇷 Português | [🇺🇸 English](README.en.md)
> **Autor:** Charles Corrêa · **Versão:** [`0.0.3-beta.1`](VERSION) (Beta) · **Licença:** MIT

Especialista completo em **todos os serviços da Cloudflare** ([developers.cloudflare.com](https://developers.cloudflare.com/)), com foco especial em **extrair o máximo do Plano Gratuito (Free Tier)** para DNS, segurança de borda, Zero Trust, armazenamento S3 sem egress e computação serverless.

---

## 🎯 Destaques do Plano Gratuito (Free Tier) Cobertos

- **Rede & Segurança:** DNS autoritativo ilimitado, DDoS unmetered, SSL Universal + Origin CA (15 anos), 5 regras WAF customizadas, Bot Fight Mode e Cache Rules.
- **Zero Trust:** Tunnels `cloudflared` ilimitados + Cloudflare Access / Gateway para **até 50 usuários grátis**.
- **Serverless & Dados:** **Cloudflare Pages** (sites e bandwidth ilimitados), **Workers** (100k req/dia), **R2** (10 GB S3 + zero taxa de egress), **D1** (5 GB SQLite), **KV** (1 GB), **Hyperdrive**, **Email Routing** e **Turnstile**.

---

## 🛠️ Utilitários & Templates Inclusos

| Arquivo | Função |
| :--- | :--- |
| [`scripts/cf_doctor.py`](scripts/cf_doctor.py) | Audita CLIs (`wrangler`, `cloudflared`, `terraform`, `tofu`) e sonda DNS/TLS/edge `cf-ray` de um domínio (`--json`). |
| [`templates/wrangler.toml`](templates/wrangler.toml) | Configuração pronta de Worker com bindings para R2, D1, KV, Hyperdrive e Queues. |
| [`templates/cloudflared-config.yml`](templates/cloudflared-config.yml) | Configuração pronta de Zero Trust Tunnel multi-serviço (HTTPS, Grafana, SSH). |

---

## 📚 Guias de Referência (`references/`)

1. [Mapa do Plano Gratuito (Free Tier Max) & Arquitetura](references/plano-gratuito-maximo-e-arquitetura.md)
2. [Guia Prático `$0/mês`: O Que Usar para Subir Site, Sistema ou Jogo na Cloudflare](references/guia-deploy-gratuito-site-sistema-e-jogo.md)
3. [DNS, SSL/TLS Full Strict, Origin CA, WAF, DDoS & Cache](references/dns-ssl-waf-ddos-e-cache.md)
4. [Zero Trust, Cloudflare Tunnel (`cloudflared`), Access & WARP](references/zero-trust-tunnel-access-e-warp.md)
5. [Workers, Pages, R2, D1, KV, Queues & Hyperdrive](references/workers-pages-r2-d1-kv-queues-hyperdrive.md)
6. [Workers AI, Vectorize, Images, Stream, Turnstile & Email Routing](references/media-stream-images-turnstile-e-email.md)
7. [IaC (Terraform), Scoped API Tokens & Ecossistema](references/iac-terraform-api-tokens-e-ecossistema.md)

---

## Instalação / Installation

> Para instruções detalhadas, leia [`install.md`](install.md).

### 🐧 Linux
```bash
git clone https://github.com/CharlesCorreaDev/skills-ai.git
cp -r skills-ai/cloudflare-expert ~/.agents/skills/cloudflare-expert
npx skills@latest add CharlesCorreaDev/skills-ai --skill=cloudflare-expert
```

### 🍎 macOS
```bash
git clone https://github.com/CharlesCorreaDev/skills-ai.git
cp -r skills-ai/cloudflare-expert ~/.agents/skills/cloudflare-expert
npx skills@latest add CharlesCorreaDev/skills-ai --skill=cloudflare-expert
```

### 🪟 Windows (PowerShell)
```powershell
git clone https://github.com/CharlesCorreaDev/skills-ai.git
Copy-Item -Recurse -Force .\skills-ai\cloudflare-expert "$HOME\.agents\skills\cloudflare-expert"
npx skills@latest add CharlesCorreaDev/skills-ai --skill=cloudflare-expert
```
