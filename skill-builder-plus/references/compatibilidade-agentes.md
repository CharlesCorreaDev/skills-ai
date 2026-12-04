# Compatibilidade entre agentes / Agent compatibility

O formato base (pasta com `SKILL.md` + frontmatter `name`/`description`) é o mesmo padrão aberto (agentskills). Só muda a pasta de instalação:

| Agente | Projeto | Global |
|---|---|---|
| Antigravity | `.agents/skills/<nome>` | `~/.gemini/config/skills/<nome>` |
| Claude Code | `.claude/skills/<nome>` | `~/.claude/skills/<nome>` |
| Codex | `.codex/skills/<nome>` | `~/.codex/skills/<nome>` |
| Cursor | `.cursor/skills/<nome>` | `~/.cursor/skills/<nome>` |
| Gemini CLI | `.gemini/skills/<nome>` | `~/.gemini/skills/<nome>` |

> Confirme os caminhos na documentação atual de cada agente: eles mudam entre versões.

## Independência de modelo
- Instruções literais e numeradas; sem depender de recursos específicos de um modelo.
- Ferramentas opcionais: sempre descreva o plano B (ex.: sem subagentes, o agente assume cada papel).
- Evite prompts que dependam de formatação proprietária.
