---
name: bootstrap-ux-ui-plus
description: Master UX/UI design, usability engineering, responsive interface architecture, cognitive ergonomics, and neurodiversity (ADHD & Autism Spectrum) using Bootstrap (v5.3 & v6.0) across HTML, PHP, Node.js, React, Python, Django, Java, and modern web frameworks. Orquestra 11 subagentes cobrindo Specs/PRs/SSD/Handoff, Leis de UX, Neurodiversidade (TDAH/TEA), Psicologia das Cores, CSS Scoped, Responsividade Mobile-First, Acessibilidade WCAG 2.2 AA, Multi-Framework, Design Anti-Slop e Design System Bilíngue. Use when designing responsive UIs, Bootstrap 5.3/6.0 components, WCAG 2.2 AA accessibility, or neurodivergent-friendly (ADHD/TEA) interfaces.
---

# Bootstrap UX/UI Plus 🎨⚡
> *by Charles Corrêa — Ecossistema Skills AI* • **Suíte Federada de 11 Subagentes de UX/UI & Ergonomia (0.8.0-beta)**

---

## 🏛️ Topologia dos 11 Subagentes Especializados

Para erradicar interfaces genéricas, falhas de acessibilidade e sobrecarga cognitiva:

```mermaid
flowchart TD
    User([Usuário / Desenvolvedor]) --> Showrunner[1. Diretor de Arte & Orquestrador UX/UI]
    Showrunner --> SpecUxHandoff[2. Specs, PRs, SSD & Handoff UX Design System]
    SpecUxHandoff --> UxArchitect[3. Leis de UX Fitts/Hick/Miller]
    UxArchitect --> NeuroErgonomist[3. Neurodiversidade TDAH/TEA]
    UxArchitect --> ColorPsychologist[4. Psicologia das Cores Eva Heller]
    NeuroErgonomist & ColorPsychologist --> ComponentDev[5. Front-end Bootstrap & CSS Scoped]
    ComponentDev --> ResponsiveArchitect[6. Responsividade & Mobile-First]
    ComponentDev & ResponsiveArchitect --> AccessibilityAuditor[7. Acessibilidade WCAG 2.2 AA]
    AccessibilityAuditor --> MultiFrameworkDev[8. Adaptador Multi-Framework]
    MultiFrameworkDev --> DesignSigner[9. Auditor de Design Anti-Slop]
    DesignSigner --> TechnicalWriter[10. Documentador Design System EN/PT-BR]
    TechnicalWriter --> UxArchitect
    UxArchitect --> OutputFinal([Interface Impecável, Acessível e Responsiva])
```

---

## ⚡ Regras Canônicas & Portões Obrigatórios (Fast Gates)

1. **Acessibilidade WCAG 2.2 AA Obrigatória:** Contraste mínimo 4.5:1 em textos normais e navegação completa via teclado.
2. **Ergonomia para Neurodiversidade:** Design com baixo ruído visual, âncoras cognitivas e passos claros (TDAH e TEA).
3. **Isolamento de CSS (Scoped):** Utilize prefixos ou namespaces de classes para evitar vazamento de estilos no DOM hospedeiro.
4. **SemVer 2.0.0 (PT-BR) & Padrão Bilíngue:** Releases e documentações estritamente em EN e PT-BR.
5. **Portão de Design Anti-Slop (`hallmark` + `antialgorithm`):** Elimine layouts genéricos de IA; aplique `overflow-x: clip` (nunca `100vw`), proíba `transition: all` e animações de `width`/`height`/`top`/`left`, exija `:focus-visible` e `prefers-reduced-motion: reduce`, nunca invente métricas/depoimentos e evite a primeira escolha média/clichê.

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

- [Metodologias SDD, Handoff, Grill-Me & TDD](references/sdd-handoff-grillme-tdd.md): Especificação rigorosa, alinhamento, TDD e handoff.
- [Arquitetura dos 10 Subagentes](references/arquitetura-subagentes-bootstrap.md): Papéis e especialidades detalhadas.
- [Leis de UX](laws/): Hick, Fitts, Miller, Jakob e Zeigarnik explicadas e aplicadas.
- [Heurísticas de Usabilidade](heuristics/): As 10 Heurísticas de Jakob Nielsen com exemplos.
- [Neurodiversidade & Ergonomia](neurodiversity/): Protocolos visuais para TDAH, Autismo e baixa carga cognitiva.
- [Psicologia das Cores](psychology/): Aplicação de paletas segundo Eva Heller e conforto sensorial.
- [Acessibilidade WCAG](accessibility/): Checklists práticos de conformidade AA.
- [Padrões de Interface & Dashboards](patterns/): Componentes corporativos criados por Charles Corrêa.
- [Design & Branding — Sistema Visual](references/design-branding-sistema-visual.md): Design system, tokens, acessibilidade (WCAG 2.2 AA), UI patterns, handoff, responsivo.
- [Qualidade, Testes, Documentação & Versionamento](references/qualidade-testes-documentacao-versionamento.md): Pirâmide de testes, docs as code, ADR, SemVer, Conventional Commits, quality gates.

## ⚙️ Limite de Recursos (Máx. 35% CPU & RAM)

- **Abrangência Global:** Válido para **toda e qualquer tarefa, neste ou em qualquer outro projeto**.
- **Detecção Dinâmica Obrigatória (Nunca Fixe Hardware):** Antes de rodar subagentes, builds, scripts paralelos ou lotes CLI, consulte a CPU lógica e a RAM total da máquina atual (`nproc` + `free -m` no Linux; `sysctl -n hw.ncpu hw.memsize` no macOS; `Win32_Processor.NumberOfLogicalProcessors` + `Win32_OperatingSystem.TotalVisibleMemorySize` no Windows) e calcule `max_workers = max(1, floor(logical_cpus * 0.35))` e `max_ram_mb = floor(total_ram_mb * 0.35)`.
- **Execução Segura:** Proibido abrir 1 janela/processo por item em paralelo; processe em 1 processo sequencial ou em lotes `<= max_workers`, limitando runtimes/builds ao teto de 35% (`-j<max_workers>`, `GOMAXPROCS=<max_workers>`, `NODE_OPTIONS=--max-old-space-size=<max_ram_mb>`).
- **Zero Janelas Novas & Instalação em 1 Processo Sequencial (Windows / Linux / macOS):** execute tudo **headless/inline na sessão atual**. Windows: proibido `Start-Process` sem `-NoNewWindow`/`-WindowStyle Hidden`, `cmd /c start`, `wt`/`wt.exe` e `subprocess` sem `CREATE_NO_WINDOW` (+ `STARTUPINFO`/`SW_HIDE`). Linux: proibido `gnome-terminal`, `konsole`, `xfce4-terminal`, `xterm`, `x-terminal-emulator`, `kitty`, `alacritty` e loops disparando processos com `&`. macOS: proibido `open -a Terminal`/`iTerm` e `osascript` abrindo janelas. Instalações em lote (`npx skills`, `npm`, `pip`, `git clone`) = **1 único comando/clone/script sequencial**, nunca 1 janela/processo por skill ou diretório-alvo; injete `NODE_OPTIONS=--max-old-space-size=<max_ram_mb>` e `GOMAXPROCS=<max_workers>` no `env` dos subprocessos.
