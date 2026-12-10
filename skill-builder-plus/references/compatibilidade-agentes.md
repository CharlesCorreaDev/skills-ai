# Compatibilidade entre agentes / Agent compatibility

O formato base (pasta com `SKILL.md` + frontmatter `name`/`description`) é o mesmo padrão aberto (agentskills). Só muda a pasta de instalação:

| Agente | Projeto | Global |
|---|---|---|
| Padrão Aberto (Agent Skills) | `.agents/skills/<nome>` | `~/.agents/skills/<nome>` |
| Antigravity | `.agent/skills/` ou `.agents/skills/` | `~/.gemini/antigravity/skills/` ou `~/.gemini/config/skills/` |
| Claude Code | `.claude/skills/<nome>` | `~/.claude/skills/<nome>` |
| Hermes Agent | `.hermes/skills/` | `~/.hermes/skills/` |
| OpenCode | `.opencode/skills/` | `~/.config/opencode/skills/` |
| Codex CLI | `.codex/skills/<nome>` | `~/.codex/skills/<nome>` |
| Cursor | `.cursor/skills/<nome>` | `~/.cursor/skills/<nome>` |
| Gemini CLI | `.gemini/skills/<nome>` | `~/.gemini/skills/<nome>` |
| GitHub Copilot | `.github/skills/` | `~/.copilot/skills/` |
| Windsurf | `.windsurf/skills/` | `~/.codeium/windsurf/skills/` |
| Cline / Roo Code | `.cline/skills/` · `.roo/skills/` | `~/.cline/skills/` · `~/.roo/skills/` |
| Kiro / Trae / Qoder / Augment / Continue / Goose / Amp / Factory / Zed / Junie | `.kiro/`, `.trae/`, `.qoder/`, `.augment/`, `.continue/`, `.goose/`, `.agents/` (Amp), `.factory/`, `.zed/`, `.junie/` | `~/.kiro/`, `~/.trae/`, `~/.qoder/`, `~/.augment/`, `~/.continue/`, `~/.config/goose/`, `~/.config/amp/`, `~/.factory/`, `~/.config/zed/`, `~/.junie/` |
| OpenHands / Devin / Mistral Vibe / Qwen / MiniMax / Grok / Rovo / IBM Bob / Snowflake / Tabnine / Posit / Crush / ForgeCode / Autohand / AiderDesk / Lingma / CodeBuddy / CodeArts / Zencoder / AstrBot / iFlow / CommandCode / Codemaker / DeepAgents / Firebender / Kilo | `.<tool>/skills/` ou `.agents/skills/` | `~/<tool>/skills/` |
| Leitura direta de `.agents/skills/` | Kimi Code, Warp, Pi, Dexto, Loaf, Sarvam, fx, Replit (`~/.config/agents/skills/`), Eve (`agent/skills/`), PromptScript | `~/.agents/skills/` |

- **Unificação & Symlinks (Windows + WSL2):** Use `npx skills add <repo> -g -a "*"` ou mantenha uma única pasta mestre em `~/.agents/skills/` com symlinks (ex. no WSL2 para compartilhar com Windows: `ln -s /mnt/c/Users/<usuario>/.agents/skills ~/.hermes/skills`).
- **Aider:** não usa `SKILL.md` por pasta; carrega Markdown via `--read` ou `.aider.conf.yml`.

> Confirme os caminhos na documentação atual de cada agente: eles mudam entre versões.

## Independência de modelo
- Instruções literais e numeradas; sem depender de recursos específicos de um modelo.
- Ferramentas opcionais: sempre descreva o plano B (ex.: sem subagentes, o agente assume cada papel).
- Evite prompts que dependam de formatação proprietária.
