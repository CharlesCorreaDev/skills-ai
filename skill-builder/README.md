# Skill Builder 🛠️⚡
> *by Charles Corrêa — Ecossistema Skills AI* • **Fábrica Universal, Padronizador e Distribuidor de Skills para Agentes de IA**

[English](README.en.md) | [Documentação Técnica (SKILL.md)](SKILL.md) | [Changelog](CHANGELOG.md)

---

## 1. 📖 Visão Geral Minuciosa

O **Skill Builder** é uma suíte arquitetural autônoma e completa de engenharia de software para agentes de inteligência artificial (Google Antigravity, Claude Code, Cursor, OpenCode, Gemini CLI, Hermes, Ollama, etc.). Sua missão primordial é transformar o agente de um mero executor de tarefas efêmeras em um **arquiteto capaz de criar, testar, empacotar e instalar novas habilidades especializadas de forma permanente**.

Em fluxos de trabalho modernos com LLMs, tarefas técnicas longas ou repetitivas frequentemente sofrem com a perda de memória de contexto, dispersão de instruções em mega-prompts frágeis e desperdício de tokens. O **Skill Builder** resolve esse gargalo através do paradigma da **Divulgação Progressiva (*Progressive Disclosure*)**, onde o conhecimento procedural é estruturado em módulos independentes (`SKILL.md` leve, guias em `references/`, utilitários em `scripts/` e modelos em `templates/`), carregando apenas o que é estritamente necessário em cada etapa da execução.

---

## 2. 💡 Por que o Skill Builder Deve Auxiliar em Suas Tarefas?

1. **Economia Brutal de Tokens (60% a 90% de Redução):** Em vez de re-explicar a arquitetura, regras e convenções em cada turno do chat, o agente consulta a skill especializada através de referências sob demanda, mantendo o contexto limpo e rápido.
2. **Erradicação de Alucinações de Sintaxe e Design:** Cada skill produzida segue regras canônicas inegociáveis (*Fast Quality Gates*), diagramas de arquitetura em Mermaid e templates rigorosamente testados.
3. **Padrão Bilíngue Mandatório (PT-BR & EN):** Documentações completas, manuais e READMEs gerados simultaneamente em Português do Brasil e Inglês com paridade técnica absoluta.
4. **Alinhamento Cirúrgico via Entrevista (`grill-me`):** Nenhuma skill é criada no vazio ou por suposição. O agente conduz uma entrevista rápida, sintetiza uma especificação técnica formal e apresenta um resumo estruturado para **autorização expressa do usuário** antes de escrever qualquer código.
5. **Instalação Multi-Agente Universal:** Uma skill gerada é distribuída e disponibilizada automaticamente para todos os ambientes de agentes instalados no sistema operacional (Antigravity/Gemini CLI, Claude Code, Cursor, Windsurf e `.agents`).
6. **Autonomia com Blindagem Anti-Atalho:** Incorpora tabelas anti-racionalização (impedindo que LLMs pulem testes, criem código pela metade ou deixem `TODOs` vazios) e planejamento fractal com checkpoints.

---

## 3. 🎯 Cenários de Uso & Casos Práticos

| Cenário de Uso | Situação no Mundo Real | Comportamento do Agente com Skill Builder |
| :--- | :--- | :--- |
| **Tarefa Longa e Complexa** | O usuário solicita refatoração profunda de um sistema legado ou integração com uma API extensa de terceiros. | O agente detecta que a tarefa ultrapassará 3 turnos complexos, aciona o `Skill Builder`, realiza a entrevista rápida, gera o resumo para aprovação e cria uma skill dedicada para guiar o trabalho. |
| **Framework ou Stack Novo** | O usuário pede código em uma tecnologia sem skill pré-existente na máquina (ex: Rust Axum, Go Fiber, Gleam, SvelteKit). | O agente pesquisa a documentação oficial, entrevista o usuário sobre requisitos, sintetiza o modelo mental na nova skill e a utiliza imediatamente no projeto. |
| **Pós-Engenharia Reversa** | Conclusão do desmonte de um binário, repositório ou biblioteca através da skill *Reverse Engineering Pro (REP)*. | O agente consolida os modelos de dados, contratos de API e diagramas de fluxo em uma nova skill permanente, garantindo que o conhecimento nunca seja perdido. |
| **Padronização Corporativa** | Equipes de engenharia que precisam que múltiplos desenvolvedores e agentes sigam as mesmas diretrizes de arquitetura e segurança. | A skill gerada serve como fonte da verdade executável, garantindo que qualquer agente de IA siga os mesmos padrões rigorosos. |

---

## 4. 🚀 Exemplos Práticos de Prompt & Execução Passo a Passo

### Exemplo 1: Criação de Skill por Solicitação Direta com Entrevista
**Prompt do Usuário:**
> *"Quero criar uma skill para desenvolvimento de APIs com FastAPI cobrindo SQLAlchemy 2.0 assíncrono e Pydantic v2."*

**Comportamento Passo a Passo do Agente:**
1. **Ativação:** O agente reconhece a intenção e invoca o `Showrunner` do Skill Builder.
2. **Entrevista `grill-me`:** O agente responde com 3 perguntas de alinhamento:
   - *"Qual versão alvo do Python e FastAPI devemos fixar?"*
   - *"Deseja incluir autenticação JWT e suíte de testes com pytest?"*
   - *"Há algum banco específico (PostgreSQL, SQLite async) como padrão?"*
3. **Apresentação do Resumo Estruturado:**
   ```markdown
   ### 📋 Resumo da Proposta de Nova Skill para Homologação:
   - **Nome da Skill:** `fastapi-dev-expert`
   - **Título Legível:** FastAPI Dev Expert
   - **Descrição Semântica:** Especialista em APIs assíncronas com FastAPI, Pydantic v2 e SQLAlchemy 2.0.
   - **Subagentes Propostos:** 8 especialistas (Arquitetura, Modelos, Rotas, Segurança, Testes, etc.)
   - **Guias em `references/`:** `sqlalchemy-async.md`, `pydantic-v2.md`, `jwt-auth.md` (Bilíngues)
   - **Scripts em `scripts/`:** `scaffold_api.py`, `test_runner.py`
   - **Locais de Instalação:** Gemini, Claude Code, Cursor e .agents

   👉 Você aprova a criação e instalação da skill com esta estrutura? (Responda 'Sim' para criar ou indique os ajustes desejados)
   ```
4. **Decisão:** O usuário responde *"Sim, aprovado"*.
5. **Execução:** O agente gera todas as pastas, `SKILL.md`, manuais em PT-BR/EN, scripts de scaffold e instala nos 4 diretórios universais.

---

### Exemplo 2: Criação Autônoma Durante Tarefa Longa
**Situação:** O usuário pede para integrar um gateway de pagamentos complexo. O agente percebe que a API possui 40 endpoints e fluxos de webhook intrincados.  
**Comportamento do Agente:**
> *"Esta tarefa possui alta densidade técnica e múltiplos fluxos de concorrência. Para economizar seus tokens e garantir rastreabilidade, proponho consolidarmos essas regras em uma skill local `gateway-pagamentos-expert`. Veja o resumo da estrutura proposta [...]. Posso criá-la?"*

---

## 5. 🛠️ Lista Completa de Comandos, Scripts e Recursos

| Script / Ferramenta | Descrição & Finalidade | Parâmetros & Flags Suportadas |
| :--- | :--- | :--- |
| **`scripts/build_skill.py`** | Motor de scaffolding e instalador universal multi-agente em Python. | `--name` (kebab-case obrigatório)<br>`--title` (título legível)<br>`--description` (gatilho semântico)<br>`--target-dir` (diretório base)<br>`--install-global` (instalação nos 4 ecossistemas) |

### Execução via Linha de Comando (CLI):
```bash
# Modo Interativo com assistente de terminal:
python scripts/build_skill.py

# Modo Parametrizado Direto:
python scripts/build_skill.py \
  --name "fastapi-dev-pro" \
  --title "FastAPI Dev Pro" \
  --description "Especialista em APIs RESTful assíncronas com FastAPI, Pydantic v2 e SQLAlchemy 2.0" \
  --target-dir "d:/ProjetosPHP/Repositórios-teste/Skills" \
  --install-global
```

---

## 6. 📦 Como Instalar o Skill Builder Universalmente

O **Skill Builder** é multiplataforma e pode ser instalado em qualquer sistema operacional (Windows, Linux ou macOS):

### 1. No Google Antigravity & Gemini CLI:
Copie ou aponte a pasta para:
```text
~/.gemini/config/skills/skill-builder/
```

### 2. No Claude Code & OpenCode:
Copie ou crie link simbólico para:
```text
~/.claude/skills/skill-builder/
```

### 3. No Cursor & Windsurf:
Copie ou configure as regras em:
```text
~/.cursor/skills/skill-builder/
```

### 4. No Repositório Local do Projeto:
Mantenha a pasta rastreada no Git sob:
```text
d:\ProjetosPHP\Repositórios-teste\Skills\.agents\skills\skill-builder/
```

---

## 7. 🗣️ Como Chamar e Invocar a Skill

O agente de IA identificará e ativará o **Skill Builder** automaticamente ao detectar intenções semânticas como:
- *"Crie uma nova skill para [linguagem / framework / ferramenta]"*
- *"Essa tarefa está ficando muito longa e complexa, transforme em uma skill"*
- *"Documente esse fluxo de trabalho como uma skill para reutilizarmos depois"*
- *"Gere uma skill a partir da engenharia reversa que acabamos de fazer"*
- Comando de atalho no chat: `/skill-builder`

---

## 📚 8. Estrutura Modular de Referências Integradas

- **[SKILL.md](SKILL.md):** Ponto de entrada leve contendo regras canônicas e roteamento semântico.
- **[Guia Canônico de Design de Prompts e Protocolo Grill-Me](references/guia-design-prompts.md):** Padrão bilíngue obrigatório, taxonomia e fluxo de entrevista prévia.
- **[Heurísticas Avançadas de Produtividade e Blindagem](references/heuristicas-avancadas-produtividade.md):** Planejamento fractal, tabelas anti-racionalização, overnight worker e skills janitor.
- **[Compêndio Global de Agent Skills](references/compendio-global-agent-skills.md):** Análise dos ecossistemas DataCamp, Maykon Oliveira, Powerdrill Bloom e Scientific Agent Skills.
- **[Arquitetura dos 12 Subagentes Federados](references/arquitetura-subagentes-skill-builder.md):** Linha de montagem completa da fábrica.
- **[Protocolo de Economia de Tokens e SDD](references/sdd-handoff-grillme-tdd.md):** Práticas de Headroom, Caveman, RTK, TDD e Impeccable Design standards.
