<a id="async-queries-via-celery"></a>

# Consultas assíncronas com Celery

## Celery

Em grandes bancos analíticos, é comum rodar consultas que levam minutos ou horas. Para habilitar
o suporte a consultas longas, que excedem o timeout típico de uma requisição web (30 a 60
segundos), é preciso configurar um backend assíncrono para o Superset, formado por:

- um ou mais workers do Superset (implementados como workers Celery), que podem ser iniciados com
  o comando `celery worker`; rode `celery worker --help` para ver as opções relacionadas.
- um broker Celery (fila de mensagens), para o qual recomendamos Redis ou RabbitMQ
- um results backend, que define onde o worker vai persistir os resultados das consultas

Configurar o Celery exige definir um `CELERY_CONFIG` no seu `superset_config.py`. Os processos do worker
e do servidor web devem ter a mesma configuração.

```python
class CeleryConfig(object):
    broker_url = "redis://localhost:6379/0"
    imports = (
        "superset.sql_lab",
        "superset.tasks.scheduler",
    )
    result_backend = "redis://localhost:6379/0"
    worker_prefetch_multiplier = 10
    task_acks_late = True
    task_annotations = {
        "sql_lab.get_sql_results": {
            "rate_limit": "100/s",
        },
    }

CELERY_CONFIG = CeleryConfig
```

Para iniciar um worker Celery com essa configuração, rode o comando:

```bash
celery --app=superset.tasks.celery_app:app worker --pool=prefork -O fair -c 4
```

Para iniciar o processo que agenda tarefas periódicas em segundo plano, rode o comando:

```bash
celery --app=superset.tasks.celery_app:app beat
```

Para configurar um results backend, passe uma instância de uma derivação de `BaseCache` (`from
flask_caching.backends.base import BaseCache`) para a chave de configuração RESULTS_BACKEND no seu
superset_config.py. Você pode usar Memcached, Redis, S3, MinIO, memória
ou o sistema de arquivos (em uma configuração de servidor único ou para testes), ou escrever sua própria
interface de cache. Seu `superset_config.py` pode ficar mais ou menos assim:

```python
# On S3
from s3cache.s3cache import S3Cache
S3_CACHE_BUCKET = 'foobar-superset'
S3_CACHE_KEY_PREFIX = 'sql_lab_result'
RESULTS_BACKEND = S3Cache(S3_CACHE_BUCKET, S3_CACHE_KEY_PREFIX)

# On Redis
from flask_caching.backends.rediscache import RedisCache
RESULTS_BACKEND = RedisCache(
    host='localhost', port=6379, key_prefix='superset_results')
```

Para ganho de desempenho, [MessagePack](https://github.com/msgpack/msgpack-python) e
[PyArrow](https://arrow.apache.org/docs/python/) agora são usados para serializar os resultados. Isso pode ser
desabilitado definindo `RESULTS_BACKEND_USE_MSGPACK = False` no seu `superset_config.py`, caso surja
algum problema. Limpe o armazenamento de cache de resultados existente ao atualizar um ambiente existente.

**Notas importantes**

- É importante que todos os nós de worker e servidores web do cluster do Superset _compartilhem um mesmo
  banco de metadados_. Isso significa que o SQLite não funciona nesse contexto, já que tem suporte limitado
  a concorrência e normalmente fica no sistema de arquivos local.

- Deve haver _apenas uma instância do celery beat rodando_ em toda a sua instalação. Caso contrário,
  tarefas em segundo plano podem ser agendadas várias vezes, causando comportamentos estranhos, como entrega
  duplicada de relatórios, carga / tráfego acima do esperado etc.

- O SQL Lab _só roda suas consultas de forma assíncrona se_ você habilitar **Asynchronous Query Execution**
  nas configurações do banco (Sources > Databases > Edit record).

- Para usar um results backend dedicado, é preciso instalar bibliotecas Python adicionais. Elas podem ser instaladas com o pip.
  - [redis-py](https://pypi.org/project/redis/) para Redis.
  - [pylibmc](https://pypi.org/project/pylibmc/) para memcached
  - [s3werkzeugcache](https://pypi.python.org/pypi/s3werkzeugcache) para S3
  - [minio-flask-cache](https://github.com/greggailly/minio-flask-cache) para MinIO ou outro serviço compatível com S3

Quando as Global Async Queries estão habilitadas para gráficos, uma consulta de gráfico que falhou, foi abortada ou
estourou o tempo exibe a mensagem de falha da tarefa no painel de erro do gráfico. O
navegador lê essa mensagem no endpoint autorizado de status da tarefa, depois que um
status terminal chega por polling ou websocket. Visualizadores convidados de embedding recebem
a mesma mensagem ocultada das requisições síncronas de gráficos. Se não houver detalhe
disponível, o gráfico exibe uma mensagem genérica de falha.

<a id="worker-logging"></a>

## Logs do worker

O entrypoint do worker, `superset.tasks.celery_app`, chama `create_app()`, então os workers Celery e o
`celery beat` aplicam o mesmo `LOGGING_CONFIGURATOR` do servidor web. Depois, o Celery roda sua própria
configuração de logs quando o processo inicia: por padrão, ele substitui os handlers do logger raiz
pelo seu handler de texto (`worker_hijack_root_logger`) e, mesmo com essa opção desabilitada no
`CELERY_CONFIG`, ainda adiciona um handler de texto ao logger `celery.task`, pelo qual escreve todo
logger criado com `celery.utils.log.get_task_logger`, e redefine o nível de log raiz para
o `--loglevel` do worker. Se o seu configurador monta logs estruturados — por exemplo, registros
JSON para um agregador de logs —, a saída do worker acaba virando uma mistura dos dois formatos.

O Celery pula totalmente sua configuração de logs assim que o sinal `setup_logging` tem um receptor.
Conecte o receptor que vem com o Superset a partir do seu `superset_config.py`:

```python
from celery.signals import setup_logging

from superset.utils.logging_configurator import keep_configured_logging

setup_logging.connect(keep_configured_logging)
```

O `superset_config.py` é importado enquanto o `create_app()` monta a aplicação, o que acontece
antes de o comando `worker` ou `beat` enviar o sinal; assim, o receptor está pronto a tempo. Um
`LOGGING_CONFIGURATOR` customizado pode conectá-lo a partir do seu `configure_logging()`.

Com o receptor conectado, o Celery ignora as opções `--loglevel` e `--logfile` de
`celery worker` e `celery beat`, assim como a configuração `worker_redirect_stdouts`: níveis e
destinos de log vêm apenas da sua configuração de logs (`LOG_LEVEL`, `ENABLE_TIME_ROTATE` e
configurações relacionadas, ou o seu próprio configurador), e saídas simples de `print()` vão para a
saída padrão do processo, e não para o log. Registros dos loggers de tarefas do Celery também são formatados
pelos seus handlers, então o nome e o id da tarefa que o formatador de tarefas do próprio Celery adiciona só
aparecem se o seu formatador os fornecer (por exemplo, `celery.app.log.TaskFormatter`). Versões mais
novas do Celery adicionam a configuração `worker_skip_logging_setup`, com o mesmo efeito; quando o seu Celery
a tiver, defina-a no `CELERY_CONFIG` em vez de conectar o receptor.

## Celery Flower

O Flower é uma ferramenta web para monitorar o cluster Celery, que você pode instalar pelo pip:

```bash
pip install flower
```

Rode o Flower com:

```bash
celery --app=superset.tasks.celery_app:app flower
```

**Recursos**

- [Blog: How to Set Up Global Async Queries (GAQ) in Apache Superset](https://medium.com/@ngigilevis/how-to-set-up-global-async-queries-gaq-in-apache-superset-a-complete-guide-9d2f4a047559)

<a id="cancelling-sql-server-queries"></a>

## Cancelando consultas no SQL Server

Consultas MCP no Microsoft SQL Server com `pyodbc` podem cancelar o cursor
ativo original quando o dono da execução atinge um prazo ou quem chamou
desconecta. O Superset espera um cancelamento nativo em andamento antes de liberar
esse cursor e ignora cancelamentos enfileirados depois que o escopo do cursor termina.

Isso usa a API `cursor.cancel()` do driver e não exige permissão para
encerrar outras sessões do banco. O Superset não captura IDs de sessão do SQL Server nem
envia `KILL`: esses IDs podem ser reatribuídos a conexões não relacionadas.

Esse suporte não se estende ao cancelamento comum do SQL Lab ou de tarefas de gráficos a partir de
outro processo, ao `pymssql` (que não tem API pública `cursor.cancel()`), ao `pytds`
(cujo cancelamento lê do socket da consulta), aos pools dedicados do Azure Synapse
nem ao SAP Sybase. Configure também os timeouts de conexão, consulta e
rede do driver: o cancelamento nativo é "melhor esforço" e não garante
que um driver inacessível ou sem resposta pare dentro de um tempo fixo.
