# Arquitetura e Diretrizes de Engenharia da Skill: Skill Builder 🛠️⚡

[English](architecture-en.md) | [Voltar ao SKILL.md](../SKILL.md) | [README](../README.md)

Este documento estabelece a especificação arquitetural profunda, os contratos de execução, as diretrizes de design de software e o ciclo de vida completo de skills operadas e geradas pelo **Skill Builder** no ecossistema Skills AI.

---

## 1. 🏛️ Visão Arquitetural Sistêmica

O **Skill Builder** é estruturado como um pipeline modular de transformação de conhecimento em procedimentos executáveis para agentes autônomos. Ele desacopla o raciocínio de alto nível da lógica instrumental repetitiva.

```mermaid
flowchart TD
    subgraph Entrada
        RawNeed([Demanda do Usuário ou Tarefa Longa])
        Discovery[Análise Heurística de Contexto & Complexidade]
    end

    subgraph Camada_Alinhamento [1. Alinhamento & Engenharia de Requisitos]
        GrillMe[Protocolo Grill-Me: Entrevista Cirúrgica 2-4 Perguntas]
        SpecSynthesis[Síntese da Especificação Técnica Formal]
        SummaryApproval{Apresentar Resumo & Portão de Autorização}
    end

    subgraph Camada_Design [2. Design & Compactação Semântica]
        Taxonomy[Modelagem de YAML Frontmatter & Triggers]
        TokenShrinking[Divulgação Progressiva & Token Shrinking Headroom/Caveman]
        Decomposition[Decomposição Fractal & Mapeamento On-Demand]
    end

    subgraph Camada_Construcao [3. Construção, Scripts & Templates]
        Scaffolding[Geração de Diretórios e SKILL.md]
        Tooling[Scripts Utilitários em Python/Node.js]
        BilingualDocs[Documentação Técnica Exaustiva PT-BR & EN]
    end

    subgraph Camada_Auditoria [4. Qualidade, Hardening & Curadoria]
        AntiShortcut[Matriz Anti-Racionalização & GodMode Tests]
        JanitorCheck[Skills Janitor: Anti-Colisão & Higiene de Catálogo]
        SecurityCheck[Auditoria SAST, CVEs e Hardening]
    end

    subgraph Camada_Distribuicao [5. Distribuição Universal]
        MultiAgentDeploy[Deploy: Antigravity, Claude Code, Cursor, .agents]
        VersionControl[Versionamento SemVer 2.0.0 & Keep a Changelog]
    end

    RawNeed --> Discovery
    Discovery --> GrillMe
    GrillMe --> SpecSynthesis
    SpecSynthesis --> SummaryApproval
    SummaryApproval -- Não / Ajustes --> GrillMe
    SummaryApproval -- Sim / Aprovado --> Taxonomy
    Taxonomy --> TokenShrinking
    TokenShrinking --> Decomposition
    Decomposition --> Scaffolding
    Scaffolding --> Tooling
    Tooling --> BilingualDocs
    BilingualDocs --> AntiShortcut
    AntiShortcut --> JanitorCheck
    JanitorCheck --> SecurityCheck
    SecurityCheck --> MultiAgentDeploy
    MultiAgentDeploy --> VersionControl
```

---

## 2. 🧩 Os Cinco Pilares Estruturais de uma Skill

Toda skill concebida ou mantida pelo Skill Builder é governada por cinco camadas fundamentais:

### 2.1. Ponto de Entrada Ultraleve (`SKILL.md`)
- **Regra de Ouro:** O `SKILL.md` nunca deve ultrapassar 150 a 250 linhas úteis de instrução.
- Ele atua como um roteador semântico: contém apenas regras canônicas inegociáveis (*Fast Quality Gates*), visão panorâmica e índices apontando para arquivos em `references/` via links de Markdown.

### 2.2. Base de Conhecimento Sob Demanda (`references/`)
- Contém a totalidade do aprofundamento técnico: especificações de API, regras gramaticais, matrizes de ferramentas, heurísticas de segurança e diretrizes de design.
- O agente só consome esses arquivos no momento exato em que a etapa em execução demandar tais detalhes (*Progressive Disclosure*).

### 2.3. Automação Instrumental Determinística (`scripts/`)
- Tudo que puder ser resolvido por um script determinístico (validações sintáticas, cálculos matemáticos, varreduras de arquivos, comandos de build/deploy) DEVE ser implementado como script em Python, Node.js ou Shell script.
- Isso poupa o LLM de realizar computações probabilísticas sujeitas a alucinações.

### 2.4. Modelos e Boilerplates Confiáveis (`templates/`)
- Fornece esqueletos pré-validados de código, contratos de API, schemas JSON e configurações padrão, evitando que o agente crie estruturas do zero a cada interação.

### 2.5. Manual de Adoção Exaustivo (`README.md` & `README.en.md`)
- Manual público completo para humanos e agentes, detalhando cenários de uso, exemplos de prompt passo a passo, comandos CLI e guias de instalação.

---

## 3. 🛡️ Portões Obrigatórios de Engenharia (Hard Gates)

Nenhuma skill é considerada pronta ou homologada sem aprovação nos 6 portões canônicos:

| Portão de Engenharia | Critério de Validação | Ação em Caso de Falha |
| :--- | :--- | :--- |
| **Gate 1: Autorização Prévia (`grill-me`)** | Resumo da proposta aprovado expressamente pelo usuário. | Abortar criação e ajustar parâmetros com o usuário. |
| **Gate 2: Paridade Bilíngue Mandatória** | Manuais, referências e READMEs com versões completas em PT-BR e EN. | Bloquear entrega até redação da versão equivalente. |
| **Gate 3: Token Budget (< 10KB no SKILL.md)** | `SKILL.md` focado em roteamento e regras rápidas, sem inchaço. | Migrar blocos longos para novos arquivos em `references/`. |
| **Gate 4: Prova Empírica no Terminal (`GodMode`)** | Scripts e validadores executados com exit code 0 comprovado. | Corrigir código até execução limpa no terminal. |
| **Gate 5: Anti-Colisão de Catálogo (`Skills Janitor`)** | Nome e triggers únicos sem conflito com skills locais existentes. | Renomear ou refinar gatilhos semânticos da skill. |
| **Gate 6: Conformidade SemVer 2.0.0** | Arquivo `VERSION` numérico semântico e `CHANGELOG.md` preenchido. | Gerar e registrar a versão inicial `0.1.0-alpha` ou correspondente. |

---

## 4. 🔄 Ciclo de Vida da Sessão e Persistência

1. **Iniciação:** Triagem de escopo pelo `Showrunner`.
2. **Homologação:** Registro de especificação aprovada.
3. **Escrita:** Execução atômica no diretório da skill.
4. **Instalação Global:** Propagação para `~/.gemini/config/skills/`, `~/.claude/skills/`, `~/.cursor/skills/` e `.agents/skills/`.
5. **Handoff:** Compactação do resumo da entrega e registro persistente.
