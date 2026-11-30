# Arquitetura dos 12 Subagentes — Skill Builder 🛠️⚡

A suíte **Skill Builder** é estruturada como uma fábrica autônoma federada de 12 subagentes especializados, encarregada de projetar, auditar, sintetizar e distribuir skills de alta eficiência para todos os agentes de IA existentes.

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

## 🇧🇷 Papéis e Atribuições dos 12 Subagentes

1. **Showrunner & Intake Interviewer:**
   - Realiza alinhamento inicial via protocolo `grill-me`, delimitando o domínio exato da nova skill (linguagem, ferramenta, biblioteca, processo repetitivo ou engenharia reversa).
   - Identifica se a criação é autônoma (acionada porque uma tarefa ficou longa) ou solicitada diretamente pelo usuário.

2. **Spec & Prompt Architect:**
   - Redige a especificação técnica formal (Tech Spec) da skill.
   - Modela o `SKILL.md` com YAML frontmatter semântico estrito (`name`, `description`), contendo triggers de ativação semântica calibrados para que outros agentes a descubram naturalmente.

3. **Token Optimization & Context Shrinker:**
   - Aplica os princípios de **Headroom**, **Caveman** e **Ponytail**: remove fluff, proíbe introduções vazias, compacta instruções e garante que o arquivo de entrada (`SKILL.md`) consuma o mínimo possível de tokens de contexto.
   - Estabelece a proporção de 80/20: 20% do conteúdo essencial no `SKILL.md` e 80% do aprofundamento técnico distribuído em arquivos `references/`.

4. **On-Demand Hierarchy Cartographer:**
   - Mapeia e divide os conhecimentos em subcapítulos em `references/`: guias de API, cheatsheets, glossários, padrões de arquitetura e mitigação de erros comuns.
   - Garante que cada arquivo referenciado tenha links diretos no formato markdown para carregamento pontual.

5. **Script & Tooling Automator:**
   - Cria scripts operacionais em Python ou Node.js dentro de `scripts/` para automações que dispensam raciocínio probabilístico do LLM (ex: scanners, instaladores, linters, validadores de esquemas).

6. **Universal Multi-Agent Packager:**
   - Formata a skill para compatibilidade simultânea e universal com:
     - **Google Antigravity & Gemini CLI:** (`~/.gemini/config/skills/<name>`)
     - **Claude Code & OpenCode:** (`~/.claude/skills/<name>`)
     - **Cursor & Windsurf:** (`~/.cursor/skills/<name>` e regras correspondentes)
     - **Repositório Central da Máquina:** (`.agents/skills/<name>` e pastas locais)

7. **Supreme Quality & Security Gatekeeper (Portão SAST):**
   - Audita a skill contra injeções de prompt, scripts inseguros (evals arbitrários, comandos shell perigosos) e violações de diretrizes.
   - Valida conformidade estrita com o formato SemVer 2.0.0 e padrões de licença aberta.

8. **Token Benchmarker & Evaluation Tester:**
   - Mede o peso em bytes e estimativa de tokens da skill gerada.
   - Valida se a skill reduz o custo de tarefas futuras em pelo menos 60% a 90% em comparação com a execução inline do agente.

9. **Bilingual Technical Documenter:**
   - Assegura que toda a documentação, README, manuais e guias sejam gerados com paridade total em **Português (Brasil)** e **Inglês (EN)**.

10. **Local & Registry Distributer:**
    - Executa a instalação física das pastas, gerencia permissões de execução dos scripts (`chmod +x`) e registra a nova versão no `CHANGELOG.md` no formato Keep a Changelog.
