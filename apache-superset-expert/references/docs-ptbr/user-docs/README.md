# Superset — Documentação do usuário (pt-BR)

> Tradução de <https://superset.apache.org/user-docs/> (o endereço `/user-docs/intro` redireciona para esta página). Fonte: `docs/docs/` do repositório `apache/superset`, branch `master`.

[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](https://opensource.org/license/apache-2-0)
[![Latest Release on Github](https://img.shields.io/github/v/release/apache/superset?sort=semver)](https://github.com/apache/superset/releases/latest)
[![PyPI version](https://badge.fury.io/py/apache_superset.svg)](https://badge.fury.io/py/apache_superset)
[![Get on Slack](https://img.shields.io/badge/slack-join-orange.svg)](http://bit.ly/join-superset-slack)

<img width="600" src="https://superset.apache.org/img/superset-logo-horiz-apache.svg" alt="Logo do Superset" />

Uma aplicação web moderna de business intelligence, pronta para uso corporativo.

[**Por que o Superset?**](#por-que-o-superset) |
[**Bancos suportados**](#bancos-de-dados-suportados) |
[**Instalação e configuração**](#instalação-e-configuração) |
[**Notas de release**](https://github.com/apache/superset/releases) |
[**Participe**](#participe) |
[**Guia do contribuidor**](#guia-do-contribuidor) |
[**Recursos**](#recursos) |
[**Organizações que usam o Superset**](https://superset.apache.org/inTheWild)

<a id="superset"></a>

## Conteúdo desta seção

| Documento | Assunto |
|---|---|
| [Início rápido](quickstart.md) | Subir o Superset com Docker Compose em minutos |
| [Criando seu primeiro dashboard](using-superset/creating-your-first-dashboard.md) | Conectar banco, criar dataset, gráfico e dashboard |
| [Explorando dados](using-superset/exploring-data.md) | Tutorial completo do Explore e do SQL Lab |
| [Templates SQL (Jinja)](using-superset/sql-templating.md) | Macros e parâmetros em consultas |
| [Incorporação (embedding)](using-superset/embedding.md) | Dashboards dentro de outras aplicações |
| [Exportando dados de dashboards](using-superset/exporting-dashboard-data.md) | CSV, Excel, imagens e PDF |
| [Histórico de versões](using-superset/version-history.md) | Versões e restauração de gráficos/dashboards/datasets |
| [Itens arquivados recentemente](using-superset/recently-archived.md) | Exclusão lógica e recuperação |
| [Usando IA com o Superset](using-superset/using-ai-with-superset.md) | Servidor MCP e assistentes de IA |
| [Gráfico Handlebars](using-superset/handlebars-chart.md) · [Formatação de números](using-superset/number-formatting.md) · [Tabela em modo árvore](using-superset/table-v2-tree-mode.md) | Recursos de visualização |
| [Conexões com camadas semânticas](using-superset/semantic-layer-connections.md) · [Seleção de membros semânticos](using-superset/semantic-member-selections.md) | Camadas semânticas |
| [Experiência em dispositivos móveis](using-superset/mobile-experience.md) | Uso no celular |
| [Códigos de erro](using-superset/issue-codes.md) | Significado dos códigos de issue |
| [Controles granulares de exportação](security/granular-export-controls.md) | Segurança |
| [FAQ](faq.md) | Perguntas frequentes |
| **[Integrações: API e MCP com PHP, Python, Rust, Go, Node.js e n8n](integracoes/README.md)** | Guia prático (acréscimo desta tradução) |

<a id="why-superset"></a>

## Por que o Superset?

O Superset é uma plataforma moderna de exploração e visualização de dados. Para muitas equipes, ele pode substituir ou complementar ferramentas proprietárias de business intelligence. O Superset se integra bem a uma grande variedade de fontes de dados.

O Superset oferece:

- Uma **interface sem código** para construir gráficos rapidamente
- Um **editor SQL** web poderoso para consultas avançadas
- Uma **camada semântica leve** para definir rapidamente dimensões e métricas customizadas
- Suporte nativo a **praticamente qualquer** banco ou engine de dados **SQL**
- Uma grande variedade de **visualizações bonitas** para exibir seus dados, de simples gráficos de barras a visualizações geoespaciais
- Uma **camada de cache** leve e configurável para aliviar a carga nos bancos
- Opções altamente extensíveis de **papéis de segurança e autenticação**
- Uma **API** para customização programática
- Uma **arquitetura cloud-native**, projetada desde o início para escalar

<a id="screenshots--gifs"></a>

## Capturas de tela e GIFs

**Vídeo de apresentação**

[superset-video-1080p.webm](https://github.com/user-attachments/assets/b37388f7-a971-409c-96a7-90c4e31322e6)

**Grande galeria de visualizações**

<kbd><img title="Galeria" src="https://superset.apache.org/img/screenshots/gallery.jpg" /></kbd>

**Crie dashboards bonitos e dinâmicos**

<kbd><img title="Dashboards" src="https://superset.apache.org/img/screenshots/dashboard.jpg" /></kbd>

**Construtor de gráficos sem código**

<kbd><img title="Explore" src="https://superset.apache.org/img/screenshots/explore.jpg" /></kbd>

**Editor SQL poderoso**

<kbd><img title="SQL Lab" src="https://superset.apache.org/img/screenshots/sql_lab.jpg" /></kbd>

<a id="supported-databases"></a>

## Bancos de dados suportados

O Superset consegue consultar dados de qualquer armazenamento ou engine de dados que fale SQL (Presto, Trino, Athena, [e muitos outros](https://superset.apache.org/user-docs/databases/)) e que tenha um driver Python DB-API e um dialeto SQLAlchemy.

Algumas das principais soluções de banco suportadas (cada link leva à página oficial com driver e string de conexão):

[Amazon Athena](https://superset.apache.org/user-docs/databases/supported/amazon-athena) · [Amazon DynamoDB](https://superset.apache.org/user-docs/databases/supported/amazon-dynamodb) · [Amazon Redshift](https://superset.apache.org/user-docs/databases/supported/amazon-redshift) · [Apache Doris](https://superset.apache.org/user-docs/databases/supported/apache-doris) · [Apache Drill](https://superset.apache.org/user-docs/databases/supported/apache-drill) · [Apache Druid](https://superset.apache.org/user-docs/databases/supported/apache-druid) · [Apache Hive](https://superset.apache.org/user-docs/databases/supported/apache-hive) · [Apache Impala](https://superset.apache.org/user-docs/databases/supported/apache-impala) · [Apache Kylin](https://superset.apache.org/user-docs/databases/supported/apache-kylin) · [Apache Pinot](https://superset.apache.org/user-docs/databases/supported/apache-pinot) · [Apache Solr](https://superset.apache.org/user-docs/databases/supported/apache-solr) · [Apache Spark SQL](https://superset.apache.org/user-docs/databases/supported/apache-spark-sql) · [Aurora MySQL (Data API)](https://superset.apache.org/user-docs/databases/supported/aurora-mysql-data-api) · [Aurora PostgreSQL (Data API)](https://superset.apache.org/user-docs/databases/supported/aurora-postgresql-data-api) · [Azure Data Explorer](https://superset.apache.org/user-docs/databases/supported/azure-data-explorer) · [Azure Synapse](https://superset.apache.org/user-docs/databases/supported/azure-synapse) · [ClickHouse](https://superset.apache.org/user-docs/databases/supported/clickhouse) · [Cloudflare D1](https://superset.apache.org/user-docs/databases/supported/cloudflare-d1) · [CockroachDB](https://superset.apache.org/user-docs/databases/supported/cockroachdb) · [Couchbase](https://superset.apache.org/user-docs/databases/supported/couchbase) · [CrateDB](https://superset.apache.org/user-docs/databases/supported/cratedb) · [Databend](https://superset.apache.org/user-docs/databases/supported/databend) · [Databricks](https://superset.apache.org/user-docs/databases/supported/databricks) · [Denodo](https://superset.apache.org/user-docs/databases/supported/denodo) · [Dremio](https://superset.apache.org/user-docs/databases/supported/dremio) · [DuckDB](https://superset.apache.org/user-docs/databases/supported/duckdb) · [Elasticsearch](https://superset.apache.org/user-docs/databases/supported/elasticsearch) · [Exasol](https://superset.apache.org/user-docs/databases/supported/exasol) · [Firebird](https://superset.apache.org/user-docs/databases/supported/firebird) · [Firebolt](https://superset.apache.org/user-docs/databases/supported/firebolt) · [Google BigQuery](https://superset.apache.org/user-docs/databases/supported/google-bigquery) · [Google Sheets](https://superset.apache.org/user-docs/databases/supported/google-sheets) · [Greenplum](https://superset.apache.org/user-docs/databases/supported/greenplum) · [Hologres](https://superset.apache.org/user-docs/databases/supported/hologres) · [IBM Db2](https://superset.apache.org/user-docs/databases/supported/ibm-db2) · [IBM Netezza Performance Server](https://superset.apache.org/user-docs/databases/supported/ibm-netezza-performance-server) · [MariaDB](https://superset.apache.org/user-docs/databases/supported/mariadb) · [Microsoft SQL Server](https://superset.apache.org/user-docs/databases/supported/microsoft-sql-server) · [MonetDB](https://superset.apache.org/user-docs/databases/supported/monetdb) · [MongoDB](https://superset.apache.org/user-docs/databases/supported/mongodb) · [MotherDuck](https://superset.apache.org/user-docs/databases/supported/motherduck) · [OceanBase](https://superset.apache.org/user-docs/databases/supported/oceanbase) · [Oracle](https://superset.apache.org/user-docs/databases/supported/oracle) · [Presto](https://superset.apache.org/user-docs/databases/supported/presto) · [RisingWave](https://superset.apache.org/user-docs/databases/supported/risingwave) · [SAP HANA](https://superset.apache.org/user-docs/databases/supported/sap-hana) · [SAP Sybase](https://superset.apache.org/user-docs/databases/supported/sap-sybase) · [Shillelagh](https://superset.apache.org/user-docs/databases/supported/shillelagh) · [SingleStore](https://superset.apache.org/user-docs/databases/supported/singlestore) · [Snowflake](https://superset.apache.org/user-docs/databases/supported/snowflake) · [SQLite](https://superset.apache.org/user-docs/databases/supported/sqlite) · [StarRocks](https://superset.apache.org/user-docs/databases/supported/starrocks) · [Superset meta database](https://superset.apache.org/user-docs/databases/supported/superset-meta-database) · [TDengine](https://superset.apache.org/user-docs/databases/supported/tdengine) · [Teradata](https://superset.apache.org/user-docs/databases/supported/teradata) · [TimescaleDB](https://superset.apache.org/user-docs/databases/supported/timescaledb) · [Trino](https://superset.apache.org/user-docs/databases/supported/trino) · [Vertica](https://superset.apache.org/user-docs/databases/supported/vertica) · [YDB](https://superset.apache.org/user-docs/databases/supported/ydb) · [YugabyteDB](https://superset.apache.org/user-docs/databases/supported/yugabytedb)

**Uma lista mais completa de bancos suportados**, com instruções de configuração, está [aqui](https://superset.apache.org/user-docs/databases/). As páginas por banco são geradas automaticamente a partir dos engine specs do código do Superset e não foram incluídas nesta tradução.

Quer adicionar suporte ao seu armazenamento ou engine de dados? Leia mais [aqui](faq.md#does-superset-work-with-insert-database-engine-here) sobre os requisitos técnicos.

<a id="installation-and-configuration"></a>

## Instalação e configuração

Experimente o guia de [início rápido](quickstart.md) do Superset ou conheça [as opções de implantação em produção](../admin-docs/installation/installation-methods.md).

<a id="get-involved"></a>

## Participe

- Faça e responda perguntas no [StackOverflow](https://stackoverflow.com/questions/tagged/apache-superset) usando a tag **apache-superset**
- [Entre no Slack da comunidade](http://bit.ly/join-superset-slack)
  e leia as [Diretrizes da comunidade no Slack](https://github.com/apache/superset/blob/master/CODE_OF_CONDUCT.md#slack-community-guidelines)
- [Entre na lista de e-mails dev@superset.apache.org](https://lists.apache.org/list.html?dev@superset.apache.org). Para entrar, basta enviar um e-mail para [dev-subscribe@superset.apache.org](mailto:dev-subscribe@superset.apache.org)
- Se quiser ajudar a resolver issues do GitHub envolvendo os vários drivers de banco que o Superset suporta, considere adicionar seu nome e os bancos a que você tem acesso no [Superset Database Familiarity Rolodex](https://docs.google.com/spreadsheets/d/1U1qxiLvOX0kBTUGME1AHHi6Ywel6ECF8xk_Qy-V9R8c/edit#gid=0)
- Participe das reuniões recorrentes Town Hall e [Operational Model](https://preset.io/blog/the-superset-operational-model-wants-you/) do Superset. As informações estão no [Calendário da comunidade Superset](https://superset.apache.org/community)

<a id="contributor-guide"></a>

## Guia do contribuidor

Tem interesse em contribuir? Veja a
[documentação para desenvolvedores](../README.md)
para encontrar recursos sobre contribuição e um guia detalhado de
como montar um ambiente de desenvolvimento.

<a id="resources"></a>

## Recursos

- [Superset "In the Wild"](https://superset.apache.org/inTheWild) — veja quem usa o Superset e [adicione sua organização](https://github.com/apache/superset/edit/master/RESOURCES/INTHEWILD.yaml) à lista!
- [Feature Flags](../admin-docs/configuration/feature-flags.md) — o status das feature flags do Superset.
- [Papéis padrão](https://github.com/apache/superset/blob/master/RESOURCES/STANDARD_ROLES.md) — como as permissões RBAC se mapeiam nos papéis.
- [Wiki do Superset](https://github.com/apache/superset/wiki) — muitos recursos adicionais da comunidade: boas práticas, conteúdo da comunidade e outras informações.
- [SIPs do Superset](https://github.com/orgs/apache/projects/170) — o status das SIPs (Superset Improvement Proposals), tanto do consenso quanto da implementação.

Entendendo os pontos de vista do Superset

- [The Case for Dataset-Centric Visualization](https://preset.io/blog/dataset-centric-visualization/)
- [Understanding the Superset Semantic Layer](https://preset.io/blog/understanding-superset-semantic-layer/)

- Primeiros passos com o Superset
  - [Superset em 2 minutos com Docker Compose](../admin-docs/installation/docker-compose.md)
  - [Instalando drivers de banco](https://superset.apache.org/user-docs/databases#installing-database-drivers)
  - [Construindo novos conectores de banco](https://preset.io/blog/building-database-connector/)
  - [Crie seu primeiro dashboard](using-superset/creating-your-first-dashboard.md)
  - [Tutorial completo para contribuir com código no Apache Superset](https://preset.io/blog/tutorial-contributing-code-to-apache-superset/)
- [Recursos para dominar o Superset, da Preset](https://preset.io/resources/)

- Implantando o Superset
  - [Imagem Docker oficial](https://hub.docker.com/r/apache/superset)
  - [Kubernetes Operator](https://apache.github.io/superset-kubernetes-operator/)

- Gravações de [eventos da comunidade Superset](https://preset.io/events)
  - [Mixed Time Series Charts](https://preset.io/events/mixed-time-series-visualization-in-superset-workshop/)
  - [How the Bing Team Customized Superset for the Internal Self-Serve Data & Analytics Platform](https://preset.io/events/how-the-bing-team-heavily-customized-superset-for-their-internal-data/)
  - [Live Demo: Visualizing MongoDB and Pinot Data using Trino](https://preset.io/events/2021-04-13-visualizing-mongodb-and-pinot-data-using-trino/)
  - [Introduction to the Superset API](https://preset.io/events/introduction-to-the-superset-api/)
  - [Building a Database Connector for Superset](https://preset.io/events/2021-02-16-building-a-database-connector-for-superset/)

- Visualizações
  - [Criando plugins de visualização](../contributing/howtos.md#creating-visualization-plugins)
  - [Managing and Deploying Custom Viz Plugins](https://medium.com/nmc-techblog/apache-superset-manage-custom-viz-plugins-in-production-9fde1a708e55)
  - [Why Apache Superset is Betting on Apache ECharts](https://preset.io/blog/2021-4-1-why-echarts/)

- [API do Superset](../api/README.md)
