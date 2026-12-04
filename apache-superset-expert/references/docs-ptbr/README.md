# Apache Superset — Documentação em português (pt-BR)

Tradução para o português do Brasil da documentação oficial do Apache Superset — **para desenvolvedores** (<https://superset.apache.org/developer-docs/>) e **para usuários** (<https://superset.apache.org/user-docs/intro/>) —, mais um **guia de integrações** (API REST e MCP em PHP, Python, Rust, Go e Node.js, e conexão com o n8n). A tradução foi feita a partir do código-fonte da documentação no repositório [`apache/superset`](https://github.com/apache/superset/tree/master/docs/developer_docs) (pastas `docs/developer_docs` e `docs/docs`, branch `master`, dezembro de 2026), com acréscimos práticos nas seções de API e integrações.

> **Sobre esta tradução**
> - Blocos de código, nomes de APIs, campos, comandos e mensagens literais da interface foram mantidos como no original (são literais que você digita ou vê na tela).
> - Componentes interativos do site oficial (playgrounds, galerias, Swagger) foram convertidos em tabelas e exemplos de código; cada página traz o link para a versão interativa.
> - A referência da API foi gerada a partir da especificação OpenAPI oficial e tem os resumos traduzidos.
> - Os links de âncora originais (em inglês) continuam funcionando: cada título traduzido mantém a âncora original.

---

## Comece por aqui

| Quero… | Caminho |
|---|---|
| **Integrar um sistema com o Superset via API** | [API REST](api/README.md) → [Autenticação](api/autenticacao.md) → exemplos em [Python](api/exemplos/python.md) · [PHP](api/exemplos/php.md) · [Node.js](api/exemplos/nodejs.md) · [Go](api/exemplos/go.md) · [Rust](api/exemplos/rust.md) |
| **Usar o MCP do Superset (IA) por código** | [MCP server](user-docs/integracoes/mcp.md) — clientes em Python · Node.js · PHP · Go · Rust |
| **Automatizar com n8n** | [n8n + API REST](user-docs/integracoes/n8n-api.md) · [n8n + MCP (AI Agent)](user-docs/integracoes/n8n-mcp.md) — workflows prontos para importar |
| **Aprender a usar o Superset** | [Introdução](user-docs/README.md) → [Início rápido](user-docs/quickstart.md) → [Primeiro dashboard](user-docs/using-superset/creating-your-first-dashboard.md) |
| **Contribuir com código** | [Configurar o ambiente](contributing/development-setup.md) → [boa primeira issue](https://github.com/apache/superset/labels/good%20first%20issue) → [Enviar o primeiro PR](contributing/submitting-pr.md) |
| **Construir uma extensão** | [Início rápido](extensions/quick-start.md) → [Desenvolvimento](extensions/development.md) → [Arquitetura](extensions/architecture.md) |
| **Reportar um bug** | [Pesquisar issues](https://github.com/apache/superset/issues) → [Reportar](contributing/issue-reporting.md) → [Enviar correção](contributing/submitting-pr.md) |
| **Pedir ajuda** | [FAQ](user-docs/faq.md) · [Slack](https://apache-superset.slack.com) · [Discussions](https://github.com/apache/superset/discussions) |

---

## Índice completo

### 0. Documentação do usuário ([user-docs/](user-docs/README.md))

- [Introdução ao Superset](user-docs/README.md) — visão geral, recursos e bancos suportados
- [Início rápido](user-docs/quickstart.md) · [FAQ](user-docs/faq.md)
- **Usando o Superset**
  - [Criando seu primeiro dashboard](user-docs/using-superset/creating-your-first-dashboard.md)
  - [Explorando dados](user-docs/using-superset/exploring-data.md)
  - [Templates SQL (Jinja)](user-docs/using-superset/sql-templating.md)
  - [Formatação de números](user-docs/using-superset/number-formatting.md)
  - [Gráfico Handlebars](user-docs/using-superset/handlebars-chart.md) · [Table V2: modo Tree](user-docs/using-superset/table-v2-tree-mode.md)
  - [Exportando dados de dashboards para o Excel](user-docs/using-superset/exporting-dashboard-data.md)
  - [Incorporando (embedding) o Superset](user-docs/using-superset/embedding.md)
  - [Usando IA com o Superset (MCP)](user-docs/using-superset/using-ai-with-superset.md)
  - [Histórico de versões](user-docs/using-superset/version-history.md) · [Arquivados recentemente](user-docs/using-superset/recently-archived.md)
  - [Conexões com camadas semânticas](user-docs/using-superset/semantic-layer-connections.md) · [Versões de seleção de membros semânticos](user-docs/using-superset/semantic-member-selections.md)
  - [Experiência em dispositivos móveis](user-docs/using-superset/mobile-experience.md)
  - [Referência de códigos de erro](user-docs/using-superset/issue-codes.md)
- **Segurança:** [Controles granulares de exportação](user-docs/security/granular-export-controls.md)
- **Bancos de dados:** as 60 páginas por banco (drivers, strings de conexão) apontam para o site oficial — veja a lista em [user-docs/README.md](user-docs/README.md)

### 0.1 Integrações ([user-docs/integracoes/](user-docs/integracoes/README.md))

- [Visão geral: API REST × MCP, credenciais](user-docs/integracoes/README.md)
- [API REST em PHP, Python, Rust, Go e Node.js](user-docs/integracoes/api-rest.md) — o mesmo caso de uso nas cinco linguagens
- [n8n + API REST](user-docs/integracoes/n8n-api.md) — dados de gráfico agendados, SQL Lab com API key, webhook de guest token
- [MCP server em PHP, Python, Rust, Go e Node.js](user-docs/integracoes/mcp.md) — protocolo, autenticação, ferramentas e clientes testados
- [n8n + MCP](user-docs/integracoes/n8n-mcp.md) — AI Agent com MCP Client Tool e chamada direta via HTTP Request

### 0.2 Administração ([admin-docs/](admin-docs/README.md))

**Instalação:** [Arquitetura](admin-docs/installation/architecture.md) · [Métodos de instalação](admin-docs/installation/installation-methods.md) · [Docker Compose](admin-docs/installation/docker-compose.md) · [Builds Docker](admin-docs/installation/docker-builds.md) · [Kubernetes](admin-docs/installation/kubernetes.md) · [PyPI](admin-docs/installation/pypi.md) · [Atualizando](admin-docs/installation/upgrading-superset.md)

**Configuração:** [Configurando o Superset](admin-docs/configuration/configuring-superset.md) · [Feature flags](admin-docs/configuration/feature-flags.md) · [Alertas e relatórios](admin-docs/configuration/alerts-reports.md) · [MCP server](admin-docs/configuration/mcp-server.md) · [Cache](admin-docs/configuration/cache.md) · [Consultas assíncronas (Celery)](admin-docs/configuration/async-queries-celery.md) · [Templates SQL](admin-docs/configuration/sql-templating.md) · [Temas](admin-docs/configuration/theming.md) · [Rede e segurança](admin-docs/configuration/networking-settings.md) · [Desempenho de dashboards](admin-docs/configuration/dashboard-performance.md) · [Logs](admin-docs/configuration/event-logging.md) · [Fusos horários](admin-docs/configuration/timezones.md) · [AWS IAM](admin-docs/configuration/aws-iam.md) · [Google Sheets](admin-docs/configuration/google-sheets.md) · [Importar/exportar](admin-docs/configuration/importing-exporting-datasources.md) · [Tiles de mapa](admin-docs/configuration/map-tiles.md) · [Country Map](admin-docs/configuration/country-map-tools.md) · [Filtros de partição](admin-docs/configuration/partition-filter-mapping.md) · [Tradução de metadados](admin-docs/configuration/asset-metadata-translation.md)

**Segurança:** [Segurança (papéis, RLS, API keys)](admin-docs/security/security.md) · [Protegendo o Superset](admin-docs/security/securing_superset.md) · [OAuth/Keycloak](admin-docs/security/oauth.md) · [CVEs](admin-docs/security/cves.md) · [Vulnerabilidades em dependências](admin-docs/security/dependency-vulnerability-remediation.md)

### 1. API REST ([api/](api/README.md))

- [Visão geral da API](api/README.md) — autenticação rápida, segredos de banco, editores/visualizadores, box plot, OAuth2
- [Autenticação](api/autenticacao.md) — JWT, refresh, CSRF, API keys, guest token
- [Parâmetro `q`: Rison, filtros e paginação](api/rison-filtros-paginacao.md)
- [Receitas](api/receitas.md) — dados de gráfico, SQL Lab, datasets, exportar/importar, embedding, RLS, cache, auditoria
- [Referência completa (365 operações)](api/referencia/README.md) · [Schemas](api/referencia/schemas.md)
- **Exemplos de conexão:** [Python](api/exemplos/python.md) · [PHP](api/exemplos/php.md) · [Node.js](api/exemplos/nodejs.md) · [Go](api/exemplos/go.md) · [Rust](api/exemplos/rust.md) — código executável em [api/exemplos/codigo/](api/exemplos/codigo/)

### 2. Contribuindo ([contributing/](contributing/overview.md))

- [Visão geral](contributing/overview.md)
- [Configurando o ambiente de desenvolvimento](contributing/development-setup.md)
- [Diretriz para PRs assistidos por IA](contributing/ai-pr-guideline.md)
- [Enviando pull requests](contributing/submitting-pr.md)
- [Diretrizes de contribuição](contributing/guidelines.md)
- [Processo de code review](contributing/code-review.md)
- [Reportando issues](contributing/issue-reporting.md)
- [Guias práticos (how-tos)](contributing/howtos.md)
- [Guia de tradução](contributing/translation-guide.md)
- [Processo de release](contributing/release-process.md)
- [Recursos](contributing/resources.md)
- [Migração do pkg_resources](contributing/pkg-resources-migration.md)

### 3. Diretrizes ([guidelines/](guidelines/design-guidelines.md))

- [Diretrizes de design](guidelines/design-guidelines.md)
- [Estilo de frontend](guidelines/frontend-style-guidelines.md)
  - [Estilo e boas práticas de componentes](guidelines/frontend/component-style-guidelines.md)
  - [Estilização com Emotion](guidelines/frontend/emotion-styling-guidelines.md)
  - [Busca e filtros em telas de listagem](guidelines/frontend/list-view-search-and-filters.md)
- [Estilo de backend](guidelines/backend-style-guidelines.md)
  - [DAOs](guidelines/backend/dao-style-guidelines.md)

### 4. Extensões ([extensions/](extensions/overview.md))

- [Visão geral](extensions/overview.md) · [Início rápido](extensions/quick-start.md) · [Arquitetura](extensions/architecture.md) · [Dependências](extensions/dependencies.md)
- [Tipos de contribuição](extensions/contribution-types.md)
- Pontos de extensão: [SQL Lab](extensions/extension-points/sqllab.md) · [Editores](extensions/extension-points/editors.md) · [Chat](extensions/extension-points/chat.md) · [Camadas semânticas](extensions/extension-points/semantic-layers.md) · [Histórico de versões](extensions/extension-points/version-history.md)
- Provedores semânticos: [Transporte HTTP](extensions/semantic-provider-transport.md) · [Prontidão e falhas](extensions/semantic-provider-boundary.md)
- [Desenvolvimento](extensions/development.md) · [Deploy](extensions/deployment.md) · [Integração MCP](extensions/mcp.md) · [Segurança](extensions/security.md)
- [Armazenamento](extensions/storage.md) · [Tarefas (Global Task Framework)](extensions/tasks.md) · [Extensões da comunidade](extensions/registry.md)
- [Componentes para extensões](extensions/components/README.md)

### 5. Camadas semânticas — documentos complementares

- [Salvar configuração e recarregar metadados (cache)](semantic-layer-cache-clear.md)
- [Testando provedores semânticos](semantic-layer-provider-testing.md)
- [Erros de consulta de provedores](semantic-query-errors.md)
- [Completude de resultados](semantic-result-completeness.md)

### 6. Testes ([testing/](testing/overview.md))

- [Visão geral](testing/overview.md) · [Diretrizes de testes](testing/testing-guidelines.md)
- [Frontend](testing/frontend-testing.md) · [Backend](testing/backend-testing.md) · [E2E (Playwright)](testing/e2e-testing.md) · [Storybook](testing/storybook.md) · [CI/CD](testing/ci-cd.md)

### 7. Componentes de UI ([components/](components/README.md))

- [Visão geral e Design System](components/README.md)
- [Componentes centrais (46)](components/ui/README.md)
- [Componentes de layout (7)](components/design-system/README.md)

---

## Recursos para desenvolvimento

### Pré-requisitos

- **Python**: 3.11 ou 3.12
- **Node.js**: 18.x ou 20.x (o frontend atual usa a versão do `superset-frontend/.nvmrc`, hoje Node 24)
- **npm**: 9.x ou 10.x
- **Git**: conhecimento básico
- **React/TypeScript**: para desenvolvimento de frontend
- **Flask/SQLAlchemy**: para desenvolvimento de backend

### Principais tecnologias

- **Frontend**: React, TypeScript, Ant Design, Redux
- **Backend**: Flask, SQLAlchemy, Celery, Redis
- **Ferramentas de build**: Webpack, Babel, npm/yarn
- **Testes**: Jest, Pytest, Playwright
- **CI/CD**: GitHub Actions, pre-commit

## Comunidade

### Obtenha ajuda

- **[Slack](https://apache-superset.slack.com)** — participe de #development, #troubleshooting ou #beginners
- **[GitHub Discussions](https://github.com/apache/superset/discussions)** — faça perguntas e compartilhe ideias
- **[Listas de e-mail](https://lists.apache.org/list.html?dev@superset.apache.org)** — discussões de desenvolvimento

### Contribua

- **[Good First Issues](https://github.com/apache/superset/labels/good%20first%20issue)** — comece por aqui!
- **[Help Wanted](https://github.com/apache/superset/issues?q=is%3Aissue+is%3Aopen+label%3A%22help+wanted%22)** — issues que precisam de ajuda
- **[Roadmap](https://github.com/orgs/apache/projects/180)** — veja o que está planejado

## Recursos adicionais

- **[Documentação do usuário](https://superset.apache.org/docs/intro)** — usando o Superset
- **[Guia de configuração](admin-docs/configuration/configuring-superset.md)** — instalação e configuração
- **[CLAUDE.md](https://github.com/apache/superset/blob/master/CLAUDE.md)** — guia de desenvolvimento com LLMs
- **[UPDATING.md](https://github.com/apache/superset/blob/master/UPDATING.md)** — registro de mudanças incompatíveis

---

Bem-vindo(a) à comunidade Apache Superset! Estamos animados com a sua contribuição.

<sub>Conteúdo original © The Apache Software Foundation, licenciado sob a [Apache License 2.0](http://www.apache.org/licenses/LICENSE-2.0). Esta tradução segue a mesma licença.</sub>
