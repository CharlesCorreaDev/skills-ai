# 🌐 Web Navigator Pro (`v0.1.0-beta`)

> **Idioma / Language:** 🇧🇷 Português | [🇺🇸 English](README.en.md)
> **Autor:** Charles Corrêa · **Versão:** [`0.1.0-beta`](VERSION) (Beta) · **Plataformas:** Windows · macOS · Linux · **Licença:** MIT

Suíte resiliente em cascata de fallback multi-camada para **navegação web**, **preenchimento de formulários**, **raspagem estruturada de dados (scraping/crawling)** e **fluxos em sessões autenticadas**, com **instalador automático multiplataforma** (programas, skills e servidores MCP) e fluxo **Human-in-the-Loop (Pausa & Retomada)**.

---

## ⚡ Instalação Automática (Programas + Skills + MCPs)

Ao instalar `web-navigator-pro`, rode o wrapper nativo do seu sistema operacional:

- **Windows:** `.\install.ps1 --yes` (PowerShell) ou `install.cmd --yes` (CMD)
- **macOS / Linux:** `chmod +x install.sh install.command && ./install.sh --yes` (ou duplo clique em `install.command` no macOS)
- **Python direto:** `python scripts/install.py --yes` (ou `--dry-run --json` para simular antes)

Consulte [`install.md`](install.md) e [`references/instalacao-automatica.md`](references/instalacao-automatica.md).

---

## 🪜 Arquitetura em Cascata (4 Camadas)

1. **Camada 1 — Leitura Leve & Scraping (Menor Custo de Tokens):** `fetch-markdown`, `r.jina.ai` (pula `localhost`), **Firecrawl** e **Crawl4AI**.
2. **Camada 2 — CLIs Compactas de Browser:** **Vercel Agent Browser** (`agent-browser` `@e1/@e2`), **Microsoft Playwright CLI** (`playwright-cli` + `storageState`) e **dev-browser**.
3. **Camada 3 — Servidores MCP & Sessão Real:** `@playwright/mcp`, `chrome-devtools-mcp` (`--remote-debugging-port=9222`), **Stagehand/Browserbase**, **BrowserMCP** e extensões nativas.
4. **Camada 4 — Motores Ultra-Leves, Docker & Autônomos:** **Lightpanda**, **Steel Browser**, **PinchTab**, **Browser-Use** e **Skyvern**.

---

## 🚦 Checkpoint Human-in-the-Loop (`BLOCKED_HUMAN_REQUIRED`)

- **Sem bypass automático:** diante de reCAPTCHA, hCaptcha, Cloudflare Turnstile, desafios WAF (`HTTP 403/429/503` com verificação) ou `2FA`, a skill **nunca tenta contornar nem escalar para evasão**.
- **Pausa e Retomada sem perder contexto:** o executor pausa imediatamente com código de saída `42` (`BLOCKED_HUMAN_REQUIRED`), devolve controle em navegador visível (`chrome-devtools-mcp :9222`, `BrowserMCP` ou `playwright-cli`) para resolução humana manual e **retoma do checkpoint** após sua confirmação.
- **Confirmação de mutações:** submissões de formulários, checkouts e exclusões exigem aprovação explícita.

---

## 🛠️ Scripts & Templates Inclusos

| Arquivo | Descrição |
| :--- | :--- |
| [`install.ps1`](install.ps1) / [`install.cmd`](install.cmd) / [`install.sh`](install.sh) / [`install.command`](install.command) | Wrappers de instalação automática para Windows, Linux e macOS. |
| [`scripts/install.py`](scripts/install.py) | Provisiona programas/CLIs, skills e configs MCP (com backup `.bak.*`). |
| [`scripts/check_engines.py`](scripts/check_engines.py) | Audita motores, Chrome CDP e MCPs no Windows/macOS/Linux (`--json`). |
| [`scripts/cascade_runner.py`](scripts/cascade_runner.py) | Executa cascata CLI/HTTP segura com checkpoint `exit 42`. |
| [`templates/mcp-browsers-config.json`](templates/mcp-browsers-config.json) | Configuração pronta de servidores MCP de browser. |
| [`templates/docker-compose.browsers.yml`](templates/docker-compose.browsers.yml) | Stack opcional com perfis `steel`, `skyvern` e `firecrawl`. |

---

## 🔗 Integração no Ecossistema de Skills

Integração bidirecional com [`website-for-markdown`](../website-for-markdown/SKILL.md), [`website-for-skill`](../website-for-skill/SKILL.md), [`docs-for-markdown`](../docs-for-markdown/SKILL.md), [`docs-for-skill`](../docs-for-skill/SKILL.md), [`humanizer-plus`](../humanizer-plus/SKILL.md), [`mcp-builder`](../mcp-builder/SKILL.md) e [`code-mode-builder`](../code-mode-builder/SKILL.md). Veja [`references/integracao-ecossistema-skills.md`](references/integracao-ecossistema-skills.md).
