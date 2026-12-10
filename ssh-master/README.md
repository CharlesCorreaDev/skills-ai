# SSH Master 🔐🖥️

> *by Charles Corrêa* · **v0.1.0-beta**

## O que é / What is it
Skill completa e **Servidor MCP em TypeScript** (Code Mode + Gate Pattern) para criar, conectar, administrar, blindar (*hardening*), tunelar e gerenciar servidores via **OpenSSH** e provedores globais (**Oracle Cloud OCI, Hostinger, Cloudflare Zero Trust Tunnel, AWS, GCP, Azure, Alibaba Cloud, DigitalOcean, Hetzner, OVHcloud, Linode, Vultr, Contabo, Scaleway, Magalu Cloud e Bare Metal IPMI/iDRAC/iLO**).

## O que contém / Contents
- `SKILL.md` — Roteador por tarefa, Gate Pattern e fluxo Code Mode.
- `mcp-server/` — Servidor MCP TypeScript (`stdio`) com gestão de `~/.ssh/config`, auditoria de `sshd_config`, geração de chaves Ed25519, `ssh-keyscan`, teste de conexão, execução remota e transferência `scp` com trava `confirm: true`.
- `references/` — Guias OpenSSH, Hardening/Túneis/Troubleshooting, Cloudflare Tunnel/Coolify e Multi-Cloud/VPS/Dedicados.
- `scripts/` — `check_env.ps1`, `check_env.sh`, `requirements.txt` e `ssh-helper.mjs`.

## Uso rápido / Quick Start
```bash
cd ssh-master/mcp-server
npm install
npm run build
npm test
```

## Instalação / Installation

Substitua `ssh-master` se necessário. Pasta do agente: `.agents/skills` (projeto) ou a pasta global do agente.

### Linux
- **Manual:** copie a pasta `ssh-master/` para `<projeto>/.agents/skills/` ou `~/.gemini/config/skills/`.
- **Terminal:**
```bash
git clone <URL-DO-REPOSITORIO> && cd <repo>
mkdir -p ~/.gemini/config/skills && cp -r ssh-master ~/.gemini/config/skills/
cd ~/.gemini/config/skills/ssh-master/mcp-server && npm install && npm run build
```

### macOS
- **Manual:** no Finder, copie `ssh-master` para `~/.gemini/config/skills/` (Cmd+Shift+. mostra pastas ocultas).
- **Terminal:**
```bash
mkdir -p ~/.gemini/config/skills && cp -R ssh-master ~/.gemini/config/skills/
cd ~/.gemini/config/skills/ssh-master/mcp-server && npm install && npm run build
```

### Windows
- **Manual:** copie a pasta `ssh-master` para `%USERPROFILE%\.gemini\config\skills\` (ou `<projeto>\.agents\skills\`).
- **PowerShell:**
```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.gemini\config\skills" | Out-Null
Copy-Item -Recurse -Force .\ssh-master "$env:USERPROFILE\.gemini\config\skills\"
Set-Location "$env:USERPROFILE\.gemini\config\skills\ssh-master\mcp-server"
npm install; npm run build
```

Reinicie o agente e confirme que a skill `ssh-master` aparece na lista.
