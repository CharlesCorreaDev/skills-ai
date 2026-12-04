<a id="resources"></a>

# Recursos

<a id="high-level-architecture"></a>

## Arquitetura de alto nível

```mermaid
flowchart TD

  %% Top Level
  LB["<b>Load Balancer(s)</b><br/>(optional)"]
  LB -.-> WebServers

  %% Web Servers
  subgraph WebServers ["<b>Web Server(s)</b>"]
    WS1["<b>Frontend</b><br/>(React, AntD, ECharts, AGGrid)"]
    WS2["<b>Backend</b><br/>(Python, Flask, SQLAlchemy, Pandas, ...)"]
  end

  %% Infra
  subgraph InfraServices ["<b>Infra</b>"]
    DB[("<b>Metadata Database</b><br/>(Postgres / MySQL)")]

    subgraph Caching ["<b>Caching Subservices<br/></b>(Redis, memcache, S3, ...)"]
      direction LR
      DummySpace[" "]:::invisible
      QueryCache["<b>Query Results Cache</b><br/>(Accelerated Dashboards)"]
      CsvCache["<b>CSV Exports Cache</b>"]
      ThumbnailCache["<b>Thumbnails Cache</b>"]
      AlertImageCache["<b>Alert/Report Images Cache</b>"]
	  QueryCache -- " " --> CsvCache
	  linkStyle 1 stroke:transparent;
      ThumbnailCache -- " " --> AlertImageCache
	  linkStyle 2 stroke:transparent;
    end

    Broker(("<b>Message Queue</b><br/>(Redis / RabbitMQ / SQS)"))
  end

  AsyncBackend["<b>Async Workers (Celery)</b><br>required for Alerts & Reports, thumbnails, CSV exports, long-running workloads, ..."]

  %% External DBs
  subgraph ExternalDatabases ["<b>Analytics Databases</b>"]
    direction LR
    BigQuery[(BigQuery)]
    Snowflake[(Snowflake)]
    Redshift[(Redshift)]
    Postgres[(Postgres)]
    Postgres[(... any ...)]
  end

  %% Connections
  LB -.-> WebServers
  WebServers --> DB
  WebServers -.-> Caching
  WebServers -.-> Broker
  WebServers -.-> ExternalDatabases

  Broker -.-> AsyncBackend

  AsyncBackend -.-> ExternalDatabases
  AsyncBackend -.-> Caching



  %% Legend styling
  classDef requiredNode stroke-width:2px,stroke:black;
  class Required requiredNode;
  class Optional optionalNode;

  %% Hide real arrow
  linkStyle 0 stroke:transparent;

  %% Styling
  classDef optionalNode stroke-dasharray: 5 5, opacity:0.9;
  class LB optionalNode;
  class Caching optionalNode;
  class AsyncBackend optionalNode;
  class Broker optionalNode;
  class QueryCache optionalNode;
  class CsvCache optionalNode;
  class ThumbnailCache optionalNode;
  class AlertImageCache optionalNode;
  class Celery optionalNode;

  classDef invisible fill:transparent,stroke:transparent;
```

Legenda: linhas tracejadas indicam componentes opcionais. Tradução dos blocos: *Load Balancer(s)* = balanceador(es) de carga (opcional); *Web Server(s)* = servidor(es) web com Frontend (React, AntD, ECharts, AGGrid) e Backend (Python, Flask, SQLAlchemy, Pandas…); *Metadata Database* = banco de metadados (Postgres/MySQL); *Caching Subservices* = subserviços de cache (Redis, memcache, S3…) para resultados de consultas (dashboards acelerados), exportações CSV, miniaturas e imagens de alertas/relatórios; *Message Queue* = fila de mensagens (Redis/RabbitMQ/SQS); *Async Workers (Celery)* = workers assíncronos, necessários para Alertas e Relatórios, miniaturas, exportações CSV e cargas longas; *Analytics Databases* = bancos analíticos (BigQuery, Snowflake, Redshift, Postgres… qualquer um).

<a id="entity-relationship-diagram"></a>

## Diagrama entidade-relacionamento

Para o diagrama entidade-relacionamento interativo completo, visite a [documentação para desenvolvedores](https://superset.apache.org/developer-docs/contributing/resources).

Você também pode [baixar o .svg](https://github.com/apache/superset/tree/master/docs/static/img/erd.svg) diretamente do GitHub.

<a id="additional-resources"></a>

## Recursos adicionais

<a id="official-documentation"></a>

### Documentação oficial

- [Documentação do Apache Superset](https://superset.apache.org/docs/intro)
- [Documentação da API](../api/README.md)
- [Guia de configuração](../admin-docs/configuration/configuring-superset.md)

<a id="community-resources"></a>

### Recursos da comunidade

- [Blog do Apache Superset](https://preset.io/blog/)
- [Canal no YouTube](https://www.youtube.com/channel/UCMuwrvBsg_jjI2gLcm04R0g)
- [Twitter/X](https://twitter.com/ApacheSuperset)

<a id="development-tools"></a>

### Ferramentas de desenvolvimento

- [Repositório no GitHub](https://github.com/apache/superset)
- [Pacote no PyPI](https://pypi.org/project/apache-superset/)
- [Docker Hub](https://hub.docker.com/r/apache/superset)
- [Pacotes npm](https://www.npmjs.com/search?q=%40superset-ui)
