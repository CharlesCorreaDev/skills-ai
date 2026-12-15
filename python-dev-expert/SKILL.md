---
name: python-dev-expert
description: Especialista no ecossistema Python moderno (Python 3.12 a 3.16+, Astral uv, Ruff, FastAPI, Django 6+, Flask, PyTorch, LangChain). Orquestra 11 subagentes especializados cobrindo Specs, PRs, SSD & Handoff Assíncronas, Tooling Astral (uv/ruff), Frameworks Web, Dados/IA (pdf-oxide/LangChain), CLI Typer, Tipagem Estrita Mypy, QA com Pytest, Auditoria SAST Bandit, SemVer e Documentação Técnica Bilíngue (EN/PT-BR). Use when writing, refactoring, or auditing modern Python 3.12+ code with uv, Ruff, FastAPI, Django, or pytest.
---

# Python Dev Expert 🐍⚡
> *by Charles Corrêa — Ecossistema Skills AI* • **Suíte Federada de 11 Subagentes para Python (0.6.0-beta)**

---

## 🏛️ Topologia dos 11 Subagentes Especializados

Para erradicar código lento, dependências conflitantes e tipagem ausente:

```mermaid
flowchart TD
    User([Usuário / Desenvolvedor]) --> Showrunner[1. Tech Lead & Orquestrador Python]
    Showrunner --> SpecArchitect[2. Specs, PRs, SSD & Handoff Arquitetura Assíncrona]
    SpecArchitect --> ToolingMaster[3. Tooling Astral uv & Ruff]
    ToolingMaster --> FrameworkDev[4. Frameworks FastAPI/Django/Flask]
    ToolingMaster --> DataAiDev[5. Dados, LLM & IA pdf-oxide/PyTorch]
    ToolingMaster --> CliAutomationDev[6. Scripts CLI & Automação Typer]
    FrameworkDev & DataAiDev & CliAutomationDev --> TypingAuditor[7. Tipagem Estrita Mypy strict]
    FrameworkDev & DataAiDev & CliAutomationDev --> QATester[8. QA & Testes Pytest/Hypothesis]
    TypingAuditor & QATester --> SecurityAuditor[9. Auditor SAST Bandit/pip-audit]
    SecurityAuditor --> ReleaseGatekeeper[10. Guardião SemVer 2.0.0]
    ReleaseGatekeeper --> TechnicalWriter[11. Documentador Bilíngue EN/PT-BR]
    TechnicalWriter --> SpecArchitect
    SpecArchitect --> OutputFinal([Código Python Moderno, Rápido e Tipado])
```

---

## ⚡ Regras Canônicas & Portões Obrigatórios (Fast Gates)

1. **Tooling Moderno (Astral uv & Ruff):** Prefira sempre uv para pacotes e ruff para linting e formatação.
2. **Tipagem Estrita Obrigatória:** Toda assinatura de função deve conter type hints e tipo de retorno explícito.
3. **PDF Oxide em Ingestão:** Processamento de PDFs e documentos pesados utiliza prioritariamente pdf_oxide.
4. **SemVer 2.0.0 (PT-BR) & Padrão Bilíngue:** Releases e documentações estritamente em EN e PT-BR.
5. **Portão de Testes Unitários:** Todo serviço e endpoint deve conter cobertura com pytest.
6. **Curadoria de Pacotes (`awesome-python-ref`):** Antes de implementar parsers, clientes ou utilitários do zero, consulte `awesome-python-ref` para adotar bibliotecas maduras do ecossistema Python.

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
- [Arquitetura dos 11 Subagentes](references/arquitetura-subagentes-python.md): Perfis e responsabilidades detalhadas.
- [Cheatsheet de Comandos](cheatsheet.md): Sintaxe moderna, match-case, pattern matching e typing.
- [Padrões de Engenharia](engineering-standards.md): Estrutura de pastas, logging estruturado e async.
- [Guia Astral Ruff](ruff-guide.md): Configuração de linting e regras de substituição do Black/Flake8.
- [Guia do Motor PDF Oxide](pdf-oxide-guide.md): Extração em alta velocidade em Rust para Python.

## ⚙️ Limite de Recursos (Máx. 35% CPU & RAM)

- **Abrangência Global:** Válido para **toda e qualquer tarefa, neste ou em qualquer outro projeto**.
- **Detecção Dinâmica Obrigatória (Nunca Fixe Hardware):** Antes de rodar subagentes, builds, scripts paralelos ou lotes CLI, consulte a CPU lógica e a RAM total da máquina atual (`nproc` + `free -m` no Linux; `sysctl -n hw.ncpu hw.memsize` no macOS; `Win32_Processor.NumberOfLogicalProcessors` + `Win32_OperatingSystem.TotalVisibleMemorySize` no Windows) e calcule `max_workers = max(1, floor(logical_cpus * 0.35))` e `max_ram_mb = floor(total_ram_mb * 0.35)`.
- **Execução Segura:** Proibido abrir 1 janela/processo por item em paralelo; processe em 1 processo sequencial ou em lotes `<= max_workers`, limitando runtimes/builds ao teto de 35% (`-j<max_workers>`, `GOMAXPROCS=<max_workers>`, `NODE_OPTIONS=--max-old-space-size=<max_ram_mb>`).
- **Zero Janelas Novas & Instalação em 1 Processo Sequencial (Windows / Linux / macOS):** execute tudo **headless/inline na sessão atual**. Windows: proibido `Start-Process` sem `-NoNewWindow`/`-WindowStyle Hidden`, `cmd /c start`, `wt`/`wt.exe` e `subprocess` sem `CREATE_NO_WINDOW` (+ `STARTUPINFO`/`SW_HIDE`). Linux: proibido `gnome-terminal`, `konsole`, `xfce4-terminal`, `xterm`, `x-terminal-emulator`, `kitty`, `alacritty` e loops disparando processos com `&`. macOS: proibido `open -a Terminal`/`iTerm` e `osascript` abrindo janelas. Instalações em lote (`npx skills`, `npm`, `pip`, `git clone`) = **1 único comando/clone/script sequencial**, nunca 1 janela/processo por skill ou diretório-alvo; injete `NODE_OPTIONS=--max-old-space-size=<max_ram_mb>` e `GOMAXPROCS=<max_workers>` no `env` dos subprocessos.
