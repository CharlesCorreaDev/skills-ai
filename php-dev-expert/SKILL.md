---
name: php-dev-expert
description: Especialista no ecossistema PHP abrangendo das versões 7.4 ao 8.5. Orquestra 11 subagentes especializados cobrindo Specs, PRs, SSD & Handoff Clean Arch, Frameworks (Laravel/Symfony/Flight/Spiral), Alta Performance (FrankenPHP/RoadRunner/Swoole), Modernização Legada, Mitigação de CVEs/PHP2Shell, QA com Pest/PHPUnit, Auditoria SAST PHPStan L9, Banco de Dados, SemVer e Documentação Técnica Bilíngue (EN/PT-BR). Use when writing, refactoring, or auditing modern PHP 8.4+ applications, APIs, or Composer packages.
---

# PHP Dev Expert 🐘⚡
> *by Charles Corrêa — Ecossistema Skills AI* • **Suíte Federada de 11 Subagentes para PHP (0.11.0-beta)**

---

## 🏛️ Topologia dos 11 Subagentes Especializados

Para erradicar código depreciado, vulnerabilidades críticas e inconsistências arquiteturais:

```mermaid
flowchart TD
    User([Usuário / Desenvolvedor]) --> Showrunner[1. Tech Lead & Orquestrador PHP]
    Showrunner --> SpecArchitect[2. Specs, PRs, SSD & Handoff Clean Arch/DDD]
    SpecArchitect --> FrameworkDev[3. Frameworks Laravel/Symfony/Flight/Spiral]
    SpecArchitect --> HighPerfDev[4. Alta Performance FrankenPHP/RoadRunner]
    SpecArchitect --> LegacyModernizer[5. Modernização Legada v7.4 a v8.5]
    FrameworkDev & HighPerfDev & LegacyModernizer --> SecurityShield[6. Mitigador CVE & PHP2Shell]
    FrameworkDev & HighPerfDev & LegacyModernizer --> QATester[7. QA & Testes Pest/PHPUnit]
    SecurityShield & QATester --> SastAuditor[8. Auditor SAST PHPStan L9/Pint]
    SastAuditor --> DevopsDatabase[9. Banco de Dados & CI/CD]
    DevopsDatabase --> VersionRelease[10. Guardião SemVer 2.0.0]
    VersionRelease --> TechnicalWriter[11. Documentador Bilíngue EN/PT-BR]
    TechnicalWriter --> SpecArchitect
    SpecArchitect --> OutputFinal([Código PHP Moderno, Blindado e Testado])
```

---

## ⚡ Regras Canônicas & Portões Obrigatórios (Fast Gates)

1. **Tipagem Estrita Obrigatória:** Sempre declare declare(strict_types=1); no topo de todo arquivo PHP moderno.
2. **Mitigação CVE / PHP2Shell:** Nunca passe inputs não sanitizados para funções de execução ou descompactação.
3. **Padrão de Qualidade SAST:** Código validado para conformidade com PHPStan Level 9 e PSR-12.
4. **SemVer 2.0.0 (PT-BR) & Padrão Bilíngue:** Releases e documentações estritamente em EN e PT-BR.
5. **Portão de Testes Unitários:** Classes críticas de negócio devem vir acompanhadas de testes em Pest ou PHPUnit.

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

## 📚 Índice Modular de Referências (Carregamento Sob Demanda)

- [Metodologias SDD, Handoff, Grill-Me & TDD](references/sdd-handoff-grillme-tdd.md): Especificação rigorosa, alinhamento, TDD e handoff.
- [Arquitetura dos 11 Subagentes](references/arquitetura-subagentes-php.md): Detalhamento dos papéis e fluxos de trabalho.
- [Cheatsheet Rápido](cheatsheet.md): Sintaxe moderna do PHP 8.x, match expressions, enums e readonly classes.
- [Padrões de Arquitetura](patterns.md): Injeção de dependências, Repository Pattern e Middlewares.
- [Blindagem de Segurança & CVEs](security-cves.md): Proteções contra PHP2Shell e ataques comuns.
- [Framework Spiral](frameworks/spiral/SKILL.md) • [Flight PHP Guide](frameworks/) • [Servidores Modernos](servers/)

## ⚙️ Limite de Recursos (Máx. 35% CPU & RAM)

- **Abrangência Global:** Válido para **toda e qualquer tarefa, neste ou em qualquer outro projeto**.
- **Detecção Dinâmica Obrigatória (Nunca Fixe Hardware):** Antes de rodar subagentes, builds, scripts paralelos ou lotes CLI, consulte a CPU lógica e a RAM total da máquina atual (`nproc` + `free -m` no Linux; `sysctl -n hw.ncpu hw.memsize` no macOS; `Win32_Processor.NumberOfLogicalProcessors` + `Win32_OperatingSystem.TotalVisibleMemorySize` no Windows) e calcule `max_workers = max(1, floor(logical_cpus * 0.35))` e `max_ram_mb = floor(total_ram_mb * 0.35)`.
- **Execução Segura:** Proibido abrir 1 janela/processo por item em paralelo; processe em 1 processo sequencial ou em lotes `<= max_workers`, limitando runtimes/builds ao teto de 35% (`-j<max_workers>`, `GOMAXPROCS=<max_workers>`, `NODE_OPTIONS=--max-old-space-size=<max_ram_mb>`).
- **Zero Janelas Novas & Instalação em 1 Processo Sequencial (Windows / Linux / macOS):** execute tudo **headless/inline na sessão atual**. Windows: proibido `Start-Process` sem `-NoNewWindow`/`-WindowStyle Hidden`, `cmd /c start`, `wt`/`wt.exe` e `subprocess` sem `CREATE_NO_WINDOW` (+ `STARTUPINFO`/`SW_HIDE`). Linux: proibido `gnome-terminal`, `konsole`, `xfce4-terminal`, `xterm`, `x-terminal-emulator`, `kitty`, `alacritty` e loops disparando processos com `&`. macOS: proibido `open -a Terminal`/`iTerm` e `osascript` abrindo janelas. Instalações em lote (`npx skills`, `npm`, `pip`, `git clone`) = **1 único comando/clone/script sequencial**, nunca 1 janela/processo por skill ou diretório-alvo; injete `NODE_OPTIONS=--max-old-space-size=<max_ram_mb>` e `GOMAXPROCS=<max_workers>` no `env` dos subprocessos.
