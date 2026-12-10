# RCS Manager 💬⚡

> *by Charles Corrêa* · **v1.0.0**

## O que é / What is it
Skill completa e **Servidor MCP em TypeScript** para configurar, manter, enviar, gerenciar e auditar mensagens e campanhas **RCS (Rich Communication Services / RBM API v1 e BSPs)**, com exemplos funcionais em **9 linguagens** (PHP, Python, Go, Rust, Node.js, JS, cURL, C#, Delphi), calculadora de custos, mapa de aparelhos compatíveis (Android e iOS 18+) e blueprint completo de Painel Administrativo.

## O que contém / Contents
- `SKILL.md` — Roteador por tarefa, Gate Pattern e fluxo Code Mode (`rcs_search_tools`/`rcs_describe_tool`/`rcs_execute`).
- `mcp-server/` — Servidor MCP TypeScript (`stdio`) com checagem de capacidade, construtor de Rich Card, estimador de custos, parser de webhook e trava `confirm: true`.
- `references/` — Guias de protocolo, aparelhos, custos, servidor próprio vs BSP, campanhas/payloads e Painel Admin RCS.
- `examples/` — Exemplos funcionais em `php/`, `python/`, `go/`, `rust/`, `nodejs/`, `js/`, `curl/`, `csharp/` e `delphi/`.
- `scripts/` — `check_env.ps1`, `check_env.sh`, `requirements.txt` e `rcs-helper.mjs`.

## Uso rápido / Quick Start
```bash
cd rcs-manager/mcp-server
npm install
npm run build
npm test
```

## Instalação / Installation

Substitua `rcs-manager` se necessário. Pasta do agente: `.agents/skills` (projeto) ou a pasta global do agente.

### Linux
- **Manual:** copie a pasta `rcs-manager/` para `<projeto>/.agents/skills/` ou `~/.gemini/config/skills/`.
- **Terminal:**
```bash
git clone <URL-DO-REPOSITORIO> && cd <repo>
mkdir -p ~/.gemini/config/skills && cp -r rcs-manager ~/.gemini/config/skills/
cd ~/.gemini/config/skills/rcs-manager/mcp-server && npm install && npm run build
```

### macOS
- **Manual:** no Finder, copie `rcs-manager` para `~/.gemini/config/skills/` (Cmd+Shift+. mostra pastas ocultas).
- **Terminal:**
```bash
mkdir -p ~/.gemini/config/skills && cp -R rcs-manager ~/.gemini/config/skills/
cd ~/.gemini/config/skills/rcs-manager/mcp-server && npm install && npm run build
```

### Windows
- **Manual:** copie a pasta `rcs-manager` para `%USERPROFILE%\.gemini\config\skills\` (ou `<projeto>\.agents\skills\`).
- **PowerShell:**
```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.gemini\config\skills" | Out-Null
Copy-Item -Recurse -Force .\rcs-manager "$env:USERPROFILE\.gemini\config\skills\"
Set-Location "$env:USERPROFILE\.gemini\config\skills\rcs-manager\mcp-server"
npm install; npm run build
```

Reinicie o agente e confirme que a skill `rcs-manager` aparece na lista.
