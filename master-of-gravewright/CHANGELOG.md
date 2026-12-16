# Changelog - Master of Gravewright ⚔️🎲

## [0.10.0-beta] - 2026-12-16

### Added
- **SOPs & Playbooks Operacionais** (`references/sops-e-playbooks-operacionais.md`): Padronização unificada de processos operacionais para Foundry VTT e Gravewright VTT.
  - SOPs de deploy: ECS/Django backend, Frontend WebGPU, Bridge Cross-VTT
  - Playbooks: Incident Response (P0/P1 com 5 Whys), Release Management
  - Métricas operacionais (KPIs): Deploy Success Rate, MTTR, Change Failure Rate
  - Templates padronizados: SOP, Playbook, ADR
  - Integração com `debugger-sistematico.md` (5 Whys + Fishbone) e `framework-decisao.md` (ICE/RICE/Eisenhower/DECIDE)

## [0.9.1-beta] - 2026-12-10

### Fixed
- Regra **Zero Janelas Novas & Execução Sequencial** (Windows/Linux/macOS) e `headless-shim` (`CREATE_NO_WINDOW`) em scripts Python (#8, #9).

All notable changes to the `master-of-gravewright` skill will be documented in this file.  
*Todas as alterações notáveis na skill `master-of-gravewright` serão documentadas neste arquivo.*

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [0.9.0-beta] - 2026-12-09

### Added / Adicionado
- **Guia Completo de Tunnels, VPNs Mesh & LAN Virtual para RPGistas (14 Soluções):** Inclusão de [docs/pt-BR/vpn-tunnels-mesh-rpg-tables.md](docs/pt-BR/vpn-tunnels-mesh-rpg-tables.md) e [docs/en/vpn-tunnels-mesh-rpg-tables.md](docs/en/vpn-tunnels-mesh-rpg-tables.md) cobrindo Tailscale, ZeroTier, Playit.gg, Cloudflare Tunnels, Radmin VPN, Hamachi, Lanemu P2P, SoftEther, NeoRouter, Freelan, NetOverNet, Wippien e alertas sobre ProtonVPN/PlanetVPN/GameRanger com configuração Django/Daphne (`ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS`, `0.0.0.0:8000`).

---

## [0.8.0-beta] - 2026-12-09

### Added / Adicionado
- **Tutorial Gravewright VTT na Cloudflare com Subdomínio Gratuito (`$0/mês`):** Inclusão de [docs/pt-BR/cloudflare-tunnel-subdomain-free.md](docs/pt-BR/cloudflare-tunnel-subdomain-free.md) e [docs/en/cloudflare-tunnel-subdomain-free.md](docs/en/cloudflare-tunnel-subdomain-free.md) integrados à `cloudflare-expert` (Daphne/ASGI via `cloudflared` Tunnel, `CSRF_TRUSTED_ORIGINS`/`SECURE_PROXY_SSL_HEADER`, WebSockets `wss://`, Cache Bypass, Rocket Loader OFF, R2 S3 e Cloudflare Access).

---

## [0.7.0-beta] - 2026-11-30

### Added / Adicionado
- **Livro Canônico de Regras SWADE (Edição Revisada):** Inclusão de [
eferences/SWADE_LIVRO_DE_REGRAS_REVISADO.md](references/SWADE_LIVRO_DE_REGRAS_REVISADO.md) como guia de referência técnica integral (250 páginas em Markdown GFM) para adaptação das regras oficiais de Savage Worlds Adventure Edition para a engine Gravewright VTT.
- **Automação Remota SSH e Hardening:** Scripts install_remote_vtt.py, manage_remote_vtt.py e auditoria de segurança de kernel/runtimes com mitigação de NoisyTCP, Vghost e Fragnesia.
- **Guias de Cloud Free Tier & DDNS:** Tutoriais completos em PT-BR e EN para OCI, AWS, GCP, Azure e 13 provedores DDNS/subdomínios gratuitos.

---

## [0.6.2-beta] - 2026-11-18

### Added / Adicionado
- **Mitigação Crítica de Outubro/Novembro de 2026 (Next.js, React2Shell e Kernel nf_tables):**
  - **Next.js & React2Shell (CVE-2025-66478 / CVE-2025-55182 — CVSS 10.0):** Atualização para Next.js v16.4.1+ / v15.5.28+ e sharp >= 0.35.5 contra RCE em funções de cache (`use cache`), desserialização RSC Flight e DoS em Server Actions.
  - **Kernel Linux nf_tables Use-After-Free (CVE-2026-23111):** Falha por erro de digitação com escalação para root, mitigada com patch de distribuição e restrição de user namespaces (`kernel.unprivileged_userns_clone = 0`).
  - **Copyfail (CVE-2026-31431):** Mitigação no subsistema `authencesn`/`algif_aead` bloqueando contaminação do Page Cache e escalada para root.
- **Proteção Contra Broccoli2Shell (Node.js CVE-2026-111497 RCE), Pillow (CVE-2026-112900) & PHP2Shell:**
  - Imunização contra RCE no decodificador Brotli (Node.js 22.23.4+ / 24.22.1+ / 26.12.1+ mandatórios, bloqueio de Node 20 EOL).
  - Atualização obrigatória de Pillow >= 13.0.0 no ecossistema Python (resolvendo CVE-2026-112900, 112403 e 112393) e expurgo de Ghostscript.
  - Mitigação de PHP2Shell (session.upload_progress.enabled = 0 e atualização para PHP 8.5.12+, 8.4.27+, 8.3.36+).
  - Ferramenta nativa udit_and_harden_security nos servidores MCP e script scripts/security_audit_hardening.py atualizados.
- **Suíte Completa de Implantação Gratuita nas 4 Maiores Nuvens (Multi-Cloud Free Tier):**
  - **Oracle Cloud Infrastructure (OCI Always Free):** Instâncias gratuitas Ampere ARM64 (até 4 OCPUs, 24 GB RAM, 200 GB Storage) (`docs/pt-BR/oracle-cloud-free-tier.md` e `docs/en/oracle-cloud-free-tier.md`).
  - **Amazon Web Services (AWS Free Tier):** 750 horas mensais de instâncias EC2 Graviton ARM / t3.micro, 30 GB EBS gp3, Elastic IP e swapfile (`docs/pt-BR/aws-free-tier.md` e `docs/en/aws-free-tier.md`).
  - **Microsoft Azure Free Services:** 750 horas mensais de VM Linux Standard_B1s, 64 GB SSD, configuração de NSG e swapfile de 3 GB (`docs/pt-BR/azure-free-tier.md` e `docs/en/azure-free-tier.md`).
  - **Google Cloud Platform (GCP Always Free):** Instância vitalícia e2-micro permanente, 30 GB Persistent Disk, IP estático gratuito e swapfile (`docs/pt-BR/gcp-free-tier.md` e `docs/en/gcp-free-tier.md`).
  - **Stack Padrão Unificado:** Configuração de Redis local, Daphne ASGI como daemon `systemd`, proxy reverso Nginx com terminação TLS/SSL Let's Encrypt (Certbot), suporte WSS de baixa latência e DNS dinâmico gratuito.
- **Catálogo Completo de Subdomínios & DDNS Gratuitos:**
  - Guia detalhado (`docs/pt-BR/free-subdomains-ddns.md` e `docs/en/free-subdomains-ddns.md`) cobrindo 13 serviços: Dynu, FreeDNS (Afraid.org), dynv6, DDNS Grátis, YDNS, ClouDNS, DuckDNS, No-IP, deSEC, EU.org, DNSExit, ChangeIP e redes Mesh (Tailscale/ZeroTier).
  - Scripts de atualização automática de IP dinâmico via cron/curl/API REST para cada provedor.
- **Scripts de Automação & Gerenciamento Remoto via Agente de IA (`scripts/`):**
  - `scripts/install_remote_vtt.py`: Assistente interativo via SSH que solicita dados de acesso, prepara swapfile, instala dependências (uv, Redis, Nginx, Certbot), cria serviço Systemd e emite certificado SSL Let's Encrypt automaticamente.
  - `scripts/manage_remote_vtt.py`: Painel de administração remota via terminal (status, restart, start, stop, live logs do journalctl, backups do SQLite/mídias em .tar.gz e execução remota de migrações).

---

## [0.5.0-beta] - 2026-11-13

### Added / Adicionado
- **Proteção Contra Broccoli2Shell (Node.js CVE-2026-111497 RCE), Pillow (CVE-2026-112900) & PHP2Shell:**
  - Imunização contra RCE no decodificador Brotli (Node.js 22.23.4+ / 24.22.1+ / 26.12.1+ mandatórios, bloqueio de Node 20 EOL).
  - Atualização obrigatória de Pillow >= 13.0.0 no ecossistema Python (resolvendo CVE-2026-112900, 112403 e 112393) e expurgo de Ghostscript.
  - Mitigação de PHP2Shell (session.upload_progress.enabled = 0 e atualização para PHP 8.5.12+, 8.4.27+, 8.3.36+).
  - Ferramenta nativa udit_and_harden_security nos servidores MCP e script scripts/security_audit_hardening.py atualizados.
- **Integração Mandatória com `GoogleChrome/modern-web-guidance` e WebMCP:**
  - Auditoria automatizada de código web em extensões frontend do Gravewright via `modern-web-guidance legacy-scan <path>`.
  - Conformidade estrita com padrões W3C/WHATWG e erradicação de práticas obsoletas nos módulos client ES Module (`module-runtime.js`).
  - Adoção de WebMCP (`agentic-forms` e `agentic-javascript-tools`) para interação de agentes em superfícies reativas e formulários de atores e itens.

---

## [0.4.0-beta] - 2026-11-13

### Fixed / Corrigido (Addressing GitHub Issue #6)
- **Manifesto Oficial (`manifest.json`) em Conformidade com JSON Schema 2020-12:**
  - Corrigido schema canônico em `SKILL.md`, `templates/`, `scripts/setup_dev_env.py` e `mcp/gravewright_mcp_server.py`.
  - Removidos campos inválidos (`title`, `compatibility`, `scripts`, `styles`, `django_app`).
  - Adicionados campos obrigatórios: `name`, `sdk` (com `requires` e `tested`), e `entry` (para módulos de navegador/sistema).
  - Sanitização de `id` para respeitar a regex oficial `^[a-z][a-z0-9]*(?:[.-][a-z0-9]+)+$`.
  - Validação estrita de `version` no formato numérico semântico `X.Y.Z`.
- **Ciclo de Vida do Runtime JS (`module-runtime.js`):**
  - O entrypoint JavaScript nos templates e scaffolder agora exporta `default { start, register, stop }` em formato ES Module.
  - Carregamento de CSS isolado via `styles.use("styles.css")` em vez de declaração no manifest.
  - Registro de superfícies reativas (`actor.directory`, `actor.sheet`, etc.) com descarte via `signal`.
- **Scaffolding de Extensões Django (`django.apps`):**
  - Bloco `"django": { "apps": ["pacote_server.apps.PacoteServerConfig"], "requirements": [] }` aderente ao schema oficial.
  - Geração de pacote Python válido com identificador sanitizado (substituindo `-` por `_`), `apps.py` com `AppConfig`, `models.py`, `services.py` e `migrations/__init__.py`.
  - Registro de APIs de sistema públicas via `api.systems.register_api` em `AppConfig.ready()`.
- **Empacotamento e Controle de Versão Git (`docs/git-guide.md`):**
  - Ajustado fluxo de empacotamento: `manifest.json` na raiz do arquivo ZIP sem pastas envoltórias intermediárias.
  - Substituição de `LICENSE` sem extensão por `LICENSE.txt` (extensões aceitas pelo validador do Gravewright).
  - Exclusão de arquivos ocultos (`.gitignore`, `.git/`, `.DS_Store`) do arquivo ZIP.
- **Servidor MCP Nativo (`master-of-gravewright-mcp`):**
  - Validador `validate_module_manifest` atualizado para validar contra o JSON Schema Draft 2020-12 oficial.
  - `list_installed_modules` agora verifica `data/media/modules/packages/` ou `GRAVEWRIGHT_MODULES_ROOT` e identifica corretamente pacotes `browser`, `django`, `system` e `translation`.
  - Atualizados IDs do catálogo marketplace para IDs canônicos (`gravewright-3d-dice` e `gravewright.5e-srd`).
  - Proteção contra path traversal em `scaffold_extension`.
  - Retorno de erros funcionais com `isError: true` no protocolo MCP.
- **Banco de Dados SQLite Exclusivo (`docs/database-guide.md`):**
  - Removidas menções a PostgreSQL, `DATABASE_URL` e `dj_database_url` (não suportados no core do Gravewright).
  - Documentado uso de SQLite em `data/gravewright.sqlite3` com transações `IMMEDIATE`.
  - Documentação de migrações para modelos de extensões Django.
- **Guia de Engenharia Reversa Cross-VTT (`docs/reverse-engineering-cross-vtt.md`):**
  - Ajustada orientação: todo sistema e regra deve ser empacotado como extensão/sistema instalado sem alterar o core do Gravewright.
  - Mapeamento correto de `actor.sheet` (com substituição de interface e controle otimista de revisão `expectedRevision`), `system.combat` e `api.systems.register_api`.
- **Suporte a Code Mode e Gestão de SQLite:**
  - Adicionada a ferramenta `code_mode` no servidor MCP (`gravewright_mcp_server.py`) com execução em sandbox Python expondo o namespace `gw.*`.
  - Criado o utilitário `scripts/manage_sqlite.py` para inspeção segura de esquemas, consultas JSON e backups pré-mutação.
  - Atualizado `docs/database-guide.md` com protocolos de autorização obrigatória pré-mutação e concorrência SQLite em modo WAL.
- **Stack Atualizada e Aviso Legal de Upstream:**
  - Stack atualizada para Python 3.14+, Django 6.1, Datastar e PixiJS em consonância com o Gravewright 0.3.4.
  - Criado [`docs/NOTICE.md`](docs/NOTICE.md) com atribuição explícita de direitos e cópia sob licença GPL-3.0-only do projeto Gravewright de Rodrigo Tristão Porfírio.
  - Removido caminho absoluto hardcoded no `mcp/README.md`.

---

## [0.3.0-beta] - 2026-11-10

### Added / Adicionado
- **Proteção Contra Broccoli2Shell (Node.js CVE-2026-111497 RCE), Pillow (CVE-2026-112900) & PHP2Shell:**
  - Imunização contra RCE no decodificador Brotli (Node.js 22.23.4+ / 24.22.1+ / 26.12.1+ mandatórios, bloqueio de Node 20 EOL).
  - Atualização obrigatória de Pillow >= 13.0.0 no ecossistema Python (resolvendo CVE-2026-112900, 112403 e 112393) e expurgo de Ghostscript.
  - Mitigação de PHP2Shell (session.upload_progress.enabled = 0 e atualização para PHP 8.5.12+, 8.4.27+, 8.3.36+).
  - Ferramenta nativa udit_and_harden_security nos servidores MCP e script scripts/security_audit_hardening.py atualizados.
- **Engenharia Reversa Cross-VTT & Adaptação de Módulos (Foundry/Roll20 ➔ Gravewright):**
  - Implementado protocolo de engenharia reversa via `rea-agents` para desconstruir sistemas, DataModels e regras de outros VTTs e adaptá-los para o ecossistema Django/WebSockets do Gravewright.
  - Criado o [Guia de Engenharia Reversa e Adaptação Cross-VTT](docs/reverse-engineering-cross-vtt.md) com tabela comparativa completa de conceitos (Foundry vs Gravewright), desconstrução em 4 fases e integração com o Porte Ético.

---

## [0.2.0-beta] - 2026-11-10

### Added / Adicionado
- **Proteção Contra Broccoli2Shell (Node.js CVE-2026-111497 RCE), Pillow (CVE-2026-112900) & PHP2Shell:**
  - Imunização contra RCE no decodificador Brotli (Node.js 22.23.4+ / 24.22.1+ / 26.12.1+ mandatórios, bloqueio de Node 20 EOL).
  - Atualização obrigatória de Pillow >= 13.0.0 no ecossistema Python (resolvendo CVE-2026-112900, 112403 e 112393) e expurgo de Ghostscript.
  - Mitigação de PHP2Shell (session.upload_progress.enabled = 0 e atualização para PHP 8.5.12+, 8.4.27+, 8.3.36+).
  - Ferramenta nativa udit_and_harden_security nos servidores MCP e script scripts/security_audit_hardening.py atualizados.
- **Servidor MCP Nativo Oficial (`master-of-gravewright-mcp`):**
  - Implementação completa em Python zero-dependency (`mcp/gravewright_mcp_server.py`) operando via protocolo JSON-RPC 2.0 (stdio).
  - 6 ferramentas expostas para Agentes de IA: `inspect_gravewright_environment`, `list_installed_modules`, `validate_module_manifest`, `query_marketplace_packages`, `scaffold_extension` e `search_offline_docs`.
  - Documentação e manual de configuração para clientes MCP em [`mcp/README.md`](mcp/README.md).

---

## [0.1.0-beta] - 2026-11-10

### Added / Adicionado
- **Proteção Contra Broccoli2Shell (Node.js CVE-2026-111497 RCE), Pillow (CVE-2026-112900) & PHP2Shell:**
  - Imunização contra RCE no decodificador Brotli (Node.js 22.23.4+ / 24.22.1+ / 26.12.1+ mandatórios, bloqueio de Node 20 EOL).
  - Atualização obrigatória de Pillow >= 13.0.0 no ecossistema Python (resolvendo CVE-2026-112900, 112403 e 112393) e expurgo de Ghostscript.
  - Mitigação de PHP2Shell (session.upload_progress.enabled = 0 e atualização para PHP 8.5.12+, 8.4.27+, 8.3.36+).
  - Ferramenta nativa udit_and_harden_security nos servidores MCP e script scripts/security_audit_hardening.py atualizados.
- **Lançamento Oficial da Skill (`v0.1.0-beta`):**
  - Engenharia reversa completa do [Gravewright VTT](https://gravewright.com/) (`Gravewright/gravewright`), o Virtual Tabletop open-source brasileiro construído em Python 3.12+, Astral `uv`, Django 5.x/6.x, Jinja2 e Django Channels (WebSockets).
  - **Script de Diagnóstico & Scaffolder (`scripts/setup_dev_env.py`):** Ferramenta automatizada em Python com comentários bilíngues (EN e pt-BR) para diagnosticar o ambiente de desenvolvimento e criar novos módulos.
  - **Acervo Offline Bilíngue Completo (`docs/en/` e `docs/pt-BR/`):** 50 guias técnicos cobrindo arquitetura, code map, APIs, módulos, frontend, campaign management, clocks, clues, mindmaps, map builder, PDF system, universal VTT (UVTT), runners e ethical porting.
