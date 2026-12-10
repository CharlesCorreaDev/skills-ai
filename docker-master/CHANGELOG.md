# Changelog - Docker Master 🐳⚡

## [0.7.1-beta] - 2026-12-10

### Fixed
- Regra **Zero Janelas Novas & Execução Sequencial** (Windows/Linux/macOS) e `headless-shim` (`CREATE_NO_WINDOW`) em scripts Python (#8, #9).

All notable changes to the `docker-master` skill will be documented in this file.  
*Todas as alterações notáveis na skill `docker-master` serão documentadas neste arquivo.*

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [0.7.0-beta] - 2026-12-09

### Added / Adicionado
- **Magalu Cloud (MKS) & Bancos no Kubernetes (`docs/kubernetes/kubernetes-local-and-cloud-guide.md`):**
  - Adicionada seção dedicada ao **Magalu Cloud Managed Kubernetes Service (MKS)** ([docs.magalu.cloud](https://docs.magalu.cloud/)), cobrindo `mgc` CLI, *nodepools*, *Container Registry* com Proxy-Cache, *Block Storage* (PVCs), *Object Storage* S3-compatível, *Turia IAM*, faturamento em reais e aderência à LGPD.
  - Adicionadas boas práticas para **bancos de dados SQL no Kubernetes** (DBaaS na mesma VPC vs. *Operators* como CloudNativePG / MySQL Operator, `StatefulSet`, PVCs `Retain` e `PodDisruptionBudget`).
- Atualização de `SKILL.md`, `README.md` e `VERSION` (`0.7.0-beta`).

---

## [0.6.0-beta] - 2026-12-01

### Added / Adicionado
- **Novo Guia Completo do Kiri Forge (`docs/kiri/kiri-forge.md`, `kfg` v0.1.3 — 30 Nov 2026):**
  - Diferenciação arquitetural clara: **Kiri (`kiri`)** = runtime & plataforma completa (equivalente a Docker Desktop/Engine) vs. **Kiri Forge (`kfg`)** = motor open-source (Apache-2.0) de build em Rust sem daemon (equivalente a Docker Buildx/BuildKit).
  - Detalhamento técnico de **Zero Daemon**, **cache granular por conteúdo de arquivo + *layer splicing***, **parser selado em processo filho**, **execução paralela multi-stage**, benchmarks reais vs. BuildKit (`23×` 1º build, `19×` rebuild de 1 arquivo, `39×` no-op, `1.8×` cold download), modos **CLI standalone (`kfg build`)**, **worker persistente (`kfg worker`)** e **crate Rust (`kiri_forge`)**, integração em CI (`libracoder/kiri-forge-action@v1`) e limitações frente ao BuildKit (`bake`, frontends customizados, drivers remotos).
- **Atualização Completa do Ecossistema Kiri v0.3.0 (`docs/kiri/README.md` e `commands-and-api-integration.md`):**
  - Correção da arquitetura (`docker CLI → kiri daemon → clone3 → container`, 0 shims, ~15 MB idle, `docker run --rm alpine true` mediano em 22 ms vs. 178 ms Docker Desktop / 279 ms OrbStack).
  - Correção de domínios automáticos para `<nome>.kiri.localhost` e `<servico>.<projeto>.kiri.localhost` (além de `.kiri.local` HTTPS no macOS), pacotes reais (`.dmg`, `.msi` Windows WSL 2, `.deb`/`.rpm` + `kiri-lite` no Linux), **Kiri Share** (`kiri share <container|porta>` → `https://<nome>.runkiri.cloud`), Kubernetes (`kiri k8s start`), máquinas Linux (`kiri machine create`), `kiri doctor`, `kiri storage reclaim`, `kiri scan`, `kiri registry`, `kiri builder use/update`, breaking changes (`com.docker.network.bridge.name` recusado no Compose) e correções de segurança da v0.3.0.
- **Evolução do Script `scripts/check_env.py`:**
  - Detecção de `kiri_version`, `kiri_forge_cli` (`kfg`) e `kiri_forge_version`, além de recomendação de instalação do Kiri Forge (`runkiri.com/forge/`) quando ausente.
- **Atualização dos Demais Documentos e Metadados:**
  - Atualizados `SKILL.md`, `README.md`, `runtimes-and-alternatives.md`, `docs/building-and-publishing-images.md`, `cheatsheet.md`, `glossary.md` e `VERSION` (`0.6.0-beta`).

---

## [0.5.0-beta] - 2026-12-01

### Added / Adicionado
- **Domínio Completo de WSL / WSL 2 no Windows (`docs/wsl/README.md`):**
  - Documentação da arquitetura interna (`wslservice.exe`, Utility VM HCS, Kernel Linux real, `init`/`systemd`, ponte `9P`/`drvfs`, WSLg, `wslc.exe`) e do marco open source sob licença MIT (19/05/2025).
  - Comparativo técnico completo WSL 1 vs WSL 2, instalação moderna (`--install`, `--web-download`), manual (`dism.exe`) e Windows Server (2019/2022/2025).
  - Referência completa da CLI `wsl.exe` (`--export`, `--import`, `--import-in-place`, `--manage --set-sparse/--move`, `--shutdown`, alerta destrutivo em `--unregister`).
  - Guia avançado de `%USERPROFILE%\.wslconfig` (`networkingMode=mirrored`, `dnsTunneling`, `autoMemoryReclaim`, `sparseVhd`) e `/etc/wsl.conf` (`systemd=true`, `automount`, `interop`).
  - Runtimes sobre WSL 2 (Kiri, Docker Engine nativo com `systemd`, Podman rootless, Docker Desktop), GPU/CUDA sem drivers Linux dentro da distro, VS Code Remote, WSLg, `WSLENV`, compactação de `ext4.vhdx` e troubleshooting.
- **Guia Avançado de Distros, Utilitários e Rede WSL (`docs/wsl/distros-tools-and-advanced.md`):**
  - Ubuntu on WSL (`cloud-init`, Snap, Ubuntu Pro), Debian no WSL, Kali Linux & Win-KeX (Window/Seamless/Enhanced Session), utilitários `wslu`, Windows Terminal, montagem de discos físicos (`wsl --mount`) e USB (`usbipd-win`), Firewall Hyper-V/`netsh portproxy` e fixes pós-restauração (`--set-default-user`, `.bashrc`).
- **Catálogo de Referências Oficiais WSL (`docs/wsl/references-and-links.md`):**
  - Links oficiais Microsoft Learn (PT-BR, `aka.ms/wsldocs` e PDF completo offline), guias por distribuição (Ubuntu, Kali, Debian Brasil), comunidade (`wsl.dev`, itexto, Devdata, Gists), anúncio Open Source, trackers no GitHub e vídeos de referência.
- **Templates Prontos de Configuração (`templates/wsl/`):**
  - Adicionados `.wslconfig.example` e `wsl.conf.example`.
- **Evolução do Script `scripts/check_env.py`:**
  - Detecção real de WSL no host Windows (`wsl --version` e `wsl -l -v` com `WSL_UTF8=1` em PT-BR e EN), leitura de `.wslconfig`, detecção de execução dentro do WSL (`WSL_DISTRO_NAME`, `/proc/version`, alerta de I/O em `/mnt/*`, verificação de `systemd`) e flag `--json`.
- **Atualização de Guias e Metadados:**
  - Atualizados `SKILL.md` (atribuição `Charles Corrêa`, topologia de subagentes e regra proativa de WSL2), `performance-and-tuning.md`, `cheatsheet.md`, `glossary.md`, `README.md` e `VERSION` (`0.5.0-beta`).

---

## [0.4.0-beta] - 2026-11-12

### Added / Adicionado
- **Runtimes de Alto Desempenho e Alternativas ao Docker Desktop:**
  - Recomendação ativa e prioritária do **Kiri** (`docs.runkiri.com`) para boot instantâneo, devolução dinâmica de memória RAM e domínios `.kiri` com HTTPS nativo.
  - Integração do **Podman** (`podman.io`) para execução rootless e sem daemon de background.
  - Manual de substituição da Docker Engine API via socket hijacking (`/var/run/docker.sock` e Named Pipe).
- **Criação, Multi-Arch e Publicação de Imagens (`docs/building-and-publishing-images.md`):**
  - Multi-stage builds para Node.js 22 e PHP 8.4 FrankenPHP.
  - Auditoria de camadas com **Dive** (`github.com/wagoodman/dive`).
  - Publicação no Docker Hub, GitHub Packages (GHCR) e Quay.io, com pipeline GitHub Actions pronto para CI/CD.
- **Suíte de Ferramentas Complementares (`docs/companion-tools.md`):**
  - **Lazydocker** (TUI completa no terminal), **Trivy** (varredura de CVEs e segredos), **Hadolint** (linter de Dockerfile), **SlimToolkit** (redução extrema de imagem) e **Testcontainers** (bancos reais efêmeros em testes).
- **Manual de Otimização e Performance (`docs/optimization/performance-and-tuning.md`):**
  - Mitigação de lentidão de I/O de disco no WSL2 (regra do filesystem nativo do Linux vs NTFS).
  - Configuração do `.wslconfig` para limitar RAM do WSL2 e VirtioFS no macOS.
  - Mounts de cache para compiladores e gerenciadores de pacotes (`--mount=type=cache`).
- **Manual Mestre de Kubernetes Local & Multi-Cloud (`docs/kubernetes/kubernetes-local-and-cloud-guide.md`):**
  - **Local:** Kind (multi-node), K3s (ultraleve), Minikube e Podman Play Kube.
  - **Nuvens Públicas:** Azure AKS, Google GKE (Autopilot/Standard), AWS EKS e Oracle OKE (Tier Always Free ARM 24GB).
  - **VPS & Edge:** DigitalOcean DOKS, Hostinger VPS (K3s self-hosted) e Cloudflare Tunnel (`cloudflared`) com SSL gratuito e proteção WAF.
- **Automação & Stacks:**
  - Script detector de ambiente e runtime (`scripts/check_env.py`).
  - Templates de stacks prontas em Compose (`templates/compose/docker-compose-stacks.yml`).
  - Documentação oficial do Docker Engine e Docker Desktop com ajustes de performance (`docs/docker/README.md`).
  - `README.md` completo da skill com comparativos e início rápido.

---

## [0.3.0-beta] - 2026-11-09

### Added / Adicionado
- **Auditoria Adversarial Cloudflare & Anti-Alucinação NVIDIA:** Diretrizes obrigatórias de segurança via cloudflare/security-audit-skill e blindagem contra portas/métricas inexistentes com NVIDIA/auto-ontology.

---

## [0.2.0-beta] - 2026-10-25

### Added / Adicionado
- **Protocolo de Feedback Proativo e Abertura Autônoma de Issues no GitHub:** Geração de documentação técnica bilíngue (EN/PT) e abertura autônoma de issues via `gh issue create` perante bugs, ferramentas ausentes ou limitações no MCP.
- **Protocolo Obrigatório de Verificação e Revisão:** Validação sintática, execução de testes funcionais e integridade de caminhos antes de qualquer entrega.
- **Diretriz de Comentários Bilíngues de Código:** Comentários estritamente necessários devem ser escritos em Inglês e Português.

---

## [0.1.0-beta] - 2026-10-23

### Added / Adicionado
- **Lançamento Inicial da Skill (Beta):**
  - Implementação de regras de detecção de SO e adaptação dinâmica para Docker Compose V2.
  - Guias para multi-stage builds, cache agressivo, rootless containers e Docker Scout.
  - Arquivo `VERSION` para governança de versão e detecção por agentes.
