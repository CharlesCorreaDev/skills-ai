# 🌐 Web Navigator Pro (`v0.1.0-beta`)

> **Language / Idioma:** [🇧🇷 Português](README.md) | 🇺🇸 English
> **Author:** Charles Corrêa · **Version:** [`0.1.0-beta`](VERSION) (Beta) · **OS:** Windows · macOS · Linux · **License:** MIT

Resilient multi-layer fallback orchestration suite for **web navigation**, **assisted form filling**, **structured data scraping/crawling**, and **authenticated browser workflows**, featuring a **cross-platform automated installer** (programs, skills, and MCP servers) and **Human-in-the-Loop Pause & Resume checkpoints**.

---

## ⚡ Automated Installation (Programs + Skills + MCPs)

Run the native installer for your operating system:

- **Windows:** `.\install.ps1 --yes` (PowerShell) or `install.cmd --yes` (CMD)
- **macOS / Linux:** `chmod +x install.sh install.command && ./install.sh --yes` (or double-click `install.command` on macOS)
- **Cross-platform Python:** `python scripts/install.py --yes` (preview safely with `--dry-run --json`)

See [`install.md`](install.md) and [`references/instalacao-automatica.md`](references/instalacao-automatica.md).

---

## 🪜 4-Layer Fallback Cascade

1. **Layer 1 — Lightweight Reading & Scraping (Lowest Token Cost):** `fetch-markdown`, `r.jina.ai` (auto-skipped for `localhost`), **Firecrawl**, and **Crawl4AI**.
2. **Layer 2 — Compact Browser CLIs:** **Vercel Agent Browser** (`agent-browser` `@e1`/`@e2`), **Microsoft Playwright CLI** (`playwright-cli` + `storageState`), and **dev-browser**.
3. **Layer 3 — MCP Servers & Real User Sessions:** `@playwright/mcp`, `chrome-devtools-mcp` (`--remote-debugging-port=9222`), **Stagehand/Browserbase**, **BrowserMCP**, and native extensions.
4. **Layer 4 — Ultra-Light, Dockerized & Autonomous Engines:** **Lightpanda**, **Steel Browser**, **PinchTab**, **Browser-Use**, and **Skyvern**.

---

## 🚦 Human-in-the-Loop Checkpoint (`BLOCKED_HUMAN_REQUIRED`)

- **Strict no-bypass policy:** On reCAPTCHA, hCaptcha, Cloudflare Turnstile, WAF challenges (`HTTP 403/429/503` verification gates), or `2FA`, automation **never attempts bypasses or evasion**.
- **Pause & Resume without losing state:** Execution pauses immediately at exit code `42` (`BLOCKED_HUMAN_REQUIRED`), hands control to a visible browser (`chrome-devtools-mcp :9222`, `BrowserMCP`, or headed `playwright-cli`) for manual human completion, and **resumes from the exact checkpoint** once confirmed.
- **Explicit mutation approval:** Form submissions, purchases, deletions, or uploads require user confirmation first.

---

## 🛠️ Included Scripts & Templates

| File | Purpose |
| :--- | :--- |
| [`install.ps1`](install.ps1) / [`install.cmd`](install.cmd) / [`install.sh`](install.sh) / [`install.command`](install.command) | OS-native auto-installers for Windows, Linux, and macOS. |
| [`scripts/install.py`](scripts/install.py) | Installs CLIs, syncs skills, and safely merges MCP configs (with `.bak.*` backups). |
| [`scripts/check_engines.py`](scripts/check_engines.py) | Audits local engines, Chrome CDP, and MCPs on Windows/macOS/Linux (`--json`). |
| [`scripts/cascade_runner.py`](scripts/cascade_runner.py) | Runs safe HTTP/CLI cascade with SPA detection and `exit 42` challenge pause. |
| [`templates/mcp-browsers-config.json`](templates/mcp-browsers-config.json) | Ready-to-use browser MCP configuration template. |
| [`templates/docker-compose.browsers.yml`](templates/docker-compose.browsers.yml) | Optional Docker Compose profiles (`steel`, `skyvern`, `firecrawl`). |

---

## 🔗 Ecosystem Integrations

Bidirectionally integrated with [`website-for-markdown`](../website-for-markdown/SKILL.md), [`website-for-skill`](../website-for-skill/SKILL.md), [`docs-for-markdown`](../docs-for-markdown/SKILL.md), [`docs-for-skill`](../docs-for-skill/SKILL.md), [`humanizer-plus`](../humanizer-plus/SKILL.md), [`mcp-builder`](../mcp-builder/SKILL.md), and [`code-mode-builder`](../code-mode-builder/SKILL.md). See [`references/integracao-ecossistema-skills.md`](references/integracao-ecossistema-skills.md).
