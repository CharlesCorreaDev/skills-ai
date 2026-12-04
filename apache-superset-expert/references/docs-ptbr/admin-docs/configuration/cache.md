<a id="caching"></a>

# Cache

<a id="semantic-containment-cache"></a>

## Cache de contenção semântica

`SEMANTIC_LAYER_CONTAINMENT_CACHE` é experimental e vem desligado por padrão. Habilitar
só a flag não basta: habilite `SEMANTIC_LAYERS`, use um provedor que
delegue explicitamente o cache de contenção e configure um `DATA_CACHE_CONFIG`
persistente e compartilhado, mais um `DISTRIBUTED_COORDINATION_CONFIG` com Redis, em todos os
processos web e workers. O backend de dados padrão `NullCache` desabilita a contenção.

Veja o [guia de configuração e validação da contenção semântica](../../extensions/extension-points/semantic-layers.md#semantic-result-containment-caching)
para o exemplo com dois backends, os backends suportados, a semântica de timeouts, as métricas
emitidas e as limitações de concorrência. Reinicie todos os processos web/worker após
mudanças de configuração e verifique a métrica de estado efetivo antes de um canary.
A barreira do leitor (reader fence) usa o formato de identidade `v4` e confere um nonce por escrita em cada
par descritor/resultado. Entradas `v3` existentes viram misses frios; não precisam de
exclusão manual. Durante uma implantação com versões misturadas, workers antigos ainda usam o caminho antigo
sem barreira; então conclua a implantação web/worker antes de validar a barreira.
Monitore `semantic_cache.containment.fence_reject` junto com os misses e as falhas de
coordenação durante testes com refresh forçado: pares rejeitados devem recair em outro
candidato válido ou no provedor, nunca servir o valor divergente do escritor desatualizado.
A poda remove descritores inválidos depois de verificar de novo o par atual e deixa os
payloads expirarem pelo TTL configurado. Mantenha a validação em espera até que
o cenário de pausa de processo com stores separados e as comparações com resultados do provedor passem.

Filtragem e rollup preservam valores inteiros, decimais e timestamps anuláveis;
conversões não suportadas ou agregados com overflow recaem no provedor.
O `metadata_cache_token` não vazio fornecido pelo host na view ORM participa da
identidade de contenção. Tokens do host ausentes, vazios ou inválidos ignoram a contenção
e executam o provedor, mesmo que existam entradas antigas. O token opcional de um provedor
não substitui a geração do host. A contenção exige o vínculo de geração do cache de metadados
do host; nenhum adaptador de refresh de metadados é necessário.

Para reverter, desabilite `SEMANTIC_LAYER_CONTAINMENT_CACHE`, reinicie todos os processos
e confirme que `semantic_cache.containment.enabled` está em zero e que as consultas ao provedor
continuam. O comportamento de fallback deste cache "melhor esforço" não muda os requisitos
de disponibilidade dos outros backends de cache descritos abaixo.

> **Nota:** quando um backend de cache está configurado, o Superset espera que ele continue disponível. As operações
> falham se o backend configurado ficar indisponível, em vez de degradar silenciosamente. Esse
> comportamento de falhar rápido garante que os operadores saibam imediatamente de problemas de infraestrutura.

O Superset usa o [Flask-Caching](https://flask-caching.readthedocs.io/) para cache.
O Flask-Caching suporta vários backends de cache, incluindo Redis (recomendado), Memcached,
SimpleCache (em memória), MinIO/S3 ou o sistema de arquivos local.
[Backends de cache customizados](https://flask-caching.readthedocs.io/en/latest/#custom-cache-backends) também são suportados.

O cache é configurado fornecendo dicionários no
`superset_config.py` que seguem [a especificação de configuração do Flask-Caching](https://flask-caching.readthedocs.io/en/latest/#configuring-flask-caching).

As seguintes configurações de cache podem ser customizadas assim:

- Estado dos filtros de dashboards (obrigatório): `FILTER_STATE_CACHE_CONFIG`.
- Form data de gráficos do Explore (obrigatório): `EXPLORE_FORM_DATA_CACHE_CONFIG`
- Cache de metadados (opcional): `CACHE_CONFIG`
- Dados de gráficos consultados a partir de datasets (opcional): `DATA_CACHE_CONFIG`

Por exemplo, para configurar o cache de estado de filtros com Redis:

```python
FILTER_STATE_CACHE_CONFIG = {
    'CACHE_TYPE': 'RedisCache',
    'CACHE_DEFAULT_TIMEOUT': 86400,
    'CACHE_KEY_PREFIX': 'superset_filter_cache',
    'CACHE_REDIS_URL': 'redis://localhost:6379/0'
}
```

<a id="database-outages-and-chart-caches"></a>

## Indisponibilidade do banco e caches de gráficos

As chaves de cache de gráficos podem depender de macros de template e de segurança em nível de linha. Se
a coleta das chaves de macros de template falhar, o Superset lança o erro subjacente,
em vez de buscar um resultado com uma chave de cache de macros incompleta.
Ao coletar chaves de cache de gráficos de datasets virtuais sem schema,
inclusive os datasources de camadas de anotação que referenciam gráficos,
o Superset reutiliza o schema padrão que o
SQLAlchemy já descobriu no engine selecionado, sem abrir uma conexão de
inspeção. Ele publica essa descoberta no `CACHE_CONFIG` com
validade de uma hora. Buscas de chave de cache "quentes" renovam a entrada no máximo uma vez a cada
meia hora por engine, para que engines de vida longa mantenham a descoberta disponível para
workers reiniciados. As entradas compartilhadas guardam o momento da descoberta, e não o
da renovação: um engine mais antigo não pode substituir uma descoberta compartilhada diferente e mais nova.
Os relógios dos workers precisam estar sincronizados para essa comparação. Se a execução descobrir um schema diferente do
valor compartilhado usado para montar a chave de um gráfico, o Superset recalcula a chave antes
de guardar o resultado, incluindo os predicados de RLS do schema vigente. Backends que suportam
"adicionar se ausente" o usam para entradas ausentes. Renovações e substituições exigem uma
atualização condicional atômica: Redis (inclusive Sentinel), SimpleCache local do processo
e backends que expõem `compare_and_set` suportam isso. Outros backends não renovam
nem substituem descobertas existentes; as entradas expiram após uma hora e precisam ser
redescobertas. Backends sem "adicionar se ausente" nem atualizações condicionais não publicam
descobertas compartilhadas. O FileSystemCache não publica descobertas, porque sua implementação
de "adicionar se ausente" não é atômica entre workers. A descoberta tem como
chave o banco, o catálogo e um hash da URL de conexão efetiva e dos
parâmetros do engine. Parâmetros de engine cuja representação contém endereços de memória
locais do processo (como callables criadores ou objetos de credenciais) não fornecem
identidades estáveis entre workers, então podem impedir o reuso da descoberta entre workers.
Configure um backend de cache compartilhado (como Redis) para que um worker reiniciado
ou ainda não usado possa reutilizar a descoberta durante uma indisponibilidade. Falhas do backend
de cache recaem na descoberta local do engine selecionado ou em uma consulta de
inspeção e são registradas no log em nível debug; elas, por si só, não impedem a construção da chave de cache.
Cada leitura ou publicação do schema compartilhado espera no máximo 200 ms pela
E/S do cache. Leituras de entradas diferentes rodam de forma independente, inclusive enquanto um
engine não relacionado renova sua descoberta. Leituras simultâneas da mesma entrada compartilham
o resultado e o prazo original. Engines "quentes" pulam publicações enquanto a E/S do cache
está ocupada. Leitores "frios" pulam uma publicação em andamento da mesma entrada sem
esperar, já que a publicação não fornece resultado de schema aos leitores. Quando uma operação
excede o prazo, as buscas seguintes recaem na descoberta local ou na inspeção, sem esperar por ela. Uma leitura tardia bem-sucedida
fica disponível para todas as buscas por até 60 segundos após concluir, a menos que seja descartada
para dar lugar a outra chave. O reuso não estende essa validade, e a publicação de um engine
ativo substitui um resultado retido contraditório.
Um processo retém no máximo 16 operações de cache de schema (incluindo resultados tardios
concluídos, que podem ser descartados para dar lugar a outras chaves). Operações travadas mantêm suas
vagas até a E/S retornar, então novas tentativas não acumulam threads em segundo plano
sem limite. Uma leitura de cache que excede o orçamento ainda pode exigir um banco ativo
na primeira busca de um engine frio. Os resultados em cache continuam
disponíveis no mesmo contexto de segurança e de template quando aquele schema (ou a
configuração de conexão) basta para montar a chave completa.
A execução de consultas e a inspeção de metadados mantêm o comportamento de descoberta de schema
específico de cada engine.

Um cache de gráficos "quente", sozinho, não garante disponibilidade durante uma indisponibilidade
do banco. Um engine frio sem descoberta compartilhada válida, inclusive um selecionado
para outra identidade de conexão, ainda precisa descobrir seu schema padrão.
Engines com SQL de pré-sessão por chamada e bancos atrás de túneis SSH não
compartilham a descoberta de schema. As URLs de conexão por túnel contêm portas locais efêmeras, então
publicá-las criaria uma chave de cache compartilhado diferente para cada túnel. Essas
buscas específicas de sessão, search paths específicos de consulta, macros baseadas em banco e
outras operações necessárias para montar a chave completa podem exigir conexão ativa.
Se a coleta das chaves de macros de template falhar, o Superset lança erro em vez de usar uma
chave de macros parcial. Cache misses e refreshes forçados continuam exigindo execução da consulta.

<a id="dependencies"></a>

## Dependências

Para usar stores de cache dedicados, é preciso instalar bibliotecas Python adicionais

- Para Redis: recomendamos o pacote Python [redis](https://pypi.python.org/pypi/redis)
- Memcached: recomendamos a biblioteca cliente [pylibmc](https://pypi.org/project/pylibmc/), já que
  o `python-memcached` não armazena dados binários corretamente.
- MinIO (S3): recomendamos o pacote [minio-flask-cache](https://github.com/greggailly/minio-flask-cache)

Essas bibliotecas podem ser instaladas com o pip.

<a id="fallback-metastore-cache"></a>

## Cache de fallback no metastore

Alguma forma de cache de estado de filtros e do Explore é obrigatória. Se algum desses caches
não estiver definido, o Superset recai em um cache nativo que guarda os dados no banco de
metadados. Embora seja recomendado usar um cache dedicado, o cache nativo também pode ser usado
para outros dados.

Por exemplo, para usar o cache nativo para guardar dados de gráficos, use a configuração:

```python
DATA_CACHE_CONFIG = {
    "CACHE_TYPE": "SupersetMetastoreCache",
    "CACHE_KEY_PREFIX": "superset_results",  # make sure this string is unique to avoid collisions
    "CACHE_DEFAULT_TIMEOUT": 86400,  # 60 seconds * 60 minutes * 24 hours
}
```

<a id="chart-cache-timeout"></a>

## Timeout do cache de gráficos

O timeout de cache dos gráficos pode ser sobrescrito pelas configurações de cada gráfico, dataset ou
banco. Cada uma dessas configurações é verificada nessa ordem, antes de recair no valor
padrão definido em `DATA_CACHE_CONFIG`.

Definindo o timeout de cache como `-1`, o cache de dados de gráficos pode ser desabilitado,
por gráfico, dataset ou banco, ou por padrão, se definido em `DATA_CACHE_CONFIG`.

Os endpoints de valores de colunas e de compatibilidade de datasources pulam leituras e gravações de cache quando
o timeout efetivo é `-1`. Eles usam o timeout do datasource (em datasets SQL, recaindo
no timeout do banco) e depois o `CACHE_DEFAULT_TIMEOUT` **de nível superior** quando esse valor
não está definido ou é zero. Eles não usam `DATA_CACHE_CONFIG["CACHE_DEFAULT_TIMEOUT"]` nesse
fallback; então definir só esse padrão aninhado como `-1` não desabilita esses endpoints.
Com o cache desabilitado, cada requisição busca valores novos ou resultados de compatibilidade na fonte.

Esse desvio não exclui entradas existentes. Versões anteriores podiam gravar entradas sem
expiração no Redis enquanto o timeout era `-1`; entradas de valores de colunas podem voltar a ser legíveis
quando o cache é reabilitado, a menos que o datasource tenha sido editado. As chaves de compatibilidade incluem
o momento de modificação do datasource, assim como as chaves de valores de colunas. Acrescentar esse componente à chave torna
inalcançáveis as entradas de compatibilidade antigas e causa um cache miss único nas listas de compatibilidade.
Antes de reabilitar, invalide as entradas `col_values:` afetadas com as ferramentas de
gestão de cache da sua implantação. Entradas `compatible:` obsoletas também podem ser removidas para liberar espaço.
Leve em conta o prefixo de chave de cache configurado ao gerenciar qualquer tipo de entrada.

As consultas de opções de filtros nativos (os valores dos dropdowns dos filtros nativos) passam por esse mesmo
cache de dados de gráficos, mas a necessidade de atualização delas costuma ser diferente da das consultas comuns de gráficos, especialmente em
datasets cujos valores visíveis mudam com frequência, inclusive datasets com RLS. Defina
`NATIVE_FILTER_OPTIONS_CACHE_TIMEOUT` no `superset_config.py` para dar a essas consultas um
timeout dedicado, verificado antes da cadeia gráfico/dataset/banco e do padrão de `DATA_CACHE_CONFIG` acima:

```python
NATIVE_FILTER_OPTIONS_CACHE_TIMEOUT = 60  # seconds
```

- `None` (padrão): as consultas de opções de filtros nativos seguem a cadeia normal de resolução
  gráfico/dataset/banco/`DATA_CACHE_CONFIG`.
- `-1`: desabilita totalmente o cache das consultas de opções de filtros nativos.
- `0`: repassado diretamente ao backend de cache; o comportamento depende do backend, então use `-1` se a intenção
  for desabilitar o cache.
- Um inteiro positivo: guarda em cache as consultas de opções de filtros nativos por esse número de segundos.

Essa configuração só vale para requisições detectadas como consultas de opções de filtros nativos. Ela tem precedência
sobre os timeouts por gráfico/dataset/banco, mas não sobre um override explícito por requisição
`custom_cache_timeout` (ex.: "Force refresh").

<a id="async-query-result-cache-ttl"></a>

## TTL do cache de resultados de consultas assíncronas

Quando as [Global Async Queries](configuring-superset.md#feature-flags) estão
habilitadas, uma requisição de dados de gráfico que roda de forma assíncrona não devolve o resultado na resposta. Em vez disso, a
consulta roda em uma tarefa em segundo plano que **grava o resultado no cache de dados**, e o navegador
então refaz a mesma requisição para ler o resultado do cache quando a tarefa termina com sucesso.

Essa releitura é o que faz o TTL do cache de resultados importar para a correção, e não só para o desempenho: se
o TTL efetivo for menor que a ida e volta assíncrona completa (execução da tarefa + intervalo de polling do cliente
+ a nova busca), a entrada pode ser **descartada antes de o cliente lê-la**, deixando o gráfico
preso rodando de novo em vez de carregar. Para evitar isso, requisições assíncronas aplicam um piso ao TTL do cache de resultados:
`GLOBAL_ASYNC_QUERIES_MIN_CACHE_TTL` (segundos, padrão `300` — cinco minutos):

```python
GLOBAL_ASYNC_QUERIES_MIN_CACHE_TTL = 300  # seconds
```

Como o piso interage com os timeouts acima:

- Ele vale **apenas para execução assíncrona**. Requisições síncronas a `/chart/data` mantêm o timeout normal
  gráfico/dataset/banco/`DATA_CACHE_CONFIG`, mesmo com Global Async Queries habilitado.
- Um TTL efetivo **maior** vindo dessa cadeia é mantido — o piso só aumenta TTLs
  menores que ele.
- Um TTL `0` ("cache para sempre") não é alterado.

Orientação de ajuste: aumente este valor se a ida e volta assíncrona da sua carga puder passar de cinco minutos (consultas
muito longas ou warehouses lentos); caso contrário, esses gráficos podem falhar ao carregar de forma intermitente. Saiba
do custo-benefício: como o piso pode elevar o TTL de um resultado assíncrono acima de uma política de retenção
de cache menor, ele mantém os resultados assíncronos no cache por mais tempo e aumenta um pouco o uso do cache
(Redis/Valkey). Não o reduza abaixo da pior ida e volta assíncrona.

<a id="limiting-cached-result-size"></a>

## Limitando o tamanho dos resultados em cache

Resultados muito grandes de gráficos ou de consultas SQL podem inundar o backend de cache (Redis/Memcached), descartando muitas
entradas menores e úteis ou esgotando a memória. Para limitar o tamanho de qualquer valor gravado no cache de dados,
defina `DATA_CACHE_MAX_VALUE_SIZE` (em bytes) no `superset_config.py`:

```python
DATA_CACHE_MAX_VALUE_SIZE = 10 * 1024 * 1024  # 10 MB
```

Quando o tamanho serializado de um resultado excede esse limite, ele não é gravado no cache de dados — o
gráfico ainda renderiza, mas o próximo carregamento consulta o datasource de novo em vez de ter acerto de cache. A
métrica statsd `skip_cache_value_too_large` é incrementada a cada vez que isso acontece. Defina como `None` (o
padrão) para desativar a verificação.

<a id="warming-the-data-cache"></a>

## Aquecendo o cache de dados

Requisições de aquecimento de cache de datasets identificam o dataset por `db_name` e `table_name`.
No endpoint legado `GET /warm_up_cache/`, passe esses nomes como parâmetros de query.
A tabela precisa pertencer ao banco informado; se algum dos nomes não corresponder, o endpoint
retorna HTTP 404. Novas integrações podem usar `PUT /api/v1/dataset/warm_up_cache`.

<a id="sql-lab-query-results"></a>

## Resultados de consultas do SQL Lab

O cache de resultados de consultas do SQL Lab é usado quando as consultas assíncronas estão habilitadas e é configurado com
`RESULTS_BACKEND`.

Essa configuração não usa um dicionário do flask-caching; ela
exige um objeto cachelib.

Veja [Consultas assíncronas com Celery](async-queries-celery.md) para detalhes.

## Celery beat

O Superset tem uma tarefa Celery que aquece o cache periodicamente com base em diferentes estratégias.
Para usá-la, adicione o seguinte ao seu `superset_config.py`:

```python
from celery.schedules import crontab
from superset.config import CeleryConfig

# User that will be used to authenticate and render dashboards for cache warmup
SUPERSET_CACHE_WARMUP_USER = "user_with_permission_to_dashboards"

# Extend the default CeleryConfig to add cache warmup schedule
class CustomCeleryConfig(CeleryConfig):
    beat_schedule = {
        **CeleryConfig.beat_schedule,
        'cache-warmup-hourly': {
            'task': 'cache-warmup',
            'schedule': crontab(minute=0, hour='*'),  # hourly
            'kwargs': {
                'strategy_name': 'top_n_dashboards',
                'top_n': 5,
                'since': '7 days ago',
            },
        },
    }

CELERY_CONFIG = CustomCeleryConfig
```

Isso coloca em cache os 5 dashboards mais populares a cada hora. Para outras
estratégias, veja o arquivo `superset/tasks/cache.py`.

<a id="warming-up-native-filter-options"></a>

### Aquecendo as opções de filtros nativos

As consultas das opções dos dropdowns de filtros nativos do tipo Value (ex.: `SELECT DISTINCT column FROM table`) são
guardadas em cache como os dados de gráficos, via `DATA_CACHE_CONFIG`. Porém, as estratégias acima só aquecem
as consultas de renderização de gráficos; então o primeiro usuário a abrir o dropdown de filtro de um dashboard depois que uma entrada
de cache expira ainda dispara uma consulta nova ao banco.

A estratégia `native_filter_options` preenche antecipadamente o cache dessas consultas de dropdown. Ela lê
a `native_filter_configuration` de cada dashboard, monta a mesma consulta de dados de gráfico `filter_select` que o
frontend enviaria e a executa como o `SUPERSET_CACHE_WARMUP_USER` configurado:

```python
class CustomCeleryConfig(CeleryConfig):
    beat_schedule = {
        **CeleryConfig.beat_schedule,
        'cache-warmup-native-filters': {
            'task': 'cache-warmup',
            'schedule': crontab(minute=0, hour=3),  # daily at 03:00
            'kwargs': {
                'strategy_name': 'native_filter_options',
                'dashboard_ids': [1, 2, 3],
            },
        },
    }
```

Requisitos e limitações:

- `SUPERSET_CACHE_WARMUP_USER` precisa ser um usuário com acesso aos dashboards e datasets
  referenciados pelos filtros nativos.
- `DATA_CACHE_CONFIG` precisa usar um backend que realmente persista as entradas (Redis recomendado); o
  `NullCache` padrão descarta as gravações, então o aquecimento não tem efeito. O timeout efetivo também
  precisa ser positivo — `NATIVE_FILTER_OPTIONS_CACHE_TIMEOUT = -1` desabilita totalmente as gravações de cache dessas
  consultas, mesmo com um backend funcional.
- Agende o aquecimento pelo menos com a mesma frequência do timeout efetivo do cache de filtros nativos (o que valer entre
  `NATIVE_FILTER_OPTIONS_CACHE_TIMEOUT`, o timeout do gráfico/dataset/banco ou o padrão de `DATA_CACHE_CONFIG`).
  Um agendamento mais espaçado ainda deixa uma janela de consultas frias, não aquecidas, entre a expiração
  e a próxima execução — o exemplo diário acima supõe um TTL de um dia ou mais.
- As entradas de cache são aquecidas na partição de cache do próprio usuário de aquecimento, a mesma entrada que esse usuário
  criaria abrindo o dropdown do filtro manualmente. Usuários com outro conjunto de papéis ou outro contexto de segurança
  em nível de linha ainda podem ter cache miss no primeiro carregamento.
- Filtros nativos em cascata/dependentes e variantes com termo de busca das consultas de opções não são
  aquecidos por esta estratégia.

<a id="caching-thumbnails"></a>

## Cache de thumbnails

É um recurso opcional que pode ser ativado pela sua [feature flag](configuring-superset.md#feature-flags) na configuração:

```
FEATURE_FLAGS = {
    "THUMBNAILS": True,
    "THUMBNAILS_SQLA_LISTENERS": True,
}
```

Por padrão, os thumbnails são renderizados como o usuário que os pede. Requisições anônimas não têm usuário
para renderizar, então ficam sem thumbnail, a menos que você adicione um executor de fallback, por exemplo
`THUMBNAIL_EXECUTORS = [ExecutorType.CURRENT_USER, FixedExecutor("admin")]`.
Para renderizar sempre como um usuário fixo (`admin` neste exemplo), use a configuração:

```python
from superset.tasks.types import FixedExecutor

THUMBNAIL_EXECUTORS = [FixedExecutor("admin")]
```

Com `ExecutorType.EDITOR`, os thumbnails são renderizados como um usuário físico representado pelos
editores do dashboard ou gráfico. O Superset prioriza o último a modificar, depois o criador,
depois o primeiro editor usuário direto e, por fim, um usuário determinístico dos papéis ou grupos editores.

Para este recurso, você precisa de um sistema de cache e de workers Celery. Todos os thumbnails ficam no cache
e são processados de forma assíncrona pelos workers.

As prévias em card de dashboards usam `changed_on_utc` da API de listagem de dashboards para montar
a URL de requisição do thumbnail. Clientes customizados que restringem `select_columns` precisam incluir
esse campo; `changed_on` não é exposto pela API de listagem.

Um exemplo de configuração em que as imagens ficam no S3:

```python
from flask import Flask
from s3cache.s3cache import S3Cache

...

class CeleryConfig(object):
    broker_url = "redis://localhost:6379/0"
    imports = (
        "superset.sql_lab",
        "superset.tasks.thumbnails",
    )
    result_backend = "redis://localhost:6379/0"
    worker_prefetch_multiplier = 10
    task_acks_late = True


CELERY_CONFIG = CeleryConfig

def init_thumbnail_cache(app: Flask) -> S3Cache:
    return S3Cache("bucket_name", 'thumbs_cache/')


THUMBNAIL_CACHE_CONFIG = init_thumbnail_cache
```

Com o exemplo acima, as chaves de cache dos dashboards serão `superset_thumb__dashboard__{ID}`. Você pode
sobrescrever a URL base que o navegador headless usa para acessar o Superset com:

```
WEBDRIVER_BASEURL = "https://superset.company.com"
```

Para controlar qual conta de usuário é usada para renderizar thumbnails e aquecer caches, configure
`THUMBNAIL_EXECUTORS` e `CACHE_WARMUP_EXECUTORS`. Cada um aceita uma lista de tipos de executor (que
resolvem para um editor, criador, modificador ou o usuário logado) e/ou um
`FixedExecutor` fixado em um nome de usuário específico. Por padrão, os thumbnails são renderizados como o usuário atual
(`ExecutorType.CURRENT_USER`) e o aquecimento de cache usa execução baseada em editor
(`ExecutorType.EDITOR`), onde o aquecimento baseado em executor é usado.

Para forçar os dois a rodarem como uma conta de serviço dedicada (`admin` neste exemplo):

```python
from superset.tasks.types import ExecutorType, FixedExecutor

THUMBNAIL_EXECUTORS = [FixedExecutor("admin")]
CACHE_WARMUP_EXECUTORS = [FixedExecutor("admin")]
```

Use aqui uma conta de serviço dedicada e somente leitura, em vez de uma conta admin pessoal, para que
as tarefas de renderização de thumbnails e de aquecimento de cache não falhem se as credenciais de um usuário mudarem.

Os thumbnails são renderizados com o Playwright e um Chromium headless. Argumentos extras de inicialização do
Chromium podem ser definidos com `WEBDRIVER_OPTION_ARGS`. Você pode implementar uma função customizada para
autenticar o contexto de navegador do Playwright. A função padrão usa o cookie de sessão do `flask-login`.
Uma função customizada substitui esse padrão, então precisa autenticar ela mesma como `user`.
Um exemplo de função customizada:

```python
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from flask_appbuilder.security.sqla.models import User
    from playwright.sync_api import BrowserContext


def auth_browser_context(
    browser_context: "BrowserContext", user: "User"
) -> "BrowserContext":
    # This replaces Superset's default session-cookie login, so it must
    # authenticate as `user` itself. For example, send a bearer token:
    # `get_token_for_user` is a placeholder for your own token lookup.
    token = get_token_for_user(user)
    browser_context.set_extra_http_headers({"Authorization": f"Bearer {token}"})
    return browser_context
```

E na configuração:

```
WEBDRIVER_AUTH_FUNC = auth_browser_context
```

Para substituir totalmente a lógica de autenticação, herde de `superset.utils.machine_auth.MachineAuthProvider`,
sobrescreva `authenticate_browser_context()` e defina `MACHINE_AUTH_PROVIDER_CLASS` com o caminho completo da sua classe (por exemplo, `"myapp.auth.MyMachineAuthProvider"`).

<a id="refreshing-successfully-rendered-thumbnails"></a>

### Atualizando thumbnails renderizados com sucesso

Thumbnails renderizados com sucesso ficam em cache até o backend de cache expirá-los ou descartá-los.
Em backends sem expiração por TTL (por exemplo, S3), uma captura desatualizada — ou válida, mas em branco — pode
portanto ser servida indefinidamente a quem não passa `force=true`.
`THUMBNAIL_UPDATED_CACHE_TTL` dispara uma atualização quando uma requisição elegível encontra um
thumbnail renderizado com sucesso mais antigo que esse limite:

```python
from datetime import timedelta

# Recompute a successfully-rendered thumbnail once it is older than 7 days (the default,
# matching THUMBNAIL_CACHE_CONFIG's CACHE_DEFAULT_TIMEOUT).
THUMBNAIL_UPDATED_CACHE_TTL = int(timedelta(days=7).total_seconds())
```

- **Desativar:** defina `THUMBNAIL_UPDATED_CACHE_TTL = 0` (ou `None`) para desativar essa verificação de atualidade
  (o comportamento anterior). A retenção passa a depender da expiração do próprio backend de cache — ex.:
  o `CACHE_DEFAULT_TIMEOUT` do `THUMBNAIL_CACHE_CONFIG` (7 dias por padrão) —, então um thumbnail renderizado
  só é servido *indefinidamente* em um backend sem descarte, como o S3.
- **Caminhos afetados:** a verificação de atualidade vale para o endpoint de screenshot de dashboard sob demanda
  (`POST /api/v1/dashboard/<pk>/cache_dashboard_screenshot/`) e para thumbnails de dashboards
  recalculados por `superset compute-thumbnails` sem `--force`. Os endpoints de thumbnails das listas de cards, de alto tráfego,
  e o endpoint de screenshot de gráfico sob demanda ficam de fora intencionalmente e
  continuam usando a política de retenção do backend de cache. Uma atualização de dashboard sem `force=true`
  mantém a última imagem válida enquanto renderiza e durante o recuo após erros. Requisições forçadas
  simultâneas podem compartilhar uma atualização sem imagem já em andamento ou sua substituta concluída.
  Uma atualização que ainda carrega bytes antigos é substituída por uma geração sem imagem, então a
  URL de imagem da requisição forçada espera pela nova captura.
- **Imagem mantida:** uma atualização só consegue continuar servindo uma captura que o backend de cache ainda
  guarda quando ela fica desatualizada. Isso vale em backends sem expiração por TTL (por exemplo, S3), quando
  o `CACHE_DEFAULT_TIMEOUT` do `THUMBNAIL_CACHE_CONFIG` é `0`, ou quando esse timeout excede este TTL.
  Com os padrões (ambos 7 dias), um backend que descarta, como o Redis, expira a captura assim que ela
  fica desatualizada; então a atualização renderiza sem imagem, como na primeira renderização. Em um backend que
  mantém a captura, o endpoint sob demanda ainda pode encontrá-la por cerca de `CACHE_DEFAULT_TIMEOUT`
  depois que ela fica desatualizada (indefinidamente quando esse timeout é `0`); uma requisição posterior renderiza sem ela.
- **Diferença de relógio:** os timestamps do cache são horários locais sem fuso, gravados pelo host que renderizou a
  imagem; então rode os servidores web e os workers de thumbnails com o mesmo `TZ` e mantenha este TTL acima de qualquer
  diferença de relógio entre eles. Um relógio de worker adiantado em relação aos servidores web só adia a
  atualização por essa diferença; um atrasado em mais que o TTL faz toda captura nova parecer
  expirada, e cada requisição dispara outra renderização.
- **Implantação:** atualize os workers de thumbnails antes dos servidores web ao habilitar isso. Durante uma implantação mista,
  um servidor web novo pode enfileirar uma atualização que um worker antigo ignora, deixando o thumbnail desatualizado
  até a atualização do pool de workers terminar (depois disso se corrige sozinho).

<a id="etag-support-for-thumbnails"></a>

## Suporte a ETag para thumbnails

Os endpoints de thumbnails e screenshots retornam cabeçalhos de resposta `ETag` com base no digest do conteúdo em cache. Os clientes podem usar requisições condicionais para não baixar imagens que não mudaram:

```
GET /api/v1/chart/42/thumbnail/
If-None-Match: "abc123..."

→ 304 Not Modified  (if unchanged)
→ 200 OK            (with new image if changed)
```

Isso é especialmente útil para dashboards incorporados e integrações externas que consultam periodicamente screenshots atualizados — thumbnails inalterados retornam na hora, sem payload.

<a id="distributed-coordination-backend"></a>

## Backend de coordenação distribuída

O Superset suporta uma coordenação distribuída opcional (`DISTRIBUTED_COORDINATION_CONFIG`) para
operações distribuídas de alto desempenho. Essa configuração habilita:

- **Lock distribuído**: move as operações de lock do banco de metadados para o Redis, melhorando o
  desempenho e reduzindo a carga no metastore
- **Notificações orientadas a eventos**: sinais de conclusão e de aborto de tarefas são entregues por **Streams**
  do Redis, para que quem espera (join-and-wait síncrono, DAGs de dependência de tarefas, listeners de aborto) acorde quando um
  sinal chega, em vez de consultar periodicamente o banco de metadados. Como as entradas de stream são persistidas, quem
  lê um pouco atrasado, reconecta ou passa por failover ainda recebe o sinal. Sem esse
  backend, essas operações consultam periodicamente o banco de metadados.

> **Nota:** isto exige especificamente Redis ou Valkey — usa recursos específicos do Redis (Streams, pub/sub,
> `SET NX EX`) que não existem nos backends gerais do Flask-Caching.

Cada stream de sinal guarda só a entrada mais recente e recebe um TTL, para que streams de sinais de tarefas que
nunca são aguardadas não se acumulem no Redis/Valkey. Defina a janela de retenção com
`DISTRIBUTED_COORDINATION_SIGNAL_TTL` (segundos, padrão 24 horas):

```python
DISTRIBUTED_COORDINATION_SIGNAL_TTL = 24 * 60 * 60
```

<a id="configuration"></a>

### Configuração

A coordenação distribuída usa configuração no estilo do Flask-Caching, por consistência com os outros backends
de cache. Configure `DISTRIBUTED_COORDINATION_CONFIG` no `superset_config.py`:

```python
DISTRIBUTED_COORDINATION_CONFIG = {
    "CACHE_TYPE": "RedisCache",
    "CACHE_REDIS_HOST": "localhost",
    "CACHE_REDIS_PORT": 6379,
    "CACHE_REDIS_DB": 0,
    "CACHE_REDIS_PASSWORD": "",  # Optional
}
```

Para implantações com Redis Sentinel:

```python
DISTRIBUTED_COORDINATION_CONFIG = {
    "CACHE_TYPE": "RedisSentinelCache",
    "CACHE_REDIS_SENTINELS": [("sentinel1", 26379), ("sentinel2", 26379)],
    "CACHE_REDIS_SENTINEL_MASTER": "mymaster",
    "CACHE_REDIS_SENTINEL_PASSWORD": None,  # Sentinel password (if different)
    "CACHE_REDIS_PASSWORD": "",  # Redis password
    "CACHE_REDIS_DB": 0,
}
```

Para conexões SSL/TLS:

```python
DISTRIBUTED_COORDINATION_CONFIG = {
    "CACHE_TYPE": "RedisCache",
    "CACHE_REDIS_HOST": "redis.example.com",
    "CACHE_REDIS_PORT": 6380,
    "CACHE_REDIS_SSL": True,
    "CACHE_REDIS_SSL_CERTFILE": "/path/to/client.crt",
    "CACHE_REDIS_SSL_KEYFILE": "/path/to/client.key",
    "CACHE_REDIS_SSL_CA_CERTS": "/path/to/ca.crt",
}
```

Por padrão, as conexões abertas para `DISTRIBUTED_COORDINATION_CONFIG` não têm timeout de
socket. Isso pode ser sobrescrito com `CACHE_REDIS_SOCKET_TIMEOUT` e
`CACHE_REDIS_SOCKET_CONNECT_TIMEOUT`, ambos em segundos:

```python
DISTRIBUTED_COORDINATION_CONFIG = {
    "CACHE_TYPE": "RedisCache",
    "CACHE_REDIS_HOST": "localhost",
    "CACHE_REDIS_PORT": 6379,
    "CACHE_REDIS_SOCKET_TIMEOUT": 5,  # seconds
    "CACHE_REDIS_SOCKET_CONNECT_TIMEOUT": 5,  # seconds
}
```

Eles também valem para conexões `RedisSentinelCache`, cobrindo tanto as conexões com os nós
sentinel quanto a conexão com o master resolvido.

<a id="distributed-lock-ttl"></a>

### TTL do lock distribuído

Você pode configurar o TTL (tempo de vida) padrão dos locks, em segundos. Os locks expiram automaticamente após
essa duração, para evitar deadlocks causados por processos que caíram:

```python
DISTRIBUTED_LOCK_DEFAULT_TTL = 30  # Default: 30 seconds
```

Aquisições individuais de lock podem sobrescrever esse valor quando necessário.

<a id="database-only-mode"></a>

### Modo somente banco de dados

Quando `DISTRIBUTED_COORDINATION_CONFIG` não está configurado, o Superset usa operações baseadas no banco:

- **Lock**: usa a tabela KeyValue, com limpeza periódica das entradas expiradas
- **Notificações de eventos**: usa polling no banco em vez de pub/sub

Embora as operações baseadas no banco funcionem de forma confiável, o backend Redis é recomendado em implantações
de produção em que baixa latência e menos carga no banco são importantes.

**Recursos**

- [Blog: The Data Engineer's Guide to Lightning-Fast Superset Dashboards](https://preset.io/blog/the-data-engineers-guide-to-lightning-fast-apache-superset-dashboards/)
- [Blog: Accelerating Dashboards with Materialized Views](https://preset.io/blog/accelerating-apache-superset-dashboards-with-materialized-views/)
