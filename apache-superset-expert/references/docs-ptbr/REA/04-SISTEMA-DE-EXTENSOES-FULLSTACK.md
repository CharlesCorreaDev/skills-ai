# 04 — Engenharia Reversa do Sistema de Extensões Full-Stack

A grande evolução arquitetural recente no `apache/superset` é o **Sistema de Extensões Full-Stack** — inspirado no modelo de extensões do VS Code, combinando **Webpack Module Federation** no frontend com um **SDK Python isolado (`superset-core`)** no backend e empacotamento em arquivos `.supx` via **`superset-extensions-cli`**.

---

## 1. Arquitetura do Ecossistema de Extensões

| Componente | Caminho no Repositório | Responsabilidade |
| :--- | :--- | :--- |
| **CLI de Extensões** | `superset-extensions-cli/` | Scaffolding (`init`), watch mode (`dev`), compilação (`build`) e empacotamento ZIP/Manifesto (`bundle` -> `.supx`). |
| **SDK Backend** | `superset-core/src/superset_core/` | Contratos Python estáveis: `extensions`, `rest_api`, `mcp`, `queries`, `semantic_layers`, `tasks`, `canvas`, `storage`. |
| **SDK Frontend** | `superset-frontend/packages/superset-core/src/` | Contratos TypeScript: `contributions`, `commands`, `menus`, `views`, `editors`, `sqlLab`, `dashboard`, `charts`, `canvas`, `chat`, `navigation`, `storage`, `theme`. |
| **Runtime Backend** | `superset/extensions/` | Descoberta (`discovery.py`), hot-reload local (`local_extensions_watcher.py`), registro de contribuições, permissões e storage (`ephemeral` + `persistent`). |
| **Runtime Frontend** | `superset-frontend/src/extensions/` | `ExtensionsLoader.ts` (carrega `remoteEntry.<hash>.js` via Module Federation), `ExtensionContext.ts`, `ExtensionsStartup.tsx`. |

---

## 2. Estrutura de uma Extensão (Gerada pelo `superset-extensions-cli`)

Os templates em `superset-extensions-cli/src/superset_extensions_cli/templates/` revelam a anatomia padrão:

```text
minha-extensao/
├── extension.json              # Manifesto (publisher, name, displayName, version, license, permissions, contributions)
├── backend/
│   ├── pyproject.toml
│   └── src/<pacote>/
│       └── entrypoint.py       # Registro de rotas REST, MCP tools, tasks, semantic layers
└── frontend/
    ├── package.json
    ├── tsconfig.json
    ├── webpack.config.js       # Configurado com Webpack Module Federation (gera remoteEntry.*.js)
    └── src/
        └── index.tsx           # Função activate(context) que registra views, comandos e menus
```

---

## 3. Pontos de Contribuição na UI (`superset-core/src/contributions/index.ts`)

Extensões podem injetar componentes React, botões, menus e painéis **sem alterar o código-fonte do Superset** nos seguintes pontos oficiais:

- **SQL Lab (`SqlLabLocation`):** `leftSidebar`, `rightSidebar`, `panels`, `editor`, `statusBar`, `results`, `queryHistory`.
- **Dashboard (`DashboardLocation`):** `header`, `headerActions`, `editActions`, `panel`, `sidebar`, `chartActions`, `chartNameCell`.
- **Explore (`ExploreLocation`):** `header`, `panel`.
- **List Views (`ListViewLocation` em `chart`, `dashboard`, `dataset`, `rls`):** `nameCell`, `statusCell`, `actions`, `deleteConfirmation`.
- **Além disso:** Novos **Comandos**, **Menus**, **Editores**, **Views dedicadas**, **Chat** e **Canvas**.

---

## 4. Capacidades do Backend (`superset-core`)

Uma extensão Python pode registrar de forma declarativa:
1. **Endpoints REST customizados** (`superset_core.rest_api.decorators`).
2. **Ferramentas MCP para Agentes de IA** (`superset_core.mcp.decorators`).
3. **Tasks assíncronas** (`superset_core.tasks.decorators`).
4. **Camadas Semânticas** (`superset_core.semantic_layers`).
5. **Storage isolado por extensão** (`ephemeral` via cache/Redis e `persistent` no banco de metadados, configuráveis via `EXTENSIONS_EPHEMERAL_STORAGE` e `EXTENSIONS_PERSISTENT_STORAGE` em `superset_config.py`).

---

## 5. Como Ativar Extensões no Superset (`superset/config.py`)

```python
# Desenvolvimento local com hot-reload (local_extensions_watcher.py):
LOCAL_EXTENSIONS = ["/caminho/para/minha-extensao"]

# Produção (diretório contendo pacotes .supx):
EXTENSIONS_PATH = "/var/lib/superset/extensions"
```
