# Bitwarden Manager 🔐

> *by Charles Corrêa* · **v1.0.0**

## O que é / What is it
Skill completa e **Servidor MCP próprio em TypeScript** para capacitar agentes de IA (Antigravity, Claude, Cursor, VS Code/Copilot, Codex, Gemini CLI) a ler, buscar, cadastrar, editar e rotacionar credenciais no **Bitwarden Password Manager** (`bw` CLI / Vault Management API `bw serve` / Public API) e no **Bitwarden Secrets Manager** (`bws` CLI / SDKs).

## Para que serve / Who & What it's for
- **Desenvolvedores e Agentes de IA:** ler segredos de projetos e cadastrar credenciais sem vazar `BW_SESSION` ou `BWS_ACCESS_TOKEN` no histórico do chat (Gate Pattern + redação por padrão).
- **DevOps & SecOps:** integrar `bws` e `bitwarden/sm-action@v3` no GitHub Actions, GitLab CI/CD e servidores Self-Hosted.
- **Administradores:** consultar membros, grupos, coleções e logs de auditoria via Public API (`/public/*`).

## O que contém / Contents
- `SKILL.md` — Roteador de tarefas, regras do Gate Pattern e fluxo Code Mode (`search`/`describe`/`execute`).
- `mcp-server/` — Servidor MCP TypeScript (`stdio`) com redação padrão de senhas/TOTP/notas, sanitização contra Prompt Injection, `execFile` sem shell injection e trava `confirm: true` para escrita/exclusão.
- `references/` — Guias sob demanda para `bw` CLI, `bw serve`, `bws` CLI, `@bitwarden/sdk-napi`, Python SDK, Public API, Self-Hosted, Segurança Agentic e configs Multi-IDE.
- `scripts/` — `check_env.ps1`, `check_env.sh`, `requirements.txt` e `bw-helper.mjs` (diagnóstico e gerador criptográfico offline).

## Como o agente trabalha / How it works
1. Checa o ambiente (`bw_status` ou `scripts/bw-helper.mjs doctor`).
2. Lista e busca itens com campos sensíveis mascarados (`***REDACTED***`).
3. Só revela segredos (`reveal: true`) ou grava alterações (`confirm: true`) após validação explícita.

## Uso rápido / Quick Start
1. Compile o Servidor MCP:
   ```bash
   cd bitwarden-manager/mcp-server
   npm install
   npm run build
   npm test
   ```
2. Configure o MCP na sua IDE usando os modelos de [references/ide-mcp-configs.md](references/ide-mcp-configs.md).
3. Exemplos de pedidos ao agente:
   - *"Liste minhas credenciais com termo 'staging' no Bitwarden sem exibir senhas."*
   - *"Cadastre um novo login 'API Pagamentos' no Bitwarden com senha forte gerada."*
   - *"Configure o Bitwarden Secrets Manager no GitHub Actions para injetar DATABASE_URL."*

## Instalação / Installation

Substitua `bitwarden-manager` se necessário. Pasta do agente: `.agents/skills` (projeto) ou a pasta global do agente.

### Linux
- **Manual:** copie a pasta `bitwarden-manager/` para `<projeto>/.agents/skills/` ou `~/.gemini/config/skills/`.
- **Terminal:**
```bash
git clone <URL-DO-REPOSITORIO> && cd <repo>
mkdir -p ~/.gemini/config/skills && cp -r bitwarden-manager ~/.gemini/config/skills/
cd ~/.gemini/config/skills/bitwarden-manager/mcp-server && npm install && npm run build
```

### macOS
- **Manual:** no Finder, copie `bitwarden-manager` para `~/.gemini/config/skills/` (Cmd+Shift+. mostra pastas ocultas).
- **Terminal:**
```bash
mkdir -p ~/.gemini/config/skills && cp -R bitwarden-manager ~/.gemini/config/skills/
cd ~/.gemini/config/skills/bitwarden-manager/mcp-server && npm install && npm run build
```

### Windows
- **Manual:** copie a pasta `bitwarden-manager` para `%USERPROFILE%\.gemini\config\skills\` (ou `<projeto>\.agents\skills\`).
- **PowerShell:**
```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.gemini\config\skills" | Out-Null
Copy-Item -Recurse -Force .\bitwarden-manager "$env:USERPROFILE\.gemini\config\skills\"
Set-Location "$env:USERPROFILE\.gemini\config\skills\bitwarden-manager\mcp-server"
npm install; npm run build
```

Reinicie o agente e confirme que a skill `bitwarden-manager` aparece na lista.
