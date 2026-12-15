# Dexter Architect 🩸🧠⚙️

> *by Charles Corrêa* · **v0.2.0-beta** · [English Version](README.en.md)

## O que é / What is it
Orquestrador e Arquiteto Mestre de Agentes e Subagentes de IA com personalidade metódica estilo **Dexter Morgan** (calmo, objetivo, inteligente, cirúrgico e sem rastros). Integra todas as skills de `https://github.com/CharlesCorreaDev/skills-ai/` e mais de 120 repositórios de referência em engenharia, segurança, design, IaC, memória e economia de tokens.

## O que contém / Contents
- `SKILL.md` — Código de conduta de Dexter, método em 3 tempos (*O Quê / Como / Resolução*), roteador de subagentes e teto de 35% CPU/RAM.
- `agents/` — 7 subagentes especializados (`01-arquiteto-sdd` a `07-memoria-e-higiene`).
- `mcp-server/` — Servidor MCP TypeScript (`stdio`) com Code Mode (`dexter_search_tools`/`describe`/`execute`), memória episódica e cálculo dinâmico de orçamento de hardware.
- `scripts/` — `dexter_memory.py` (sucessos + erros/causa-raiz), `dexter_sync.py` (instalador global obrigatório de `CharlesCorreaDev/skills-ai` + 35 skills companheiras + 6 repositórios de referência em 1 único processo sequencial headless) e `skill_maintenance.py` (auto-update + auto-issue).
- `references/` — Guias bilíngues PT-BR/EN de persona, catálogo completo de skills (incluindo `n8n-io/skills` para automação e workflows n8n) e protocolo de memória/issue.

## Uso rápido / Quick Start
```bash
# 1. Compilar e testar o Servidor MCP
cd dexter-architect/mcp-server
npm install && npm run build && npm test

# 2. Instalar todas as skills de CharlesCorreaDev/skills-ai globalmente (após confirmar)
cd ..
python scripts/dexter_sync.py install-repo --yes

# 3. Consultar orçamento de 35% CPU/RAM e memória episódica
python scripts/dexter_memory.py resource-budget
python scripts/dexter_memory.py stats
```

## Instalação / Installation

Substitua `dexter-architect` se necessário. Pasta do agente: `.agents/skills` (projeto) ou a pasta global do agente.

### Linux
- **Manual:** copie a pasta `dexter-architect/` para `<projeto>/.agents/skills/` ou `~/.gemini/config/skills/`.
- **Terminal:**
```bash
git clone https://github.com/CharlesCorreaDev/skills-ai.git && cd skills-ai
mkdir -p ~/.gemini/config/skills && cp -r dexter-architect ~/.gemini/config/skills/
cd ~/.gemini/config/skills/dexter-architect/mcp-server && npm install && npm run build
```

### macOS
- **Manual:** no Finder, copie `dexter-architect` para `~/.gemini/config/skills/` (Cmd+Shift+. mostra pastas ocultas).
- **Terminal:**
```bash
mkdir -p ~/.gemini/config/skills && cp -R dexter-architect ~/.gemini/config/skills/
cd ~/.gemini/config/skills/dexter-architect/mcp-server && npm install && npm run build
```

### Windows
- **Manual:** copie a pasta `dexter-architect` para `%USERPROFILE%\.gemini\config\skills\` (ou `<projeto>\.agents\skills\`).
- **PowerShell:**
```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.gemini\config\skills" | Out-Null
Copy-Item -Recurse -Force .\dexter-architect "$env:USERPROFILE\.gemini\config\skills\"
Set-Location "$env:USERPROFILE\.gemini\config\skills\dexter-architect\mcp-server"
npm install; npm run build
```

Reinicie o agente e confirme que a skill `dexter-architect` aparece na lista.
