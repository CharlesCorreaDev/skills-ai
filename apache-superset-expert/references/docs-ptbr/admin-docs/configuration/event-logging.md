<a id="logging"></a>

# Logs

<a id="event-logging"></a>

## Log de eventos

Por padrão, o Superset registra eventos de ações especiais no seu banco interno (DBEventLogger). Esses logs podem ser vistos
na interface em **Security > Action Log**. Você pode customizar esses logs à vontade,
implementando sua própria classe de log de eventos.
**Quando uma classe de log customizada está habilitada, o DBEventLogger fica desabilitado e os logs
deixam de ser preenchidos na tela de logs da interface.**
Para ter os dois, a classe de log customizada deve estender a classe nativa DBEventLogger.

Aqui está um exemplo de uma classe simples que escreve JSON na saída padrão:

```python
    def log(self, user_id, action, *args, **kwargs):
        records = kwargs.get('records', list())
        dashboard_id = kwargs.get('dashboard_id')
        slice_id = kwargs.get('slice_id')
        duration_ms = kwargs.get('duration_ms')
        referrer = kwargs.get('referrer')

        for record in records:
            log = dict(
                action=action,
                json=record,
                dashboard_id=dashboard_id,
                slice_id=slice_id,
                duration_ms=duration_ms,
                referrer=referrer,
                user_id=user_id
            )
            print(json.dumps(log))
```

Por fim, atualize sua configuração para passar uma instância do logger que deseja usar:

```
EVENT_LOGGER = JSONStdOutEventLogger()
```

<a id="statsd-logging"></a>

## Log via StatsD

O Superset pode ser configurado para registrar eventos no [StatsD](https://github.com/statsd/statsd)
se você quiser. A maioria dos acessos a endpoints é registrada,
assim como eventos-chave, como início e fim de consultas no SQL Lab.

O Superset também pode coletar [métricas](https://gunicorn.org/instrumentation/) do gunicorn.
Para habilitá-las, defina as seguintes variáveis de ambiente:

```bash
SERVER_STATSD_HOST=localhost
SERVER_STATSD_PORT=8125
SERVER_STATSD_PREFIX=superset
```

Para configurar o log via StatsD no Superset, basta configurar o logger no seu `superset_config.py`.

```python
import os
from superset.stats_logger import StatsdStatsLogger

try:
    STATSD_PORT = int(os.environ.get("SERVER_STATSD_PORT", "8125"))
except ValueError:
    STATSD_PORT = 8125

STATS_LOGGER = StatsdStatsLogger(
    host=os.environ.get("SERVER_STATSD_HOST", "localhost"),
    port=STATSD_PORT,
    prefix=os.environ.get("SERVER_STATSD_PREFIX", "superset"),
)
```

O [statsd](https://pypi.org/project/statsd/) na versão ~3.3.0 precisa estar instalado.

Também é possível implementar seu próprio logger derivando de
`superset.stats_logger.BaseStatsLogger`.

<a id="chart-data-latency-metrics"></a>

### Métricas de latência de dados de gráficos

A API de dados de gráficos (`/api/v1/chart/data` e `/api/v1/chart/<pk>/data/`) emite
timers (em milissegundos) e contadores que dividem uma requisição por fase, para que
a latência de dashboards possa ser atribuída ao processamento do Superset, ao cache de resultados
ou ao banco de dados. As chaves são estáticas; a única dimensão codificada em uma chave é o
nome do engine do banco, um conjunto limitado.

O endpoint como um todo é medido pelos timers genéricos da API REST
`ChartDataRestApi.data.time` e `ChartDataRestApi.get_data.time`. As fases são aninhadas,
então durações de níveis diferentes se sobrepõem e não devem ser somadas entre
níveis.

| Métrica | Tipo | Mede |
| --- | --- | --- |
| `chart_data.auth` | timer | Autenticação e verificações de permissão (`@protect`) antes de o handler rodar |
| `chart_data.chart_lookup` | timer | Carregamento do gráfico salvo (apenas `GET /chart/<pk>/data/`) |
| `chart_data.dashboard_filters` | timer | Resolução do contexto de filtros do dashboard (apenas `filters_dashboard_id`) |
| `chart_data.query_context.build` | timer | Interpretação da requisição em um query context, incluindo o carregamento do datasource |
| `chart_data.query_context.validate` | timer | Verificações de acesso no nível do objeto sobre o query context |
| `chart_data.async.submit` | timer | Agendamento de tarefas de consulta assíncrona (quando a requisição retorna 202) |
| `chart_data.command.execute` | timer | Execução de todas as consultas da requisição (caminho síncrono) |
| `chart_data.totals` | timer | Consulta de totais de contribuição, quando um gráfico precisa |
| `chart_data.query.total` | timer | Uma consulta, da validação à montagem do payload |
| `chart_data.query.planning` | timer | Validação da consulta, chave de cache e resolução de force |
| `chart_data.cache.key` | timer | Cálculo da chave do cache de resultados (inclui renderização de templates para chaves de cache extras) |
| `chart_data.cache.get` | timer | Leitura do backend do cache de resultados, incluindo desserialização |
| `chart_data.cache.hit` / `.miss` / `.bypass` | contador | Resultado do cache de resultados; `bypass` é um refresh forçado ou cache desabilitado |
| `chart_data.query.data_acquisition` | timer | Busca de dados no datasource em um cache miss ou bypass |
| `chart_data.query.annotations` | timer | Carregamento dos dados de camadas de anotação em um cache miss ou bypass |
| `chart_data.cache.set` | timer | Gravação de um resultado novo no backend do cache de resultados, incluindo a serialização do backend (gravações puladas não são medidas) |
| `chart_data.query.payload_assembly` | timer | Montagem do payload de resposta de cada consulta |
| `chart_data.query.materialize` | timer | Conversão do resultado obtido no payload de resposta (registros, CSV/XLSX, dtypes, detecção de moeda AUTO) |
| `chart_data.response.serialize` | timer | Codificação JSON do corpo da resposta |
| `datasource.query.sql_generation` | timer | Montagem e renderização do SQL de uma consulta |
| `datasource.query.normalize` | timer | Normalização das colunas temporais e de métricas do resultado |
| `datasource.query.time_offsets` | timer | Consultas e joins de comparação de tempo |
| `datasource.query.post_processing` | timer | Operações de pós-processamento com pandas |
| `database.connect.<engine>` | timer | Abertura de uma conexão com o banco |
| `database.execute.<engine>` | timer | Chamada `execute` do driver para uma instrução; com drivers cujo `execute` bloqueia até a consulta terminar, inclui fila e execução no banco |
| `database.fetch.<engine>` | timer | Busca das linhas de resultado no driver |
| `database.dataframe.<engine>` | timer | Montagem do DataFrame pandas a partir das linhas obtidas |

Os timers `datasource.*` e `database.*` são emitidos pelo código compartilhado de execução
de consultas, então também cobrem outros recursos que consultam datasources
pelo mesmo caminho. Da mesma forma, as métricas `chart_data.query.*` e
`chart_data.cache.*` também são emitidas por outros recursos que obtêm
dados pelo caminho de consulta de dados de gráficos (por exemplo, valores de filtros de dashboard
no MCP). Consultas assíncronas de gráficos emitem as métricas `chart_data.query.*`,
`chart_data.cache.*`, `datasource.*` e `database.*` a partir do worker.
