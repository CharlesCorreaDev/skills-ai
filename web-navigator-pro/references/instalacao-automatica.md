# 🛠️ Arquitetura do Instalador Automático (Windows · macOS · Linux)

> **Autor:** Charles Corrêa · **Versão:** `0.1.0-beta`

O instalador unificado (`scripts/install.py` + wrappers `install.ps1`, `install.cmd`, `install.sh`, `install.command`) garante que, ao instalar **`web-navigator-pro`**, todo o ecossistema de execução esteja pronto sem configuração manual repetitiva.

## 1. Matriz Multiplataforma de Wrappers e Caminhos

| Sistema Operacional | Wrapper / Comando | Caminho do Claude Desktop MCP | Comando Padrão Chrome CDP `:9222` |
| :--- | :--- | :--- | :--- |
| **Windows 10/11** | `.\install.ps1 --yes` ou `install.cmd --yes` | `%APPDATA%\Claude\claude_desktop_config.json` | `"C:\Program Files\Google\Chrome\Application\chrome.exe" --remote-debugging-port=9222 --user-data-dir="%TEMP%\chrome-cdp-9222"` |
| **macOS (Darwin)** | `./install.sh --yes` ou `install.command` | `~/Library/Application Support/Claude/claude_desktop_config.json` | `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --remote-debugging-port=9222 --user-data-dir="/tmp/chrome-cdp-9222"` |
| **Linux / WSL2** | `./install.sh --yes` | `~/.config/Claude/claude_desktop_config.json` | `google-chrome --remote-debugging-port=9222 --user-data-dir="/tmp/chrome-cdp-9222"` |

> ⚠️ `install.sh` e `install.command` são mantidos com quebra de linha **LF (`\n`)** estrita para execução direta em macOS e Linux.

---

## 2. As 4 Fases Idempotentes de `scripts/install.py`

1. **Pré-Bootstrap — Python 3 & Node.js Automáticos:**
   - Caso Python 3 não exista na máquina, `install.ps1` / `install.cmd` (Windows) e `install.sh` / `install.command` (macOS/Linux) instalam **Python 3.12** automaticamente (`winget`/`choco`/`scoop`/`python.org` no Windows; `brew` ou `uv` no macOS; `apt-get`/`dnf`/`yum`/`pacman`/`zypper`/`apk` ou `uv` no Linux) e atualizam o `PATH` na mesma sessão.
   - Caso `node`/`npm` não exista, `scripts/install.py` tenta instalar **Node.js LTS** automaticamente antes da Fase A.
2. **Fase A — Programas & CLIs (`--skip-programs` para pular):**
   - Instala (somente se ausente no `PATH` / Python env): `agent-browser` + `agent-browser install`, `@playwright/cli`, `firecrawl-cli`, `crawl4ai`, `playwright` + binário `chromium`, e `browser-use` (apenas no `--profile full`).
3. **Fase B — Skills Locais, Globais e Upstream (`--skip-skills` / `--skip-upstream-skills`):**
   - Replica `web-navigator-pro` (excluindo `__pycache__` e `.pyc`) em `.agents/skills/`, `~/.gemini/config/skills/`, `~/.claude/skills/`, `~/.cursor/skills/` e `~/.agents/skills/`.
   - Sincroniza `SKILL.md` das 7 skills integradas presentes no repositório.
   - Registra skills upstream via `npx -y skills add ... -y` (timeout seguro de 45s, não bloqueia instalação offline).
3. **Fase C — Mesclagem Segura de MCPs (`--skip-mcp`):**
   - Lê `templates/mcp-browsers-config.json` e mescla `playwright`, `chrome-devtools` e `browsermcp` (mais `stagehand` somente quando `BROWSERBASE_API_KEY` existe no ambiente) em todos os arquivos MCP válidos encontrados.
   - **Proteções:** cria backup `*.bak.YYYYMMDDHHMMSS` antes de gravar, preserva servidores já configurados pelo usuário e nunca modifica arquivos com JSON corrompido (`skipped_invalid_json`).
4. **Fase D — Auditoria Pós-Instalação:**
   - Executa `scripts/check_engines.py --json` e inclui o inventário verificado no relatório final.

---

## 3. Rollback & Troubleshooting

- **Restaurar config MCP:** copie o arquivo `*.bak.YYYYMMDDHHMMSS` sobre o arquivo original do cliente.
- **Erro `running scripts is disabled` no Windows PowerShell:** execute via `install.cmd --yes` ou `python scripts/install.py --yes`.
- **`Permission denied` no macOS/Linux:** execute `chmod +x install.sh install.command` antes de rodar.
