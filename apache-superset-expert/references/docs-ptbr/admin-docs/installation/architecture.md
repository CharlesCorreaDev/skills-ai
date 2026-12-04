<a id="architecture"></a>

# Arquitetura

Esta página dá a novos administradores uma visão dos componentes do Superset.

<a id="components"></a>

## Componentes

Uma instalação do Superset é formada por estes componentes:

1. A aplicação Superset em si
2. Um banco de metadados
3. Uma camada de cache (opcional, mas necessária para alguns recursos)
4. Um worker e um beat (opcionais, mas necessários para alguns recursos)

<a id="optional-components-and-associated-features"></a>

### Componentes opcionais e recursos associados

Os componentes opcionais acima são necessários para habilitar estes recursos:

- [Alertas e Relatórios](../configuration/alerts-reports.md)
- [Cache](../configuration/cache.md)
- [Consultas assíncronas](../configuration/async-queries-celery.md)
- [Thumbnails de dashboards](../configuration/cache.md#caching-thumbnails)

Se você instala com Kubernetes ou Docker Compose, todos esses componentes são criados.

Já a instalação pelo PyPI cria só a aplicação. Quem instala pelo PyPI precisa configurar por conta própria a camada de cache, o worker e o beat se quiser habilitar os recursos acima. A configuração desses componentes em uma instalação PyPI não é coberta por esta documentação atualmente.

A seguir, mais detalhes sobre cada componente.

<a id="the-superset-application"></a>

### A aplicação Superset

É a aplicação principal. O Superset funciona assim:

- Um usuário acessa um gráfico ou dashboard
- Isso dispara uma consulta SQL ao data warehouse que contém o dataset subjacente
- Os dados resultantes são exibidos em uma visualização
- A aplicação Superset é composta pela aplicação backend em Python (Flask) (servidor), pela camada de API, pelo frontend em React, gerado via Webpack, e pelos arquivos estáticos necessários para a aplicação funcionar

<a id="metadata-database"></a>

### Banco de metadados

É onde ficam as definições de gráficos e dashboards, as informações de usuários, os logs etc. O Superset é testado com PostgreSQL e MySQL como banco de metadados (não confundir com uma fonte de dados como o seu data warehouse, que pode ser uma variedade muito maior de opções, como Snowflake, Redshift etc.).

Alguns métodos de instalação, como o Início rápido e o PyPI, vêm configurados por padrão para usar um banco SQLite em disco. E, em uma instalação com Docker Compose, os dados ficam em um volume de um contêiner PostgreSQL. Nenhum desses casos é recomendado para instâncias de produção.

Para produção, recomenda-se um banco independente, gerenciado e bem configurado. Seja qual for o banco, planeje backups regulares.

<a id="caching-layer"></a>

### Camada de cache

A camada de cache tem duas funções principais:

- Guardar os resultados das consultas ao data warehouse, de modo que, quando um gráfico é carregado duas vezes, a segunda leitura vem do cache, deixando a aplicação mais rápida e reduzindo a carga no data warehouse.
- Atuar como message broker do worker, habilitando os recursos de Alertas e Relatórios, consultas assíncronas e cache de thumbnails.

A maioria usa Redis como cache, mas o Superset suporta outras opções. Veja a [documentação de cache](../configuration/cache.md) para mais detalhes.

<a id="worker-and-beat"></a>

### Worker e beat

São um ou mais workers que executam tarefas como rodar consultas assíncronas ou tirar snapshots de relatórios e enviar e-mails, e um "beat" que atua como agendador e diz aos workers quando executar suas tarefas. A maioria das instalações usa o Celery para esses componentes.

<a id="other-components"></a>

## Outros componentes

Outros componentes podem ser incorporados ao Superset. O melhor lugar para conhecer configurações adicionais é a [página de Configuração](../configuration/configuring-superset.md). Por exemplo, você pode montar um balanceador de carga ou proxy reverso para ter HTTPS na frente da aplicação Superset, ou especificar uma URL do Mapbox para habilitar gráficos geoespaciais etc.

O Superset nem inicia sem certas configurações definidas, então é essencial revisar aquela página.
