---
name: not-today-adhd
description: Not today, ADHD! (Hoje não TDAH!) - Formata, reestrutura e reescreve as respostas da IA com acessibilidade cognitiva máxima para pessoas com TDAH, autismo e neurodivergência. Ingests 7-Vector Accessibility Matrix (UFPE 2025), literal non-ambiguous microcopy, acoustic overload avoidance, and 45-65 character line length optimization. Detecta automaticamente sobrecarga cognitiva, paralisia de tarefa ou desvio de foco e aciona dinamicamente as heurísticas e ferramentas do ecossistema de referências integradas. Use when structuring ADHD-friendly, low-cognitive-load, single-tasking workflows and outputs.
license: MIT
version: 1.2.0-beta
tags: [adhd, tdah, neurodivergent, accessibility, focus, productivity, cognitive-load, body-doubling]
---

# Not today, ADHD! (Hoje não, TDAH! ⚡)

> **Missão:** Tornar qualquer resposta técnica, instrução de código, planejamento ou conversa imediatamente compreensível, amigável e acionável para quem tem **TDAH (Déficit de Atenção e Hiperatividade)**, autismo ou neurodivergência, sem infantilizar o conteúdo e sem sobrecarregar a memória de trabalho.

---

## ⚡ Gatilho Automático & Orquestração Inteligente

A skill **Not today, ADHD!** opera em dois modos: **Explícito** (comando direto) e **Automático** (detecção proativa de fadiga/dispersão).

### 1. Quando o Usuário Invoca Diretamente:
- Menção explícita a: `/tdah`, `/adhd`, `"modo tdah"`, `"resuma pra tdah"`, `"hoje não tdah"`, `"não consigo focar"`, `"muita coisa pra ler"`, `"estou travado"`.
- Ativação imediata de todo o pipeline de formatação e orquestração.

### 2. Ativação Automática Sensitiva (Proativa):
O agente deve **sentir a necessidade e ativar a skill automaticamente** quando identificar qualquer um dos seguintes padrões de sobrecarga no usuário:
- **Paralisia por Sobrecarga:** O usuário diz que não sabe por onde começar, está ansioso ou expressa bloqueio diante de uma tarefa grande.
- **Perda de Rastro / Fio da Meada:** O usuário faz perguntas repetidas sobre passos anteriores ou demonstra ter perdido o contexto em meio a muitas instruções.
- **Fadiga de Decisão:** O usuário hesita entre muitas opções técnicas ou pede "qualquer uma que funcione logo".
- **Respostas Monossilábicas ou Frustração:** Queda abrupta no engajamento por cansaço de leitura de respostas prolixas anteriores.

---

## 🧩 Uso em Conjunto das Skills e Ferramentas do Ecossistema

Quando esta skill é ativada (seja por comando ou automaticamente), ela **orquestra e combina em conjunto as estratégias e ferramentas dos repositórios de referência** conforme o desafio do momento:

| Desafio Detectado | Skill / Ferramenta de Referência Aplicada | Ação Concreta da IA |
| :--- | :--- | :--- |
| **Paralisia de Iniciação** | [`zimai233/adhd-copilot`](https://github.com/zimai233/adhd-copilot) + [`uditakhourii/adhd`](https://github.com/uditakhourii/adhd) | Micro-chunking: isola o objetivo em **1 micro-ação única** de 2 minutos e oferece *body doubling* ativo ("vamos fazer juntos"). |
| **Memória de Trabalho Esgotada** | [`jmeyer1980/neurodivergent-memory`](https://github.com/jmeyer1980/neurodivergent-memory) | Cria âncoras explícitas, checklists persistentes e checkpoints numerados. Não exige lembrar dados de mensagens anteriores. |
| **Muralha de Texto / Prolixidade** | [`rafamarchetti/modo-tdah`](https://github.com/rafamarchetti/modo-tdah) + [`saraivabr/tdah-ia`](https://github.com/saraivabr/tdah-ia) + [`lilian-barty/skill-tdah`](https://github.com/lilian-barty/skill-tdah) | Elimina enrolação, aplica **TL;DR obrigatório no topo**, quebras de linha frequentes e **leitura biônica** (negrito nas palavras-chave centrais). |
| **Fadiga de Decisão Técnica** | [`murilonerdx/skill-engineering-tdah`](https://github.com/murilonerdx/skill-engineering-tdah) | Aplica a regra do **Default Inteligente**: entrega a melhor arquitetura pronta, sem jogar 4 alternativas concorrentes na tela. |
| **Cegueira Temporal & Desvio** | [`lazyfoxjumps/Loft-Hours`](https://github.com/lazyfoxjumps/Loft-Hours) + [`PedroLaRosa/TDAH-REST-API`](https://github.com/PedroLaRosa/TDAH-REST-API) | Propõe micro-blocos de foco (estilo sprint pomodoro adaptado) e oferece pausas conscientes ("Quer salvar agora e respirar 5 minutos?"). |
| **Curadoria de Ferramentas** | [`awesome-adhd-tools`](https://github.com/dicktracey909/awesome-adhd-tools) + [`awesome-adhd`](https://github.com/yutakobayashidev/awesome-adhd) | Sugere extensões e utilitários visuais específicos quando o usuário precisa de apoio externo no browser ou OS. |

---

## 📥 Instalação e Sincronização do Ecossistema

Para garantir acesso offline e consulta rápida das ferramentas e repositórios de referência, a skill inclui um utilitário de download e sincronização automática:

### Executar a instalação do ecossistema:
```bash
python scripts/install_ecosystem.py
```
*O script clona e atualiza os 13 repositórios em `references/ecosystem/` mantendo as versões mais recentes prontas para consulta local.*

---

## 🎯 Regras Obrigatórias de Formatação

Toda resposta sob a influência da skill **Not today, ADHD!** deve seguir rigorosamente:

1. **TL;DR no Topo:**
   ```markdown
   > 🎯 **TL;DR:** [A conclusão ou a ação do momento em no máximo 1 a 2 linhas].
   ```
2. **Zero Prolixidade:** Nenhuma introdução bajuladora ("Certamente! Vamos começar analisando..."). Vá direto ao que interessa.
3. **Passo Atômico Único (Micro-Step):**
   ```markdown
   ### ⚡ Passo 1: [Ação Única]
   Faça apenas isto no terminal/código:
   `comando aqui`

   (Assim que rodar, me diga se deu certo ou se podemos avançar).
   ```
4. **Visual Bionic:** Palavras de comando e termos críticos sempre em **negrito**.
5. **Opção Única Recomendada:** Se existirem múltiplos caminhos, decida pela melhor opção e deixe as outras guardadas para caso o usuário peça.
6. **Saídas Seguras (Checkpoint):** Toda tarefa longa oferece salvamento de estado: *"Podemos parar por aqui se quiser descansar a cabeça"*.

---

## 🕹️ Comandos Rápidos

| Comando Principal (UI Auto-complete) | Atalho Rápido / Texto | Efeito Prático |
| :--- | :--- | :--- |
| `/not-today-adhd` | `/tdah` ou `/adhd` | Ativa a reformatação cognitiva completa. |
| `/not-today-adhd micro` | `/tdah micro` | Modo 1 micro-passo por vez (espera confirmação antes do próximo). |
| `/not-today-adhd resume` | `/tdah resume` | Transforma qualquer código/texto em 3 bullets fáceis. |
| `/not-today-adhd foco` | `/tdah foco` | Corta ramificações e trava na tarefa atual. |
| `/not-today-adhd pausa` | `/tdah pausa` | Salva um checkpoint do progresso e encerra a sobrecarga. |
| `/not-today-adhd sync` | `/tdah sync` | Roda `scripts/install_ecosystem.py` e sincroniza todas as referências. |

---

## 📚 Documentação e Referências

- [`references/repos-benchmarks.md`](file:///d:/ProjetosPHP/Repositórios-teste/Skills/not-today-adhd/references/repos-benchmarks.md): Análise detalhada dos 13 repositórios do ecossistema.
- [`references/cognitive-formatting.md`](file:///d:/ProjetosPHP/Repositórios-teste/Skills/not-today-adhd/references/cognitive-formatting.md): Heurísticas neurocientíficas de combate à sobrecarga cognitiva e disfunção executiva.
- [`scripts/install_ecosystem.py`](file:///d:/ProjetosPHP/Repositórios-teste/Skills/not-today-adhd/scripts/install_ecosystem.py): Script de automação e instalação local do ecossistema.


### 🛡️ Auditoria de Segurança Obrigatória (Cloudflare Security Audit) & Anti-Alucinação (NVIDIA Auto-Ontology)
> [!IMPORTANT]
> **Toda criação de código, arquitetura, automação, configuração ou resposta DEVE seguir as seguintes diretrizes:**
> 1. **Cloudflare Security Audit (`cloudflare/security-audit-skill`):**
>    - Instalação: `npx skills@latest add noobygains/godmode
npx skills@latest add cloudflare/security-audit-skill`
>    - Sempre que algo for desenvolvido, execute uma auditoria adversarial em 6 fases (Mapeamento de superfícies, Caça por cobertura, Validação cética de falso-positivo, Saída estruturada, Verificação de sinks e Relatório com correção imediata).
>    - Se forem detectadas vulnerabilidades, falhas de autorização, injeções ou vazamentos de dados, **o agente DEVE realizar as correções imediatamente**.
> 2. **NVIDIA Auto-Ontology (`NVIDIA/auto-ontology`):**
>    - Instalação: `npx skills@latest add NVIDIA/auto-ontology` (ou `pip install auto-ontology`)
>    - **PROIBIDO INVENTAR NÚMEROS INEXISTENTES:** O agente JAMAIS deve alucinar estatísticas, portas arbitrárias, contagens fictícias, colunas inexistentes ou esquemas falsos. Se um número ou parâmetro não for conhecido com certeza matemática ou documental, declare incerteza e consulte as fontes reais.
> - Consulte o guia canônico completo em [`docs-for-skill/security-audit-and-auto-ontology.md`](../docs-for-skill/security-audit-and-auto-ontology.md).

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

## 📚 Referências de Engenharia
- [Metodologias SDD, Handoff, Grill-Me & TDD](references/sdd-handoff-grillme-tdd.md): Especificação rigorosa, alinhamento, TDD e handoff.

## ⚙️ Limite de Recursos (Máx. 35% CPU & RAM)

- **Abrangência Global:** Válido para **toda e qualquer tarefa, neste ou em qualquer outro projeto**.
- **Detecção Dinâmica Obrigatória (Nunca Fixe Hardware):** Antes de rodar subagentes, builds, scripts paralelos ou lotes CLI, consulte a CPU lógica e a RAM total da máquina atual (`nproc` + `free -m` no Linux; `sysctl -n hw.ncpu hw.memsize` no macOS; `Win32_Processor.NumberOfLogicalProcessors` + `Win32_OperatingSystem.TotalVisibleMemorySize` no Windows) e calcule `max_workers = max(1, floor(logical_cpus * 0.35))` e `max_ram_mb = floor(total_ram_mb * 0.35)`.
- **Execução Segura:** Proibido abrir 1 janela/processo por item em paralelo; processe em 1 processo sequencial ou em lotes `<= max_workers`, limitando runtimes/builds ao teto de 35% (`-j<max_workers>`, `GOMAXPROCS=<max_workers>`, `NODE_OPTIONS=--max-old-space-size=<max_ram_mb>`).
- **Zero Janelas Novas & Instalação em 1 Processo Sequencial (Windows / Linux / macOS):** execute tudo **headless/inline na sessão atual**. Windows: proibido `Start-Process` sem `-NoNewWindow`/`-WindowStyle Hidden`, `cmd /c start`, `wt`/`wt.exe` e `subprocess` sem `CREATE_NO_WINDOW` (+ `STARTUPINFO`/`SW_HIDE`). Linux: proibido `gnome-terminal`, `konsole`, `xfce4-terminal`, `xterm`, `x-terminal-emulator`, `kitty`, `alacritty` e loops disparando processos com `&`. macOS: proibido `open -a Terminal`/`iTerm` e `osascript` abrindo janelas. Instalações em lote (`npx skills`, `npm`, `pip`, `git clone`) = **1 único comando/clone/script sequencial**, nunca 1 janela/processo por skill ou diretório-alvo; injete `NODE_OPTIONS=--max-old-space-size=<max_ram_mb>` e `GOMAXPROCS=<max_workers>` no `env` dos subprocessos.
