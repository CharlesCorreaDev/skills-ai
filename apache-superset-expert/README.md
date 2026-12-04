# Apache Superset Expert 📊

> Versão `1.1.0-beta` · Ecossistema Skills AI · by Charles Corrêa
> 🇺🇸 English: see [README.en.md](README.en.md)

## O que é
Uma skill que transforma o agente de IA em **especialista em [Apache Superset](https://github.com/apache/superset)** nos três perfis: **usuário**, **administrador** e **desenvolvedor**. Ela traz a documentação oficial traduzida para PT-BR (250 arquivos) e um **roteador de tarefas** que faz o agente abrir só os 1–3 arquivos certos, em vez de carregar tudo.

## Para que serve
| Perfil | Exemplos de tarefas |
|---|---|
| **Desenvolvedor** | Chamar a API REST (JWT, API key, CSRF, filtros Rison), criar temas, plugins de gráfico e extensões full-stack `.supx`, ferramentas MCP, camadas semânticas, contribuir com PRs. |
| **Controle de acesso** | Guia completo de RLS: usuário só vê dashboards/regiões permitidos (ex.: vê Vendas, não Faturamento) combinando papéis de dataset, viewers por grupo e RLS. |
| **Login corporativo** | Manual passo a passo de OAuth/SSO com Google e Microsoft 365 (Entra ID): console, superset_config.py, papéis, erros comuns. |
| **Administrador** | Instalar (Docker, Kubernetes, PyPI), configurar Celery, cache, alertas e relatórios, feature flags, timezone, OAuth/SSO, RBAC, RLS, hardening e CVEs. |
| **Usuário** | Criar dashboards, explorar dados, SQL Lab, embedding, exportações, integrações com n8n e IA. |

## O que ela contém
- **`SKILL.md`**: tabela "se a tarefa é X → abra o arquivo Y", fatos canônicos, fluxo de trabalho e regras de segurança (PT-BR/EN).
- **`references/docs-ptbr/`**: `api/` (autenticação, receitas, referência por recurso, exemplos em Python/Node/Go/PHP/Rust), `admin-docs/`, `user-docs/`, `extensions/`, `contributing/`, `testing/`, `components/`, `REA/` (engenharia reversa da arquitetura).
- **`references/INDEX.md`**: índice de todos os documentos com título.
- **`scripts/superset_client.py`**: cliente da API sem dependências (login JWT/API key, CSRF automático, Rison).
- **`scripts/skill_maintenance.py`**: checagem semanal de versão e abertura de issues de melhoria.
- **`templates/superset_mcp_server.py`**: servidor MCP opcional no modelo code-mode (`search`/`describe`/`execute`).

## Como o agente trabalha
1. Classifica a tarefa e a versão do Superset.
2. Lê o mínimo necessário e **cita o arquivo de origem**.
3. Usa o cliente pronto para chamadas reais à API.
4. Busca nos sites oficiais se faltar detalhe.
5. Pede confirmação antes de ações destrutivas (DELETE, import com overwrite, mudanças em roles/RLS).

## Uso rápido
```powershell
$env:SUPERSET_URL="http://localhost:8088"; $env:SUPERSET_USERNAME="admin"; $env:SUPERSET_PASSWORD="***"
python scripts/superset_client.py GET /api/v1/dashboard/ --rison "(page:0,page_size:5)"
```
Exemplos de pedidos ao agente: *"Gere um guest token para embedar o dashboard 12"*, *"Como configuro Celery para consultas assíncronas?"*, *"Crie uma extensão que adiciona um painel no SQL Lab."*

## Manutenção automática (beta)
- **Semanal:** `python scripts/skill_maintenance.py check` avisa se há versão nova em https://github.com/CharlesCorreaDev/skills-ai/ e só atualiza com a sua autorização.
- **Melhorias:** ao achar falha ou atalho, o agente abre uma issue nesse repositório (sem segredos) pedindo atualização da skill.

## Instalação / Installation

### Linux
- **Manual:** copie a pasta `apache-superset-expert/` para `<projeto>/.agents/skills/` ou `~/.gemini/config/skills/`.
- **Terminal:** `mkdir -p ~/.gemini/config/skills && cp -r apache-superset-expert ~/.gemini/config/skills/`

### macOS
- **Manual:** no Finder, copie `apache-superset-expert` para `~/.gemini/config/skills/` (Cmd+Shift+. mostra pastas ocultas).
- **Terminal:** `mkdir -p ~/.gemini/config/skills && cp -R apache-superset-expert ~/.gemini/config/skills/`

### Windows
- **Manual:** copie a pasta `apache-superset-expert` para `%USERPROFILE%\.gemini\config\skills\` ou `<projeto>\.agents\skills\`.
- **PowerShell:** `New-Item -ItemType Directory -Force "$env:USERPROFILE\.gemini\config\skills" | Out-Null; Copy-Item -Recurse -Force .\apache-superset-expert "$env:USERPROFILE\.gemini\config\skills\"`

Outros agentes (Claude Code, Codex, Cursor, Gemini CLI): troque a pasta destino (ex.: `.claude/skills`). Reinicie o agente após instalar.
