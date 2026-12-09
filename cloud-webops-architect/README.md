# 🌐 Cloud, WebDev & ServerOps Architect (`v0.0.5-beta.1`)

> **Idioma / Language:** 🇧🇷 Português | [🇺🇸 English](README.en.md)
> **Autor:** Charles Corrêa · **Versão:** [`0.0.5-beta.1`](VERSION) (Beta) · **Licença:** MIT

Suíte unificada de **Desenvolvimento Web Full-Stack**, **Administração Multi-Cloud (IaC/FinOps/IAM)** e **Manutenção & Otimização de Servidores Linux e Redes na Nuvem**, conectando 17 skills especialistas do ecossistema Skills AI em um único fluxo operacional.

---

## 🎯 Os 3 Pilares Integrados

1. **WebDev Orchestrator Full-Stack:** Frontend (`bootstrap-ux-ui-plus`), Backend (`php-dev-expert`, `python-dev-expert`), Dados/SQL (`sql-expert`), GitOps (`git-master`), MCP/Code Mode (`mcp-builder`, `code-mode-builder`), Scraping/QA E2E (`web-navigator-pro`), Documentação/Engenharia Reversa (`website-for-*`, `docs-for-*`, `humanizer-plus`, `reverse-engineering-pro`, `skill-builder-plus`).
2. **Administração Multi-Cloud & IaC:** AWS, GCP, Azure, OCI, DigitalOcean, Akamai/Linode, Magalu Cloud (`mgc`), Hostinger e Cloudflare com Terraform/OpenTofu, Ansible, IAM, Containers (`docker-master`, `kubernetes-master`) e FinOps.
3. **Servidores Linux, Web Servers & Redes na Nuvem:** Tuning de kernel (`sysctl` BBR/TCP), **Apache (MPM event)**, **LiteSpeed/OpenLiteSpeed (`LSCache`/HTTP3)**, **Nginx**, **Caddy**, **Traefik**, **HAProxy**, PHP-FPM, VPCs privadas, Cloudflare WAF/Tunnel, WireGuard/Tailscale, TLS/ACME, observabilidade SRE e Disaster Recovery.

---

## 🛠️ Scripts & Templates Inclusos

| Arquivo | Função |
| :--- | :--- |
| [`scripts/infra_audit.py`](scripts/infra_audit.py) | Audita CLIs de Cloud, IaC, Kubernetes, Containers, Rede e WebDev disponíveis localmente (`--json`). |
| [`scripts/net_tls_probe.py`](scripts/net_tls_probe.py) | Testa DNS, conectividade TCP, versão TLS e expiração de certificado SSL sem dependências externas (`--json`). |
| [`templates/sysctl-web-tuning.conf`](templates/sysctl-web-tuning.conf) | Tuning seguro de rede TCP BBR, filas de socket, inotify e proteção SYN para servidores web Linux. |
| [`templates/nginx-hardened-proxy.conf`](templates/nginx-hardened-proxy.conf) | Reverse proxy Nginx endurecido com TLS 1.2/1.3, HSTS, rate limit e headers de segurança. |

---

## 📚 Guias de Referência (`references/`)

1. [Orquestração WebDev Full-Stack & Pipeline de Skills](references/orquestracao-webdev-full-stack.md)
2. [Administração Multi-Cloud & IaC (Terraform, OpenTofu, Ansible, FinOps)](references/administracao-multi-cloud-e-iac.md)
3. [Servidores Linux, Manutenção Preventiva & Tuning](references/servidores-linux-manutencao-e-tuning.md)
4. [Servidores Web & Proxies (Apache, LiteSpeed/OLS, Nginx, Caddy, Traefik, HAProxy)](references/servidores-web-apache-litespeed-nginx-caddy-traefik.md)
5. [Redes na Nuvem, VPC, Cloudflare WAF/Tunnel, VPN & TLS](references/redes-nuvem-dns-cdn-vpn-e-firewall.md)
6. [DNS: Arquitetura, Resolução, Registros & DNSSEC](references/dns-arquitetura-resolucao-registros-e-seguranca.md)
7. [Cloudflare Completo (SSL Strict, WAF, Tunnel, Workers, R2 & Hyperdrive)](references/cloudflare-waf-tunnel-workers-r2.md)
8. [Supabase (Plataforma, Self-Hosting, Segurança, Observabilidade & PHP)](references/supabase-plataforma-selfhost-e-integracoes.md)
9. [Observabilidade SRE, Hardening & Disaster Recovery](references/observabilidade-sre-seguranca-e-dr.md)
10. [Matriz Completa de Skills Integradas & Fontes Oficiais](references/fontes-oficiais-e-matriz-skills.md)

---

## Instalação / Installation

> Para detalhes de instalação por agente, leia [`install.md`](install.md).

### 🐧 Linux
```bash
git clone https://github.com/CharlesCorreaDev/skills-ai.git
cp -r skills-ai/cloud-webops-architect ~/.agents/skills/cloud-webops-architect
npx skills@latest add CharlesCorreaDev/skills-ai --skill=cloud-webops-architect
```

### 🍎 macOS
```bash
git clone https://github.com/CharlesCorreaDev/skills-ai.git
cp -r skills-ai/cloud-webops-architect ~/.agents/skills/cloud-webops-architect
npx skills@latest add CharlesCorreaDev/skills-ai --skill=cloud-webops-architect
```

### 🪟 Windows (PowerShell)
```powershell
git clone https://github.com/CharlesCorreaDev/skills-ai.git
Copy-Item -Recurse -Force .\skills-ai\cloud-webops-architect "$HOME\.agents\skills\cloud-webops-architect"
npx skills@latest add CharlesCorreaDev/skills-ai --skill=cloud-webops-architect
```
