---
name: master-of-foundryvtt
description: Master development, administration, and automation suite for Foundry Virtual Tabletop (v8 to v14.370 Stable) by GM Charles Corrêa. Orquestra 14 subagentes especializados cobrindo especificações técnicas (Specs/PRs/Handoff), scaffolding moderno via Foundry Next Factory (FNF), engenharia de regras de RPG (60+ sistemas), backend com TypeDataModel, frontend reativo com ApplicationV2, Canvas/PixiJS, integração de APIs de módulos (Midi-QOL, Sequencer, Item Piles), QA com Vitest/Jest, auditoria de código com SAST, verificação de releases e documentação técnica bilíngue (EN/PT-BR). Ingests KB, Release Notes, Policies, API docs across all versions e servidor MCP nativo oficial. Use when building Foundry VTT modules, macros, systems, or VTT automation.
---

# Master of Foundry VTT 🎲⚡
> *by GM Charles Corrêa* • **Suíte Multiagente com 14 Especialistas para Foundry VTT (v8 até v14.370 Stable)**

---

## 🏛️ Topologia dos 14 Subagentes Federados

Para erradicar alucinações de API entre versões do Foundry e garantir código limpo e testado, a suíte opera em pipeline modular:

```mermaid
flowchart TD
    User([Usuário / Desenvolvedor]) --> Showrunner[1. Showrunner & Orquestrador Mestre]
    Showrunner --> SpecHandoff[2. Specs, PRs, SSD & Handoff SemVer]
    SpecHandoff -->|Scaffolding| Scaffolder[3. Arquiteto FNF Vite/ESM]
    SpecHandoff -->|Regras RPG| RuleEngineer[4. Engenheiro de Regras 60+ Sistemas]
    RuleEngineer --> BackendDev[5. Backend & TypeDataModel]
    RuleEngineer --> FrontendDev[6. Frontend & ApplicationV2]
    BackendDev & FrontendDev --> CanvasDev[7. Canvas, PixiJS, Macros & Sockets]
    BackendDev & FrontendDev --> ApiIntegrator[8. APIs de Módulos Midi-QOL/Sequencer]
    CanvasDev & ApiIntegrator --> QAEvaluator[9. QA & Testes Vitest/Jest]
    QAEvaluator --> CodeReviewer[10. Auditor Geral de Código & Portão SAST]
    CodeReviewer --> VersionGatekeeper[11. Guardião de Versões & Releases v8-v14]
    VersionGatekeeper --> TechnicalWriter[12. Documentador Bilíngue EN/PT-BR]
    TechnicalWriter --> SpecHandoff
    SpecHandoff --> OutputFinal([Pacote Pronto, Testado e Homologado])
```

---

## ⚡ Regras Canônicas & Portões Obrigatórios (Fast Gates)

1. **Gatekeeper de Versão & Releases Semanais:** Pergunte a versão-alvo do Foundry. Execute python scripts/check_releases.py --installed <versão> para verificar novidades em oundryvtt.com/releases/ e avisar sobre updates.
2. **Foundry Next Factory (FNF) Obrigatório:** Novos módulos e sistemas utilizam FNF com ApplicationV2, TypeDataModel e CSS isolado. 	emplate.json e FormApplication são estritamente depreciados.
3. **Padrão Bilíngue Estrito:** Documentações, manuais, JSDoc e i18n (languages/*.json) devem ser entregues simultaneamente em **Inglês e Português do Brasil**.
4. **SemVer 2.0.0 (PT-BR):** Releases, RFCs e PRs seguem rigorosamente a especificação [semver.org/lang/pt-BR/](https://semver.org/lang/pt-BR/).
5. **Portão de Auditoria Supremo:** Nenhum código é entregue sem passar pelo Revisor Supremo (SAST, mitigação de injeção, sem segredos vazados).

---

## 🔗 Protocolo de Skills Companheiras (SDD, Handoff, TDD & Rigor)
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

## 📚 Índice Modular de Referências & Documentação (Carregamento Sob Demanda)

### 🤖 Arquitetura Multiagente & Processos
- [Arquitetura dos 12 Subagentes](references/arquitetura-subagentes-foundry.md): Perfis, responsabilidades e fluxos de cada agente.
- [Specs, PRs e Handoff](references/specs-prs-e-handoff.md): Templates de RFC, pull requests e regras do SemVer 2.0.0.
- [QA e Testes Automatizados](references/qa-e-testes-automatizados.md): Vitest, Jest, fixtures e simulações de Hooks.
- [Integração de APIs de Módulos](references/integracao-apis-modulos.md): Guias para Midi-QOL, Sequencer, Item Piles e lib-wrapper.
- [Padrão de Documentação Bilíngue](references/padrao-documentacao-bilingue.md): Diretrizes para documentação e arquivos de i18n.
- [Guia Técnico de Desenvolvimento](references/guia-tecnico-desenvolvimento-foundry.md): Guia profundo de setup, CLI e compêndios.
- [Diretrizes Completas (EN)](references/mandatory-directives-en.md) | [Diretrizes Completas (PT-BR)](references/diretrizes-obrigatorias-ptbr.md): Os 24 mandatos normativos.
- [SOPs & Playbooks Operacionais](references/sops-e-playbooks-operacionais.md): Padronização de processos, incident response, release management, deploy templates para Foundry VTT e Gravewright VTT.

### ⚡ Consulta Rápida & Padrões
- [Cheatsheet do Desenvolvedor](cheatsheet.md): Hooks essenciais, CRUD de documentos e canvas.
- [Glossário Canônico](glossary.md): Definições técnicas (Document, DataModel, ApplicationV2).
- [Padrões de Arquitetura](patterns.md): Exemplos canônicos de TypeDataModel e ApplicationV2.
- [Deployment e Cloud](cloud-deployment-guide.md): Guia de deploy nas 4 nuvens (Oracle, AWS, GCP, Azure, Hostinger), Docker e SSL.
- [Diretriz de Segurança do Kernel Linux & Runtimes](guides/security-kernel-runtimes.md) · [English](guides/security-kernel-runtimes-en.md): Mitigação de NoisyTCP, Vghost, Fragnesia, Copyfail, DirtyClone/COW e hardening de Node.js/Caddy.
- [Catálogo de Subdomínios & DDNS Gratuitos](guides/free-subdomains-ddns.md) · [English](guides/free-subdomains-ddns-en.md): 13 serviços gratuitos (DuckDNS, Dynu, FreeDNS, dynv6, DDNS Grátis, YDNS, ClouDNS, deSEC, etc.) e redes Mesh (Tailscale/ZeroTier).
- [Foundry VTT na Cloudflare com Subdomínio Gratuito (`cloudflared` + R2)](guides/cloudflare-tunnel-subdomain-free.md) · [English](guides/cloudflare-tunnel-subdomain-free-en.md): Tunnel sem abrir porta `30000`, `options.json`, Cache Bypass, Rocket Loader OFF e R2 S3 grátis.
- [Guia de Tunnels, VPNs Mesh & LAN Virtual para RPGistas (14 Soluções)](guides/vpn-tunnels-mesh-rpg-tables.md) · [English](guides/vpn-tunnels-mesh-rpg-tables-en.md): Tailscale, ZeroTier, Playit.gg, Cloudflare Tunnels, Radmin VPN, Hamachi, Lanemu, SoftEther, NeoRouter, Freelan, NetOverNet, Wippien e alertas sobre Proton/Planet/GameRanger.
- [Scripts de Automação Remota SSH](scripts/install_remote_foundry.py): Instalador interativo (`install_remote_foundry.py`) e gerenciador remoto (`manage_remote_foundry.py`).

### 📖 Guias Temáticos de Desenvolvimento (guides/)
- [Criação de Módulos](guides/creating-modules.md) • [Criação de Sistemas](guides/creating-systems.md) • [Publicação de Pacotes](guides/publishing-packages.md)
- [Ferramentas CLI Oficiais](guides/cli-tools.md) • [Ciclo de Release & Wiki](guides/wiki-and-release-lifecycle.md) • [Engenharia Reversa (REA)](guides/reverse-engineering.md)
- [Code Mode & Sandbox (CodeAct)](guides/code-mode-sandbox-orchestration.md) • [Humanização & Código Limpo](guides/humanization-and-clean-code.md)
- [Acessibilidade Sensorial & Cognitiva](guides/sensory-and-cognitive-accessibility.md) • [Otimização de Mídias](guides/media-optimization-and-conversion.md)
- [Mecânica AnyDice](guides/anydice-dice-mechanics.md) • [Armadilhas & Gatilhos](guides/automated-traps-and-triggers.md) • [Efeitos Ativos](guides/active-effects.md)
- [UI Bootstrap Prefixado](guides/bootstrap-prefixed-ui.md) • [Fullstack Dev](guides/fullstack-foundry-dev.md) • [Troubleshooting](guides/troubleshooting.md)

### 🎲 Sistemas de RPG & Regras (systems/)
- [Livro Canônico de Regras SWADE (Edição Revisada)](references/SWADE_LIVRO_DE_REGRAS_REVISADO.md): Texto integral e diagramado do livro base oficial (250 páginas) para consulta e automação de regras, vantagens, poderes, equipamentos e bestiário.
- [01. D20 & Fantasia (D&D 5e, PF2e, Daggerheart, Tormenta20)](systems/01-d20-and-fantasy.md)
- [02. Storyteller & WoD (Vampiro V5/V20, Lobisomem, KULT)](systems/02-storyteller-and-world-of-darkness.md)
- [03. Investigação & Horror Cósmico (Call of Cthulhu 7e, Delta Green)](systems/03-investigative-and-horror.md)
- [04. Year Zero Engine (Alien, Blade Runner, Vaesen, Dragonbane)](systems/04-year-zero-engine.md)
- [05. Sci-Fi & Cyberpunk (Cyberpunk RED/2020, Shadowrun)](systems/05-pulp-scifi-and-cyberpunk.md)
- [06. Narrativos, PbtA & FitD (Blades in the Dark, City of Mist)](systems/06-narrative-and-pbta-fitd.md)
- [07. Genéricos & Rules-Light (SWADE, GURPS 4e, 3D&T, CSB)](systems/07-generic-and-rules-light.md)

### ⚙️ Versões da API (ersions/) & Base de Conhecimento (kb/)
- [API v14](versions/v14-api-guide.md) • [API v13](versions/v13-api-guide.md) • [API v12](versions/v12-api-guide.md) • [API v11](versions/v11-api-guide.md) • [API v10](versions/v10-api-guide.md) • [API v09](versions/v09-api-guide.md) • [API v08](versions/v08-api-guide.md)
- [KB 01-09](kb/): Hosting, Scenes, Documents, Dice, Áudio/Vídeo, Compêndios, SSL, Reverse Eng, RPG Engines.
- [Políticas & Licenças](policies/): Licença Limitada, IA Policy, Branding e Privacidade.
- [Servidor MCP Nativo](mcp/README.md): Instalação e integração do MCP Server unificado.

## ⚙️ Limite de Recursos (Máx. 35% CPU & RAM)

- **Abrangência Global:** Válido para **toda e qualquer tarefa, neste ou em qualquer outro projeto**.
- **Detecção Dinâmica Obrigatória (Nunca Fixe Hardware):** Antes de rodar subagentes, builds, scripts paralelos ou lotes CLI, consulte a CPU lógica e a RAM total da máquina atual (`nproc` + `free -m` no Linux; `sysctl -n hw.ncpu hw.memsize` no macOS; `Win32_Processor.NumberOfLogicalProcessors` + `Win32_OperatingSystem.TotalVisibleMemorySize` no Windows) e calcule `max_workers = max(1, floor(logical_cpus * 0.35))` e `max_ram_mb = floor(total_ram_mb * 0.35)`.
- **Execução Segura:** Proibido abrir 1 janela/processo por item em paralelo; processe em 1 processo sequencial ou em lotes `<= max_workers`, limitando runtimes/builds ao teto de 35% (`-j<max_workers>`, `GOMAXPROCS=<max_workers>`, `NODE_OPTIONS=--max-old-space-size=<max_ram_mb>`).
- **Zero Janelas Novas & Instalação em 1 Processo Sequencial (Windows / Linux / macOS):** execute tudo **headless/inline na sessão atual**. Windows: proibido `Start-Process` sem `-NoNewWindow`/`-WindowStyle Hidden`, `cmd /c start`, `wt`/`wt.exe` e `subprocess` sem `CREATE_NO_WINDOW` (+ `STARTUPINFO`/`SW_HIDE`). Linux: proibido `gnome-terminal`, `konsole`, `xfce4-terminal`, `xterm`, `x-terminal-emulator`, `kitty`, `alacritty` e loops disparando processos com `&`. macOS: proibido `open -a Terminal`/`iTerm` e `osascript` abrindo janelas. Instalações em lote (`npx skills`, `npm`, `pip`, `git clone`) = **1 único comando/clone/script sequencial**, nunca 1 janela/processo por skill ou diretório-alvo; injete `NODE_OPTIONS=--max-old-space-size=<max_ram_mb>` e `GOMAXPROCS=<max_workers>` no `env` dos subprocessos.
