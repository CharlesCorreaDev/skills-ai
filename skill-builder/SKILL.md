---
name: skill-builder
description: Fábrica autônoma, padronizador e instalador universal de skills para agentes de IA (Google Antigravity, Claude Code, Cursor, OpenCode, Gemini CLI, Hermes, Ollama). Acionado automaticamente sempre que uma tarefa ou projeto se torna longo, repetitivo ou complexo (>3 turnos), ou sob demanda do usuário. Conduz entrevista de alinhamento (grill-me), sintetiza especificações técnicas, exige autorização prévia por resumo estruturado, compila manuais bilíngues exaustivos (PT-BR e EN), aplica planejamento fractal, tabelas anti-racionalização, curadoria de catálogo (skills janitor) e instala a nova skill universalmente com economia de 60% a 90% em tokens.
---

# Skill Builder 🛠️⚡
> *by Charles Corrêa — Ecossistema Skills AI* • **Fábrica Universal de Skills para Agentes de IA (v0.3.0-beta)**

[English](README.en.md) | [README Detalhado](README.md) | [Changelog](CHANGELOG.md) | [Arquitetura](references/arquitetura.md)

---

## 🎯 1. Objetivo & Missão da Skill

O **Skill Builder** é a meta-skill arquitetural do ecossistema. Sua missão é dotar qualquer agente de IA da capacidade de **projetar, codificar, testar, documentar exaustivamente e instalar novas habilidades permanentes** para si e para outros agentes. 

Em vez de repetir instruções manuais a cada novo chat ou dispersar procedimentos em mega-prompts frágeis, o Skill Builder ensina o agente a modularizar o conhecimento técnico em pacotes duradouros, auditados e padronizados sob o princípio da **Divulgação Progressiva (*Progressive Disclosure*)**.

### Quando Acionar o Skill Builder:
1. **Tarefas Longas e Complexas (> 3 Turnos):** Sempre que um fluxo de trabalho envolver múltiplos passos, regras de negócios intrincadas ou APIs densas.
2. **Novas Tecnologias ou Stacks Inexploradas:** Quando o usuário solicitar códigos em linguagens, frameworks ou bibliotecas sem skill pré-existente na máquina.
3. **Consolidação de Engenharia Reversa:** Ao concluir uma análise com o *Reverse Engineering Pro (REP)*, consolidar o aprendizado em uma skill perene.
4. **Padronização Corporativa de Equipes:** Criação de diretrizes canônicas compartilhadas entre desenvolvedores humanos e copilotos de IA.

---

## 🏛️ 2. Topologia dos 12 Subagentes Federados

A fábrica opera através de uma linha de montagem com 12 especialistas virtuais, garantindo rigor de ponta a ponta:

```mermaid
flowchart TD
    User([Usuário / Demanda do Agente]) --> Showrunner[1. Showrunner & Intake Interviewer]
    Showrunner --> SpecEngineer[2. Spec & Prompt Architect]
    SpecEngineer --> TokenOptimizer[3. Token Optimization & Context Shrinker]
    TokenOptimizer --> HierarchyCartographer[4. On-Demand Hierarchy Cartographer]
    HierarchyCartographer --> ScriptEngineer[5. Script & Tooling Automator]
    ScriptEngineer --> UniversalPackager[6. Universal Multi-Agent Packager]
    UniversalPackager --> SupremeAuditor[7. Supreme Quality & Security Gatekeeper]
    SupremeAuditor --> Benchmarker[8. Token Benchmarker & Evaluation Tester]
    Benchmarker --> TechnicalWriter[9. Bilingual Technical Documenter]
    TechnicalWriter --> JanitorCurator[10. Skills Janitor & Catalog Curator]
    JanitorCurator --> OvernightWorker[11. Overnight Autonomous Worker]
    OvernightWorker --> Distributer[12. Local & Multi-Agent Distributer]
    Distributer --> OutputFinal([Nova Skill Blindada, Testada e Instalada])
```

---

## ⚡ 3. Regras Canônicas & Portões Obrigatórios (Fast Gates)

1. **Portão Obrigatório de Entrevista & Autorização (`grill-me`):**
   - É terminantemente proibido criar arquivos ou pastas de uma nova skill sem antes conduzir a entrevista rápida de alinhamento (2 a 4 perguntas) e apresentar o **Resumo Estruturado da Proposta**. A execução só inicia após o *"Sim / Aprovado"* expresso do usuário.
2. **Padrão Bilíngue Mandatório (PT-BR & EN):**
   - Todos os arquivos de documentação, manuais em `references/`, `README.md` (Português) e `README.en.md` (Inglês) devem ser entregues com paridade técnica absoluta.
3. **Divulgação Progressiva & Token Shrinking:**
   - O `SKILL.md` gerado deve ser ultraleve (150 a 250 linhas úteis), funcionando como roteador semântico. Detalhes minuciosos, tabelas extensas e contratos de API residem obrigatoriamente em `references/`.
4. **Tabela Anti-Racionalização (Bloqueio de Atalhos de LLM):**
   - Proibido pular testes alegando "ser apenas um protótipo".
   - Proibido aprovar código sem prova empírica no terminal (`GodMode`).
   - Proibido deixar métodos vazios ou incompletos (`// TODO`, `pass`).
   - Obrigatoriedade de cobrir casos de borda (*Edge Cases*).
5. **Rigor em Ingestão de Manuais & Anti-Artefatos Documentais:**
   - Skills baseadas em manuais ou livros (via `docs-for-skill`) devem incorporar filtros ativos contra artefatos gráficos: desduplicação de camadas vetoriais de sombra, expurgo de glifos de controle ANSI (`IND`/`BS`), cura de quebras de espaçamento em fontes manuscritas/artísticas e reconstrução em tabelas GFM nativas.
5. **Autonomia com Planejamento Fractal:**
   - Dividir metas complexas em camadas verificáveis. Atacar primeiro as incertezas técnicas mais arriscadas (*Spikes*) antes do código trivial.
6. **Skills Janitor (Higiene de Catálogo):**
   - Validar se a nova skill não colide em nome ou gatilhos com skills existentes em `~/.gemini/config/skills/`, `~/.claude/skills/` ou `d:\ProjetosPHP\Repositórios-teste\Skills\`.
7. **SemVer 2.0.0 & Keep a Changelog:**
   - Toda skill gerada nasce com `VERSION` (ex: `0.1.0-alpha`) e `CHANGELOG.md` estruturado.

---

## 📋 4. Protocolo Operacional Passo a Passo para Criar uma Nova Skill

Quando você (agente) for instruído a criar uma skill ou identificar a necessidade autônoma, execute rigorosamente este fluxo:

### Passo 1: Entrevista Cirúrgica de Alinhamento (`grill-me`)
Faça ao usuário de 2 a 4 perguntas objetivas:
- **Domínio Principal:** Qual biblioteca, framework, API ou processo específico a skill deve dominar?
- **Escopo & Limites:** O que a skill **NÃO** deve fazer ou quais tecnologias concorrentes estão fora de escopo?
- **Scripts & Ferramentas:** Há utilitários CLI, scripts locais ou dependências que a skill deve incluir?
- **Preferências Especiais:** Alguma regra de arquitetura ou convenção particular do projeto?

### Passo 2: Síntese e Apresentação do Resumo Estruturado
Antes de tocar no disco, apresente o resumo para homologação:
```markdown
### 📋 Resumo da Proposta de Nova Skill para Homologação:
- **Nome da Skill:** `[nome-kebab-case]`
- **Título Legível:** `[Título da Skill]`
- **Descrição Semântica:** `[Texto com gatilhos positivos e negativos para o frontmatter]`
- **Topologia Proposta:** `[Lista de especialistas virtuais]`
- **Guias em `references/`:** `[Lista de manuais bilíngues propostos]`
- **Scripts em `scripts/`:** `[Lista de utilitários em Python/Node.js]`
- **Locais de Instalação:** `[Antigravity, Claude Code, Cursor, .agents]`

👉 Você aprova a criação e instalação da skill com esta estrutura? (Responda 'Sim' para criar ou indique os ajustes desejados)
```

### Passo 3: Criação da Estrutura e Compilação dos Arquivos
Após aprovação do usuário:
1. Crie os diretórios: `<skill-name>/`, `references/`, `scripts/`, `templates/`.
2. Escreva o `SKILL.md` leve e roteador.
3. Escreva o `README.md` (PT-BR) e `README.en.md` (EN) exaustivos com visão geral, motivos para usar, cenários práticos, exemplos de prompt passo a passo e tabela de comandos.
4. Escreva os guias em `references/` em ambas as línguas.
5. Crie scripts determinísticos em `scripts/` e modelos em `templates/`.
6. Crie `VERSION` e `CHANGELOG.md`.

### Passo 4: Instalação Multi-Agente Universal
Execute o script instalador ou copie para todos os diretórios de agentes da máquina:
```bash
python scripts/build_skill.py --name <skill-name> --install-global
```

---

## 🛠️ 5. Scripts e Ferramentas Integradas

- **Gerador & Instalador Universal:** [`scripts/build_skill.py`](scripts/build_skill.py)
  - Execução interativa ou CLI direta para criar e propagar a skill nos 4 ecossistemas (`.gemini`, `.claude`, `.cursor`, `.agents`).

---

## 📚 6. Índice Modular de Referências (Carregamento Sob Demanda)

Para aprofundar diretrizes e protocolos específicos, consulte os manuais integrados:

### 🏛️ Arquitetura, Metodologia & Design de Prompts
- **[Manual de Arquitetura e Diretrizes de Engenharia](references/arquitetura.md) · [English](references/architecture-en.md):** Especificação completa das 5 camadas estruturais, contratos de execução e ciclo de vida da sessão.
- **[Arquitetura dos 12 Subagentes Federados](references/arquitetura-subagentes-skill-builder.md):** Detalhamento dos papéis de cada especialista da fábrica (Showrunner, Spec Engineer, Token Optimizer, Supreme Auditor, Janitor, etc.).
- **[Guia Canônico de Design de Prompts e Protocolo Grill-Me](references/guia-design-prompts.md):** Padrão de YAML frontmatter anti-alucinação, técnicas de token shrinking e roteiro da entrevista prévia.

### 🧠 Heurísticas de Produtividade, Autonomia & Governança
- **[Heurísticas Avançadas de Produtividade, Autonomia e Blindagem](references/heuristicas-avancadas-produtividade.md):** Decomposição fractal com Spikes de incerteza, matriz anti-racionalização de LLMs, overnight worker assíncrono e curadoria contínua com skills janitor.
- **[Compêndio Global de Agent Skills (DataCamp, Maykon Oliveira & Powerdrill)](references/compendio-global-agent-skills.md):** Evolução histórica dos agentes, princípio da divulgação progressiva, taxonomia das 9 áreas críticas e referências da literatura técnica.
- **[Estudo e Benchmarks das Principais Skill Creators](references/estudos-skill-creator.md):** Análise dos repositórios da Anthropic, OpenCode, MyClaw, AgenticSkills e Gemini CLI.
- **[Protocolo de Eficiência de Tokens, SDD, TDD, Handoff & Rigor](references/sdd-handoff-grillme-tdd.md):** Integração canônica com Headroom, Caveman, RTK, GodMode, Impeccable Design (Paul Bakaus) e Second Brain.
