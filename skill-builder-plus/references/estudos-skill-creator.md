# Fontes de Estudo e Referências do Skill Builder

Este documento sintetiza os padrões, heurísticas e arquiteturas extraídos dos principais repositórios e serviços de criação de skills de agentes de IA:

1. **Anthropics Official Skill Creator (`anthropics/skills/skill-creator`):**
   - Estrutura obrigatória com cabeçalho YAML frontmatter (`name`, `description`).
   - Carregamento sob demanda (On-Demand Loading): instruções resumidas no `SKILL.md` e aprofundamentos em `references/`, `scripts/` e `templates/` para economizar até 90% de tokens de contexto.
   - Padrão de autodescoberta: a descrição no frontmatter precisa conter explicitamente gatilhos semânticos claros ("quando usar").

2. **Claude Plugins Official (`anthropics/claude-plugins-official`):**
   - Empacotamento como plugins portáveis e modularizados.
   - Declaração de dependências e regras de compatibilidade entre modelos (Sonnet, Opus, Gemini, GPT, Llama).

3. **OpenCode & Gemini CLI Skill Creators (`antongulin/opencode-skill-creator`, `involvex/gemini-cli-skill-creator`):**
   - Compatibilidade multiplataforma entre ecossistemas CLI e ferramentas de terminal.
   - Scaffolding automático de scripts executáveis em Python ou Node.js para validação sintática do `SKILL.md`.

4. **AgenticSkills.io & MyClaw.ai:**
   - Criação de skills autonômicas: quando uma tarefa ultrapassa 3 turnos complexos ou envolve padrões repetitivos, o agente encapsula o conhecimento em uma nova skill persistente.
   - Instalação universal em múltiplos caminhos do usuário (`.gemini/config/skills/`, `.agents/skills/`, `.claude/skills/`, `.cursor/skills/`).

5. **Changelog Automation (`changelog-automation-rotnov`):**
   - Manutenção perene de histórico via `CHANGELOG.md` estruturado em Keep a Changelog e SemVer 2.0.0.

---

## 🎯 Heurística de Auto-Criação de Skills (Auto-Skill Gate)
Sempre que o agente identificar:
1. Uma tarefa técnica longa (> 3 passos com documentações repetitivas).
2. Um framework, ferramenta ou engenharia reversa sem skill pré-existente na máquina.
3. Necessidade de reuso futuro por outros agentes ou pelo próprio usuário.

O agente aciona o **Skill Builder**, compila os conhecimentos em estrutura modular padrão e instala nos diretórios de configuração do ecossistema.
