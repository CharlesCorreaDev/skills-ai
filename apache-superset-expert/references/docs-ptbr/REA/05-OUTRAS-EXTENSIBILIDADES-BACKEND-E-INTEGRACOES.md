# 05 — Outras Extensibilidades de Backend, Segurança e Integrações

Além de **Temas**, **Chart Plugins** e **Extensões Full-Stack**, a engenharia reversa do repositório revela mais 7 frentes oficiais que o Apache Superset permite desenvolver e estender:

---

## 1. Conectores de Banco de Dados (`superset/db_engine_specs/`)
- O Superset inclui **77 especificações de engines** (`BaseEngineSpec` em `superset/db_engine_specs/base.py`).
- Para suportar um banco SQL proprietário ou customizar comportamento de um dialeto existente (formatação de datas, funções de tempo, tratamento de erros, cancelamento de queries, SSO/impersonation), basta criar uma subclasse de `BaseEngineSpec` e registrá-la via entry point Python (`superset.db_engine_specs`) ou módulo no `PYTHONPATH`.

## 2. Segurança Customizada, OAuth/SSO, RBAC e RLS (`superset/security/` e `superset/row_level_security/`)
- **`CUSTOM_SECURITY_MANAGER`**: Em `superset_config.py`, você pode fornecer uma subclasse de `SupersetSecurityManager` para:
  - Integrar provedores OAuth2, OIDC, SAML ou LDAP customizados;
  - Mapear grupos/claims do IdP diretamente para Roles do Superset;
  - Implementar regras dinâmicas de acesso a datasets, dashboards e queries.
- **Row-Level Security (RLS):** Filtros SQL dinâmicos por papel/usuário combináveis com macros Jinja.

## 3. Macros Jinja Customizadas e Validadores SQL
- **`JINJA_CONTEXT_ADDONS`** (em `superset_config.py`): Permite expor funções Python arbitrárias dentro de queries SQL no SQL Lab, Virtual Datasets e filtros RLS (ex.: `{{ minha_funcao(current_username()) }}`).
- **SQL Validators (`superset/sql_validators/`):** Permite criar validadores customizados de sintaxe/governança executados antes da execução no SQL Lab.

## 4. Serviço MCP Nativo (`superset/mcp_service/` e `superset_core.mcp`)
- O Superset já possui um **servidor Model Context Protocol (MCP)** embutido para integração direta com agentes de IA.
- Via `superset_core.mcp.decorators`, extensões podem registrar novas **MCP Tools** respeitando o contexto de segurança e permissões do usuário autenticado.

## 5. Camadas Semânticas (`superset/semantic_layers/` e `superset_core.semantic_layers`)
- Arquitetura plugável para conectar motores semânticos externos (como Cube, dbt Semantic Layer, MetricFlow ou motores próprios), expondo métricas e dimensões governadas diretamente no fluxo de exploração.

## 6. Embedded SDK (`superset-embedded-sdk/` e `superset/embedded/`)
- Permite embutir dashboards interativos do Superset em qualquer aplicação web externa (React, Vue, Angular, PHP, etc.) usando `@superset-ui/embedded-sdk`.
- A autenticação ocorre via **Guest Tokens** (JWT curtos emitidos pelo backend da aplicação host via `POST /api/v1/security/guest_token/`), com suporte a filtros RLS injetados por sessão de cliente e comunicação bidirecional via `superset-ui-switchboard`.

## 7. Tipos de Dados Avançados, UI Overrides e Feature Flags
- **Advanced Data Types (`superset/advanced_data_type/`):** Permite registrar tipos customizados (ex.: CIDR, moeda, identificadores corporativos) com parsers e formatadores próprios.
- **UI Overrides (`superset-frontend/packages/superset-ui-core/src/ui-overrides/`):** `ExtensionsRegistry` clássico que permite substituir componentes pontuais da UI (ex.: cabeçalho, menus, barras de ferramentas) sem fork do código principal.
- **REST API v1 (`/api/v1/*` + OpenAPI em `superset/openapi/`):** Praticamente todas as entidades (Dashboards, Charts, Datasets, Databases, Themes, Security, Cache) possuem endpoints REST documentados para automação e CI/CD (GitOps de BI).
