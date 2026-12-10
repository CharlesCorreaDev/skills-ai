# Caminhos de Configuração MCP Multi-Agente (60+ Clientes)

Guia completo de onde instalar arquivos de configuração MCP (Global vs Projeto) e qual formato/chave raiz cada cliente exige.

## 1. Diferenças Estruturais Obrigatórias (Não use symlink único entre famílias)
- **Clássico (`"mcpServers"` JSON):** Claude Code (`~/.claude.json` / `.mcp.json`), Claude Desktop, Cursor (`~/.cursor/mcp.json`), Gemini CLI (`~/.gemini/settings.json`), Antigravity (`~/.gemini/antigravity/mcp_config.json` / `.agents/mcp_config.json`), Kiro, Trae, Windsurf (`serverUrl`), Copilot CLI, LM Studio, Cline, Roo Code, Qwen, Kimi, Factory, Rovo Dev, Warp, AnythingLLM, Jan, Raycast.
- **VS Code (`"servers"` JSON):** `.vscode/mcp.json` e `%APPDATA%\Code\User\mcp.json` (Win) / `~/.config/Code/User/mcp.json` (Linux).
- **OpenCode / Kilo Code / Crush (`"mcp"` JSON):** usa `"type": "local" | "remote"` e `"command"` como array único (`["npx", "-y", "..."]`).
- **Zed (`"context_servers"` JSON):** `~/.config/zed/settings.json` e `.zed/settings.json`.
- **TOML (`[mcp_servers.<nome>]`):** Codex CLI (`~/.codex/config.toml`), Grok Build (`~/.grok/config.toml`), Mistral Vibe (`[[mcp_servers]]` em `~/.vibe/config.toml`), OpenHands (`[mcp]` em `~/.openhands/config.toml`).
- **YAML (`mcp_servers:` / `extensions:` / `mcpServers:`):** Hermes Agent (`~/.hermes/config.yaml`), Goose (`~/.config/goose/config.yaml` com `extensions:`), Continue.dev (`~/.continue/config.yaml`), LibreChat (`librechat.yaml`).
- **Open WebUI (Docker/HTTP):** suba o proxy `uvx mcpo --config mcp.json --port 8000` para expor servidores `stdio` via OpenAPI/HTTP.
