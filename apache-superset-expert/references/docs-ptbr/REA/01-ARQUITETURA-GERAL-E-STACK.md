# 01 — Arquitetura Geral e Stack Tecnológica do Apache Superset

## 1. Mapa do Monorepo

| Diretório | Linguagem / Runtime | Responsabilidade Principal |
| :--- | :--- | :--- |
| `superset/` | Python (Flask + FAB + SQLAlchemy) | Backend principal, API REST v1, modelos de metadados, segurança, cache, Celery, temas, extensões e MCP service. |
| `superset-frontend/` | TypeScript / React / Webpack | SPA principal, pacotes internos (`packages/`) e plugins de gráficos (`plugins/`). |
| `superset-core/` | Python | SDK oficial de contratos do backend para desenvolvimento de **Extensões** (`superset_core`). |
| `superset-extensions-cli/` | Python (Click + Jinja2 + Watchdog) | CLI oficial para criar, desenvolver (`dev`), compilar (`build`) e empacotar (`bundle` `.supx`) extensões. |
| `superset-embedded-sdk/` | TypeScript | SDK client-side (`@superset-ui/embedded-sdk`) para embutir dashboards via iframe com Guest Token. |
| `superset-websocket/` | Node.js / TypeScript | Servidor WebSocket para consultas assíncronas (Global Async Queries) via Redis Streams. |

---

## 2. Diagrama Arquitetural de Alto Nível

```mermaid
flowchart TB
    subgraph Client["Frontend (superset-frontend)"]
        SPA["React SPA + Ant Design v5 + Emotion"]
        ThemeEngine["ThemeController + SupersetThemeProvider"]
        ChartRegistry["Chart Registries (MainPreset + Plugins)"]
        ExtLoader["ExtensionsLoader (Module Federation)"]
        CoreFE["@apache-superset/core"]
    end

    subgraph Backend["Backend (superset/)"]
        Flask["Flask + Flask-AppBuilder (FAB)"]
        RestAPI["REST API v1 (/api/v1/*)"]
        ThemesAPI["superset/themes/"]
        ExtEngine["superset/extensions/"]
        QueryEngine["SQLAlchemy + 77 DB Engine Specs"]
        Security["SupersetSecurityManager (RBAC/OAuth/RLS)"]
        MCP["superset/mcp_service/"]
        CoreBE["superset-core"]
    end

    subgraph Infra["Infraestrutura"]
        MetaDB[("Metadata DB")]
        Cache[("Redis / Cache")]
        Celery["Celery Workers"]
        TargetDB[("Bancos Analíticos")]
    end

    SPA --> ThemeEngine
    SPA --> ChartRegistry
    SPA --> ExtLoader
    ExtLoader --> CoreFE
    SPA --> RestAPI
    RestAPI --> Flask
    Flask --> ThemesAPI
    Flask --> ExtEngine
    ExtEngine --> CoreBE
    Flask --> Security
    Flask --> QueryEngine
    Flask --> MCP
    Flask --> MetaDB
    Flask --> Cache
    Cache --> Celery
    QueryEngine --> TargetDB
```

---

## 3. Pacotes do Frontend (`superset-frontend/packages/`)

1. **`superset-core` (`@apache-superset/core`)**: Núcleo unificado com API pública para extensões e UI — motor de **Temas** (`theme/`), **Contribuições** (`contributions/`), **Comandos**, **Menus**, **Views**, **SQL Lab**, **Dashboard**, **Charts**, **Canvas**, **Chat**, **Storage** e **Traduções (i18n)**.
2. **`superset-ui-core` (`@superset-ui/core`)**: Infraestrutura clássica de visualização (`ChartPlugin`, `ChartMetadata`, `ChartProps`, registros singleton, `query`, `color`, `number-format`, `time-format`, `dynamic-plugins`, `ui-overrides`).
3. **`superset-ui-chart-controls`**: Controles compartilhados do painel lateral do **Explore**.
4. **`superset-ui-switchboard`**: Canal `MessageChannel` bidirecional para o modo **Embedded**.
5. **`generator-superset`**: Gerador Yeoman para scaffolding de Chart Plugins.

---

## 4. Módulos-Chave do Backend (`superset/`)

- `superset/config.py`: Configuração central (~4.000+ linhas) sobrescrita em produção via `superset_config.py` (`SUPERSET_CONFIG_PATH`).
- `superset/themes/`: API REST, schemas e tipos do sistema de temas.
- `superset/extensions/`: Descoberta (`discovery.py`), watcher local (`local_extensions_watcher.py`), contribuições, permissões e storage (`ephemeral` e `persistent`).
- `superset/db_engine_specs/`: 77 conectores e dialetos SQL.
- `superset/security/`: `SupersetSecurityManager`, RBAC e OAuth/SSO.
- `superset/mcp_service/`: Serviço nativo de Model Context Protocol.
- `superset/semantic_layers/`: Integração com camadas semânticas.
