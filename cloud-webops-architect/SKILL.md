---
name: cloud-webops-architect
description: Orquestrador mestre de Desenvolvimento Web Full-Stack, Administração Multi-Cloud (AWS, GCP, Azure, OCI, DigitalOcean, Akamai/Linode, Magalu Cloud, Hostinger, Cloudflare) e Manutenção/Tuning de Servidores Linux e Redes na Nuvem (v0.0.1-beta.1). Unifica em pipeline ponta a ponta as skills docker-master, kubernetes-master, sql-expert, php-dev-expert, python-dev-expert, bootstrap-ux-ui-plus, git-master, mcp-builder, code-mode-builder, web-navigator-pro, website-for-*, docs-for-*, humanizer-plus, reverse-engineering-pro e skill-builder-plus. Use para arquitetar apps web, provisionar clouds/IaC, tunar servidores/redes, blindar firewalls/TLS e operar deploys em produção.
---

# 🌐 Cloud, WebDev & ServerOps Architect (`v0.0.5-beta.1`)

> **Autor:** Charles Corrêa · **Versão:** `0.0.5-beta.1` (Beta) · **Escopo:** WebDev Full-Stack · Multi-Cloud Admin · Servidores & Redes

Suíte orquestradora ponta a ponta que une **engenharia web full-stack**, **administração multi-cloud (IaC/FinOps/IAM)** e **manutenção/otimização de servidores Linux e redes na nuvem**.

## 🚦 5 Portões Obrigatórios (Gates Invioláveis)

1. **Gate 1 — Alinhamento & Topologia Antes de Provisionar:** Defina stack web, nuvem(ns) alvo, região/LGPD, orçamento FinOps e nível de disponibilidade (VM única vs. Load Balancer + DBaaS vs. Kubernetes).
2. **Gate 2 — IaC & Dry-Run Obrigatório:** Prefira infraestrutura declarativa (**Terraform / OpenTofu / Ansible**); exija `terraform plan`, `ansible --check` ou `kubectl diff` e **confirmação explícita** antes de alterações destrutivas em rede, firewall, DNS ou produção.
3. **Gate 3 — Zero-Trust em Rede, SSH & Segredos:** Proíba expor bancos (`5432`, `3306`, `3050`, `6379`) ou SSH aberto irrestrito sem hardening; use VPC privada, **Cloudflare Tunnel / Tailscale / WireGuard / Bastion**, chaves Ed25519 e cofres de segredos.
4. **Gate 4 — Read-Only Diagnostic First:** Antes de reiniciar serviços ou editar `sysctl`/Nginx/firewall, colete diagnóstico com `scripts/infra_audit.py` e `scripts/net_tls_probe.py`.
5. **Gate 5 — Delegação Especializada:** Não duplique regras profundas de SQL, K8s, Docker ou Git — delegue diretamente para as skills especialistas integradas.
6. **Gate 6 — Automação n8n & APIs (`n8n-io/skills` + `public-apis-catalog`):** Em workflows n8n, prefira expressões/Edit Fields antes de Code node, isole fluxos reutilizáveis em subworkflows stateless, exija error branch em nós falíveis e valide com `validate_workflow` antes de publicar.

## 👥 Topologia de 10 Subagentes Funcionais

| Subagente Funcional | Responsabilidade & Skill Parceira |
| :--- | :--- |
| **1. Orquestrador WebDev Full-Stack** | Coordena frontend/UX (`bootstrap-ux-ui-plus`), backend (`php-dev-expert`, `python-dev-expert`) e QA E2E (`web-navigator-pro`). |
| **2. Arquiteto de Dados & BI** | Schema, tuning SQL, DBaaS, backups PITR, LGPD e Flow PHP/BI via `sql-expert`. |
| **3. Engenheiro de Containers & K8s** | Imagens (`Kiri Forge`/`Docker`) e orquestração multi-cloud via `docker-master` e `kubernetes-master`. |
| **4. Administrador Multi-Cloud & IaC** | AWS, GCP, Azure, OCI, DigitalOcean, LKE, Magalu Cloud (`mgc`), Hostinger, Terraform/OpenTofu e Ansible. |
| **5. Especialista Servidores Linux & Web Servers** | `systemd`, `sysctl` (BBR/TCP), **Apache (MPM event)**, **LiteSpeed/OLS (`LSCache`)**, **Nginx**, **Caddy**, **Traefik**, **HAProxy**, FrankenPHP e PHP-FPM. |
| **6. Arquiteto de Redes, DNS, CDN & VPN** | VPCs, Security Groups, Cloudflare WAF/Tunnel, WireGuard/Tailscale, Load Balancers e TLS/ACME. |
| **7. Engenheiro SRE, Observabilidade & DR** | Prometheus, Grafana, Loki, OpenTelemetry, SLOs, alertas e planos de Disaster Recovery (`RPO`/`RTO`). |
| **8. Auditor de Segurança & Hardening** | SSH Ed25519, Fail2Ban/CrowdSec, `nftables`/`ufw`, headers HTTP e zero credenciais em Git. |
| **9. Arquiteto FinOps & Automação MCP** | Rightsizing, Spot/reserved, orçamento em nuvem e servidores MCP enxutos (`mcp-builder` + `code-mode-builder`). |
| **10. Guardião GitOps, Docs & Conhecimento** | `git-master`, `reverse-engineering-pro`, `website-for-*`, `docs-for-*`, `humanizer-plus` e `skill-builder-plus`. |

## ⚡ Utilitários CLI Inclusos

```bash
python scripts/infra_audit.py --json
python scripts/net_tls_probe.py --host cloudflare.com --port 443 --json
```

## 📚 Referências Modulares (Carregamento Sob Demanda)

- [Orquestração WebDev Full-Stack & Pipeline de Skills](references/orquestracao-webdev-full-stack.md)
- [Administração Multi-Cloud & Infraestrutura como Código (IaC / FinOps)](references/administracao-multi-cloud-e-iac.md)
- [Servidores Linux, Manutenção Preventiva & Tuning de Kernel/Web](references/servidores-linux-manutencao-e-tuning.md)
- [Servidores Web & Proxies (Apache, LiteSpeed/OLS, Nginx, Caddy, Traefik, HAProxy)](references/servidores-web-apache-litespeed-nginx-caddy-traefik.md)
- [Redes na Nuvem, VPCs, Cloudflare WAF/Tunnel, VPN & TLS](references/redes-nuvem-dns-cdn-vpn-e-firewall.md)
- [DNS: Arquitetura, Resolução, Registros, Anycast/GeoDNS & DNSSEC](references/dns-arquitetura-resolucao-registros-e-seguranca.md)
- [Cloudflare Completo (SSL Strict, WAF, Zero Trust Tunnel, Workers, R2 & Hyperdrive)](references/cloudflare-waf-tunnel-workers-r2.md)
- [Supabase (Plataforma, Self-Hosting Docker, Segurança, Observabilidade, SDKs & PHP)](references/supabase-plataforma-selfhost-e-integracoes.md)
- [Observabilidade SRE, Hardening & Disaster Recovery](references/observabilidade-sre-seguranca-e-dr.md)
- [Matriz Completa de Skills Integradas & Fontes Oficiais](references/fontes-oficiais-e-matriz-skills.md)
- [Template `sysctl`](templates/sysctl-web-tuning.conf) · [Nginx](templates/nginx-hardened-proxy.conf) · [Apache](templates/apache-event-phpfpm.conf) · [Cloudflared](templates/cloudflared-tunnel.yml) · [Instalação](install.md)

## ⚙️ Limite de Recursos (Máx. 35% CPU & RAM)

- **Abrangência Global:** Válido para **toda e qualquer tarefa, neste ou em qualquer outro projeto**.
- **Detecção Dinâmica Obrigatória (Nunca Fixe Hardware):** Antes de rodar subagentes, builds, scripts paralelos ou lotes CLI, consulte a CPU lógica e a RAM total da máquina atual (`nproc` + `free -m` no Linux; `sysctl -n hw.ncpu hw.memsize` no macOS; `Win32_Processor.NumberOfLogicalProcessors` + `Win32_OperatingSystem.TotalVisibleMemorySize` no Windows) e calcule `max_workers = max(1, floor(logical_cpus * 0.35))` e `max_ram_mb = floor(total_ram_mb * 0.35)`.
- **Execução Segura:** Proibido abrir 1 janela/processo por item em paralelo; processe em 1 processo sequencial ou em lotes `<= max_workers`, limitando runtimes/builds ao teto de 35% (`-j<max_workers>`, `GOMAXPROCS=<max_workers>`, `NODE_OPTIONS=--max-old-space-size=<max_ram_mb>`).
- **Zero Janelas Novas & Instalação em 1 Processo Sequencial (Windows / Linux / macOS):** execute tudo **headless/inline na sessão atual**. Windows: proibido `Start-Process` sem `-NoNewWindow`/`-WindowStyle Hidden`, `cmd /c start`, `wt`/`wt.exe` e `subprocess` sem `CREATE_NO_WINDOW` (+ `STARTUPINFO`/`SW_HIDE`). Linux: proibido `gnome-terminal`, `konsole`, `xfce4-terminal`, `xterm`, `x-terminal-emulator`, `kitty`, `alacritty` e loops disparando processos com `&`. macOS: proibido `open -a Terminal`/`iTerm` e `osascript` abrindo janelas. Instalações em lote (`npx skills`, `npm`, `pip`, `git clone`) = **1 único comando/clone/script sequencial**, nunca 1 janela/processo por skill ou diretório-alvo; injete `NODE_OPTIONS=--max-old-space-size=<max_ram_mb>` e `GOMAXPROCS=<max_workers>` no `env` dos subprocessos.
