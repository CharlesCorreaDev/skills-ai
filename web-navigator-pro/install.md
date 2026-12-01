# 🚀 Instalação Automática Completa — `web-navigator-pro` (`v0.1.0-beta`)

> **Autor:** Charles Corrêa · **Plataformas:** Windows · macOS · Linux

Ao instalar a skill **`web-navigator-pro`**, execute o instalador nativo do seu sistema operacional para provisionar automaticamente **programas/CLIs**, **skills locais e upstream** e **servidores MCP de browser**.

## ⚡ Comando Único por Sistema Operacional

### 🪟 Windows (PowerShell ou CMD)
```powershell
.\install.ps1 --yes
```
```cmd
install.cmd --yes
```

### 🍎 macOS (Terminal / `.command`)
```bash
chmod +x ./install.sh ./install.command
./install.sh --yes
```
*(Ou dê duplo clique em `install.command` no Finder.)*

### 🐧 Linux / WSL2 (Bash / `sh`)
```bash
chmod +x ./install.sh
./install.sh --yes
```

### 🐍 Multiplataforma Direto via Python
```bash
python scripts/install.py --yes
```

> 💡 **Simulação segura (sem alterar nada):**
> ```bash
> python scripts/install.py --dry-run --json
> ```

---

## 📦 O Que o Instalador Provisiona Automaticamente

1. **Bootstrap Automático de Runtimes (se ausentes):**
   - **Python 3.9+ ausente:** os wrappers nativos (`install.ps1`, `install.cmd`, `install.sh`, `install.command`) instalam **Python 3.12 automaticamente** antes de acionar `scripts/install.py` (Windows via `winget`/`choco`/`scoop`/instalador oficial `python.org`; macOS via `brew` ou `uv`; Linux via `apt-get`/`dnf`/`yum`/`pacman`/`zypper`/`apk` ou fallback sem root via `uv`).
   - **Node.js / `npm` ausente:** `scripts/install.py` tenta instalar **Node.js LTS** automaticamente (`winget` no Windows, `brew` no macOS, `apt`/`dnf`/`pacman` no Linux) antes de instalar as CLIs globais.
2. **Programas & Motores CLI (Camadas 1, 2 e 4):**
   - `agent-browser` (`npm install -g agent-browser` + `agent-browser install`)
   - `@playwright/cli` e `firecrawl-cli` via `npm` (best-effort)
   - `crawl4ai`, `playwright` e navegador `chromium` via `uv` / `pip`
   - Com `--profile full`: `browser-use`
   - Se `node` ou `python` estiver ausente, o instalador informa o comando exato do gerenciador do SO (`winget` no Windows, `brew` no macOS, `apt`/`dnf` no Linux).
2. **Skills Locais, Globais e Upstream:**
   - Copia `web-navigator-pro` para `.agents/skills/`, `~/.gemini/config/skills/`, `~/.claude/skills/`, `~/.cursor/skills/` e `~/.agents/skills/`.
   - Sincroniza `SKILL.md` das 7 skills integradas (`website-for-markdown`, `website-for-skill`, `docs-for-markdown`, `docs-for-skill`, `humanizer-plus`, `mcp-builder`, `code-mode-builder`).
   - Registra skills complementares (`vercel-labs/agent-browser`, `microsoft/playwright-cli`, `firecrawl/cli`, `mattpocock/skills --skill grill-me`).
3. **Configuração Segura de Servidores MCP (`templates/mcp-browsers-config.json`):**
   - Mescla `playwright`, `chrome-devtools` (`http://127.0.0.1:9222`) e `browsermcp` nos clientes válidos detectados por SO:
     - **Windows:** `%APPDATA%\Claude\claude_desktop_config.json`, Antigravity, Gemini CLI, Claude Code, Cursor, Windsurf, Copilot CLI.
     - **macOS:** `~/Library/Application Support/Claude/claude_desktop_config.json`, Gemini CLI, Claude Code, Cursor, Windsurf, Copilot CLI.
     - **Linux:** `~/.config/Claude/claude_desktop_config.json`, Gemini CLI, Claude Code, Cursor, Windsurf, Copilot CLI.
   - Adiciona `stagehand` automaticamente se `BROWSERBASE_API_KEY` estiver definida.
   - Cria backup timestampado (`*.bak.YYYYMMDDHHMMSS`), preserva servidores existentes e ignora arquivos com JSON inválido.

---

## 🖥️ Abrindo Chrome com `--remote-debugging-port=9222` (Human-in-the-Loop & Sessão Real)

| Sistema Operacional | Comando |
| :--- | :--- |
| **Windows (CMD/PowerShell)** | `"C:\Program Files\Google\Chrome\Application\chrome.exe" --remote-debugging-port=9222 --user-data-dir="%TEMP%\chrome-cdp-9222"` |
| **macOS** | `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --remote-debugging-port=9222 --user-data-dir="/tmp/chrome-cdp-9222"` |
| **Linux** | `google-chrome --remote-debugging-port=9222 --user-data-dir="/tmp/chrome-cdp-9222"` |

## ✅ Verificação Pós-Instalação

```bash
python scripts/check_engines.py
```

Para rollback, perfis `--profile` e diagnóstico, leia [`references/instalacao-automatica.md`](references/instalacao-automatica.md).
