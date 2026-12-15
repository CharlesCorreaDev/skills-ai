---
name: second-brain-plus
description: Persistent memory, context management, and second brain orchestration suite for AI agents via Notion API, GitHub CLI (gh), GitLab CLI (glab), and local structured files. Orquestra 7 subagentes cobrindo Contexto/Memoria, Specs/PRs/SSD/Handoff, Ingestao P.A.R.A. 2.0, ADRs Imutaveis, Integracao Notion API, Versionamento Git gh/glab e Ergonomia Cognitiva TDAH. Sincroniza automaticamente conhecimentos do projeto, logs episodicos e decisoes de arquitetura para eliminar amnesia e alucinacoes. Use when persisting ADRs, specs, PRs, handoffs, or Obsidian/Notion knowledge in .second-brain/.
---

# Second Brain Plus 🧠⚡💾
> *by Charles Corrêa — Ecossistema Skills AI* • **Suíte Federada de 7 Subagentes de Memória Persistente (v0.2.0-beta)**

---

## 🏛️ Topologia dos 7 Subagentes Especializados

Para erradicar a amnésia e registrar 100% das decisões, especificações, PRs e handoffs do projeto em memória persistente:

```mermaid
flowchart TD
    User([Usuário / Desenvolvedor / User]) --> Showrunner[1. Orquestrador de Contexto & Memória]
    Showrunner --> SpecHandoff[2. Specs, PRs, SSD & Handoff]
    Showrunner --> Ingestor[3. Ingestor & Triador P.A.R.A. 2.0]
    SpecHandoff --> AdrArchitect[4. Arquiteto de Decisões & ADRs Imutáveis]
    Ingestor & AdrArchitect --> NotionBridge[5. Integração Notion API]
    SpecHandoff & AdrArchitect --> GitSync[6. Versionamento Git gh/glab]
    NotionBridge & GitSync --> NeuroSync[7. Auditor de Saúde & Ergonomia TDAH]
    NeuroSync --> OutputFinal([Memória Sincronizada, Consistente & Blindada])
```

---

## ⌨️ Comandos de Barra Canônicos (/second-brain)

| Comando | Descrição / Finalidade |
|---|---|
| /second-brain install | Executa wizard interativo e provisiona o cofre PARA e bancos do Notion. |
| /second-brain save memory <fato> | Salva fato ou aprendizado atômico na memória persistente. |
| /second-brain adr <título> | Registra uma Decisão de Arquitetura (ADR) imutável anti-alucinação. |
| /second-brain spec <título> | Registra uma Especificação Técnica (Tech Spec / SSD) formal do projeto. |
| /second-brain pr <título> | Gera e persiste a descrição atômica de PR e critérios de aceitação. |
| /second-brain handoff <título> | Estrutura o guia de handoff e homologação do projeto. |
| /second-brain sync | Dispara sincronização bidirecional imediata (Notion, Git, claude-mem). |
| /second-brain status | Exibe telemetria, integridade de notas e conectividade com a API. |
| /second-brain git-sync | Comita e envia alterações do cofre para o repositório remoto Git. |
| /second-brain focus / tdah | Ativa visão de tarefa única e formatação neurodivergente (not-today-adhd). |

---

## ⚡ Regras Canônicas & Portões Obrigatórios (Fast Gates)

1. **Auto-Sync Obrigatório:** Sempre que uma nota, decisão, spec ou PR for alterada, execute `python second-brain-plus/scripts/auto_sync.py --now` (no Windows, se `python` apontar para o alias da Microsoft Store e falhar, use `py -3`, `python3`, `uv run --no-project` ou o caminho explícito do interpretador ativo).
2. **Memória de Ciclo de Vida (Specs/SSD/PRs/Handoff):** Registre decisões e alterações de arquitetura em .second-brain/ para consulta de futuras sessões de IA.
3. **5 Camadas de Memória:** Respeite a hierarquia: Memória de Trabalho (RAM/Caveman), Episódica (claude-mem), Semântica (graphify), Procedural (Skills) e Decisória (ADRs/Specs).
4. **SemVer 2.0.0 (PT-BR) & Padrão Bilíngue:** Releases e documentações estritamente em EN e PT-BR.
5. **Grill-then-Persist:** Alinhe decisões complexas com o usuário antes de gravá-las como ADR/Spec definitiva.
6. **Obsidian Flavored Markdown (`obsidian-markdown`):** Ao escrever notas em `.second-brain/`, suporte `[[wikilinks|Alias]]` (escapando `\|` em tabelas), `![[embeds]]`, `^block-id` e callouts `> [!type]` respeitando `.obsidian/app.json`.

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
- [Arquitetura dos 7 Subagentes](references/arquitetura-subagentes-second-brain.md): Perfis e responsabilidades de cada especialista.
- [Guia Completo em Português](references/guide-ptbr.md): Arquitetura detalhada das 5 camadas, sinergias e comandos de terminal.
- [Full Documentation Guide (English)](references/guide-en.md): In-depth 5-layer memory model, Notion developer ecosystem and CLI options.
- [Blueprint do Notion](templates/notion/second_brain_blueprint.json): Especificação JSON dos 7 bancos de dados relacionais.

## ⚙️ Limite de Recursos (Máx. 35% CPU & RAM)

- **Abrangência Global:** Válido para **toda e qualquer tarefa, neste ou em qualquer outro projeto**.
- **Detecção Dinâmica Obrigatória (Nunca Fixe Hardware):** Antes de rodar subagentes, builds, scripts paralelos ou lotes CLI, consulte a CPU lógica e a RAM total da máquina atual (`nproc` + `free -m` no Linux; `sysctl -n hw.ncpu hw.memsize` no macOS; `Win32_Processor.NumberOfLogicalProcessors` + `Win32_OperatingSystem.TotalVisibleMemorySize` no Windows) e calcule `max_workers = max(1, floor(logical_cpus * 0.35))` e `max_ram_mb = floor(total_ram_mb * 0.35)`.
- **Execução Segura:** Proibido abrir 1 janela/processo por item em paralelo; processe em 1 processo sequencial ou em lotes `<= max_workers`, limitando runtimes/builds ao teto de 35% (`-j<max_workers>`, `GOMAXPROCS=<max_workers>`, `NODE_OPTIONS=--max-old-space-size=<max_ram_mb>`).
- **Zero Janelas Novas & Instalação em 1 Processo Sequencial (Windows / Linux / macOS):** execute tudo **headless/inline na sessão atual**. Windows: proibido `Start-Process` sem `-NoNewWindow`/`-WindowStyle Hidden`, `cmd /c start`, `wt`/`wt.exe` e `subprocess` sem `CREATE_NO_WINDOW` (+ `STARTUPINFO`/`SW_HIDE`). Linux: proibido `gnome-terminal`, `konsole`, `xfce4-terminal`, `xterm`, `x-terminal-emulator`, `kitty`, `alacritty` e loops disparando processos com `&`. macOS: proibido `open -a Terminal`/`iTerm` e `osascript` abrindo janelas. Instalações em lote (`npx skills`, `npm`, `pip`, `git clone`) = **1 único comando/clone/script sequencial**, nunca 1 janela/processo por skill ou diretório-alvo; injete `NODE_OPTIONS=--max-old-space-size=<max_ram_mb>` e `GOMAXPROCS=<max_workers>` no `env` dos subprocessos.
