# Publicação Open-Source de Servidores MCP & Companion Skills (`skills.sh` / npm / PyPI / Registries)

> **Autor:** Charles Corrêa · **Versão:** `0.7.0-beta`  
> **Fontes Oficiais:** [Vercel — Agent Skills Guide](https://vercel.com/kb/guide/agent-skills-creating-installing-and-sharing-reusable-agent-context) · [Model Context Protocol](https://modelcontextprotocol.io/) · [skills.sh](https://skills.sh/)

---

## 1. Como Publicar um Servidor MCP Open-Source + Companion Skill

Para que qualquer desenvolvedor ou agente de IA consiga instalar e usar seu servidor MCP com 1 comando:

### A. Empacotamento Zero-Friction do Servidor MCP
1. **Node.js / TypeScript (`npx`):**
   - Configure `"bin": { "meu-mcp": "./dist/index.js" }` com shebang `#!/usr/bin/env node` e publique no **npm** (`npm publish --access public`).
   - Instalação pelo usuário: `npx -y @org/meu-mcp`.
2. **Python (`uvx` / `pip`):**
   - Defina `[project.scripts]` no `pyproject.toml` e publique no **PyPI** (`uv build && uv publish`).
   - Instalação pelo usuário: `uvx meu-mcp`.
3. **Go / Rust / PHP / Docker:**
   - Publique binários multiplataforma no **GitHub Releases** ou imagem leve no **GHCR / Docker Hub** (`ghcr.io/org/meu-mcp:latest`).

### B. Inclua uma Companion `SKILL.md` no Mesmo Repositório
Seguindo o guia oficial da Vercel ([Agent Skills](https://vercel.com/kb/guide/agent-skills-creating-installing-and-sharing-reusable-agent-context)):
- Adicione uma pasta `<nome-da-skill>/SKILL.md` no repositório público explicando **quando o agente deve acionar o MCP**, ferramentas disponíveis, variáveis de ambiente necessárias (sem segredos hardcoded!) e configuração JSON para **Antigravity**, **Claude Desktop** e **Cursor**.
- Assim, qualquer usuário instala a skill (e os agentes aprendem a configurar seu MCP) via:
  ```bash
  npx skills add <owner>/<repo>
  ```
- A execução de `npx skills add <owner>/<repo>` também indexa a skill automaticamente no diretório **[skills.sh](https://skills.sh/)**.

### C. Diretórios Públicos para Divulgar o MCP
- **Official MCP Registry:** `registry.modelcontextprotocol.io` (`server.json`)
- **Diretórios da Comunidade:** `skills.sh` (companion skill), `mcpmarket.com`, `mcpservers.org`, `smithery.ai` e Awesome MCP Lists no GitHub.

---

## 2. Checklist de Segurança Antes de Publicar Open-Source

- [ ] **Zero segredos ou tokens** no código, `README.md`, `SKILL.md` ou histórico Git (use `.env.example` e variáveis de ambiente).
- [ ] **Sanitização contra Prompt Injection:** conteúdo retornado de APIs/web passa pelo `security/prompt_shield.py` e respeita schemas JSON estritos.
- [ ] **Auditoria SAST & Smoke Test:** handshake JSON-RPC `initialize` + `tools/list` validado em `stdio`/`Streamable HTTP`.
- [ ] **Licença explícita** (`MIT` ou `Apache-2.0`) e **SemVer 2.0.0** (`VERSION` + `CHANGELOG.md` + GitHub Release).
