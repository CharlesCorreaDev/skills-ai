# Caminhos Globais e de Projeto para Skills & MCPs / Global & Project Paths for Skills & MCPs

Referência unificada de diretórios de instalação de `SKILL.md` e arquivos de configuração MCP em 60+ agentes, CLIs, IDEs e UIs self-hosted.

---

## 1. Diretórios de Skills (`SKILL.md`)

### Principais Agentes & CLIs
| Agente / CLI | Diretório Global (Usuário) | Diretório Local (Projeto) |
|---|---|---|
| **Padrão Aberto (Agent Skills)** | `~/.agents/skills/` | `.agents/skills/` |
| **Claude Code** | `~/.claude/skills/` | `.claude/skills/` |
| **Hermes Agent** | `~/.hermes/skills/` | `.hermes/skills/` |
| **OpenCode** | `~/.config/opencode/skills/` | `.opencode/skills/` |
| **Google Antigravity** | `~/.gemini/antigravity/skills/` (ou `~/.gemini/config/skills/`) | `.agent/skills/` (ou `.agents/skills/`) |
| **Gemini CLI** | `~/.gemini/skills/` | `.gemini/skills/` |
| **Codex CLI (OpenAI)** | `~/.codex/skills/` | `.codex/skills/` |
| **Cursor** | `~/.cursor/skills/` | `.cursor/skills/` |
| **GitHub Copilot** | `~/.copilot/skills/` | `.github/skills/` |
| **Windsurf** | `~/.codeium/windsurf/skills/` | `.windsurf/skills/` |
| **Cline / Roo Code** | `~/.cline/skills/` · `~/.roo/skills/` | `.cline/skills/` · `.roo/skills/` |

### IDEs, Extensões & Agentes de Engenharia
| Agente / Ferramenta | Diretório Global (Usuário) | Diretório Local (Projeto) | Observação |
|---|---|---|---|
| **OpenClaw** | `~/.openclaw/skills/` | `.openclaw/skills/` | Gating de ambiente e ClawHub |
| **Kiro (AWS)** | `~/.kiro/skills/` | `.kiro/skills/` | IDE agêntica Spec-Driven |
| **Trae (ByteDance)** | `~/.trae/skills/` | `.trae/skills/` | Fallback para `.agents/skills/` |
| **Qoder / Lingma (Alibaba)** | `~/.qoder/skills/` · `~/.lingma/skills/` | `.qoder/skills/` · `.lingma/skills/` | Reconhece `.agents/skills/` |
| **Augment Code** | `~/.augment/skills/` | `.augment/skills/` | Lê `.augment/` e `.agents/` |
| **Continue.dev** | `~/.continue/skills/` | `.continue/skills/` | VS Code e JetBrains |
| **Goose (Block)** | `~/.config/goose/skills/` | `.goose/skills/` | CLI open-source + MCP |
| **Amp (Sourcegraph)** | `~/.config/amp/skills/` | `.agents/skills/` | Adota padrão aberto no projeto |
| **Factory (Droid)** | `~/.factory/skills/` | `.factory/skills/` | Terminal e CI/CD |
| **Zed Agent** | `~/.config/zed/skills/` | `.zed/skills/` | Painel de agentes Zed |
| **Aider** | `~/.aider/` | `.aider/` | Carrega Markdown via `--read` / `.aider.conf.yml` |
| **Junie (JetBrains)** | `~/.junie/skills/` | `.junie/skills/` | PhpStorm, IntelliJ, WebStorm |

### Outros Agentes, Plataformas & Padrão Compartilhado
| Agente / Plataforma | Diretório Global (Usuário) | Diretório Local (Projeto) |
|---|---|---|
| **OpenHands (OpenDevin)** | `~/.openhands/skills/` | `.openhands/skills/` |
| **Devin for Terminal** | `~/.config/devin/skills/` | `.devin/skills/` |
| **Mistral Vibe** | `~/.vibe/skills/` | `.vibe/skills/` |
| **Qwen Code (Alibaba)** | `~/.qwen/skills/` | `.qwen/skills/` |
| **MiniMax Code** | `~/.minimax/skills/` | `.minimax/skills/` |
| **Grok Build (xAI)** | `~/.grok/skills/` | `.grok/skills/` |
| **Rovo Dev (Atlassian)** | `~/.rovodev/skills/` | `.rovodev/skills/` |
| **IBM Bob** | `~/.bob/skills/` | `.bob/skills/` |
| **Snowflake Cortex Code** | `~/.snowflake/cortex/skills/` | `.cortex/skills/` |
| **Tabnine CLI** | `~/.tabnine/agent/skills/` | `.tabnine/agent/skills/` |
| **Posit Assistant** | `~/.posit/assistant/skills/` | `.posit/assistant/skills/` |
| **Crush** | `~/.config/crush/skills/` | `.crush/skills/` |
| **ForgeCode** | `~/.forge/skills/` | `.forge/skills/` |
| **Autohand Code CLI** | `~/.autohand/skills/` | `.autohand/skills/` |
| **AiderDesk** | `~/.aider-desk/skills/` | `.aider-desk/skills/` |
| **CodeBuddy (Tencent)** | `~/.codebuddy/skills/` | `.codebuddy/skills/` |
| **CodeArts Agent (Huawei)** | `~/.codeartsdoer/skills/` | `.codeartsdoer/skills/` |
| **Zencoder / Zenflow** | `~/.zencoder/skills/` | `.zencoder/skills/` |
| **AstrBot** | `~/.astrbot/data/skills/` | `data/skills/` |
| **iFlow CLI** | `~/.iflow/skills/` | `.iflow/skills/` |
| **Command Code** | `~/.commandcode/skills/` | `.commandcode/skills/` |
| **Codemaker / Code Studio** | `~/.codemaker/skills/` · `~/.codestudio/skills/` | `.codemaker/skills/` · `.codestudio/skills/` |
| **Deep Agents** | `~/.deepagents/agent/skills/` | `.agents/skills/` |
| **Firebender / Kilo Code** | `~/.firebender/skills/` · `~/.kilo/skills/` | `.agents/skills/` |

- **Leitura direta de `.agents/skills/` & `~/.agents/skills/`:** Kimi Code CLI, Warp, Pi, Dexto, Loaf, Sarvam Code, fx.
- **Padrão `~/.config/agents/skills/` + `.agents/skills/`:** Replit e agentes genéricos.
- **Apenas projeto:** Eve (`agent/skills/`) e PromptScript (`.agents/skills/`).
- **Unificação & WSL2:** Use `npx skills add <repo> -g -a "*"` ou mantenha uma única pasta mestre em `~/.agents/skills/` com symlinks (no WSL2 para compartilhar com Windows: `ln -s /mnt/c/Users/<usuario>/.agents/skills ~/.hermes/skills`).

---

## 2. Arquivos de Configuração MCP (`Global` vs `Projeto` & Formato)

### 1. CLIs e Agentes de Terminal
| Agente / CLI | Configuração Global | Configuração Local (Projeto) | Chave / Formato |
|---|---|---|---|
| **Claude Code** | `~/.claude.json` | `.mcp.json` | JSON (`"mcpServers"`) |
| **Hermes Agent** | `~/.hermes/config.yaml` | — | YAML (`mcp_servers:`) |
| **OpenCode** | `~/.config/opencode/opencode.json` | `opencode.json` | JSON (`"mcp"`) |
| **Gemini CLI** | `~/.gemini/settings.json` | `.gemini/settings.json` | JSON (`"mcpServers"`) |
| **Codex CLI (OpenAI)** | `~/.codex/config.toml` | `.codex/config.toml` | TOML (`[mcp_servers.<nome>]`) |
| **GitHub Copilot CLI** | `~/.copilot/mcp-config.json` | `.mcp.json` | JSON (`"mcpServers"`) |
| **Goose (Block)** | `~/.config/goose/config.yaml` | — | YAML (`extensions:`) |
| **Qwen Code** | `~/.qwen/settings.json` | `.qwen/settings.json` | JSON (`"mcpServers"`) |
| **Kimi Code CLI** | `~/.kimi-code/mcp.json` | `.kimi-code/mcp.json` | JSON (`"mcpServers"`) |
| **Grok Build (xAI)** | `~/.grok/config.toml` | `.grok/config.toml` | TOML (`[mcp_servers]`) |
| **Mistral Vibe** | `~/.vibe/config.toml` | `.vibe/config.toml` | TOML (`[[mcp_servers]]`) |
| **Factory (Droid)** | `~/.factory/mcp.json` | `.factory/mcp.json` | JSON (`"mcpServers"`) |
| **Rovo Dev CLI** | `~/.rovodev/mcp.json` | — | JSON (`"mcpServers"`) |
| **Amp (Sourcegraph)** | `~/.config/amp/settings.json` | — | JSON (`"amp.mcpServers"`) |
| **Crush** | `~/.config/crush/crushrc` | `.crushrc` | JSON (`"mcp"`) |

### 2. IDEs, Editores e Extensões
| IDE / Extensão | Configuração Global | Configuração Local (Projeto) | Chave / Formato |
|---|---|---|---|
| **Cursor** | `~/.cursor/mcp.json` | `.cursor/mcp.json` | JSON (`"mcpServers"`) |
| **VS Code (Copilot)** | `~/.config/Code/User/mcp.json` (Linux) / `%APPDATA%\Code\User\mcp.json` (Win) | `.vscode/mcp.json` | JSON (`"servers"`) |
| **Google Antigravity** | `~/.gemini/antigravity/mcp_config.json` (ou `~/.gemini/config/mcp_config.json`) | `.agents/mcp_config.json` | JSON (`"mcpServers"`) |
| **Windsurf** | `~/.codeium/windsurf/mcp_config.json` | — | JSON (`"mcpServers"` com `serverUrl`) |
| **Kiro (AWS)** | `~/.kiro/settings/mcp.json` | `.kiro/settings/mcp.json` | JSON (`"mcpServers"`) |
| **Trae (ByteDance)** | `~/.trae/mcp.json` | `.trae/mcp.json` | JSON (`"mcpServers"`) |
| **Zed Agent** | `~/.config/zed/settings.json` | `.zed/settings.json` | JSON (`"context_servers"`) |
| **JetBrains (AI / Junie)** | `~/.config/github-copilot/intellij/mcp.json` ou `~/.junie/mcp/mcp.json` | `.junie/mcp/mcp.json` | JSON (`"mcpServers"`) |
| **Cline (VS Code)** | `.../globalStorage/saoudrizwan.claude-dev/settings/cline_mcp_settings.json` | — | JSON (`"mcpServers"`) |
| **Roo Code (VS Code)** | `.../globalStorage/rooveterinaryinc.roo-cline/settings/mcp_settings.json` | `.roo/mcp.json` | JSON (`"mcpServers"`) |
| **Kilo Code** | `~/.config/kilo/kilo.json` | `kilo.json` | JSON (`"mcp"`) |
| **Continue.dev** | `~/.continue/config.yaml` | `.continue/mcpServers/` | YAML (`mcpServers:`) |
| **Warp** | `~/.warp/.mcp.json` | `.warp/.mcp.json` | JSON (`"mcpServers"`) |
| **Qoder / Lingma** | `~/.qoder/mcp.json` (legado: `~/.lingma/mcp.json`) | `.qoder/mcp.json` | JSON (`"mcpServers"`) |
| **CodeBuddy / CodeArts Doer / Zencoder / Posit** | `~/.<tool>/mcp.json` | `.<tool>/mcp.json` | JSON (`"mcpServers"`) |

### 3. Desktop Apps, Agentes Autônomos & Web UIs Self-Hosted
- **Claude Desktop:** `~/.config/Claude/claude_desktop_config.json` (Linux) / `%APPDATA%\Claude\claude_desktop_config.json` (Win) — JSON (`"mcpServers"`)
- **LM Studio:** `~/.lmstudio/mcp.json` (Linux) / `%USERPROFILE%\.lmstudio\mcp.json` (Win) — JSON (`"mcpServers"`)
- **OpenHands:** `~/.openhands/config.toml` — TOML (`[mcp]` / `stdio_servers` e `sse_servers`)
- **Devin / OpenClaw / MiniMax / Pi / OMP / Tabnine / Snowflake / ForgeCode / iFlow / Muse:** JSON (`"mcpServers"`), **Augment Code** JSON (`"augment.advanced.mcpServers"`).
- **AnythingLLM:** `~/.anythingllm/plugins/anythingllm_mcp_servers.json` (Desktop) ou `$STORAGE_LOCATION/plugins/anythingllm_mcp_servers.json` (Docker) — JSON (`"mcpServers"`).
- **LibreChat:** `librechat.yaml` — YAML (`mcpServers:`).
- **Jan (Desktop):** `~/jan/settings/@janhq/mcp-extension/settings.json` — JSON (`"mcpServers"`).
- **Raycast (macOS):** `~/Library/Application Support/com.raycast.macos/mcp-config.json` — JSON (`"mcpServers"`).
- **Cherry Studio / Open WebUI:** UI gráfica ou proxy `uvx mcpo --config mcp.json --port 8000` (converte `stdio` para OpenAPI/HTTP).

> **Diferenças estruturais na sincronização de MCPs:** Ao contrário das skills, **não** compartilhe um único arquivo de configuração MCP via symlink entre famílias diferentes, pois as chaves raiz mudam (`"mcpServers"` vs `"servers"` no VS Code vs `"mcp"` com `command` array no OpenCode/Kilo/Crush vs `"context_servers"` no Zed vs TOML `[mcp_servers]` no Codex/Vibe/Grok vs YAML `mcp_servers:` no Hermes/Continue).
