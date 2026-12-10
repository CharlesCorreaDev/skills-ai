# Changelog

## [0.1.1-beta] - 2026-12-10

### Fixed
- Regra **Zero Janelas Novas & Execução Sequencial** (Windows/Linux/macOS) e `headless-shim` (`CREATE_NO_WINDOW`) em scripts Python (#8, #9).

Todas as mudanças notáveis da skill `web-navigator-pro` serão documentadas neste arquivo seguindo o padrão [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/) e [Semantic Versioning 2.0.0](https://semver.org/lang/pt-BR/).

## [0.1.0-beta] - 2026-12-01

### Adicionado
- Lançamento inicial em estágio **Beta (`0.1.0-beta`)** da suíte **Web Navigator Pro**, autoria de **Charles Corrêa**.
- **Instalador automático multiplataforma (Windows, macOS e Linux)** via `scripts/install.py`, `install.ps1`, `install.cmd`, `install.sh` (LF), `install.command` (LF) e `install.md`:
  - Instala programas/CLIs (`agent-browser`, `@playwright/cli`, `firecrawl-cli`, `crawl4ai`, `playwright` + `chromium`, opcional `browser-use`).
  - Instala/sincroniza `web-navigator-pro` e skills integradas em `.agents/skills`, `~/.gemini/config/skills`, `~/.claude/skills`, `~/.cursor/skills`, `~/.agents/skills`, além de skills upstream (`vercel-labs/agent-browser`, `microsoft/playwright-cli`, `firecrawl/cli`, `mattpocock/skills --skill grill-me`).
  - Mescla servidores MCP de browser (`playwright`, `chrome-devtools`, `browsermcp`, opcional `stagehand`) nos clientes detectados por SO (incluindo Claude Desktop no Windows/macOS/Linux) com backup automático `.bak.*` e preservação de JSONs existentes ou inválidos.
- Entrevista obrigatória pré-tarefa baseada em `https://www.aihero.dev/skills-grill-me` (`references/protocolo-grill-me.md`).
- Arquitetura em cascata de fallback multi-camada (Camada 1 Leitura/Scraping → Camada 2 CLIs compactas → Camada 3 MCPs/Sessão Real → Camada 4 Motores Ultra-Leves/Docker/Autônomos).
- Scripts CLI determinísticos Python 3.9+ stdlib (`scripts/check_engines.py` com detecção de Chrome CDP Windows/macOS/Linux e `scripts/cascade_runner.py` com checkpoint Human-in-the-Loop `BLOCKED_HUMAN_REQUIRED`, código de saída `42`).
- Templates prontos para produção (`templates/mcp-browsers-config.json` e `templates/docker-compose.browsers.yml`).
- 7 guias modulares em `references/` e integração bidirecional com `website-for-markdown`, `website-for-skill`, `docs-for-markdown`, `docs-for-skill`, `humanizer-plus`, `mcp-builder` e `code-mode-builder`.
- Documentação bilíngue (`README.md` em PT-BR e `README.en.md` em EN).
