---
name: master-of-gravewright
description: Suíte de Engenharia Reversa, Desenvolvimento de Sistemas, Módulos, Extensões, Itens, Compêndios e Diagnóstico Especializado para Gravewright VTT por GM Charles Corrêa. Orquestra 12 subagentes especializados cobrindo Specs, PRs, SSD & Handoff SemVer, Scaffolding, regras de RPG, backend ECS/Django, UI reativa, Canvas WebGPU/WebGL, Sockets em tempo real, Bridge Cross-VTT, QA automatizado, auditoria SAST e documentação técnica bilíngue (EN/PT-BR). Use when building Gravewright VTT content, rulesets, or GM tooling.
---

# Master of Gravewright ⚔️🎲
> *by GM Charles Corrêa — Ecossistema Skills AI* • **Suíte Federada de 12 Subagentes para Gravewright VTT (0.6.0-beta)**

---

## 🏛️ Topologia dos 14 Subagentes Especializados

Para erradicar alucinações de engine, falhas de sincronização e perda de performance no canvas, a suíte opera em pipeline federado:

```mermaid
flowchart TD
    User([Usuário / Desenvolvedor]) --> Showrunner[1. Showrunner & Orquestrador Gravewright]
    Showrunner --> SpecHandoff[2. Specs, PRs, SSD & Handoff SemVer]
    SpecHandoff --> Scaffolder[3. Scaffolding & Módulos GW]
    SpecHandoff --> RuleEngineer[4. Regras RPG & Compêndios]
    RuleEngineer --> EcsBackendDev[5. Backend ECS & Modelos Django]
    RuleEngineer --> FrontendDev[6. UI, Fichas & Reatividade Web]
    EcsBackendDev & FrontendDev --> CanvasGpuDev[7. Canvas WebGPU/WebGL & Shaders]
    EcsBackendDev & FrontendDev --> SocketsSyncDev[8. Sockets, Rede & Multiplayer]
    CanvasGpuDev & SocketsSyncDev --> CrossVttBridge[9. Portabilidade & Bridge Cross-VTT]
    CrossVttBridge --> QAEvaluator[10. QA & Testes de Integração]
    QAEvaluator --> SupremeAuditor[11. Auditor SAST & Portão de Qualidade]
    SupremeAuditor --> CloudDevOps[12. Engenheiro Cloud & Deploy Free Tier]
    CloudDevOps --> SecOpsKernel[13. Guardião de Segurança, Kernel & Runtimes]
    SecOpsKernel --> TechnicalWriter[14. Documentador Bilíngue EN/PT-BR]
    TechnicalWriter --> SpecHandoff
    SpecHandoff --> OutputFinal([Pacote Validado, Blindado, Testado e Homologado])
```

---

## ⚡ Regras Canônicas & Portões Obrigatórios (Fast Gates)

1. **Arquitetura ECS Desacoplada:** Entidades são IDs, Componentes são dados puros e Sistemas contêm toda a lógica de execução.
2. **WebGPU/Canvas a 60 FPS:** Proibido gargalos de renderização; otimize draw calls e utilize texturas compactadas.
3. **Bridge Cross-VTT Precisa:** Conversões de Foundry ou Roll20 devem validar paridade de atributos e grids.
4. **SemVer 2.0.0 (PT-BR) & Padrão Bilíngue:** Releases e documentações obrigatoriamente bilíngues (EN/PT-BR).
5. **Portão de Auditoria Supremo:** O Auditor Geral (SAST) valida segurança e estabilidade antes da homologação.

---

## 🔗 Protocolo de Skills Companheiras
```bash
# Stack Supremo de Economia de Tokens & Otimizacao
npx skills@latest add headroomlabs-ai/headroom
npx skills@latest add rtk-ai/rtk
npx skills@latest add JuliusBrussee/caveman
npx skills@latest add dietrichgebert/ponytail

# Suite de Engenharia Rigorosa, SDD, TDD, Handoff & GodMode
npx skills@latest add noobygains/godmode
npx skills@latest add addyosmani/agent-skills --skill=spec-driven-development
npx skills@latest add mattpocock/skills --skill=grill-me
npx skills@latest add mattpocock/skills --skill=handoff
npx skills@latest add mattpocock/skills --skill=tdd
npx skills@latest add mattpocock/skills --skill=code-review
npx skills@latest add awesome-skills/code-review-skill
npx skills@latest add multica-ai/andrej-karpathy-skills
npx skills@latest add cloudflare/security-audit-skill
npx skills@latest add NVIDIA/auto-ontology
`

---

## 📚 Índice Modular de Referências (Carregamento Sob Demanda)

- [Livro Canônico de Regras SWADE (Edição Revisada)](references/SWADE_LIVRO_DE_REGRAS_REVISADO.md): Guia de referência canônica integral (250 páginas) em Markdown GFM para consultas ao livro base oficial de Savage Worlds Adventure Edition (regras, combate, perseguições, poderes, perícias, vantagens, complicação, equipamentos e bestiário) para adaptação e engines no Gravewright VTT.
- [Diretriz de Segurança do Kernel Linux & Runtimes](docs/pt-BR/security-kernel-runtimes.md) · [English](docs/en/security-kernel-runtimes.md): Mitigação de NoisyTCP, Vghost, Fragnesia, Copyfail, DirtyClone/COW e hardening de Python/Redis/PHP.
- [Guia de Subdomínios & DDNS Gratuitos](docs/pt-BR/free-subdomains-ddns.md) · [English](docs/en/free-subdomains-ddns.md): 13 provedores gratuitos (DuckDNS, Dynu, FreeDNS, dynv6, DDNS Grátis, YDNS, ClouDNS, deSEC, EU.org, etc.) e redes Mesh (Tailscale/ZeroTier).
- [Gravewright VTT na Cloudflare com Subdomínio Gratuito (`cloudflared` + R2)](docs/pt-BR/cloudflare-tunnel-subdomain-free.md) · [English](docs/en/cloudflare-tunnel-subdomain-free.md): Tutorial passo a passo de `cloudflared` Tunnel sem portas abertas, `CSRF_TRUSTED_ORIGINS`/`SECURE_PROXY_SSL_HEADER`, WebSockets `wss://`, Cache Bypass e R2.
- [Guia de Tunnels, VPNs Mesh & LAN Virtual para RPGistas (14 Soluções)](docs/pt-BR/vpn-tunnels-mesh-rpg-tables.md) · [English](docs/en/vpn-tunnels-mesh-rpg-tables.md): Tailscale, ZeroTier, Playit.gg, Cloudflare Tunnels, Radmin VPN, Hamachi, Lanemu, SoftEther, NeoRouter, Freelan, NetOverNet, Wippien e configuração Django/Daphne (`ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS`).
- [Automação de Instalação e Administração Remota SSH](scripts/install_remote_vtt.py): Scripts interativos `install_remote_vtt.py` e `manage_remote_vtt.py` para deploy e monitoramento via agente de IA.
- [Implantação Gratuita na Oracle Cloud Free Tier (OCI)](docs/pt-BR/oracle-cloud-free-tier.md) · [English](docs/en/oracle-cloud-free-tier.md): Deploy gratuito em VM Ampere ARM64 (até 4 OCPUs, 24GB RAM, 200GB Disco).
- [Implantação Gratuita na AWS Free Tier (EC2)](docs/pt-BR/aws-free-tier.md) · [English](docs/en/aws-free-tier.md): 750 horas mensais em instâncias Graviton ARM/t3.micro, 30GB EBS e SSL Let's Encrypt.
- [Implantação Gratuita na Azure Free Services](docs/pt-BR/azure-free-tier.md) · [English](docs/en/azure-free-tier.md): 750 horas mensais de VM B1s Linux, 64GB SSD gerenciado e proxy reverso Daphne.
- [Implantação Gratuita no Google Cloud Platform (GCP Free Tier)](docs/pt-BR/gcp-free-tier.md) · [English](docs/en/gcp-free-tier.md): Instância Always Free e2-micro vitalícia, 30GB de disco permanente e WSS.
- [Metodologias SDD, Handoff, Grill-Me & TDD](references/sdd-handoff-grillme-tdd.md): Especificação rigorosa, alinhamento, TDD e handoff.
- [Arquitetura dos 12 Subagentes](references/arquitetura-subagentes-gravewright.md): Perfis, entregáveis e fluxos detalhados.
- [Contratos de API & Schemas](contracts/): Especificações de eventos e serialização de dados.
- [Templates de Desenvolvimento](templates/): Scaffolding moderno de módulos e extensões.
- [Documentação Técnica da Engine](docs/): Guias aprofundados sobre a engine Gravewright.
- [SOPs & Playbooks Operacionais](references/sops-e-playbooks-operacionais.md): Padronização de processos, incident response, release management, deploy templates para Foundry VTT e Gravewright VTT.

## ⚙️ Limite de Recursos (Máx. 35% CPU & RAM)

- **Abrangência Global:** Válido para **toda e qualquer tarefa, neste ou em qualquer outro projeto**.
- **Detecção Dinâmica Obrigatória (Nunca Fixe Hardware):** Antes de rodar subagentes, builds, scripts paralelos ou lotes CLI, consulte a CPU lógica e a RAM total da máquina atual (`nproc` + `free -m` no Linux; `sysctl -n hw.ncpu hw.memsize` no macOS; `Win32_Processor.NumberOfLogicalProcessors` + `Win32_OperatingSystem.TotalVisibleMemorySize` no Windows) e calcule `max_workers = max(1, floor(logical_cpus * 0.35))` e `max_ram_mb = floor(total_ram_mb * 0.35)`.
- **Execução Segura:** Proibido abrir 1 janela/processo por item em paralelo; processe em 1 processo sequencial ou em lotes `<= max_workers`, limitando runtimes/builds ao teto de 35% (`-j<max_workers>`, `GOMAXPROCS=<max_workers>`, `NODE_OPTIONS=--max-old-space-size=<max_ram_mb>`).
- **Zero Janelas Novas & Instalação em 1 Processo Sequencial (Windows / Linux / macOS):** execute tudo **headless/inline na sessão atual**. Windows: proibido `Start-Process` sem `-NoNewWindow`/`-WindowStyle Hidden`, `cmd /c start`, `wt`/`wt.exe` e `subprocess` sem `CREATE_NO_WINDOW` (+ `STARTUPINFO`/`SW_HIDE`). Linux: proibido `gnome-terminal`, `konsole`, `xfce4-terminal`, `xterm`, `x-terminal-emulator`, `kitty`, `alacritty` e loops disparando processos com `&`. macOS: proibido `open -a Terminal`/`iTerm` e `osascript` abrindo janelas. Instalações em lote (`npx skills`, `npm`, `pip`, `git clone`) = **1 único comando/clone/script sequencial**, nunca 1 janela/processo por skill ou diretório-alvo; injete `NODE_OPTIONS=--max-old-space-size=<max_ram_mb>` e `GOMAXPROCS=<max_workers>` no `env` dos subprocessos.
