# Guia Canônico de Design de Prompts e Engenharia de Skills

Este documento estabelece as normas mandatórias de engenharia de prompt, taxonomia de ativação, protocolo de entrevista prévia (`grill-me`), padrão bilíngue e requisitos estritos para a documentação e README de skills criadas pelo **Skill Builder**.

---

## 1. Padrão Bilíngue Mandatório (PT-BR & EN)

Toda e qualquer skill gerada pelo **Skill Builder** DEVE possuir paridade linguística completa em **Português (Brasil)** e **Inglês**:
1. **Documentações e Manuais Técnicos (`references/`):** Devem ser gerados em ambas as línguas (ex: `arquitetura.md` e `architecture-en.md`, ou seções bilíngues estruturadas com divisores claros).
2. **README.md:** Deve conter versão integral em Português e Inglês, ou possuir `README.md` (PT-BR) acompanhado de `README.en.md` com link recíproco no topo.
3. **Instruções Operacionais (`SKILL.md`):** Descrição e regras canônicas bilíngues ou claramente compreensíveis por modelos multilíngues.

---

## 2. Requisitos Exaustivos para o README.md

O `README.md` de qualquer skill gerada não pode ser superficial. Ele deve ser um manual completo de engenharia e adoção contendo obrigatoriamente:

1. **Visão Geral Minuciosa:** O que a skill é, sua missão fundamental e qual dor específica ela resolve.
2. **Motivos para Auxiliar nas Tarefas:** Por que utilizar a skill em vez de instruções manuais soltas (economia de 60% a 90% de tokens, erradicação de alucinações, conformidade estrita com padrões).
3. **Cenários de Uso & Casos Práticos:** Listagem clara de cenários do mundo real onde a skill brilha.
4. **Exemplos Práticos de Prompt & Execução:** Demonstrações concretas de comandos, perguntas ou tarefas do usuário com a resposta/comportamento esperado do agente.
5. **Lista Completa de Comandos e Recursos:** Tabela de scripts utilitários em `scripts/`, ferramentas de automação, CLI ou flags (se houver).
6. **Guia de Instalação Universal:** Instruções passo a passo de como instalar nos diretórios suportados:
   - Antigravity / Gemini CLI (`~/.gemini/config/skills/<name>`)
   - Claude Code / OpenCode (`~/.claude/skills/<name>`)
   - Cursor / Windsurf (`~/.cursor/skills/<name>`)
   - Repositório local (`.agents/skills/<name>`)
7. **Como Invocar e Acionar:** Exemplos de frases de ativação semântica e comandos de chamada da skill.

---

## 3. Protocolo de Entrevista do Usuário (`grill-me`) Pré-Criação

Inspirado nas práticas de [`mattpocock/skills/grill-me`](https://github.com/mattpocock/skills/blob/main/docs/productivity/grill-me.md) e [`aihero-dev/skills-grill-me`](https://www.aihero.dev/skills-grill-me), **nenhuma skill deve ser criada sem antes entrevistar o usuário, alinhar os requisitos e obter autorização expressa**.

### Fluxo de Trabalho do Gatekeeper:

```mermaid
flowchart TD
    User([Usuário solicita Skill ou Tarefa Longa Detectada]) --> GrillMe[Entrevista Grill-Me: Perguntas de Alinhamento]
    GrillMe --> SpecSynthesis[Sintetizar Especificação Técnica da Skill]
    SpecSynthesis --> PresentSummary[Apresentar Resumo Estruturado ao Usuário]
    PresentSummary --> UserDecision{Usuário Aprovou o Resumo?}
    UserDecision -- Sim / Autorizado --> BuildAndInstall[Criar Pastas, SKILL.md, Scripts e Instalar Universalmente]
    UserDecision -- Não / Ajustes Solicitados --> RefineSpec[Aplicar Ajustes Solicitados pelo Usuário]
    RefineSpec --> PresentSummary
    BuildAndInstall --> FinalDelivery([Skill Criada, Blindada e Pronta para Uso])
```

### 3.1. Perguntas da Entrevista (`grill-me`):
Ao ser acionado para criar uma nova skill, o agente deve fazer de 2 a 4 perguntas cirúrgicas:
1. **Domínio e Foco Principal:** Qual tecnologia, framework, biblioteca ou processo a skill deve dominar?
2. **Escopo e Limites (Fast Gates):** O que a skill **NÃO** deve fazer ou quais tecnologias concorrentes ela não deve cobrir?
3. **Dependências e Ferramentas:** Há scripts, CLIs ou bibliotecas locais que a skill deve incluir ou orquestrar?
4. **Preferência de Idioma e Padrão:** Algum requisito específico além do padrão obrigatório bilíngue (PT-BR / EN)?

### 3.2. Resumo Estruturado Obrigatório:
Antes de escrever qualquer arquivo no disco, o agente deve exibir o resumo para o usuário:

```markdown
### 📋 Resumo da Proposta de Nova Skill para Homologação:
- **Nome da Skill:** `[nome-kebab-case]`
- **Título Legível:** `[Título da Skill]`
- **Descrição Semântica:** `[Texto do YAML frontmatter]`
- **Subagentes / Especialistas Propostos:** `[Lista de 6 a 10 subagentes]`
- **Arquivos & Guias em `references/`:** `[Lista de manuais bilíngues]`
- **Scripts em `scripts/`:** `[Lista de utilitários executáveis]`
- **Locais de Instalação:** `[Antigravity, Claude, Cursor, .agents]`

👉 **Você aprova a criação e instalação da skill com esta estrutura? (Responda 'Sim' para criar ou indique os ajustes desejados)**
```

- **Se o usuário aprovar:** Inicia imediatamente o scaffolding completo, a escrita dos manuais bilíngues, scripts e instalação.
- **Se o usuário solicitar ajustes:** O agente refatora o plano, apresenta o resumo atualizado e pede confirmação novamente.

---

## 4. A Arte do YAML Frontmatter: Como Evitar Alucinações de Ativação

O cabeçalho YAML é lido pelos motores de roteamento de skills antes de qualquer outro conteúdo. Uma descrição genérica faz com que o agente nunca ative a skill ou a ative nos momentos errados.

### ❌ Exemplo Ruim (Genérico e Frouxo):
```yaml
---
name: my-skill
description: Faz coisas úteis com Python.
---
```

### ✅ Exemplo Padrão Ouro (Específico, com Gatilhos Positivos e Negativos):
```yaml
---
name: fastapi-dev-expert
description: Especialista em arquitetura, APIs RESTful, tipagem estrita com Pydantic v2 e banco de dados SQLAlchemy 2.0 usando FastAPI (v0.115+). Ative quando o usuário solicitar desenvolvimento de APIs, rotas assíncronas, middlewares, migrações com Alembic ou autenticação JWT. Não utilize para scripts simples de automação em Python (utilize python-dev-expert).
---
```

---

## 5. Diretrizes de Compactação Semântica (Token Shrinking)

1. **Evite Verbosidade Conversacional:** Instruções para agentes de IA não são postagens de blog. Elimine saudações, preâmbulos, retóricas vazias e despedidas.
2. **Utilize Listas Enumeradas e Checklists:** Modelos de linguagem processam checklists com ordem lógica com uma precisão 35% superior a parágrafos corridos.
3. **Mermaid Diagrams para Relações Complexas:** Em vez de 500 palavras descrevendo um pipeline, use um diagrama `flowchart TD` ou `sequenceDiagram` em Mermaid. É altamente compreendido pelos LLMs e economiza até 80% de tokens de contexto.
4. **Isolamento de Código em `templates/` e `scripts/`:** Nunca coloque códigos de centenas de linhas no `SKILL.md`. Salve em arquivos separados e aponte para eles.
