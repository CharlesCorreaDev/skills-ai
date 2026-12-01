# 🔌 Servidores MCP & Sessão Real (Camada 3 + Pause/Resume)

> **Autor:** Charles Corrêa · **Versão:** `0.1.0-beta`

Quando a Camada 1/2 encontrar SPAs densas, seletores frágeis, necessidade de cookies reais do usuário ou um **checkpoint Human-in-the-Loop** (login, `2FA`, CAPTCHA), escale para a Camada 3.

## 1. Servidores MCP Provisionados

| Servidor MCP | Pacote / Comando | Melhor Caso de Uso |
| :--- | :--- | :--- |
| **Playwright MCP** | `npx -y @playwright/mcp@latest` | Formulários multi-etapa, snapshots acessíveis e validação E2E |
| **Chrome DevTools MCP** | `npx -y chrome-devtools-mcp@latest --browserUrl http://127.0.0.1:9222` | Depuração XHR/Fetch, console e acoplamento ao Chrome real do usuário |
| **BrowserMCP** | `npx -y @browsermcp/mcp@latest` | Operar diretamente em abas já abertas via extensão do Chrome |
| **Stagehand MCP** | `npx -y @browserbasehq/mcp-stagehand@latest` | Ações semânticas (`act`, `extract`, `observe`) resistentes a mudanças de CSS |

Consulte a configuração pronta em [`../templates/mcp-browsers-config.json`](../templates/mcp-browsers-config.json).

---

## 2. Abrindo o Chrome em Modo CDP (`--remote-debugging-port=9222`)

Use um perfil separado (`--user-data-dir`) para segurança:

- **Windows:**
  ```cmd
  "C:\Program Files\Google\Chrome\Application\chrome.exe" --remote-debugging-port=9222 --user-data-dir="%TEMP%\chrome-cdp-9222"
  ```
- **macOS:**
  ```bash
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --remote-debugging-port=9222 --user-data-dir="/tmp/chrome-cdp-9222"
  ```
- **Linux:**
  ```bash
  google-chrome --remote-debugging-port=9222 --user-data-dir="/tmp/chrome-cdp-9222"
  ```

Teste se a porta está ativa com:
```bash
python ../scripts/check_engines.py
```

---

## 3. Fluxo Pausa & Retomada (`Human-in-the-Loop`)

1. A Camada 1/2 detecta barreira (`BLOCKED_HUMAN_REQUIRED`, `exit 42`) ou fluxo de `2FA`/login obrigatório.
2. O agente **NÃO** tenta resolver nem contornar o desafio automaticamente. Em vez disso:
   - Registra o estado atual (URL, etapa e dados já coletados) em memória da tarefa;
   - Solicita que o usuário conclua manualmente o login/`2FA`/CAPTCHA na janela visível (`Chrome CDP :9222` ou `BrowserMCP`).
3. Assim que o usuário confirmar ("pronto, concluído"), o agente **retoma do checkpoint** lendo o novo DOM/estado da mesma aba e opcionalmente salvando `storageState` autorizado para as etapas seguintes.
