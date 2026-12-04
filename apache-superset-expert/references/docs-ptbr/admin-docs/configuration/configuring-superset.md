<a id="configuring-superset"></a>

# Configurando o Superset

## superset_config.py

O Superset expõe centenas de parâmetros configuráveis no seu
[módulo config.py](https://github.com/apache/superset/blob/master/superset/config.py). As
variáveis e objetos expostos funcionam como uma interface pública da maior parte do que você pode querer
configurar, alterar e integrar. Nesse módulo Python você encontra todos esses
parâmetros, padrões sensatos e documentação farta em forma de comentários.

Para configurar a aplicação, crie seu próprio módulo de configuração, que
permite sobrescrever poucos ou muitos desses parâmetros. Em vez de alterar o módulo core,
defina seu próprio módulo (normalmente um arquivo chamado `superset_config.py`).
Adicione esse arquivo ao seu `PYTHONPATH` ou crie a variável de ambiente
`SUPERSET_CONFIG_PATH` com o caminho completo do `superset_config.py`.

Por exemplo, ao implantar o Superset diretamente em um sistema Linux com o
`superset_config.py` no diretório `/app`, você pode rodar:

```bash
export SUPERSET_CONFIG_PATH=/app/superset_config.py
```

Se você usa seu próprio Dockerfile com a imagem oficial do Superset como base,
pode adicionar seus overrides assim:

```bash
COPY --chown=superset superset_config.py /app/
ENV SUPERSET_CONFIG_PATH /app/superset_config.py
```

Implantações com Docker Compose tratam a configuração da aplicação de outro jeito, com convenções específicas.
Veja as [dicas e configuração do docker compose](../installation/docker-compose.md#docker-compose-tips--configuration)
para detalhes.

A seguir, um exemplo com apenas alguns dos parâmetros que você pode definir no `superset_config.py`:

```
# Superset specific config
ROW_LIMIT = 5000

# Flask App Builder configuration
# Your App secret key will be used for securely signing the session cookie
# and encrypting sensitive information on the database
# Make sure you are changing this key for your deployment with a strong key.
# Alternatively you can set it with `SUPERSET_SECRET_KEY` environment variable.
# You MUST set this for production environments or the server will refuse
# to start and you will see an error in the logs accordingly.
SECRET_KEY = 'YOUR_OWN_RANDOM_GENERATED_SECRET_KEY'

# The SQLAlchemy connection string to your database backend
# This connection defines the path to the database that stores your
# superset metadata (slices, connections, tables, dashboards, ...).
# Note that the connection information to connect to the datasources
# you want to explore are managed directly in the web UI
# The check_same_thread=false property ensures the sqlite client does not attempt
# to enforce single-threaded access, which may be problematic in some edge cases
SQLALCHEMY_DATABASE_URI = 'sqlite:////path/to/superset.db?check_same_thread=false'

# Flask-WTF flag for CSRF
WTF_CSRF_ENABLED = True
# Add endpoints that need to be exempt from CSRF protection
WTF_CSRF_EXEMPT_LIST = []
# A CSRF token that expires in 1 year
WTF_CSRF_TIME_LIMIT = 60 * 60 * 24 * 365

# Set this API key to enable Mapbox visualizations
MAPBOX_API_KEY = ''
```

> **Dica:** é comum copiar e colar [só] os trechos do
> [superset/config.py](https://github.com/apache/superset/blob/master/superset/config.py) core que
> você quer alterar, junto com os comentários relacionados, para o seu `superset_config.py`.

Todos os parâmetros e valores padrão definidos
em [superset/config.py](https://github.com/apache/superset/blob/master/superset/config.py)
podem ser alterados no seu `superset_config.py` local. Os administradores devem ler o arquivo
para entender o que pode ser configurado localmente e quais são os padrões vigentes.

Como o `superset_config.py` funciona como módulo de configuração do Flask, ele pode alterar as
configurações do próprio Flask e das extensões Flask que vêm com o Superset, como
`flask-wtf`, `flask-caching`, `flask-migrate`
e `flask-appbuilder`. Cada uma dessas extensões oferece muitas opções de configuração.
O Flask App Builder, o framework web usado pelo Superset, também tem muitas
configurações. Consulte a
[documentação do Flask App Builder](https://flask-appbuilder.readthedocs.org/en/latest/config.html)
para saber como configurá-lo.

No mínimo, você vai querer mudar `SECRET_KEY` e `SQLALCHEMY_DATABASE_URI`. Continue lendo para saber mais sobre cada um.

<a id="bigquery-fetch-memory-budget"></a>

## Orçamento de memória para buscas no BigQuery

`BQ_FETCH_MAX_MB` limita o tamanho estimado dos resultados do BigQuery buscados para
gráficos na tela e para o SQL Lab. O padrão é `200` MiB. O SQL Lab identifica
resultados truncados abaixo do limite de linhas da consulta por esse orçamento com o
fator limitante `MEMORY`. Resultados de gráficos mantêm o aviso de truncamento quando uma busca de
comparação de tempo cabe no orçamento. Mudar o orçamento também muda a
identidade de cache dos resultados renderizados de gráficos do BigQuery; entradas de cache de download são
independentes do orçamento.

O orçamento de busca também entra nas chaves de cache do executor SQL e dos valores de colunas.

Downloads CSV/XLSX/JSON de gráficos ignoram esse orçamento de memória, mas mantêm os limites de
linhas da consulta. Downloads CSV do SQL Lab também ignoram o orçamento quando a consulta é segura
para reexecutar. Uma consulta somente leitura elegível truncada por memória é executada de novo, em vez de
usar o resultado armazenado incompleto. Quando o SQL Lab não tem limite de linhas configurado
(incluindo `SQL_MAX_ROW = 0` sem `queryLimit` na API), os resultados na tela
e as exportações preservam todas as linhas permitidas por um `LIMIT` escrito pelo usuário. Nenhuma linha
extra de sondagem é adicionada ou removida nesse caso.
O SQL Lab usa apenas linhas armazenadas nos scripts a seguir, então os downloads deles
podem continuar limitados pela memória:

- Scripts com mutações de dados ou de schema detectadas, em qualquer engine (incluindo
  `LOAD DATA INTO` e `LOAD DATA OVERWRITE` do BigQuery).
- Blocos de controle de fluxo opacos em **qualquer engine**, mesmo somente leitura. Exemplos
  incluem `BEGIN SELECT 1 END; SELECT 2` e
  `BEGIN TRY SELECT 1 END TRY BEGIN CATCH SELECT 2 END CATCH` do SQL Server.
  Um corpo não interpretado pode esconder escritas que não devem rodar de novo.
- Instruções do BigQuery que não podem ser totalmente interpretadas, incluindo blocos opacos
  `IF ... ELSE ... END IF` e `BEGIN ... END`, mesmo somente leitura.

A detecção de mutações no BigQuery distingue expressões `CASE` (inclusive
chamadas `REPLACE()` nos seus ramos) de instruções procedurais `CASE` com
instruções de escrita nos ramos. Uma classificação de somente leitura não é
prova de que um bloco opaco é seguro de repetir: a exportação dele ainda precisa
de resultados armazenados, pela política acima.

Downloads em streaming recaem na exportação com buffer para esses scripts. Se o
results backend não estiver configurado, a consulta não tiver chave de resultado ou os resultados
armazenados tiverem expirado, a exportação retorna HTTP 400 explicando que o script não pode
ser reexecutado com segurança. Rode uma consulta somente leitura independente para exportar os dados.

Consultas somente leitura elegíveis rodam de novo quando os resultados armazenados não estão disponíveis (ou
estão limitados pela memória). No BigQuery, a reexecução exige instruções totalmente interpretadas, sem
mutações detectadas nem corpos de controle de fluxo opacos. Outros engines também permitem
reexecutar comandos de metadados, como `SHOW TABLES` / `SHOW TABLES FROM some_schema` do MySQL,
`SHOW server_version` do PostgreSQL e leituras KQL do Kusto: a falta de uma
AST completa, por si só, não os bloqueia, mas uma mutação detectada ou um corpo de controle de fluxo opaco
bloqueia. SQL que gera erro de interpretação continua falhando no caminho normal
de execução de consultas, antes de conectar.

Para desativar o orçamento também nos resultados na tela, defina `BQ_FETCH_MAX_MB = None`
(ou `0`) no `superset_config.py`. Downloads e resultados na tela sem limite podem
usar bem mais memória do servidor e do navegador, respectivamente.

<a id="localizing-d3-date-and-time-labels"></a>

## Localizando rótulos de data e hora do D3

`BABEL_DEFAULT_LOCALE` controla as traduções da aplicação Superset, enquanto
`D3_TIME_FORMAT` fornece nomes localizados de datas e horas às visualizações que
usam o registro de formatadores D3, inclusive o Calendar Heatmap. Configure os dois quando
quiser que a aplicação e os rótulos dos gráficos usem o mesmo locale.

`D3_TIME_FORMAT` aceita overrides parciais. Por exemplo, nomes de meses em russo
podem ser configurados no `superset_config.py` assim:

```python
BABEL_DEFAULT_LOCALE = "ru"

D3_TIME_FORMAT = {
    "months": [
        "Январь",
        "Февраль",
        "Март",
        "Апрель",
        "Май",
        "Июнь",
        "Июль",
        "Август",
        "Сентябрь",
        "Октябрь",
        "Ноябрь",
        "Декабрь",
    ],
    "shortMonths": [
        "Янв",
        "Фев",
        "Мар",
        "Апр",
        "Май",
        "Июн",
        "Июл",
        "Авг",
        "Сен",
        "Окт",
        "Ноя",
        "Дек",
    ],
}
```

> **Exemplo pt-BR:** para português, use `BABEL_DEFAULT_LOCALE = "pt_BR"` e, em `D3_TIME_FORMAT`,
> `"months": ["Janeiro", "Fevereiro", ..., "Dezembro"]` e `"shortMonths": ["Jan", "Fev", ..., "Dez"]`
> (e, se quiser, `"days"` / `"shortDays"` com os dias da semana).

Reinicie o Superset depois de alterar o `superset_config.py`, para que o frontend receba
a configuração de formatador atualizada.

<a id="csv-decimal-separators"></a>

## Separadores decimais no CSV

Exportações CSV contêm os valores dos dados, e não as strings de exibição D3 do gráfico.
Configure o delimitador e o separador decimal da exportação independentemente do idioma da
interface, no `superset_config.py`. Por exemplo (é o formato que o Excel em português espera):

```python
CSV_EXPORT = {"encoding": "utf-8-sig", "sep": ";", "decimal": ","}
```

Isso grava `12,3400` para um valor decimal do banco igual a `12.3400` e `1,25` para
um valor de ponto flutuante `1.25`, inclusive em células numéricas de colunas de objetos
mistas. A serialização CSV direta preserva a precisão Decimal e os zeros à direita.
Relatórios CSV de gráficos de tabela e tabela dinâmica, e exportações CSV pivotadas, passam
por um pós-processamento no cliente que relê os dados CSV e infere tipos
numéricos. Esses caminhos podem perder zeros à direita (por exemplo, `12.3400` vira
`12.34`, ou `12,3400` vira `12,34` com `decimal=","`). Valores de texto
como `"1.25"` mantêm o conteúdo, e a proteção contra fórmulas de planilha
continua valendo para strings. Exportações CSV em streaming usam o mesmo separador
decimal. O separador padrão continua sendo `.`.
Rótulos de linha duplicados e nomes de colunas verbosos repetidos preservam o valor de cada
célula de forma independente ao formatar e escapar as exportações CSV.

Mudar `BABEL_DEFAULT_LOCALE` ou o formato de número de um gráfico não define essas
opções de CSV. Essas configurações também não convertem células numéricas XLSX em
texto localizado; os aplicativos de planilha exibem células numéricas conforme as
configurações da pasta de trabalho e do aplicativo.

<a id="serving-translated-language-packs"></a>

## Servindo pacotes de idioma traduzidos

Carregamentos de página em idiomas diferentes do inglês precisam do catálogo de traduções do frontend (o "pacote
de idioma") disponível antes de o bundle de entrada rodar, para que as traduções estejam prontas
já na primeira renderização, em vez de competir com uma busca posterior. O Superset entrega
esse pacote como um script separado e cacheável, em vez de embuti-lo no
HTML:

```html
<script src="/language_pack/pt_BR/1a2b3c4d5e6f/script.js"></script>
```

O `spa.html` emite essa tag, apontando para a view `language_pack_script`, antes
de carregar o bundle de entrada sempre que o locale da requisição não é inglês. O
segmento `<version>` é um hash curto do conteúdo do pacote, então a URL é
endereçada por conteúdo:

- Quando a versão na URL coincide com o pacote atual do servidor, a resposta
  traz `Cache-Control: public, max-age=31536000, immutable` — o navegador
  busca o pacote daquele idioma uma vez e o reutiliza entre sessões.
- Se uma página HTML em cache referenciar uma versão que mudou desde então (ex.: após
  uma atualização de tradução ou upgrade), o endpoint continua servindo o pacote
  atual, mas com `Cache-Control: no-cache`, para que qualquer cópia guardada sob a
  URL agora desatualizada seja revalidada com o servidor antes de ser reutilizada.
- Páginas em inglês não emitem tag de script; não há pacote a carregar.

Cada worker guarda em memória o pacote e o hash de versão de um locale durante toda a
vida; então um arquivo de tradução alterado em disco não é percebido, nem
gera um novo hash de versão, até o worker reiniciar. Reinicie (ou faça rolling de)
o Superset depois de implantar uma atualização de tradução, para que os clientes recebam o novo pacote.

Esse endpoint é intencionalmente sem autenticação. Os catálogos de tradução são
conteúdo estático e público distribuído no repositório do Superset, e a página de login e
os dashboards incorporados precisam deles antes de existir uma sessão de usuário.

Se você já sobrescreve o pacote de idioma via `COMMON_BOOTSTRAP_OVERRIDES_FUNC`
(um valor `common.language_pack`, usado historicamente para contornar condições de corrida
nas traduções), esse override continua tendo precedência: o `spa.html` pula a
tag de script e usa o pacote fornecido por você.

<a id="chart-data-query-timing"></a>

## Medição de tempo das consultas de dados de gráficos

Defina `CHART_DATA_INCLUDE_TIMING = True` para acrescentar um objeto opcional e versionado de timing
a cada resultado JSON de consulta bem-sucedido retornado pela API de dados de gráficos. A configuração
é `False` por padrão, então habilitá-la é uma escolha explícita de contrato de API do
operador. Exportações de arquivos, respostas em streaming e respostas de erro HTTP não
incluem esse objeto.

```json
{
  "timing": {
    "version": 1,
    "query": {
      "query_planning_ms": 1.23,
      "cache_resolution_ms": 0.45,
      "data_acquisition_ms": null,
      "payload_assembly_ms": 0.67,
      "total_ms": 2.98
    }
  }
}
```

As durações são em milissegundos, arredondadas para duas casas decimais. Um `0.0` numérico
significa que a etapa correspondente rodou, mas ficou abaixo dessa precisão;
`null` significa que não se aplicou. Por exemplo, `data_acquisition_ms` é null em
um acerto normal de cache do dataframe, enquanto resultados só de metadados têm valores nulos nas fases
e um total numérico.

As fases têm responsabilidades fixas: `query_planning_ms` inclui a renderização Jinja,
a transformação de segurança em nível de linha e a identidade de cache; `cache_resolution_ms`
inclui busca no cache, política de compatibilidade, desserialização e reidratação;
`data_acquisition_ms` inclui o trabalho no banco e as dependências de anotações; e
`payload_assembly_ms` inclui a montagem da resposta e o fallback de moeda AUTO.

`total_ms` é medido sobre um intervalo contínuo de execução por consulta. Ele
contém as etapas expostas e trabalho não atribuído, como a persistência do cache de resultados
da consulta; por isso não é a soma dos valores das fases. A persistência do cache de query context
fica de fora. O total também exclui a interpretação da requisição,
a autorização, o trabalho de totais de contribuição antes do laço por consulta, o pós-processamento
no cliente, a serialização JSON, a transferência pela rede e a execução assíncrona do produtor em
segundo plano. Campos opcionais aditivos podem manter a versão 1; renomear,
remover ou mudar a semântica de um campo exige uma nova versão.

<a id="tagging-queries-in-the-databases-query-log"></a>

## Marcando consultas no log de consultas do banco

Defina `QUERY_LOG_COMMENT_FUNC` para marcar cada consulta que o Superset envia com o usuário,
dashboard e gráfico para os quais ela rodou. O ClickHouse (`clickhousedb://`) guarda a marcação em
`system.query_log.log_comment`, inclusive nas consultas de shard de tabelas Distributed,
e a mostra nas consultas em execução em `system.processes`.

```python
# superset_config.py
import json


def QUERY_LOG_COMMENT_FUNC(database, context):
    return json.dumps({"app": "superset", **context})
```

A função recebe o `Database` e um dict com as chaves que se aplicarem
entre estas:

- `user`: o nome de usuário do Superset
- `dashboard_id` e `chart_id`: de dashboards, Explore, exportações de gráficos,
  relatórios e aquecimento de cache
- `report_id`: o alerta ou relatório que rodou a consulta, incluindo o SQL do alerta e
  as consultas de CSV e screenshot
- `sqllab_query_id`: a consulta do SQL Lab

Consultas assíncronas de gráficos (`GLOBAL_ASYNC_QUERIES`) levam o mesmo contexto até o
worker Celery.

Ela retorna a string a enviar, ou `None` para não enviar nada naquela consulta. A
configuração tem padrão `None`, que não envia nada.

```sql
SELECT
    event_time,
    JSONExtractString(log_comment, 'user') AS superset_user,
    JSONExtractUInt(log_comment, 'dashboard_id') AS dashboard_id,
    JSONExtractUInt(log_comment, 'chart_id') AS chart_id,
    JSONExtractUInt(log_comment, 'report_id') AS report_id,
    query_duration_ms,
    read_rows
FROM system.query_log
WHERE type = 'QueryFinish' AND JSONExtractString(log_comment, 'app') = 'superset'
ORDER BY event_time DESC
```

- O usuário é o usuário logado no Superset. Os ids de dashboard e gráfico vêm
  da requisição, então trate-os como uma indicação, e não como registro de auditoria.
- Qualquer pessoa que consiga ler `system.query_log` vê esses valores; então deixe `user`
  fora da string retornada se os nomes de usuário não devem ficar visíveis ali.
- Resultados servidos pelo cache do Superset nunca chegam ao banco; então o log
  mostra as consultas que rodaram, e não todas as visualizações de gráficos.
- Consultas de metadados (listas de schemas, tabelas e colunas) não são marcadas.
- O ClickHouse recusa a configuração para um usuário com `readonly = 1`; então o Superset
  a pula e registra um aviso. Para permitir só essa configuração, dê ao usuário um
  settings profile com
  `SETTINGS readonly = 1, log_comment CHANGEABLE_IN_READONLY`.
- Quando a função retorna um valor, ele substitui um `log_comment` definido na
  URI de conexão.

<a id="specifying-a-secret_key"></a>

## Definindo uma SECRET_KEY

<a id="adding-an-initial-secret_key"></a>

### Adicionando uma SECRET_KEY inicial

O Superset exige uma SECRET_KEY definida pelo usuário para iniciar. Essa exigência foi [adicionada na versão 2.1.0 para forçar configurações seguras](https://preset.io/blog/superset-security-update-default-secret_key-vulnerability/). Adicione uma SECRET_KEY forte ao seu `superset_config.py`, assim:

```python
SECRET_KEY = 'YOUR_OWN_RANDOM_GENERATED_SECRET_KEY'
```

Você pode gerar uma chave forte e segura com `openssl rand -base64 42`.

Como alternativa, você pode definir a chave secreta com a variável de ambiente `SUPERSET_SECRET_KEY`:

Em um sistema Unix, como Linux ou macOS, rode o seguinte comando no terminal:

```bash
export SUPERSET_SECRET_KEY=$(openssl rand -base64 42)
```

> **Cuidado — use uma chave secreta forte:** essa chave é usada para assinar com segurança os cookies de sessão e criptografar informações sensíveis guardadas no banco de metadados da aplicação Superset.
> Sua implantação precisa usar uma chave complexa e única.

<a id="rotating-to-a-newer-secret_key"></a>

### Fazendo a rotação para uma SECRET_KEY nova

Se quiser mudar sua SECRET_KEY existente, adicione a SECRET_KEY atual ao seu `superset_config.py` como
`PREVIOUS_SECRET_KEY =` e informe a nova como `SECRET_KEY =`. Você pode ver a SECRET_KEY atual com estes
comandos — se rodar o Superset com Docker, execute-os dentro do contêiner da aplicação Superset:

```python
superset shell
from flask import current_app; print(current_app.config["SECRET_KEY"])
```

Salve o `superset_config.py` com esses valores e depois rode `superset re-encrypt-secrets`.

<a id="revealing-the-ending-of-stored-database-secrets"></a>

## Revelando o final de segredos de banco armazenados

O campo Secure extra de uma conexão de banco fica mascarado depois de salvo, então um
editor não consegue saber qual token ou chave está armazenado, por exemplo após uma rotação.
Defina `ENCRYPTED_EXTRA_HINT_CHARS` para permitir que editores revelem os últimos caracteres de
cada segredo armazenado:

```python
ENCRYPTED_EXTRA_HINT_CHARS = 5
```

O padrão, `0`, desliga o recurso. Quando maior que zero, o final de
cada segredo armazenado em um caminho sensível do engine pode ser pedido ao
endpoint abaixo. O modal de edição do banco então mostra um campo por segredo mascarado,
com um ícone de olho que revela o final sob demanda.

- No máximo 25% de um valor é revelado: um valor menor que quatro vezes o
  número de caracteres configurado não revela nada, e seu tamanho também não é
  informado.
- Para uma chave privada PEM, o final vem do corpo base64, sem o
  rodapé fixo, as quebras de linha ou o padding.
- Um JWT armazenado também mostra quando expira, lido da claim `exp` sem
  verificar a assinatura; nenhuma outra claim é lida. O aviso exibido quando o
  modal abre com um JWT expirado ou perto de expirar não depende desta configuração:
  ele lê a expiração de `GET /api/v1/database/<pk>/connection`.
- Os finais vêm de
  `GET /api/v1/database/<pk>/encrypted_extra_hints/`, que exige a mesma
  permissão de editar o banco. Cada chamada é registrada no log de eventos.

<a id="setting-up-a-production-metadata-database"></a>

## Configurando um banco de metadados de produção

O Superset precisa de um banco para guardar as informações que gerencia, como as definições de
gráficos, dashboards e muitas outras coisas.

Por padrão, o Superset é configurado para usar o [SQLite](https://www.sqlite.org/),
um banco autocontido, em arquivo único, que oferece um jeito simples e rápido de começar
(sem exigir instalação). Porém, em ambientes de produção,
o uso do SQLite é fortemente desaconselhado por motivos de segurança, escalabilidade e integridade dos dados.
É importante usar só os engines de banco suportados e considerar usar um engine
em um host ou contêiner separado.

Quando a poda da auditoria de purgas está habilitada em um banco de metadados SQLite, o SQLite 3.25+
usa consultas com janela. Versões mais antigas ou desconhecidas do SQLite usam consultas
correlacionadas com o predecessor; meça o custo da poda no backend escolhido antes de habilitá-la.

O Superset suporta os seguintes engines/versões de banco:

| Engine de banco                           | Versões suportadas                                                                                               |
| ----------------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| [PostgreSQL](https://www.postgresql.org/) | Testado regularmente contra o PostgreSQL 17 (veja docker-compose.yml). Outras versões do PostgreSQL com suporte ativo devem funcionar, mas não são cobertas pela CI. |
| [MySQL](https://www.mysql.com/)           | 5.7, 8.X                                                                                                         |

Use os seguintes drivers de banco e strings de conexão:

| Banco                                     | Pacote PyPI               | String de conexão                                                      |
| ----------------------------------------- | ------------------------- | ---------------------------------------------------------------------- |
| [PostgreSQL](https://www.postgresql.org/) | `pip install psycopg2`    | `postgresql://<UserName>:<DBPassword>@<Database Host>/<Database Name>` |
| [MySQL](https://www.mysql.com/)           | `pip install mysqlclient` | `mysql://<UserName>:<DBPassword>@<Database Host>/<Database Name>`      |

> **Dica:** configurar adequadamente o repositório de metadados está fora do escopo desta documentação. Recomendamos
> usar um serviço gerenciado, como o [Amazon RDS](https://aws.amazon.com/rds/) ou os
> [Google Cloud Databases](https://cloud.google.com/products/databases?hl=en), que cuidam do
> serviço, da infraestrutura de suporte e da estratégia de backup.

Para configurar o metastore do Superset, defina a chave `SQLALCHEMY_DATABASE_URI` no `superset_config`
com a string de conexão adequada.

<a id="running-on-a-wsgi-http-server"></a>

## Rodando em um servidor HTTP WSGI

Embora você possa rodar o Superset com NGINX ou Apache, recomendamos usar o Gunicorn em modo assíncrono. Isso
dá uma concorrência impressionante e é bem fácil de instalar e configurar. Consulte a
documentação da tecnologia de sua preferência para montar esta aplicação WSGI Flask de um jeito que funcione
bem no seu ambiente. Aqui está uma configuração assíncrona que funciona bem em produção:

```
      -w 10 \
      -k gevent \
      --worker-connections 1000 \
      --timeout 120 \
      -b  0.0.0.0:6666 \
      --limit-request-line 0 \
      --limit-request-field_size 0 \
      --statsd-host localhost:8125 \
      "superset.app:create_app()"
```

Consulte a [documentação do Gunicorn](https://docs.gunicorn.org/en/stable/design.html) para mais
informações. _O servidor web de desenvolvimento (`superset run` ou `flask run`) não se destina
a uso em produção._

Se você não usa o Gunicorn, talvez queira desativar o `flask-compress` definindo
`COMPRESS_REGISTER = False` no seu `superset_config.py`.

Atualmente, o SDK Python do Google BigQuery não é compatível com o `gevent`, por causa de monkeypatching dinâmico que o `gevent` faz na biblioteca core do Python.
Então, quando você usa o datasource `BigQuery` no Superset, precisa usar um tipo de worker do `gunicorn` diferente de `gevent`.

<a id="https-configuration"></a>

## Configuração de HTTPS

Você pode configurar o HTTPS antes da aplicação, via balanceador de carga ou proxy reverso (como o nginx), fazendo o offloading de SSL/TLS antes de o tráfego chegar ao Superset. Nesse arranjo, o tráfego local de um worker Celery tirando um snapshot de gráfico para Alertas e Relatórios pode acessar o Superset por uma URL `http://`, atrás do ponto de entrada.
Você também pode configurar [SSL no Gunicorn](https://docs.gunicorn.org/en/stable/settings.html#ssl) (o servidor web Python) se usar uma imagem Docker oficial do Superset.

<a id="configuration-behind-a-load-balancer"></a>

## Configuração atrás de um balanceador de carga

Se você roda o Superset atrás de um balanceador de carga ou proxy reverso (ex.: NGINX ou ELB na AWS), talvez
precise de um endpoint de health check para o balanceador saber se a sua instância do Superset
está rodando. Ele fica em `/health`, que retorna uma resposta 200 contendo "OK"
se o servidor web estiver rodando.

As rotas do blueprint de health, incluindo `/health`, `/healthcheck`, `/ping` e
`/version`, ficam isentas da troca de senha obrigatória. Mesmo com
`ENABLE_FORCE_PASSWORD_CHANGE = True`, uma sonda com cookie de sessão de um usuário
com troca de senha pendente recebe a resposta normal da rota, e não um
redirecionamento para a troca de senha na página de perfil. Essa isenção não contorna outras verificações
de segurança nem muda quais detalhes de versão o usuário pode ver.

Se o balanceador de carga inserir os cabeçalhos `X-Forwarded-For/X-Forwarded-Proto`, defina
`ENABLE_PROXY_FIX = True` no arquivo de configuração do Superset (`superset_config.py`) para extrair e usar
esses cabeçalhos.

Se o proxy reverso for usado para fornecer criptografia SSL, pode ser necessária uma definição explícita de
`X-Forwarded-Proto`. No servidor web Apache, isso pode ser definido assim:

```
RequestHeader set X-Forwarded-Proto "https"
```

<a id="configuring-the-application-root"></a>

## Configurando a raiz da aplicação

_Atenção: este recurso está em BETA._

O Superset suporta rodar a aplicação em um caminho que não seja a raiz. O prefixo do caminho
raiz pode ser especificado de três formas:

- Customizando o [entrypoint do Flask](https://github.com/apache/superset/blob/master/superset/app.py#L29),
  passando a variável `superset_app_root`; ou
- Definindo a variável de ambiente `SUPERSET_APP_ROOT` com o prefixo desejado; ou
- Definindo a configuração `APPLICATION_ROOT` no seu arquivo `superset_config.py`.

O prefixo deve começar com `/`.

<a id="customizing-the-flask-entrypoint"></a>

### Customizando o entrypoint do Flask

Para configurar um prefixo, ex.: `/analytics`, passe o argumento `superset_app_root` para
`create_app` ao chamar o flask run, seja pela variável de ambiente `FLASK_APP`:

```sh
FLASK_APP="superset:create_app(superset_app_root='/analytics')"
```

ou como parte do argumento `--app` do `flask run`:

```sh
flask --app "superset.app:create_app(superset_app_root='/analytics')"
```

<a id="docker-builds"></a>

### Builds Docker

A configuração de desenvolvimento do [docker compose](../installation/docker-compose.md#configuring-further)
inclui uma variável de ambiente adicional,
[`SUPERSET_APP_ROOT`](https://github.com/apache/superset/blob/master/docker/.env),
para simplificar a configuração de um caminho raiz diferente do padrão em todos os serviços.

Em `docker/.env-local`, defina `SUPERSET_APP_ROOT` com o prefixo desejado e depois suba os
serviços com `docker compose up --detach`.

### Swagger UI

Por padrão, o Swagger UI e a especificação OpenAPI do Superset (habilitados via `FAB_API_SWAGGER_UI`) são
servidos pelo Flask-AppBuilder e não levam em conta um prefixo `APPLICATION_ROOT` diferente da raiz. Se
você roda o Superset atrás de um prefixo de URL e quer que o Swagger UI e a especificação OpenAPI
resolvam corretamente, defina:

```python
FAB_API_SWAGGER_UI_SUPERSET_APP_ROOT = True
```

no seu `superset_config.py`. Isso serve um Swagger UI e uma especificação OpenAPI cientes do `APPLICATION_ROOT`
em `/swagger/<version>` e `/api/<version>/_openapi`, respectivamente, resolvidos
pelo prefixo configurado. Essa flag só tem efeito quando `FAB_API_SWAGGER_UI` também
está habilitado, e tem padrão `False`.

<a id="custom-oauth2-configuration"></a>

## Configuração customizada de OAuth2

O Superset é construído sobre o Flask-AppBuilder (FAB), que suporta vários provedores de fábrica
(GitHub, Twitter, LinkedIn, Google, Azure etc.). Além desses, o Superset pode ser configurado para se conectar
a outras implementações de servidor de autorização OAuth2 que suportem a autorização "code".

Garanta que o pacote pip [`Authlib`](https://authlib.org/) esteja instalado no servidor web.

Primeiro, configure a autorização no `superset_config.py` do Superset.

```python
from flask_appbuilder.security.manager import AUTH_OAUTH

# Set the authentication type to OAuth
AUTH_TYPE = AUTH_OAUTH

OAUTH_PROVIDERS = [
    {   'name':'egaSSO',
        'token_key':'access_token', # Name of the token in the response of access_token_url
        'icon':'fa-address-card',   # Icon for the provider
        'remote_app': {
            'client_id':'myClientId',  # Client Id (Identify Superset application)
            'client_secret':'MySecret', # Secret for this Client Id (Identify Superset application)
            'client_kwargs':{
                'scope': 'read'               # Scope for the Authorization
            },
            'access_token_method':'POST',    # HTTP Method to call access_token_url
            'access_token_params':{        # Additional parameters for calls to access_token_url
                'client_id':'myClientId'
            },
            'jwks_uri':'https://myAuthorizationServe/adfs/discovery/keys', # may be required to generate token
            'access_token_headers':{    # Additional headers for calls to access_token_url
                'Authorization': 'Basic Base64EncodedClientIdAndSecret'
            },
            'api_base_url':'https://myAuthorizationServer/oauth2AuthorizationServer/',
            'access_token_url':'https://myAuthorizationServer/oauth2AuthorizationServer/token',
            'authorize_url':'https://myAuthorizationServer/oauth2AuthorizationServer/authorize'
        }
    }
]

# Will allow user self registration, allowing to create Flask users from Authorized User
AUTH_USER_REGISTRATION = True

# The default user self registration role
AUTH_USER_REGISTRATION_ROLE = "Public"
```

Caso queira atribuir o papel `Admin` no registro de novos usuários, faça assim:

```python
AUTH_USER_REGISTRATION_ROLE = "Admin"
```

Se você esbarrar no [problema](https://github.com/apache/superset/issues/13243) de não conseguir listar usuários nas configurações da página principal do Superset, mesmo um usuário recém-registrado tendo o papel `Admin`, rode `superset init` de novo para sincronizar as permissões necessárias. Abaixo está o comando para rodar `superset init` de novo com o docker compose.

```
docker-compose exec superset superset init
```

Depois, crie um `CustomSsoSecurityManager` que estende `SupersetSecurityManager` e sobrescreve
`oauth_user_info`:

```python
import logging
from superset.security import SupersetSecurityManager

class CustomSsoSecurityManager(SupersetSecurityManager):

    def oauth_user_info(self, provider, response=None):
        logging.debug("Oauth2 provider: {0}.".format(provider))
        if provider == 'egaSSO':
            # As example, this line request a GET to base_url + '/' + userDetails with Bearer  Authentication,
    # and expects that authorization server checks the token, and response with user details
            me = self.appbuilder.sm.oauth_remotes[provider].get('userDetails').data
            logging.debug("user_data: {0}".format(me))
            return { 'name' : me['name'], 'email' : me['email'], 'id' : me['user_name'], 'username' : me['user_name'], 'first_name':'', 'last_name':''}
    ...
```

Esse arquivo precisa ficar no mesmo diretório do `superset_config.py`, com o nome
`custom_sso_security_manager.py`. Por fim, adicione as 2 linhas a seguir ao `superset_config.py`:

```
from custom_sso_security_manager import CustomSsoSecurityManager
CUSTOM_SECURITY_MANAGER = CustomSsoSecurityManager
```

**Notas**

- A URL de redirecionamento será `https://<superset-webserver>/oauth-authorized/<provider-name>`
  ao configurar um provedor de autorização OAuth2, se necessário. Por exemplo, a URL de redirecionamento será
  `https://<superset-webserver>/oauth-authorized/egaSSO` para a configuração acima.

- Quando `OAUTH_PROVIDERS` contém exatamente um provedor, a página de login pula a escolha do provedor e
  manda os usuários direto para o login desse provedor. Depois do logout, os usuários caem na página de login
  e são mandados ao provedor de novo, que pode autenticá-los de volta na hora enquanto a sessão deles no
  provedor estiver ativa. Defina `LOGOUT_REDIRECT_URL`, ou sobrescreva `logout` em uma view OAuth customizada como em
  [Configuração de OAuth](../security/oauth.md), para mandá-los a outro lugar ou encerrar a sessão no provedor.

- Se um servidor de autorização OAuth2 suportar OpenID Connect 1.0, você pode configurar apenas a URL do
  documento de configuração, sem informar `api_base_url`, `access_token_url`, `authorize_url` e outras
  opções obrigatórias, como endpoint de user info, jwks uri etc. Por exemplo:

  ```python
  OAUTH_PROVIDERS = [
    {   'name':'egaSSO',
        'token_key':'access_token', # Name of the token in the response of access_token_url
        'icon':'fa-address-card',   # Icon for the provider
        'remote_app': {
            'client_id':'myClientId',  # Client Id (Identify Superset application)
            'client_secret':'MySecret', # Secret for this Client Id (Identify Superset application)
            'server_metadata_url': 'https://myAuthorizationServer/.well-known/openid-configuration'
        }
    }
  ]
  ```

<a id="pkce-support"></a>

### Suporte a PKCE

Para clientes OAuth2 públicos que não conseguem guardar um client secret com segurança, habilite o Proof Key for Code Exchange (PKCE) adicionando `code_challenge_method` à configuração `remote_app`:

```python
OAUTH_PROVIDERS = [
    {
        'name': 'myProvider',
        'remote_app': {
            'client_id': 'myClientId',
            'client_secret': 'mySecret',  # may be empty for pure public clients
            'code_challenge_method': 'S256',  # enables PKCE
            'server_metadata_url': 'https://myAuthorizationServer/.well-known/openid-configuration'
        }
    }
]
```

O PKCE (`S256`) é recomendado em todos os fluxos OAuth2, mesmo com client secret, pois protege contra ataques de interceptação do código de autorização.

Para um exemplo completo com Keycloak (PKCE, mapeamento de grupos para papéis, negação de acesso e logout único), veja [Configuração de OAuth](../security/oauth.md).

<a id="ldap-authentication"></a>

## Autenticação LDAP

O FAB suporta autenticar as credenciais dos usuários em um servidor LDAP.
Para usar LDAP, é preciso instalar o pacote [python-ldap](https://www.python-ldap.org/en/latest/installing.html).
Veja a [documentação LDAP do FAB](https://flask-appbuilder.readthedocs.io/en/latest/security.html#authentication-ldap)
para detalhes.

<a id="mapping-ldap-or-oauth-groups-to-superset-roles"></a>

## Mapeando grupos LDAP ou OAUTH para papéis do Superset

`AUTH_ROLES_MAPPING`, no Flask-AppBuilder, é um dicionário que mapeia nomes de grupos LDAP/OAUTH para papéis do FAB.
Ele é usado para atribuir papéis a usuários que se autenticam via LDAP ou OAuth.

<a id="mapping-oauth-groups-to-superset-roles"></a>

### Mapeando grupos OAUTH para papéis do Superset

O dicionário `AUTH_ROLES_MAPPING` a seguir mapeia o grupo OAUTH "superset_users" para os papéis "Gamma" e "Alpha" do Superset, e o grupo OAUTH "superset_admins" para o papel "Admin".

```python
AUTH_ROLES_MAPPING = {
"superset_users": ["Gamma","Alpha"],
"superset_admins": ["Admin"],
}
```

<a id="mapping-ldap-groups-to-superset-roles"></a>

### Mapeando grupos LDAP para papéis do Superset

O dicionário `AUTH_ROLES_MAPPING` a seguir mapeia o DN LDAP "cn=superset_users,ou=groups,dc=example,dc=com" para os papéis "Gamma" e "Alpha" do Superset, e o DN LDAP "cn=superset_admins,ou=groups,dc=example,dc=com" para o papel "Admin".

```python
AUTH_ROLES_MAPPING = {
"cn=superset_users,ou=groups,dc=example,dc=com": ["Gamma","Alpha"],
"cn=superset_admins,ou=groups,dc=example,dc=com": ["Admin"],
}
```

Nota: isso exige que `AUTH_LDAP_SEARCH` esteja definido. Para mais detalhes, veja a [documentação de segurança do FAB](https://flask-appbuilder.readthedocs.io/en/latest/security.html).

<a id="syncing-roles-at-login"></a>

### Sincronizando papéis no login

Você também pode usar a variável de configuração `AUTH_ROLES_SYNC_AT_LOGIN` para controlar com que frequência o Flask-AppBuilder sincroniza os papéis do usuário com os grupos LDAP/OAUTH. Se `AUTH_ROLES_SYNC_AT_LOGIN` for True, o Flask-AppBuilder sincroniza os papéis do usuário a cada login. Se for False, o Flask-AppBuilder só sincroniza os papéis no primeiro registro do usuário.

<a id="flask-app-configuration-hook"></a>

## Hook de configuração do app Flask

`FLASK_APP_MUTATOR` é uma função de configuração que pode ser fornecida no seu ambiente; ela recebe
o objeto app e pode alterá-lo como quiser. Por exemplo, adicione `FLASK_APP_MUTATOR` ao seu
`superset_config.py` para definir a expiração do cookie de sessão em 24 horas:

```python
from flask import session
from flask import Flask


def make_session_permanent():
    '''
    Enable maxAge for the cookie 'session'
    '''
    session.permanent = True

# Set up max age of session to 24 hours
PERMANENT_SESSION_LIFETIME = timedelta(hours=24)
def FLASK_APP_MUTATOR(app: Flask) -> None:
    app.before_request_funcs.setdefault(None, []).append(make_session_permanent)
```

<a id="reacting-to-chart-dashboard-and-canvas-creation"></a>

## Reagindo à criação de gráficos, dashboards e canvas

`AFTER_ASSET_CREATE` é um hook opcional que roda depois que um gráfico, dashboard ou
canvas é criado, permitindo que as implantações reajam a novos ativos sem fazer fork dos
comandos ou views de criação — por exemplo, para categorizar automaticamente o ativo, gravar
uma entrada de auditoria ou disparar uma notificação.

O hook recebe a instância do modelo e a string do tipo de ativo (`"chart"`,
`"dashboard"` ou `"canvas"`). Ramifique pelo tipo de ativo em vez de supor um
formato de modelo: um hook que lê `slice_name` ou `dashboard_title` em algo
que não é gráfico gera exceção a cada criação de canvas e, como o hook roda
dentro da transação de criação, isso cancela a criação.

```python
# superset_config.py
from superset import db


def _after_asset_create(model, asset_type):
    # The model is pending in the session but may not be flushed yet, so
    # flush first if you need database-assigned fields like ``id``.
    db.session.flush()
    # Only read fields the asset type actually has: a chart has
    # ``slice_name``, a dashboard ``dashboard_title``, a canvas ``title``.
    audit_log.write(f"{asset_type} {model.id} created by {model.created_by}")


AFTER_ASSET_CREATE = _after_asset_create
```

O padrão é `None`, que não faz nada: sem nada configurado, a criação de gráficos,
dashboards e canvas se comporta exatamente como antes de este hook
existir.

O hook roda antes de a transação de banco em volta ser confirmada; então uma
exceção lançada dentro dele aborta a criação do ativo, enquanto o trabalho
feito fora da sessão (uma gravação de auditoria externa, uma notificação) não é
desfeito se a transação for revertida depois. Mantenha-o rápido e com
poucos efeitos colaterais, e evite lançar exceções, a menos que queira cancelar a
criação. O modelo pode não ter sido enviado ao banco (flush) quando o hook é chamado (o comando de criação
de gráficos nunca faz flush antes); então `id`, `created_by` e outros
campos atribuídos pelo banco ainda podem ser `None`, a menos que o próprio hook faça flush da
sessão, como no exemplo acima.

O hook dispara para qualquer gráfico, dashboard ou canvas criado pela API REST
(incluindo o Save As do Explore) e para dashboards em branco criados pelo botão
"+ New dashboard" da interface. Gráficos gerados pelo MCP passam pelo mesmo caminho, mas
dashboards gerados pelo MCP atualmente montam o dashboard diretamente e pulam o
hook. O endpoint de cópia de dashboards (`POST /api/v1/dashboard/<id>/copy/`) também
o ignora, já que clona o dashboard diretamente, sem passar pelo
comando de criação. Os endpoints de importação de gráficos, dashboards e ativos em massa
(`POST /api/v1/chart/import/`, `POST /api/v1/dashboard/import/` e
`POST /api/v1/assets/import/`) criam ativos via `import_from_dict` e também pulam
o hook.

<a id="carrying-extra-data-through-chart-and-dashboard-exports"></a>

## Levando dados extras nas exportações de gráficos e dashboards

As implantações costumam anexar metadados próprios a gráficos e dashboards — um time
responsável, uma entrada de catálogo, um centro de custo — e precisam que eles sobrevivam a uma ida e volta de
exportação/importação entre ambientes. `EXTRA_ASSET_EXPORT_FIELDS` e
`EXTRA_ASSET_IMPORT_HANDLER` permitem isso sem fazer fork dos comandos de exportação.

O hook de exportação recebe o modelo e o tipo de ativo (`"chart"` ou `"dashboard"`)
e retorna um mapeamento, que é serializado sob a chave `extra` do YAML do ativo.
O hook de importação recebe o modelo, o tipo de ativo e esse mesmo mapeamento,
depois que o ativo existe e tem id:

```python
# superset_config.py
def _export_fields(model, asset_type):
    return {"owning_team": lookup_team(model)}


def _import_handler(model, asset_type, extra):
    if team := extra.get("owning_team"):
        assign_team(model, team)


EXTRA_ASSET_EXPORT_FIELDS = _export_fields
EXTRA_ASSET_IMPORT_HANDLER = _import_handler
```

O YAML exportado então traz:

```yaml
slice_name: Revenue by region
...
extra:
  owning_team: analytics-platform
```

Algumas coisas que vale saber:

- **Os dois hooks são opcionais e têm padrão `None`.** Sem nenhum configurado,
os arquivos exportados ficam idênticos, byte a byte, ao que eram antes, e as importações se comportam
da mesma forma.
- **Tudo fica sob a chave única `extra`.** Os schemas de importação rejeitam
campos de nível superior desconhecidos; então agrupar sob `extra` mantém esse rigor
e deixa você livre para mudar o formato do seu próprio payload depois.
- **Um hook de exportação que retorna `None` ou um mapeamento vazio não grava nada**; então
ativos sem seus metadados não ganham um bloco `extra` vazio.
- **O handler de importação roda depois de o ativo ser criado ou atualizado**, o que significa
que você pode contar com `model.id`. Lançar exceção nele faz a importação falhar.

<a id="customizing-the-landing-page-index-view"></a>

## Customizando a página inicial (index view)

A página servida em `/` é renderizada por uma index view. Por padrão, o Superset registra a
`SupersetIndexView`, que redireciona para `/superset/welcome/` e também adiciona o
handler de locale `/lang/<locale>`. Você pode substituí-la pela sua própria view, por exemplo
para mandar os usuários direto a um dashboard específico ou a uma lista de gráficos.

Defina `FAB_INDEX_VIEW` com o **caminho pontilhado importável** da sua classe de view. O Flask-AppBuilder
resolve isso na inicialização da aplicação e usa no lugar do padrão:

```python
# my_overrides.py — must be importable on the PYTHONPATH
from flask import redirect
from superset.initialization import SupersetIndexView
from superset.superset_typing import FlaskResponse
from flask_appbuilder import expose


class MyIndexView(SupersetIndexView):
    @expose("/")
    def index(self) -> FlaskResponse:
        return redirect("/chart/list/")
```

```python
# superset_config.py
FAB_INDEX_VIEW = "my_overrides.MyIndexView"
```

Algumas coisas que costumam confundir:

- **Herde de `SupersetIndexView`, e não da `IndexView` simples do Flask-AppBuilder.** Herdar
  mantém o tratamento de locale `/lang/<locale>` do Superset; substituí-la por uma `IndexView` simples
  descarta silenciosamente esse comportamento.
- **A classe precisa ser importável como um módulo de verdade.** `FAB_INDEX_VIEW` é resolvido
  importando o caminho pontilhado, o que independe de como o próprio `superset_config.py` é
  carregado. O Superset só copia nomes em **maiúsculas** do `superset_config.py` para a sua
  configuração de execução; então uma referência `FAB_INDEX_VIEW = "superset_config.MyIndexView"` só funciona
  se o próprio `superset_config` for importável por esse nome no `PYTHONPATH`. Se você carrega a
  configuração via `SUPERSET_CONFIG_PATH` (um caminho de arquivo arbitrário), coloque a view em um módulo
  importável separado e referencie esse módulo.
- **Não defina `appbuilder.indexview` no `FLASK_APP_MUTATOR`.** O mutator roda depois de
  as rotas já estarem registradas, então a atribuição não tem efeito na rota `/`. Use
  `FAB_INDEX_VIEW`.

## Feature flags

Para atender a um conjunto diverso de usuários, o Superset tem alguns recursos que não vêm habilitados por padrão. Por
exemplo, alguns usuários têm restrições de segurança mais fortes, e outros não. Então o Superset
permite habilitar ou desabilitar alguns recursos por configuração. Quem desenvolve recursos pode adicionar funcionalidades
opcionais ao Superset, que só afetarão um subconjunto dos usuários.

Você pode habilitar ou desabilitar recursos com flags no `superset_config.py`:

```python
FEATURE_FLAGS = {
    'PRESTO_EXPAND_DATA': False,
}
```

A lista atual de feature flags está na documentação de [Feature flags](feature-flags.md).

<a id="security-configuration"></a>

## Configuração de segurança

### HASH_ALGORITHM

Controla o algoritmo de hash usado em checksums internos e chaves de cache (thumbnails, chaves de cache etc.). O padrão é `sha256`, que atende a ambientes com requisitos de conformidade mais rígidos (ex.: FedRAMP). Defina como `md5` para manter o comportamento legado de implantações antigas do Superset:

```python
HASH_ALGORITHM = "sha256"  # default; set to "md5" for legacy behavior
```

Uma lista complementar, `HASH_ALGORITHM_FALLBACKS` (padrão: `["md5"]`), permite que buscas por UUID recaiam em algoritmos antigos, possibilitando uma migração gradual sem quebrar entradas existentes. Defina como `[]` para o modo estrito (usar só `HASH_ALGORITHM`).

> **Nota:** essa configuração afeta apenas operações internas do Superset, e não senhas de usuários nem tokens de autenticação. Mudá-la em uma implantação existente pode invalidar valores em cache, mas não exige migração do banco.

<a id="self-service-password-recovery"></a>

### Recuperação de senha pelo próprio usuário

Com `AUTH_TYPE = AUTH_DB`, os usuários podem redefinir uma senha esquecida pela página de login. O Superset envia por e-mail um link de uso único que expira após `token_ttl_minutes` (30 por padrão); abri-lo permite escolher uma nova senha, que passa pelo `FAB_PASSWORD_COMPLEXITY_VALIDATOR` configurado e encerra todas as sessões de navegador existentes da conta. Tokens de acesso da API obtidos em `/api/v1/security/login` não são revogados e continuam válidos até expirarem.

O fluxo vem desligado por padrão. Ele precisa de configurações `SMTP_*` funcionando e de um endereço público para os links:

```python
AUTH_PASSWORD_RECOVERY = {
    "enabled": True,
    # The address users reach Superset at. Links are never built from the
    # request's Host header. Falls back to WEBDRIVER_BASEURL_USER_FRIENDLY.
    "base_url": "https://superset.example.com/",
    # How long a reset link stays valid. Capped at 24 hours (1440); a value
    # that is not a positive whole number falls back to 30.
    "token_ttl_minutes": 30,
    # Flask-Limiter limit per client address, applied when RATELIMIT_ENABLED is on.
    "rate_limit": "5 per 15 minutes",
    # Minimum time between two recovery emails to the same address.
    "resend_cooldown_seconds": 120,
}
```

O limite de taxa tem como chave o endereço do cliente. Atrás de um proxy reverso ou balanceador de carga, esse é o endereço do proxy, a menos que `ENABLE_PROXY_FIX` esteja ligado, e, com o armazenamento padrão `memory://`, cada worker conta separadamente; defina `RATELIMIT_STORAGE_URI` com um backend compartilhado, como o Redis, para um limite válido em toda a implantação. O intervalo mínimo de reenvio por endereço fica no banco de metadados e não depende de nenhuma dessas configurações.

As chaves que você omitir mantêm seus padrões, assim como `token_ttl_minutes` quando não é um número inteiro positivo; valores acima de 1440 são cortados para 24 horas. Se a configuração inteira não for um dict, o Superset registra um aviso e se comporta como se ela não estivesse definida. Nenhum link é enviado enquanto o endereço base ainda for o `http://0.0.0.0:8080/` de fábrica; o Superset registra um erro no lugar.

A resposta a um pedido de recuperação é a mesma, pertença ou não o endereço a uma conta. Só contas ativas com senha local recebem link; contas provisionadas por OAuth, LDAP ou outro backend, não. Pedidos, redefinições concluídas e tentativas com falha são registrados como eventos `PasswordRecoveryRequested`, `PasswordRecoveryCompleted` e `PasswordRecoveryFailed` no action log.

Tokens expirados são limpos sempre que chega um novo pedido de recuperação. Eles também são removidos pela tarefa Celery beat `prune_key_value`, se você a habilitar.

<a id="impala-result-fetching"></a>

## Busca de resultados no Impala

Instruções que não produzem conjunto de resultados não retornam linhas, sem tentar buscar.
No Impala, o Superset espera a execução assíncrona terminar antes de procurar
resultados e repassa os erros assíncronos do banco. Se uma operação ainda estiver
pendente quando a busca de resultados começa, a espera adicional de polling é limitada por
`SQLLAB_TIMEOUT` (em segundos); ao expirar, o Superset pede o cancelamento e informa
timeout. Configure o timeout de rede do driver separadamente para limitar cada chamada
RPC. Um limite de tempo do SQL Lab baseado em sinal pode interromper qualquer resposta
do HiveServer2, incluindo execução, metadados preguiçosos do resultado, status, logs, linhas ou
limpeza. O Superset abandona o cursor e a conexão Impala ou Hive afetados
antes de os handlers de exceção do driver rodarem: chamadas seguintes de cancelamento, fechamento e
finalização não enviam RPCs nesse transporte. O socket é descartado localmente;
falhas de limpeza são registradas no log sem substituir a exceção original de limite de tempo.
Nenhuma reconexão ou cancelamento é tentado após um RPC interrompido. Configure
timeouts de consulta e de sessão no servidor para liberar uma operação abandonada.
Um limite de tempo entre RPCs deixa o transporte utilizável: o Impala pede o cancelamento,
e o Hive mantém a limpeza normal da sessão. Durante a busca de resultados no Impala, só o
CancelOperation é enviado antes de abandonar o cursor localmente; CloseOperation e
CloseSession são pulados para encurtar a limpeza na janela entre os limites suave e rígido de alertas/relatórios.
O próprio RPC de cancelamento não é limitado por esse handler. Configure um timeout de
rede no driver ou aumente `ALERT_REPORTS_WORKING_TIME_OUT_LAG` para alertas/relatórios
no Impala. O polling de status de execução do SQL Lab mantém a limpeza completa de operação/sessão
após o cancelamento.
Conexões Impala e Hive abandonadas são invalidadas ao voltar para um
pool do SQLAlchemy, então checkouts seguintes abrem uma conexão nova, em vez de repetir
o limite de tempo anterior ou reutilizar um transporte descartado localmente.
O prazo local de polling do Impala e um Stop explícito também pedem cancelamento
quando o transporte não foi interrompido; uma resposta de limpeza incompleta abandona
o transporte em vez de tentar outro RPC de limpeza.

O Impala informa um `SELECT` em streaming como concluído assim que suas linhas podem ser buscadas;
então a maior parte dessa consulta roda enquanto o SQL Lab lê os resultados. Durante a busca, o
worker verifica se houve Stop entre os RPCs de resultado, no máximo uma vez a cada
`DB_POLL_INTERVAL_SECONDS`, e cancela a consulta na própria conexão. Cada RPC de resultado
retorna dentro da opção de consulta `FETCH_ROWS_TIMEOUT_MS` do Impala (10 segundos por
padrão, disponível a partir do Impala 3.4) quando ela é positiva, mesmo sem linhas prontas;
então um Stop tem efeito em cerca desse timeout mais `DB_POLL_INTERVAL_SECONDS`.
Reduzir um timeout positivo ou o intervalo de polling faz o Stop ter efeito mais cedo.
Definir `FETCH_ROWS_TIMEOUT_MS=0` desativa o timeout e pode atrasar o Stop até a
busca retornar. O Impala verifica o cancelamento entre lotes de linhas, então um lote cujas
linhas demoram para ser calculadas roda até o fim antes de a consulta parar.

<a id="sql-lab-query-history-pruning"></a>

## Poda do histórico de consultas do SQL Lab

O histórico de consultas do SQL Lab fica no banco de metadados e **não** é podado por padrão. Para eliminar linhas antigas, habilite a tarefa Celery beat `prune_query`, descomentando-a em `CELERY_BEAT_SCHEDULE` e escolhendo uma janela de retenção:

```python
CELERY_BEAT_SCHEDULE = {
    "prune_query": {
        "task": "prune_query",
        "schedule": crontab(minute=0, hour=0, day_of_month=1),
        "kwargs": {"retention_period_days": 180},
    },
}
```

Ajuste `retention_period_days` para controlar por quanto tempo as linhas de consultas são mantidas. Há tarefas opcionais complementares (`prune_logs`, `prune_tasks`) para podar as tabelas de logs e de tarefas; veja os exemplos comentados em `superset/config.py`. Sem habilitar essas tarefas, o banco de metadados cresce sem limite com o tempo.

<a id="dashboard-layout-size-limit"></a>

## Limite de tamanho do layout de dashboards

Cada dashboard guarda seu layout (a posição, o tamanho e o aninhamento de cada gráfico, linha e aba) como um blob JSON no banco de metadados. O Superset limita o tamanho desse blob serializado com `SUPERSET_DASHBOARD_POSITION_DATA_LIMIT`, cujo padrão é `65535`:

```python
SUPERSET_DASHBOARD_POSITION_DATA_LIMIT = 65535
```

É um limite no nível do Python (65535 é 2¹⁶ − 1), independente da capacidade da coluna no banco — a coluna `position_json` é `MEDIUMTEXT`, que comporta bem mais. Quando o layout serializado atinge esse limite, o editor bloqueia o salvamento e informa o tamanho atual, o limite e o nome desta configuração. Um aviso aparece quando o layout passa de 90% do limite.

Dashboards grandes — por exemplo, com muitos gráficos espalhados em abas aninhadas — podem exceder o padrão. Como a coluna subjacente comporta valores maiores com folga, você pode aumentar o limite com segurança:

```python
SUPERSET_DASHBOARD_POSITION_DATA_LIMIT = 131072  # double the default
```

Como alternativa, divida um dashboard muito grande em vários menores. Essa verificação é aplicada ao salvar edições de layout na interface; um dashboard importado de um ZIP com layout grande demais carrega e renderiza, mas não pode ser editado e salvo de novo até o limite ser aumentado.

<a id="semantic-layer-setup-documentation"></a>

## Documentação de configuração da camada semântica

Defina `SEMANTIC_LAYER_DOCUMENTATION_URL` no `superset_config.py` com uma URL HTTP ou HTTPS
absoluta para o guia de configuração da camada semântica da sua implantação. Os diálogos New
Semantic Layer e Add Semantic View mostram esse link opcional. Ele abre
em uma nova aba. Deixe a configuração como `None` (o padrão) para ocultar o link. URLs inválidas
e URLs com userinfo de usuário/senha são omitidas do bootstrap da página,
em vez de parcialmente sanitizadas; o servidor registra um aviso sem o valor da URL.

Essa configuração não muda o `DOCUMENTATION_URL` do menu principal de documentação,
não instala provedores, não concede permissões nem habilita o recurso `SEMANTIC_LAYERS`.
As descrições de configuração dos provedores vêm dos metadados de cada provedor registrado.

**Recursos**

- [Blog: Feature Flags in Apache Superset](https://preset.io/blog/feature-flags-in-apache-superset-and-preset/)
