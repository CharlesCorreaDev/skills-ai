# Engenharia Reversa Profissional (REA) — Apache Superset

> **Alvo Analisado:** [`apache/superset`](https://github.com/apache/superset) (branch `master`)  
> **Metodologia:** Reverse Engineering Pro (`reverse-engineering-pro`)  
> **Objetivo:** Estudar como o Apache Superset funciona internamente para desenvolver **Temas**, **Plugins de Visualização**, **Extensões Full-Stack** e **outras customizações** suportadas oficialmente.

---

## Resumo Executivo: O que o Apache Superset permite desenvolver?

| Frente de Desenvolvimento | Suporte Oficial | Mecanismo Principal no Código-Fonte | Guia |
| :--- | :---: | :--- | :--- |
| **Temas (Design Tokens, Dark/Light, Fontes, Branding)** | Sim | Ant Design v5 `ThemeConfig` + `SupersetSpecificTokens` + `superset/themes/` + `ThemeController.ts` | [02-DESENVOLVIMENTO-DE-TEMAS.md](./02-DESENVOLVIMENTO-DE-TEMAS.md) |
| **Plugins de Visualização (Chart Plugins)** | Sim | `ChartPlugin` (`@superset-ui/core`) + `MainPreset.ts` + `generator-superset` | [03-DESENVOLVIMENTO-DE-PLUGINS-DE-VISUALIZACAO.md](./03-DESENVOLVIMENTO-DE-PLUGINS-DE-VISUALIZACAO.md) |
| **Extensões Full-Stack (UI + Backend + `.supx`)** | Sim (Novo) | `superset-extensions-cli` + `@apache-superset/core` + `superset-core` + Module Federation | [04-SISTEMA-DE-EXTENSOES-FULLSTACK.md](./04-SISTEMA-DE-EXTENSOES-FULLSTACK.md) |
| **Conectores de Banco (DB Engine Specs)** | Sim | Subclasses de `BaseEngineSpec` em `superset/db_engine_specs/` (77 specs) | [05-OUTRAS-EXTENSIBILIDADES-BACKEND-E-INTEGRACOES.md](./05-OUTRAS-EXTENSIBILIDADES-BACKEND-E-INTEGRACOES.md) |
| **Segurança, OAuth/SSO, RBAC e RLS** | Sim | `SupersetSecurityManager` (`superset/security/`) + `CUSTOM_SECURITY_MANAGER` | [05-OUTRAS-EXTENSIBILIDADES-BACKEND-E-INTEGRACOES.md](./05-OUTRAS-EXTENSIBILIDADES-BACKEND-E-INTEGRACOES.md) |
| **Macros Jinja e Validadores SQL** | Sim | `JINJA_CONTEXT_ADDONS` + `superset/sql_validators/` | [05-OUTRAS-EXTENSIBILIDADES-BACKEND-E-INTEGRACOES.md](./05-OUTRAS-EXTENSIBILIDADES-BACKEND-E-INTEGRACOES.md) |
| **Ferramentas MCP (AI / Model Context Protocol)** | Sim | `superset/mcp_service/` + `superset_core.mcp.decorators` | [05-OUTRAS-EXTENSIBILIDADES-BACKEND-E-INTEGRACOES.md](./05-OUTRAS-EXTENSIBILIDADES-BACKEND-E-INTEGRACOES.md) |
| **Camadas Semânticas (Semantic Layers)** | Sim | `superset/semantic_layers/` + `superset_core.semantic_layers` | [05-OUTRAS-EXTENSIBILIDADES-BACKEND-E-INTEGRACOES.md](./05-OUTRAS-EXTENSIBILIDADES-BACKEND-E-INTEGRACOES.md) |
| **Embedding em Apps Externos** | Sim | `@superset-ui/embedded-sdk` (`superset-embedded-sdk/`) + Guest Tokens | [05-OUTRAS-EXTENSIBILIDADES-BACKEND-E-INTEGRACOES.md](./05-OUTRAS-EXTENSIBILIDADES-BACKEND-E-INTEGRACOES.md) |
| **Tipos de Dados Avançados e UI Overrides** | Sim | `superset/advanced_data_type/` + `superset-ui-core/src/ui-overrides/` | [05-OUTRAS-EXTENSIBILIDADES-BACKEND-E-INTEGRACOES.md](./05-OUTRAS-EXTENSIBILIDADES-BACKEND-E-INTEGRACOES.md) |

---

## Índice dos Documentos

1. [00-DIAGRAMA-REPOSITORIO.md](./00-DIAGRAMA-REPOSITORIO.md) — Dissecação automática do repositório (`generate_repo_diagram.mjs`).
2. [01-ARQUITETURA-GERAL-E-STACK.md](./01-ARQUITETURA-GERAL-E-STACK.md) — Arquitetura do monorepo, stack e pacotes.
3. [02-DESENVOLVIMENTO-DE-TEMAS.md](./02-DESENVOLVIMENTO-DE-TEMAS.md) — Motor de Temas (Ant Design v5, tokens, API, UI Admin e fontes).
4. [03-DESENVOLVIMENTO-DE-PLUGINS-DE-VISUALIZACAO.md](./03-DESENVOLVIMENTO-DE-PLUGINS-DE-VISUALIZACAO.md) — Anatomia de Chart Plugins, pipeline de dados e registro.
5. [04-SISTEMA-DE-EXTENSOES-FULLSTACK.md](./04-SISTEMA-DE-EXTENSOES-FULLSTACK.md) — Novo ecossistema de Extensões Full-Stack (CLI, manifesto, Module Federation e SDK Python).
6. [05-OUTRAS-EXTENSIBILIDADES-BACKEND-E-INTEGRACOES.md](./05-OUTRAS-EXTENSIBILIDADES-BACKEND-E-INTEGRACOES.md) — DB Engine Specs, Segurança, Jinja, MCP, Semantic Layers e Embedded SDK.
