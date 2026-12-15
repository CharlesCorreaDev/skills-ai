---
name: web-navigator-pro
description: Orquestrador resiliente de navegação web, preenchimento de formulários, raspagem de dados (scraping/crawling), sessões autenticadas e automação de browser em cascata de fallback multi-camada (Beta v0.1.0-beta). Inclui instalador automático multiplataforma (Windows, macOS e Linux) para programas/CLIs, skills e MCPs, entrevista prévia obrigatória (mattpocock/skills --skill=grill-me), leitura leve (fetch-markdown, Jina, Firecrawl, Crawl4AI), CLIs compactas (agent-browser, playwright-cli, dev-browser), servidores MCP (@playwright/mcp, chrome-devtools-mcp, Stagehand, BrowserMCP) e motores Docker/autônomos, com checkpoint Human-in-the-Loop em UI visível diante de CAPTCHA, WAF ou 2FA. Use when navigating, scraping, form-filling, or E2E testing live web pages with Playwright/MCP.
version: 0.1.0-beta
author: Charles Corrêa
license: MIT
status: beta
---

# 🌐 Web Navigator Pro (`v0.1.0-beta`)

> **Autor:** Charles Corrêa · **Versão:** `0.1.0-beta` (Beta) · **SO:** Windows · macOS · Linux

Suíte resiliente para navegação web, preenchimento assistido de formulários, raspagem estruturada de dados e fluxos em sessões autenticadas em **cascata de 4 camadas (menor custo de tokens primeiro)**, com instalador automático completo de **programas, skills e servidores MCP**.

## ⚡ Setup Automático (Programas + Skills + MCPs)

Ao instalar `web-navigator-pro`, execute o instalador correspondente ao seu SO (detalhes em [`install.md`](install.md)):
- **Windows:** `.\install.ps1 --yes` ou `install.cmd --yes`
- **macOS / Linux:** `chmod +x install.sh install.command && ./install.sh --yes` (ou `python scripts/install.py --yes`)

## 🚦 5 Portões Obrigatórios (Gates Invioláveis)

1. **Gate 1 — Entrevista `grill-me` prévia ([`mattpocock/skills --skill=grill-me`](https://www.mattpocock/skills --skill=grill-me)):** Antes de navegar, raspar ou preencher formulários em um alvo novo, execute a entrevista rápida de 5 vetores ([`references/protocolo-grill-me.md`](references/protocolo-grill-me.md)).
2. **Gate 2 — Cascata de Menor Custo:** Comece pela Camada 1 (HTTP/Markdown) antes de escalar para Camada 2 (CLI compacta `@e1`), Camada 3 (MCP/sessão real) ou Camada 4 (Docker/autônomo). Audite com `python scripts/check_engines.py`.
3. **Gate 3 — Checkpoint Human-in-the-Loop em CAPTCHA / WAF / 2FA (`BLOCKED_HUMAN_REQUIRED`, exit `42`):** NUNCA tente resolver, clicar, aguardar ou fazer bypass automático de reCAPTCHA, hCaptcha, Cloudflare Turnstile, desafios WAF (`403/429/503`) ou 2FA. Ao detectar a barreira, pause a automação imediatamente (`exit 42`) em **checkpoint** sem tentar contornar, deixe o usuário resolver na UI visível (`chrome-devtools-mcp :9222`, `BrowserMCP` ou `playwright-cli` visível) e **retome do mesmo ponto** após confirmação.
4. **Gate 4 — Confirmação Prévia de Mutações:** Antes de submeter formulários críticos, pagamentos, exclusões ou ações irreversíveis, pause e peça confirmação explícita com resumo dos campos.
5. **Gate 5 — Fato Observado Apenas:** Todo dado extraído ou estado de UI reportado deve vir diretamente do DOM/Markdown/snapshot capturado.
6. **QA Playwright (`webapp-testing`):** Para regressão visual, emulação mobile (*device presets*) e mocking de APIs (`page.route`), aplique os padrões de `webapp-testing`.

## 🪜 Arquitetura em Cascata (4 Camadas)

| Camada | Estratégia | Ferramentas Principais | Quando Escalar |
| :--- | :--- | :--- | :--- |
| **Camada 1** | Leitura leve & Scraping Markdown | `fetch-markdown`, `r.jina.ai`, `Firecrawl`, `Crawl4AI` | Corpo vazio/SPA (`<120` chars) ou exige interação |
| **Camada 2** | CLIs compactas de browser | `agent-browser` (`@e1`), `playwright-cli`, `dev-browser` | Fluxo visual complexo, sessão real ou seletor semântico |
| **Camada 3** | Servidores MCP & Sessão Real | `@playwright/mcp`, `chrome-devtools-mcp` (`:9222`), `Stagehand`, `BrowserMCP` | Requer sandbox isolado ou agente visual autônomo |
| **Camada 4** | Ultra-leve, Docker & Autônomos | `Lightpanda`, `Steel Browser`, `PinchTab`, `Browser-Use`, `Skyvern` | Checkpoint humano imediato se houver Gate 3 |

## 👥 Orquestração de 9 Subagentes Funcionais

| Subagente Funcional | Responsabilidade |
| :--- | :--- |
| **1. Entrevistador Grill-Me** | Conduz `mattpocock/skills --skill=grill-me` antes da tarefa. |
| **2. Instalador Multiplataforma** | Provisiona programas, skills e MCPs (`scripts/install.py`) em Windows/macOS/Linux. |
| **3. Orquestrador de Cascata** | Executa `check_engines.py` e coordena `cascade_runner.py` entre camadas. |
| **4. Especialista de Leitura Leve** | Opera `fetch-markdown`, `r.jina.ai`, `Firecrawl` e `Crawl4AI`. |
| **5. Operador CLI Compacto** | Executa `agent-browser` (`@e1/@e2`), `playwright-cli` e `dev-browser`. |
| **6. Controlador MCP & Sessão Real** | Conecta `@playwright/mcp`, `chrome-devtools-mcp`, `Stagehand` e `BrowserMCP`. |
| **7. Operador de Motores Autônomos** | Gerencia `Lightpanda`, `Steel`, `PinchTab`, `Browser-Use` e `Skyvern`. |
| **8. Auditor Security & Human-in-the-Loop** | Garante Gate 3 (`exit 42` + retomada), Gate 4 (mutações) e sigilo. |
| **9. Integrador & Specs Handoff** | Encadeia saídas com `website-for-*`, `docs-for-*`, `humanizer-plus`, `mcp-builder`, `code-mode-builder`. |

## 📚 Referências Modulares (Carregamento Sob Demanda)

- [Guia de Instalação Multiplataforma](install.md) · [Arquitetura do Instalador Automático](references/instalacao-automatica.md)
- [Protocolo Grill-Me Pré-Tarefa](references/protocolo-grill-me.md)
- [Arquitetura da Cascata de Fallback](references/arquitetura-cascata-fallback.md)
- [Motores CLI e Scraping (Camadas 1 e 2)](references/motores-cli-e-scraping.md)
- [Servidores MCP e Sessão Real (Camada 3)](references/servidores-mcp-e-sessao-real.md)
- [Motores Ultra-Leves, Docker e Autônomos (Camada 4)](references/motores-leves-docker-e-autonomos.md)
- [Integração Bidirecional no Ecossistema](references/integracao-ecossistema-skills.md)
- [Configuração MCP de Browsers](templates/mcp-browsers-config.json) · [Stack Docker](templates/docker-compose.browsers.yml)

## ⚙️ Limite de Recursos (Máx. 35% CPU & RAM)

- **Abrangência Global:** Válido para **toda e qualquer tarefa, neste ou em qualquer outro projeto**.
- **Detecção Dinâmica Obrigatória (Nunca Fixe Hardware):** Antes de rodar subagentes, builds, scripts paralelos ou lotes CLI, consulte a CPU lógica e a RAM total da máquina atual (`nproc` + `free -m` no Linux; `sysctl -n hw.ncpu hw.memsize` no macOS; `Win32_Processor.NumberOfLogicalProcessors` + `Win32_OperatingSystem.TotalVisibleMemorySize` no Windows) e calcule `max_workers = max(1, floor(logical_cpus * 0.35))` e `max_ram_mb = floor(total_ram_mb * 0.35)`.
- **Execução Segura:** Proibido abrir 1 janela/processo por item em paralelo; processe em 1 processo sequencial ou em lotes `<= max_workers`, limitando runtimes/builds ao teto de 35% (`-j<max_workers>`, `GOMAXPROCS=<max_workers>`, `NODE_OPTIONS=--max-old-space-size=<max_ram_mb>`).
- **Zero Janelas Novas & Instalação em 1 Processo Sequencial (Windows / Linux / macOS):** execute tudo **headless/inline na sessão atual**. Windows: proibido `Start-Process` sem `-NoNewWindow`/`-WindowStyle Hidden`, `cmd /c start`, `wt`/`wt.exe` e `subprocess` sem `CREATE_NO_WINDOW` (+ `STARTUPINFO`/`SW_HIDE`). Linux: proibido `gnome-terminal`, `konsole`, `xfce4-terminal`, `xterm`, `x-terminal-emulator`, `kitty`, `alacritty` e loops disparando processos com `&`. macOS: proibido `open -a Terminal`/`iTerm` e `osascript` abrindo janelas. Instalações em lote (`npx skills`, `npm`, `pip`, `git clone`) = **1 único comando/clone/script sequencial**, nunca 1 janela/processo por skill ou diretório-alvo; injete `NODE_OPTIONS=--max-old-space-size=<max_ram_mb>` e `GOMAXPROCS=<max_workers>` no `env` dos subprocessos.
