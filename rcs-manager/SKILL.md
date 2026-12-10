---
name: rcs-manager
description: Gerencia, configura, envia e audita mensagens e campanhas RCS (Rich Communication Services / Google RBM API v1 e BSPs como Sinch, Infobip, Blip, Zenvia e Twilio), com Servidor MCP TypeScript (Code Mode + Gate Pattern), calculadora de custos, suporte de aparelhos (Android/iOS 18+), blueprint de painel administrativo, fallback SMS e exemplos funcionais em PHP, Python, Go, Rust, Node.js, JS, cURL, C# e Delphi. Use ao integrar RCS, criar Rich Cards/Carousels, estimar custos, montar painel admin ou escolher entre RBM direto e BSP. / Manage, configure, send, and audit RCS Business Messaging campaigns via MCP Server, RBM API v1, BSPs, and 9-language examples.
---

# RCS Manager 💬⚡

> *by Charles Corrêa* · **v1.0.0** · Google RBM API v1 + BSPs (Sinch/Infobip/Blip/Zenvia/Twilio) + Servidor MCP TypeScript (Code Mode & Gate Pattern).

## 🇧🇷 Regras Obrigatórias para o Agente
1. **Zero segredos no chat:** Nunca peça ao usuário para colar `RBM_ACCESS_TOKEN` ou chave `.json` de Service Account no prompt. Use variáveis de ambiente do processo host ou o bloco `env` do MCP.
2. **Check de capacidade antes de disparar:** Sempre execute `rcs_check_capabilities` (`GET /v1/phones/{E164}/capabilities`) antes de enviar RCS. Se `rbmEnabled: false`, acione **fallback para SMS** (integrável com `../sms-legal/SKILL.md`).
3. **Confirmação em envio e revogação:** Antes de chamar `rcs_send_message` ou `rcs_revoke_message`, confirme destinatário, conteúdo e custo estimado com o usuário e passe `confirm: true`.
4. **Validação de payload e E.164:** Normalize números para E.164 (`+5551999999999`) e respeite os limites RBM (máx. 25 chars por botão/chip, 2–10 cards em Carousels, mídia em HTTPS).

## 🧭 Roteador por Tarefa / Task Router

| Se a tarefa é... | Ferramenta / Caminho | Referência |
|---|---|---|
| Entender protocolo RCS, aparelhos (Android / iOS 18+), operadoras BR e custos | `rcs_estimate_cost` (MCP) ou `scripts/rcs-helper.mjs estimate` | [references/protocolo-aparelhos-e-custos.md](references/protocolo-aparelhos-e-custos.md) |
| Subir servidor RCS (RBM API v1 vs BSP), configurar webhooks e fallback SMS | `rcs_status`, `rcs_check_capabilities`, `rcs_parse_webhook` | [references/servidor-rbm-bsp-e-arquitetura.md](references/servidor-rbm-bsp-e-arquitetura.md) |
| Criar Rich Card, Carousel, Suggested Replies/Actions ou campanhas | `rcs_build_rich_card` (MCP) | [references/interacoes-campanhas-e-payloads.md](references/interacoes-campanhas-e-payloads.md) |
| Arquitetar Painel Administrativo de RCS (DB, filas, inbox 24h, RBAC) | Blueprint SQL + Arquitetura | [references/painel-administrativo-rcs.md](references/painel-administrativo-rcs.md) |
| Operadoras (MNOs), Jibe Cloud, Jibe Hub, MaaP e Universal Profile | `https://docs.jibemobile.com/?hl=pt` | [references/operadoras-e-jibe-cloud.md](references/operadoras-e-jibe-cloud.md) |
| Partner Console, Design Toolkit (logo/banner/WCAG), Segurança & Releases | `Partner.emails`, `250 KiB`, `100 MiB` | [references/portal-oficial-politicas-e-console.md](references/portal-oficial-politicas-e-console.md) |
| Exemplos de código (PHP, Python, Go, Rust, Node.js, JS, cURL, C#, Delphi) | `examples/<linguagem>/` | [references/INDEX.md](references/INDEX.md) |
| Configurar Servidor MCP no Antigravity, Claude, Cursor ou VS Code | `mcp-server/dist/index.js` | [references/ide-mcp-configs.md](references/ide-mcp-configs.md) |

## ⚡ Fluxo Padrão (MCP & Code Mode)
1. **Diagnosticar:** rode `rcs_status` (MCP) ou `node scripts/rcs-helper.mjs --help`.
2. **Descobrir (Code Mode):** use `rcs_search_tools` e `rcs_describe_tool`; execute via `rcs_execute` ou pela ferramenta tipada direta.
3. **Montar & Estimar:** valide o card com `rcs_build_rich_card` e calcule custos com `rcs_estimate_cost`.
4. **Checar & Enviar:** execute `rcs_check_capabilities`; se suportado, dispare `rcs_send_message` com `confirm: true`.

## 🇺🇸 English Summary
- Keep `RBM_ACCESS_TOKEN` and Service Account JSON in host `env` only.
- Always check device capabilities (`rcs_check_capabilities`) before sending; route non-RCS devices to SMS fallback (`sms-legal`).
- Use the TypeScript MCP server (`mcp-server/dist/index.js`) with Code Mode (`rcs_search_tools`/`rcs_describe_tool`/`rcs_execute`) and `confirm: true` send guards.

## ⚙️ Limite de Recursos (Máx. 35% CPU & RAM)

- **Abrangência Global:** Válido para **toda e qualquer tarefa, neste ou em qualquer outro projeto**.
- **Detecção Dinâmica Obrigatória (Nunca Fixe Hardware):** Antes de rodar subagentes, builds, scripts paralelos ou lotes CLI, consulte a CPU lógica e a RAM total da máquina atual (`nproc` + `free -m` no Linux; `sysctl -n hw.ncpu hw.memsize` no macOS; `Win32_Processor.NumberOfLogicalProcessors` + `Win32_OperatingSystem.TotalVisibleMemorySize` no Windows) e calcule `max_workers = max(1, floor(logical_cpus * 0.35))` e `max_ram_mb = floor(total_ram_mb * 0.35)`.
- **Execução Segura:** Proibido abrir 1 janela/processo por item em paralelo; processe em 1 processo sequencial ou em lotes `<= max_workers`, limitando runtimes/builds ao teto de 35% (`-j<max_workers>`, `GOMAXPROCS=<max_workers>`, `NODE_OPTIONS=--max-old-space-size=<max_ram_mb>`).
- **Zero Janelas Novas & Instalação em 1 Processo Sequencial (Windows / Linux / macOS):** execute tudo **headless/inline na sessão atual**. Windows: proibido `Start-Process` sem `-NoNewWindow`/`-WindowStyle Hidden`, `cmd /c start`, `wt`/`wt.exe` e `subprocess` sem `CREATE_NO_WINDOW` (+ `STARTUPINFO`/`SW_HIDE`). Linux: proibido `gnome-terminal`, `konsole`, `xfce4-terminal`, `xterm`, `x-terminal-emulator`, `kitty`, `alacritty` e loops disparando processos com `&`. macOS: proibido `open -a Terminal`/`iTerm` e `osascript` abrindo janelas. Instalações em lote (`npx skills`, `npm`, `pip`, `git clone`) = **1 único comando/clone/script sequencial**, nunca 1 janela/processo por skill ou diretório-alvo; injete `NODE_OPTIONS=--max-old-space-size=<max_ram_mb>` e `GOMAXPROCS=<max_workers>` no `env` dos subprocessos.
