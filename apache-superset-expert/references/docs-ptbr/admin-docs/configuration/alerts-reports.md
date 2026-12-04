<a id="alerts-and-reports"></a>

# Alertas e relatórios

Os usuários podem configurar alertas e relatórios automáticos que enviam dashboards ou gráficos para um destinatário de e-mail ou canal do Slack.

- _Alertas_ são enviados quando uma condição SQL é atingida
- _Relatórios_ são enviados em um agendamento

Alertas e relatórios vêm desabilitados por padrão. Para ligá-los, é preciso mudar configurações e instalar um navegador headless adequado no ambiente.

> **Veja também:** para receber alertas em um webhook do **n8n** (e repassá-los ao Teams, WhatsApp etc.), use a
> [integração por webhook](#webhook-integration) abaixo; veja também [n8n + API REST](../../user-docs/integracoes/n8n-api.md).

<a id="content-format-options"></a>

## Opções de formato de conteúdo

Ao agendar um alerta ou relatório, você escolhe o formato de entrega do dashboard ou gráfico:

- **PDF** – um screenshot de página inteira renderizado como anexo PDF. Disponível para dashboards e gráficos.
- **PNG** – um screenshot entregue como anexo. E-mails embutem a imagem no corpo da mensagem; destinatários de Slack e webhook a recebem como arquivo enviado. Disponível para dashboards e gráficos.
- **CSV** – dados do gráfico anexados como arquivo `.csv`. Só para gráficos.
- **XLSX (Excel)** – dados do gráfico anexados como arquivo `.xlsx`. Só para gráficos. Se os dados do gráfico ocuparem vários arquivos paginados no servidor, a entrega por e-mail detecta o pacote e renomeia o anexo para `.zip`; entregas por Slack e webhook sempre nomeiam o arquivo com extensão `.xlsx`, mesmo quando o conteúdo é um ZIP com vários arquivos.
- **Texto** – dados do gráfico embutidos diretamente no corpo do e-mail ou da mensagem do Slack. Só para gráficos com tipo de visualização baseado em texto (ex.: Table, Pivot Table, Paired t-test).

Relatórios e alertas de dashboards são limitados aos formatos PDF e PNG; as opções CSV, XLSX e Texto só estão disponíveis ao agendar um relatório ou alerta para um gráfico individual.

Em alertas (não em relatórios agendados), screenshots PNG/PDF, dados CSV/XLSX de gráficos e tabelas de texto embutidas só são gerados quando **Enable attachments for alerts** está ligado na [configuração de Alertas e Relatórios](#alerts--reports-configuration) (o padrão segue a [feature flag](configuring-superset.md#feature-flags) `ALERTS_ATTACH_REPORTS`, habilitada por padrão). Com ela desligada, a notificação do alerta ainda é enviada, mas sem o conteúdo renderizado do gráfico ou dashboard. Cada alerta também tem a opção **Include attachment** no topo da seção Content.

Tabelas de texto embutidas usam o limite de linhas configurado no gráfico, e não o
tamanho de página salvo da paginação no servidor. A exportação zera o deslocamento de página e omite a
consulta de contagem de linhas. Tabelas embutidas limitam esse valor a `SQL_MAX_ROW`, inclusive quando
o limite configurado é zero ou não está definido; anexos CSV/Excel mantêm seu limite de
exportação. Tabelas embutidas usam os parâmetros atuais do gráfico quando disponíveis e, caso contrário,
recaem nas configurações salvas do query context. Os anexos usam as configurações salvas do query context;
então configurações salvas desatualizadas podem gerar linhas diferentes. Gráficos sem paginação
mantêm os limites de consulta salvos. Um limite de linhas não é um limite de bytes: tabelas largas ainda
podem exceder os limites de entrega de e-mail, então use um anexo em relatórios grandes.

<a id="requirements"></a>

## Requisitos

<a id="commons"></a>

### Comuns

<a id="in-your-superset_configpy-or-superset_config_dockerpy"></a>

#### No seu `superset_config.py` ou `superset_config_docker.py`

- A [feature flag](configuring-superset.md#feature-flags) `"ALERT_REPORTS"` precisa estar como True.
- O `beat_schedule` do CeleryConfig precisa conter o agendamento de `reports.scheduler`.
- Pelo menos um destes precisa estar configurado, conforme o que você quer usar:
  - e-mails: configurações `SMTP_*`
  - mensagens no Slack: `SLACK_API_TOKEN`
- Os usuários podem customizar o assunto do e-mail incluindo placeholders de data, substituídos pela data UTC correspondente no envio, se **Format dates in email subjects** estiver habilitado na [configuração de Alertas e Relatórios](#alerts--reports-configuration). Enquanto essa configuração não for salva, ela segue a [feature flag](configuring-superset.md#feature-flags) `"DATE_FORMAT_IN_EMAIL_SUBJECT"`.
  - Use os códigos de data de [strftime.org](https://strftime.org/) para montar o assunto (ex.: `Vendas %d/%m/%Y`).
  - Se nenhum código de data for informado, a string original é usada como assunto.
- Cada alerta/relatório tem a opção "Include a link back to Superset" (habilitada por padrão), que controla se o link de chamada para ação entra nas notificações de e-mail e Slack. O texto do link nos e-mails é configurável via `EMAIL_REPORTS_CTA`; a mensagem do Slack sempre usa "Explore in Superset". Desmarque a opção quando os destinatários não devem receber um link para o seu host do Superset, por exemplo, públicos externos.

<a id="disable-dry-run-mode"></a>

##### Desative o modo dry-run

Os screenshots são tirados, mas nenhuma mensagem é de fato enviada enquanto `ALERT_REPORTS_NOTIFICATION_DRY_RUN = True`, seu valor padrão em `docker/pythonpath_dev/superset_config.py`. Para desativar o dry-run e começar a receber notificações por e-mail/Slack, defina `ALERT_REPORTS_NOTIFICATION_DRY_RUN` como `False` na [configuração do superset](https://github.com/apache/superset/blob/master/docker/pythonpath_dev/superset_config.py).

<a id="in-your-dockerfile"></a>

#### No seu `Dockerfile`

A partir da 7.0.0, o Superset tira screenshots apenas com o [Playwright](https://playwright.dev/python/) controlando um Chromium headless. Selenium, Firefox, geckodriver e a configuração `WEBDRIVER_TYPE` não são suportados, e nenhuma feature flag é necessária para usar o Playwright. Antes da 7.0.0, os usuários eram responsáveis por instalar o próprio navegador headless e podiam usar o Selenium se quisessem.

- A imagem padrão do Superset (por exemplo, as tags `latest` e `<version>`) inclui o Playwright e o Chromium.
- As imagens `-lean` e `-dev`, não. Para adicioná-los a uma imagem baseada em `-lean`, veja o Dockerfile de exemplo em "Construindo sua própria imagem Docker de produção", na página [Builds Docker](../installation/docker-builds.md#building-your-own-production-docker-image).
- Para construir o alvo `dev` a partir do código-fonte com Chromium, passe `--build-arg INCLUDE_CHROMIUM=true`. Com Docker Compose, rode `INCLUDE_CHROMIUM=true docker compose build`.

Só o contêiner do worker precisa do navegador.

<a id="slack-integration"></a>

### Integração com o Slack

Para enviar alertas e relatórios a canais do Slack, é preciso criar uma nova Slack Application no seu workspace.

1. Conecte-se ao seu workspace do Slack e vá até [https://api.slack.com/apps].
2. Crie um novo app.
3. Vá à seção "OAuth & Permissions" e dê os seguintes escopos ao app:
   - `incoming-webhook`
   - `files:write`
   - `chat:write`
   - `channels:read`
   - `groups:read`
4. No topo da seção "OAuth and Permissions", clique em "install to workspace".
5. Selecione um canal padrão para o app e continue.
   (Você pode postar em qualquer canal convidando o app do Superset para ele.)
6. O app agora deve estar instalado no workspace, e um "Bot User OAuth Access Token" deve ter sido criado. Copie esse token para a variável `SLACK_API_TOKEN` do seu `superset_config.py`.
7. Garanta que a feature flag `ALERT_REPORT_SLACK_V2` esteja como True no `superset_config.py`
8. Reinicie o serviço (ou rode `superset init`) para carregar a nova configuração.

Nota: ao configurar um alerta ou relatório, a lista de canais do Slack recebe os nomes sem o '#' inicial, ex.: use `alerts` em vez de `#alerts`.

<a id="large-slack-workspaces-10k-channels"></a>

#### Workspaces grandes do Slack (10 mil+ canais)

Em workspaces com muitos canais, buscar a lista completa de canais pode levar vários minutos e esbarrar nos limites de taxa da API do Slack. Adicione o seguinte ao seu `superset_config.py`:

```python
from datetime import timedelta

# Increase cache timeout to reduce API calls
# Default: 1 day (86400 seconds)
SLACK_CACHE_TIMEOUT = int(timedelta(days=2).total_seconds())

# Increase retry count for rate limit errors
# Default: 2
SLACK_API_RATE_LIMIT_RETRY_COUNT = 5
```

Quando o backend de cache é `SupersetMetastoreCache`, a execução de relatórios não
grava as listas de canais no cache, porque esse backend faz commit da sessão de banco
do relatório. Agende a tarefa de aquecimento dedicada, para que os cache misses sejam
preenchidos de novo fora das transações de relatórios:

```python
from celery.schedules import crontab

from superset.config import CeleryConfig

class CustomCeleryConfig(CeleryConfig):
    beat_schedule = {
        **CeleryConfig.beat_schedule,
        "slack.cache_channels": {
            "task": "slack.cache_channels",
            "schedule": crontab(minute="0", hour="*"),
        },
    }

CELERY_CONFIG = CustomCeleryConfig
```

<a id="slack-enterprise-grid-org-scoped-tokens"></a>

#### Slack Enterprise Grid (tokens com escopo de organização)

Em uma organização Slack Enterprise Grid, um token com escopo de organização abrange vários workspaces; então
métodos com escopo de workspace, como `conversations.list`, exigem um `team_id` para
indicar o workspace de destino. Defina `SLACK_TEAM_ID` com o ID do seu workspace (team)
para o Superset conseguir listar canais e entregar relatórios:

```python
# The workspace (team) ID to target, e.g. "T01234567"
SLACK_TEAM_ID = "T01234567"
```

O padrão é `None` e só precisa ser definido ao usar um token com escopo de organização;
ele é aceito, mas ignorado, em tokens comuns de workspace.

<a id="slack-delivery-timeouts-and-retries"></a>

#### Timeouts e novas tentativas de entrega no Slack

A entrega no Slack usa um timeout de requisição e um orçamento de novas tentativas da aplicação:

```python
# Timeout for one Slack API request, in seconds
SLACK_API_TIMEOUT = 30

# Retry budget shared by every Slack destination and upload phase
SLACK_SEND_RETRY_MAX_TIME = 150

# Number of explicit HTTP 429 responses retried using Slack's Retry-After value
SLACK_API_RATE_LIMIT_RETRY_COUNT = 2

# Cooldown after an on-demand channel-cache refresh
SLACK_CHANNEL_REFRESH_COOLDOWN_SECONDS = 300
```

Todos os canais e fases de upload de uma execução de relatório compartilham um único
orçamento `SLACK_SEND_RETRY_MAX_TIME`. Isso impede que uma lista grande de destinatários
multiplique o tempo total de novas tentativas do relatório. O orçamento também é limitado ao
tempo de trabalho restante do relatório, deixando a folga de timeout configurada no Celery
disponível para a persistência do estado final. O orçamento efetivo configurado é pelo menos
um segundo maior que `SLACK_API_TIMEOUT`.

Para não postar o mesmo relatório duas vezes, o Superset não repete operações terminais
`chat.postMessage` nem `files.completeUploadExternal` após falhas ambíguas de
servidor ou transporte. Respostas HTTP 429 explícitas do Slack continuam podendo
ser repetidas. Essas configurações e semânticas de entrega valem para relatórios Slack v2 e para a
entrega legada só de texto no Slack, independentemente da
feature flag `ALERT_REPORT_SLACK_V2`.

<a id="webhook-integration"></a>

### Integração por webhook

O Superset pode enviar notificações de alertas e relatórios para qualquer endpoint HTTP — útil para plataformas de chat, ferramentas de gestão de incidentes ou automações próprias (como um webhook do **n8n**).

<a id="enabling-webhooks"></a>

#### Habilitando webhooks

Habilite a feature flag no `superset_config.py`:

```python
FEATURE_FLAGS = {
    "ALERT_REPORTS": True,
    "ALERT_REPORT_WEBHOOK": True,
}
```

<a id="configuring-a-webhook-recipient"></a>

#### Configurando um destinatário webhook

Ao criar ou editar um alerta ou relatório, selecione **Webhook** como método de notificação e informe a URL do endpoint.

<a id="payload-format"></a>

#### Formato do payload

O Superset envia um HTTP POST com `Content-Type: application/json`:

```json
{
  "name": "My Alert",
  "header": {
    "notification_format": "JSON",
    "notification_type": "Alert",
    "notification_source": "Alert",
    "chart_id": 42,
    "dashboard_id": null
  },
  "text": "Alert condition met: value exceeded threshold",
  "description": "Monthly revenue dropped below target",
  "url": "https://your-superset-host/dashboard/1/"
}
```

Quando um relatório inclui arquivos anexos (CSV, Excel, PDF ou screenshots PNG), a requisição é enviada como `multipart/form-data`. Nesse caso, cada campo de nível superior do payload (`name`, `text`, `description`, `url`) vira um campo de formulário próprio, e estruturas aninhadas como `header` são serializadas como string JSON em campo próprio. Cada anexo é adicionado como um campo de formulário repetido chamado `files`:

```
POST /webhook HTTP/1.1
Content-Type: multipart/form-data; boundary=...

--...
Content-Disposition: form-data; name="name"

My Alert
--...
Content-Disposition: form-data; name="header"

{"notification_format": "JSON", "notification_type": "Alert", ...}
--...
Content-Disposition: form-data; name="text"

Alert condition met: value exceeded threshold
--...
Content-Disposition: form-data; name="files"; filename="report.csv"
Content-Type: text/csv

<file bytes>
--...
```

Os consumidores do webhook devem ramificar pelo `Content-Type`: interpretar o corpo como JSON quando for `application/json`, ou ler os campos de formulário individuais (decodificando `header` como JSON) quando for `multipart/form-data`.

> **Dica n8n:** no node **Webhook** do n8n, o modo JSON chega em `$json.body`; no modo multipart, os campos de texto chegam em `$json.body` e os anexos como dados binários (`files`, `files0` etc.). Use um node **Code** para fazer `JSON.parse($json.body.header)` quando necessário.

<a id="https-enforcement"></a>

#### Exigência de HTTPS

Para exigir URLs de webhook HTTPS (recomendado em produção), defina:

```python
ALERT_REPORTS_WEBHOOK_HTTPS_ONLY = True
```

Quando habilitado, o Superset rejeita configurações de webhook que usam URLs `http://`.

<a id="request-timeout"></a>

#### Timeout da requisição

As entregas por webhook usam um timeout de socket, para que uma requisição não fique presa para sempre se o destino do webhook estiver inacessível, o que deixaria o agendamento do relatório preso no estado `WORKING`. Configure-o com:

```python
ALERT_REPORTS_WEBHOOK_TIMEOUT = 60  # seconds
```

Defina como `None` para desativar o timeout (não recomendado).

<a id="retry-behavior"></a>

#### Comportamento de novas tentativas

O Superset tenta de novo automaticamente as entregas por webhook em `429 Too Many Requests` e em erros de servidor `5xx`, com recuo exponencial. As novas tentativas são limitadas a cerca de 120 segundos de tempo acumulado (no pior caso, ~210 segundos, porque o limite é verificado contra o tempo decorrido antes de cada tentativa; então a requisição final pode começar logo abaixo do limite e ainda rodar seu timeout completo), após o que a entrega é abandonada.

<a id="kubernetes-specific"></a>

### Específico do Kubernetes

- É preciso ter um pod `celery beat` rodando. Em implantações no Kubernetes, use a [documentação do Apache Superset Kubernetes Operator](https://apache.github.io/superset-kubernetes-operator/) para a configuração.
- Implantações existentes com o Helm chart legado configuram isso com `supersetCeleryBeat.enabled = true` no override de values.

<a id="docker-compose-specific"></a>

### Específico do Docker Compose

<a id="you-must-have-in-your-docker-composeyml"></a>

#### Você precisa ter no seu `docker-compose.yml`

- Um message broker Redis
- Banco PostgreSQL em vez de SQLite
- Um ou mais `celery worker`
- Um único `celery beat`

Esse processo também funciona em um ambiente Docker swarm; basta adicionar `Deploy:` aos serviços do Superset, Redis e Postgres, com as configurações específicas do seu swarm.

<a id="detailed-config"></a>

### Configuração detalhada

As configurações a seguir precisam ser adicionadas ao arquivo `superset_config.py`. Esse arquivo é carregado quando a imagem roda, e qualquer configuração nele sobrescreve os padrões do `config.py`.

Você encontra a documentação de cada campo no `config.py` padrão, no repositório do GitHub, em [superset/config.py](https://github.com/apache/superset/blob/master/superset/config.py).

Substitua os valores padrão pela sua configuração de Redis, Slack e/ou SMTP.

O Superset usa o Celery beat e worker(s) Celery para enviar alertas e relatórios.

- O beat é o agendador que diz ao worker quando executar as tarefas. Esse agendamento é definido ao criar o alerta ou relatório.
- O worker processa as tarefas que precisam ser executadas quando um alerta ou relatório dispara.

No `CeleryConfig`, só o `beat_schedule` importa para este recurso; o resto do `CeleryConfig` pode ser alterado conforme a sua necessidade.

```python
from celery.schedules import crontab

FEATURE_FLAGS = {
    "ALERT_REPORTS": True
}

REDIS_HOST = "superset_cache"
REDIS_PORT = "6379"

class CeleryConfig:
    broker_url = f"redis://{REDIS_HOST}:{REDIS_PORT}/0"
    imports = (
        "superset.sql_lab",
        "superset.tasks.scheduler",
    )
    result_backend = f"redis://{REDIS_HOST}:{REDIS_PORT}/0"
    worker_prefetch_multiplier = 10
    task_acks_late = True
    task_annotations = {
        "sql_lab.get_sql_results": {
            "rate_limit": "100/s",
        },
    }
    beat_schedule = {
        "reports.scheduler": {
            "task": "reports.scheduler",
            "schedule": crontab(minute="*", hour="*"),
        },
        "reports.prune_log": {
            "task": "reports.prune_log",
            "schedule": crontab(minute=0, hour=0),
        },
    }
CELERY_CONFIG = CeleryConfig

# Scheduled reports share one deadline across browser readiness, capture/PDF
# generation, delivery, and terminal-state persistence. The effective budget
# for a schedule is min(this value, the schedule's working_timeout), so the
# per-schedule field keeps its meaning as a user-facing cap. The default (one
# hour) matches the historical working_timeout default, so upgrading changes
# no default behavior; lower it to enforce a tighter report SLA.
ALERT_REPORTS_EXECUTION_BUDGET_SECONDS = 3600

# These reserves are part of (not additions to) the total budget and their sum
# must be less than it. Readiness polling stops in time to leave capacity for
# the later phases.
ALERT_REPORTS_EXECUTION_CAPTURE_RESERVE_SECONDS = 60
ALERT_REPORTS_EXECUTION_DELIVERY_RESERVE_SECONDS = 120
ALERT_REPORTS_EXECUTION_CLEANUP_RESERVE_SECONDS = 30

# Celery's hard limit leaves this additional window for terminal cleanup after
# the soft limit, which equals the resolved execution budget (the configured
# budget capped by each schedule's working_timeout).
# ALERT_REPORTS_WORKING_TIME_OUT_KILL controls these Celery limits; disabling
# it does not disable the application deadline above.
ALERT_REPORTS_EXECUTION_HARD_TIMEOUT_GRACE_SECONDS = 30

# Invalid budget/reserve combinations fail application startup instead of
# allowing every scheduled report to fail later. A report Celery soft timeout
# records ERROR and increments `reports.execute.celery_soft_timeout`; it does
# not attempt an in-band customer error notification during the hard-limit
# grace window. Alert schedules retain their existing timeout notifications.
#
# The application deadline is cooperative between synchronous phases. The
# Celery limits provide the final preemption boundary when the worker pool
# supports them; PDF construction is checked immediately before and after the
# synchronous builder but cannot be interrupted inside that call.
#
# Sizing the budget against infrastructure limits:
# - Kubernetes (or similar) pod termination grace must exceed
#   budget + hard-timeout grace, or in-flight reports are killed mid-run on
#   every deploy/node drain despite the application deadline.
# - The web server's per-request timeout (e.g. gunicorn ``timeout``) bounds
#   each individual chart data request made by the headless browser -- not
#   the report as a whole. Readiness allowance beyond that per-request
#   ceiling buys nothing for a single slow chart (its request dies at the
#   web layer and the chart reaches an error state), but multi-chart and
#   tiled captures legitimately accumulate total time well past it.

# Screenshot-specific waits continue to apply to thumbnails and other
# standalone screenshot calls. Scheduled reports derive their waits from the
# shared execution deadline above, with one exception: once a dashboard layout
# has rendered but no chart holder has mounted (for example a tab that renders
# no charts), the report waits at most SCREENSHOT_LOAD_WAIT before failing.
# A dashboard that is still loading its layout keeps the whole report budget.
SCREENSHOT_LOCATE_WAIT = 100
SCREENSHOT_LOAD_WAIT = 600

# Slack configuration
SLACK_API_TOKEN = "xoxb-"

# Email configuration
SMTP_HOST = "smtp.sendgrid.net" # change to your host
SMTP_PORT = 2525 # your port, e.g. 587
SMTP_STARTTLS = True
SMTP_SSL_SERVER_AUTH = True # If you're using an SMTP server with a valid certificate
SMTP_SSL = False
SMTP_USER = "your_user" # use the empty string "" if using an unauthenticated SMTP server
SMTP_PASSWORD = "your_password" # use the empty string "" if using an unauthenticated SMTP server
SMTP_MAIL_FROM = "noreply@youremail.com"
EMAIL_REPORTS_SUBJECT_PREFIX = "[Superset] " # optional - overwrites default value in config.py of "[Report] "

# Screenshot browser configuration
# Playwright always launches Chromium, so there is no browser type to set, and the
# defaults work for most deployments. The values below are the defaults. To render
# sharper screenshots, raise pixel_density in WEBDRIVER_WINDOW. Extra Chromium
# launch arguments can be passed with WEBDRIVER_OPTION_ARGS.
# WEBDRIVER_WINDOW = {"dashboard": (1600, 2000), "slice": (3000, 1200), "pixel_density": 1}
# WEBDRIVER_OPTION_ARGS = []

# This is for internal use, you can keep http
WEBDRIVER_BASEURL = "http://superset:8088" # This is also the default for Docker Compose, where the app service is named "superset"
# This is the link sent to the recipient. Change to your domain, e.g. https://superset.mydomain.com
WEBDRIVER_BASEURL_USER_FRIENDLY = "http://localhost:8088"
```

> **Nota da tradução:** os comentários dentro do bloco acima (em inglês) explicam o orçamento de execução
> compartilhado (`ALERT_REPORTS_EXECUTION_BUDGET_SECONDS`, padrão 1 hora, limitado pelo `working_timeout` de cada
> agendamento), as reservas para captura, entrega e limpeza (que fazem parte do orçamento e cuja soma deve ser menor que ele)
> e a folga do limite rígido do Celery. Dimensione o orçamento considerando o tempo de encerramento de pods no
> Kubernetes (que deve exceder orçamento + folga) e o timeout por requisição do servidor web (gunicorn), que limita cada
> requisição de dados de gráfico feita pelo navegador headless, e não o relatório inteiro. Em Docker Compose,
> `WEBDRIVER_BASEURL` é o endereço interno (`http://superset:8088`) e `WEBDRIVER_BASEURL_USER_FRIENDLY` é o link
> enviado aos destinatários (ex.: `https://superset.suaempresa.com.br`).

Você também precisa
especificar em nome de qual usuário os dashboards serão renderizados. Em geral, dashboards e gráficos
não ficam acessíveis a requisições não autorizadas; por isso o worker precisa assumir as credenciais
de um usuário existente para tirar o snapshot.

Por padrão, Alertas e Relatórios são executados como um usuário físico representado pelos editores do alerta/relatório
(com prioridade para o último a modificar, depois o criador, depois o primeiro editor usuário direto e, por fim, um
usuário determinístico dos papéis ou grupos editores). Para usar uma conta de usuário fixa, basta mudar a configuração
assim (`admin` neste exemplo):

```python
from superset.tasks.types import FixedExecutor

ALERT_REPORTS_EXECUTORS = [FixedExecutor("admin")]
```

Veja `ExecutorType` no código para outros tipos de executor.

<a id="draft-dashboard-access"></a>

#### Acesso a dashboards em rascunho

Alertas e relatórios podem incluir dashboards em rascunho, mas a conta que executa o
agendamento precisa ser Admin ou editora do dashboard. O acesso de quem
cria o agendamento não dá acesso à conta de execução. Ser visualizador do dashboard
ou ter acesso aos datasets, por si só, não dá acesso a um rascunho.

Use uma conta de execução com o acesso necessário, ou publique o dashboard quando
ele estiver pronto para compartilhar. Onde o controle **Run as** estiver habilitado, selecione uma conta
autorizada. Caso contrário, peça a um administrador que confira `ALERT_REPORTS_EXECUTORS`.
O seletor de dashboards marca os rascunhos. Tanto o formulário de agendamento quanto o formulário de relatório
no cabeçalho do dashboard mostram orientação apenas para um dashboard em rascunho selecionado. Os administradores
podem ver a conta de execução fixa configurada. Um agendamento que roda como o usuário atual
mostra orientação para esse usuário.

Os erros de salvamento e de execução explicam como restaurar o acesso. Antes de tornar rascunho um dashboard
publicado, uma confirmação avisa que agendamentos ativos podem parar de entregar.
Confira as contas de execução antes de confirmar; o aviso não conta os agendamentos
afetados.

<a id="per-schedule-run-as-executor"></a>

#### Executor "Run As" por agendamento

`ALERT_REPORTS_EXECUTORS` é uma configuração global, no servidor, invisível para quem
configura alertas e relatórios, o que dificulta diagnosticar problemas de permissão e é
especialmente penoso em bancos autenticados por OAuth2, em que a conta personificada
precisa ter um token válido. O [SIP-209](https://github.com/apache/superset/issues/39642)
introduz uma alternativa explícita, por agendamento, atrás da [feature flag](configuring-superset.md#feature-flags)
`ALERT_REPORT_DYNAMIC_EXECUTOR`:

```python
FEATURE_FLAGS = {
    "ALERT_REPORTS": True,
    "ALERT_REPORT_DYNAMIC_EXECUTOR": True,
}
```

Com a flag habilitada:

- Todo alerta/relatório ganha um campo **Run as**, que registra as permissões RBAC e as
  credenciais de banco de qual usuário são usadas para renderizar o conteúdo. Alertas ganham um campo adicional,
  **Run alert query as**, para o SQL da condição do alerta, para que o público de um alerta
  não precise de acesso direto ao banco.
- Admins podem selecionar **Application default** ou **Specific user**:
  * **Application default:** resolve pelo valor de `ALERT_REPORTS_EXECUTORS`.
  * **Specific user:** opção de seleção de usuário.
  Não admins só podem selecionar a si mesmos. Eles não veem a busca de usuários, e a API rejeita
  a seleção de outro usuário. Novos relatórios agendados a partir de um dashboard ou gráfico executam
  como o usuário que se inscreveu. Inscrições existentes sem executor armazenado continuam usando
  `ALERT_REPORTS_EXECUTORS`: recrie a inscrição com a flag habilitada ou
  atualize-a pelo menu Alerts & Reports. Não admins só podem selecionar a si mesmos.
- Quando um não admin edita um alerta/relatório configurado para renderizar como outra pessoa, ele pode
  mudar o nome e o agendamento, mas não o gráfico/dashboard selecionado, os filtros, o formato de
  entrega, o tipo nem os destinatários. Mudar o banco, o SQL ou o validador de um alerta também exige que a
  consulta de condição seja executada como esse editor. Para mudar campos protegidos, ele pode selecionar
  a própria conta com **Execute using my permissions** (ou pedir a um admin). Em alertas,
  essa ação seleciona o usuário atual tanto para o conteúdo quanto para a execução da condição SQL.
  Um não admin não pode limpar um executor separado da consulta do alerta se a consulta passasse a
  herdar o executor de conteúdo de outro usuário.
  Agendamentos legados que usam o executor padrão da aplicação precisam da mesma troca antes
  que um não admin mude campos executados com essa identidade.
- Agendamentos legados não tocados continuam usando `ALERT_REPORTS_EXECUTORS`. **Application
  default** preserva esse comportamento no seletor Run as, inclusive quando um admin
  limpa um executor explícito.
- Com a flag desligada, os agendamentos executam com `ALERT_REPORTS_EXECUTORS`. Salvar um
  agendamento com a flag desligada limpa as seleções armazenadas de executor de conteúdo e de consulta do alerta,
  para que esse agendamento continue em **Application default** se a flag for
  habilitada de novo. Agendamentos não salvos com a flag desligada mantêm as seleções.
- Um usuário selecionado que for excluído continua registrado como seleção **Specific user**.
  Resolver um usuário excluído ou inativo falha, em vez de trocar para um executor legado.
  Templates SQL do alerta, hooks de mutação de SQL, autorização e acesso ao banco usam todos
  a identidade do executor da consulta.

É possível definir um texto customizado para a tooltip de "Run As" com a configuração `ALERT_REPORTS_RUN_AS_TOOLTIP`
no `superset_config.py`. Isso é útil para dar mais contexto sobre o que
"Application default" significa. **Isso não muda o comportamento do recurso**.
`ALERT_REPORTS_EXECUTORS` está descontinuado em favor deste campo e será removido quando o
recurso sair da flag.

<a id="alerts--reports-configuration"></a>

### Configuração de Alertas e Relatórios

Os admins podem gerenciar as configurações globais de Alertas e Relatórios em tempo de execução pelo botão **Configuration**,
na página de listagem de Alerts & Reports (também disponível via
`GET`/`PUT /api/v1/report/configuration/`). Os valores ficam guardados como um documento versionado na
tabela `key_value` do banco de metadados (que sobrevive ao comando de reset de fábrica); uma configuração que
nunca foi salva recai no valor correspondente do `superset_config.py` ou da feature flag.

| Configuração | Fallback | Descrição |
| --- | --- | --- |
| Enable attachments for alerts | FF `ALERTS_ATTACH_REPORTS` | Se os alertas entregam o conteúdo renderizado de gráficos ou dashboards, incluindo tabelas de texto embutidas. |
| Format dates in email subjects | FF `DATE_FORMAT_IN_EMAIL_SUBJECT` | Renderiza placeholders de data nos assuntos de e-mails de alertas e relatórios usando a data UTC da entrega. |
| Alert minimum interval | config `ALERT_MINIMUM_INTERVAL` | Intervalo mínimo entre duas execuções de um alerta. |
| Report minimum interval | config `REPORT_MINIMUM_INTERVAL` | Intervalo mínimo entre duas execuções de um relatório. |
| Limit recipients to users | desligado | Só endereços de e-mail de usuários ativos existentes são aceitos como destinatários. |
| Allowed e-mail domains | qualquer | Lista de domínios de e-mail aceitos como destinatários. |

Salvar uma configuração mais restritiva é recusado quando alertas/relatórios existentes (inclusive agendamentos desabilitados)
a violariam. A resposta lista os agendamentos afetados em páginas de dez, para que sejam corrigidos antes. A
política de destinatários é aplicada ao salvar um alerta/relatório e de novo na execução; então um agendamento
para um destinatário que deixou de ser permitido falha, em vez de ser enviado. Essas restrições também valem
para os destinatários configurados de avisos de nova tentativa e de falha final. Avisos operacionais de erro para donos/editores
ficam isentos; se a validação de destinatários falhar durante um aviso de nova tentativa, só os avisos operacionais
elegíveis são tentados.

A comparação de domínios não diferencia maiúsculas de minúsculas. Uma entrada exata como `example.com` não
inclui subdomínios. Use `*.example.com` para permitir subdomínios em qualquer profundidade, ou
`example.*` para permitir `example.com`, `example.org` e outros domínios de nível superior
de um único segmento.
Combinar curingas no início e no fim, ou colocar curingas dentro de um rótulo,
não é suportado. Um endereço proibido em Para, Cc ou Cco bloqueia toda a entrega normal.

Um alerta sem anexo só precisa do executor da consulta de condição. O executor de conteúdo
não usado pode estar ausente ou inativo quando um executor de consulta separado e válido está selecionado.
Se o alerta tiver um gráfico ou dashboard, a notificação ainda pode incluir um link simples
para esse ativo.
Defina **No attachment** para um alerta sem gráfico ou dashboard, mesmo quando os anexos globais de alertas
estiverem desabilitados. Um formato de anexo exige um ativo quando o alerta é salvo.
Habilitar **Include attachment** valida o gráfico/dashboard selecionado e o executor de
conteúdo antes de salvar. Relatórios sempre exigem conteúdo. Configurações de anexo informadas
continuam armazenadas enquanto desligado e são ignoradas na geração de anexos; referências a ativos
informadas ainda exigem verificações de existência e acesso.
Religar a opção durante a edição restaura o formato selecionado; ao reabrir
um alerta salvo sem anexos, escolha um formato ao reabilitar os anexos.

Executores ausentes/inativos e violações da política de destinatários são falhas terminais e
nunca agendam nova tentativa. As novas tentativas servem para recuperar falhas de execução, como
erros transitórios de fonte de dados ou do navegador; novas tentativas de alertas reavaliam a condição.
Edições de agendamentos e mudanças de configurações globais não cancelam novas tentativas enfileiradas. Uma nova tentativa lê
o agendamento e a configuração efetiva mais recentes quando começa; então pode usar executores,
conteúdo ou destinatários atualizados. As verificações de autorização e de destinatários continuam valendo quando
uma tentativa roda. Uma tentativa já em execução durante uma edição pode terminar usando os valores do agendamento
que carregou antes da edição.

`ALERTS_ATTACH_REPORTS`, `ALERT_MINIMUM_INTERVAL` e `REPORT_MINIMUM_INTERVAL` estão
descontinuados em favor desta configuração.

**Notas importantes**

- Atenção à configuração de concorrência do celery (usando `-c 4`). Cada processo de worker mantém sua própria
  instância de Chromium headless, que pode consumir bastante CPU / memória nos servidores.
- Se a memória do worker crescer com o tempo, tente rodar os processos celery com
  `celery worker --pool=prefork --max-tasks-per-child=128 ...`, para que os processos de worker, e as
  instâncias de Chromium que eles mantêm, sejam reciclados periodicamente.
- Recomenda-se rodar workers separados para as tarefas `sql_lab` e `email_reports`. Isso pode ser
  feito com o campo `queue` em `task_annotations`.
- Ajuste `WEBDRIVER_BASEURL` no arquivo de configuração se os workers celery não conseguirem acessar o Superset
  pelo valor padrão `http://0.0.0.0:8080/`.

Também é possível especificar um intervalo mínimo entre as execuções de cada relatório pelo arquivo de configuração.
Esses valores só são usados como fallback quando a configuração correspondente não foi salva na interface de
[configuração de Alertas e Relatórios](#alerts--reports-configuration):

```python
# Set a minimum interval threshold between executions (for each Alert/Report)
# Value should be an integer
ALERT_MINIMUM_INTERVAL = int(timedelta(minutes=10).total_seconds())
REPORT_MINIMUM_INTERVAL = int(timedelta(minutes=5).total_seconds())
```

Como alternativa, você pode atribuir uma função a `ALERT_MINIMUM_INTERVAL` e/ou `REPORT_MINIMUM_INTERVAL`. Isso é útil para obter o valor dinamicamente:

```python
def alert_dynamic_minimal_interval(**kwargs) -> int:
    """
    Define logic here to retrieve the value dynamically
    """

ALERT_MINIMUM_INTERVAL = alert_dynamic_minimal_interval
```

<a id="external-link-redirection"></a>

## Redirecionamento de links externos

Por segurança, o Superset reescreve os links externos no HTML dos e-mails de alertas/relatórios para
que passem por uma página de aviso antes de o usuário ser levado ao site
externo. Links internos (que correspondem à URL base configurada) não são afetados.

```python
# Disable external link redirection entirely (default: True)
ALERT_REPORTS_ENABLE_LINK_REDIRECT = False
```

O recurso usa `WEBDRIVER_BASEURL_USER_FRIENDLY` (ou `WEBDRIVER_BASEURL`)
para determinar quais hosts são internos.

<a id="retry-on-failure"></a>

## Nova tentativa em caso de falha

Este recurso fica atrás da feature flag `ALERT_REPORTS_RETRY`, que vem
desabilitada por padrão:

```python
FEATURE_FLAGS = {
    "ALERT_REPORTS_RETRY": True,
}
```

Com a flag habilitada, alertas e relatórios podem ser configurados para
tentar de novo automaticamente quando a execução falha — isso cobre falhas de
renderização/exportação (ex.: erro no screenshot de um gráfico ou na exportação CSV), mas não
falhas de entrega, já que um provedor pode ter aceitado a notificação
antes de retornar um erro —, em vez de
ir direto para o estado `Error`. Um agendamento que fica em `WORKING` além do
seu `working_timeout` sempre vai direto para `Error`, sem nova tentativa,
qualquer que seja a configuração. Timeouts de execução (o limite de tempo suave do Celery) e
o estouro do orçamento `ALERT_REPORTS_EXECUTION_BUDGET_SECONDS` só ficam
de fora das novas tentativas enquanto o agendamento não está tendo sucesso — ou seja,
na primeira execução, ou enquanto já está em `Error`/`Retrying`. Depois que um agendamento
tem um `Success` anterior, essas mesmas falhas seguem o caminho normal de nova tentativa,
como qualquer outra. Isso é configurado por relatório, na seção
**Error Handling** do modal do relatório:

- **Enable Retries** – liga as novas tentativas automáticas para este relatório.
- **Maximum Retry Attempts** – quantas vezes tentar de novo antes de desistir (1–10, padrão 3).
- **Send Failed Reports** – envia uma notificação final de falha aos destinatários do relatório quando todas as novas tentativas falham (padrão desligado).
- **Failure Notifications** – escolha se **Owners** e/ou **Report Recipients** recebem uma notificação após uma nova tentativa que falhou (não na falha inicial). Os destinatários do relatório são notificados no canal configurado (e-mail, Slack etc.). Notificações para donos só vão para donos que são usuários individuais — um relatório cujo dono é apenas um papel ou grupo não gera notificação para donos, mesmo com isso habilitado.

Enquanto uma nova tentativa está pendente, o status do relatório aparece como **Retrying**
(`RETRYING` em `ReportState`), e não `Error`. Cada nova tentativa usa
recuo exponencial — o atraso dobra a cada tentativa, até um
teto configurável:

```python
# Delay before the first retry, in seconds. Each subsequent retry doubles
# this value, up to ALERT_REPORTS_RETRY_MAX_DELAY_SECONDS.
ALERT_REPORTS_RETRY_BASE_DELAY_SECONDS = 60

# Maximum delay between retries, in seconds.
ALERT_REPORTS_RETRY_MAX_DELAY_SECONDS = 3600
```

Os dois valores são lidos como estão, sem validação; então mantenha-os positivos e
garanta que o máximo seja maior ou igual ao atraso base — caso contrário,
as novas tentativas disparam imediatamente ou o recuo exponencial não se comporta como
anunciado.

Se o agendamento regular do relatório disparar de novo enquanto uma execução anterior ainda está
em novas tentativas, o Superset pula a nova execução e deixa as tentativas em andamento terminarem,
a menos que essa cadeia de tentativas pareça abandonada (sem atividade há mais de
`ALERT_REPORTS_RETRY_MAX_DELAY_SECONDS`); nesse caso, a nova execução prossegue
com um novo orçamento de tentativas.

Depois de esgotadas todas as novas tentativas, o relatório vai para o estado `Error`. Com
Send Failed Reports habilitado, uma notificação final de falha (não o conteúdo de
screenshot/PDF/CSV/XLSX do relatório) é enviada aos destinatários normais do relatório,
mesmo com o estado final sendo `Error`.

Esse orçamento de novas tentativas por relatório é independente do
[orçamento de novas tentativas de entrega no Slack](#slack-delivery-timeouts-and-retries) e do
[comportamento de novas tentativas do webhook](#retry-behavior) descritos acima, que repetem
requisições de entrega individuais dentro de uma única execução, em vez de
rodar o relatório inteiro de novo.

<a id="troubleshooting"></a>

## Solução de problemas

Há muitos motivos para relatórios não funcionarem. Siga estes passos para verificar problemas específicos.

<a id="blank-pdf-or-png-captures"></a>

### Capturas PDF ou PNG em branco

Os bytes finais do screenshot são validados independentemente da implementação da captura.
A entrega em PDF exige evidência de que aquele PDF exato foi montado a partir de imagens validadas
durante esta execução. A rejeição de uma captura é permanente durante a execução;
substituir por outro anexo não a desfaz. Preenchimentos uniformes são rejeitados,
qualquer que seja a cor ou o tema. Um pequeno rótulo ou logo não anula uma classificação
de "em branco". Saídas legítimas extremamente esparsas podem, portanto, ser rejeitadas;
um KPI de cor sólida sem estrutura visível não tem exceção baseada só em pixels.

Estados reconhecidos de erro e de vazio dos gráficos satisfazem a espera de prontidão; eles não
disparam, por si só, novas tentativas de captura nem bloqueiam a entrega. Gráficos em estado de erro podem
ser entregues com um aviso, mas um erro renderizado não é um dado de gráfico bem-sucedido.
Os logs distinguem `rendered_holders`, `empty_holders`,
`error_holders` e `semantic_success`; `report_semantic_status` avisa quando uma
captura concluída inclui erros terminais de gráficos.
Em capturas por blocos (tiles), as contagens finais de holders agregam os estados terminais observados durante
a rolagem. Não são um censo de holders que nunca entraram em uma viewport capturada;
use os diagnósticos por bloco e a contagem esperada de holders ao investigar lacunas.

A detecção é uma heurística, e não garantia de que todo gráfico entregue contém
dados úteis ou corretos. Não há exceção especial para rótulos ou logos, mas
um que ocupe pixels suficientes pode ultrapassar os limites de conteúdo do detector enquanto
o resto da página está incompleto. A invariante estrita é que um artefato
**classificado como inválido** não pode ser entregue; falhas de renderização não detectadas
continuam possíveis.

Bytes de imagem idênticos são validados por pixel uma vez por execução; as etapas seguintes de montagem
e de verificação por destinatário conferem a identidade SHA-256 e o estado de rejeição permanente.
Bytes alterados precisam ser validados de novo. O bootstrap de query context usado pelas exportações de dados
descarta seus screenshots e pula a validação adicional da imagem final;
ele mantém o comportamento existente de prontidão/captura do navegador. Não há flag para
entregar capturas rejeitadas. Reverta a mudança para desativar a verificação adicional.

Capturas de relatórios com Playwright são verificadas quanto a conteúdo de imagem em branco, além da
prontidão dos gráficos. Capturas detectadas como em branco onde se espera conteúdo de gráfico são repetidas
até três tentativas no total, dentro do prazo de execução. Se continuarem em branco,
o relatório falha em vez de entregar o anexo em branco ou parcial. Isso também
vale para alertas que anexam relatórios. Procure nos logs do worker
`ScreenshotBlankCaptureError` e `report_capture_validation` ao investigar
essas falhas.

A entrega de relatórios renderizados falha fechada. Uma rejeição terminal na etapa de validação padrão,
por bloco ou da imagem combinada fica registrada no contexto de execução do relatório
e é verificada de novo imediatamente antes de cada envio de notificação. Um PDF ou PNG
sem contexto de captura aceito também é rejeitado. Isso vale igualmente para
agendamentos de relatórios e alertas que anexam relatórios renderizados. Notificações de falha só de texto
ainda podem ser enviadas. Procure `report_delivery_blocked` quando essa
salvaguarda no limite da entrega for acionada. As capturas de thumbnails continuam permissivas, e
o evento de bloco em branco retido se chama `thumbnail_capture_blank_tile_retained`, para que
não seja confundido com um evento de entrega de relatório.

Imediatamente antes de cada screenshot de relatório agendado, a prontidão dos gráficos precisa permanecer
estável por 500 milissegundos, a menos que reste menos de uma janela de estabilidade do
orçamento de execução; nesse caso, a verificação é pulada e registrada com
`skipped=True`. Essa verificação final roda depois da rolagem, da expansão de
conteúdo e das esperas de animação, para que um gráfico que volte a carregar não seja
capturado durante a janela de estabilidade. Verificações bem-sucedidas emitem
`report_capture_readiness_stable`; um timeout emite
`report_capture_readiness_changed` e interrompe a captura e a entrega.

<a id="whole-execution-retries"></a>

### Novas tentativas da execução inteira

Habilite `ALERT_REPORTS_RETRY` e selecione **Enable Retries** nas configurações de tratamento de erros
de cada alerta ou relatório. Isso não inclui automaticamente os agendamentos existentes.
O padrão permite três tentativas adicionais, com atrasos exponenciais a partir de
60 segundos e limitados por `ALERT_REPORTS_RETRY_MAX_DELAY_SECONDS`. As novas tentativas de blocos de screenshot
são separadas dessas tentativas da execução inteira.

Cada nova tentativa ganha um contexto de navegador novo e reavalia a condição de um alerta; se
a condição não disparar mais, ela termina sem enviar o alerta. Mensagens de nova tentativa duplicadas
ou obsoletas não conseguem reivindicar a mesma janela de execução. O worker
registra `report_retry_discarded` ou `report_execution_not_claimed` quando a admissão falha.

A nova tentativa da execução inteira vale antes de a entrega da notificação começar. Uma falha de
entrega não é repetida, já que um provedor pode ter aceitado a notificação
antes de retornar um erro. Não é uma garantia de entrega exatamente uma vez, nem
garantia de recuperação após um encerramento forçado do worker. As notificações opcionais de nova tentativa/falha
final são só de texto e omitem os diagnósticos brutos do provedor. Anexos PDF/PNG rejeitados
nunca vão anexados a essas notificações.

E-mails de erro comuns enviados só aos editores do agendamento mantêm o texto de diagnóstico
sanitizado de HTML. Avisos de nova tentativa e de falha final enviados aos destinatários configurados o omitem.
Desligar as novas tentativas cancela uma nova tentativa correspondente enfileirada, sem bloquear a próxima
janela do cron. Cadeias de novas tentativas abandonadas passam a ser elegíveis para recuperação após
`ALERT_REPORTS_RETRY_MAX_DELAY_SECONDS`. Os alertas mantêm o timeout Celery por agendamento,
em vez de herdar o orçamento global de execução de relatórios.
Anexos renderizados de alertas têm um orçamento separado de captura no navegador, limitado pelo
tempo restante do alerta e pelo orçamento de execução de relatórios configurado. O tempo gasto
avaliando a condição do alerta não consome esse orçamento de captura separado.

<a id="feature-flag-and-permissions-checks"></a>

### Verificações de feature flag e permissões

Se você não vê "Alerts & Reports" na seção _Manage_ do dropdown Settings na interface do Superset, precisa habilitar a feature flag `ALERT_REPORTS` (veja acima). Habilite outra feature flag e verifique se ela teve efeito, para confirmar que seu arquivo de configuração está sendo carregado.

Entre como admin para garantir que tem as permissões adequadas.

<a id="check-the-logs-of-your-celery-worker"></a>

### Confira os logs do worker Celery

É a melhor fonte de informação sobre o problema. Em uma implantação com docker compose, você pode fazer isso com um comando como `docker logs superset_worker --since 1h`.

<a id="csv-and-excel-chart-data-request-failures"></a>

### Falhas nas requisições de dados de gráficos em CSV e Excel

O worker usa o query context salvo para fazer POST no endpoint de exportação de dados de gráficos,
recaindo na exportação GET legada quando não é possível gerar um query context.
`ALERT_REPORTS_CSV_REQUEST_TIMEOUT` (60 segundos por padrão) limita as operações de socket;
o orçamento de execução do relatório e suas reservas de entrega/limpeza também limitam a requisição.
Timeouts de conexão e de leitura são informados como timeouts de geração de CSV/Excel.
Esses timeouts de anexo são registrados em nível de erro e marcam explicitamente a tarefa do relatório
como falha, enquanto a execução do relatório mantém o estado ERROR e o histórico separado de
notificações de erro. O tratamento de outras exceções HTTP 408 não muda.

Para tolerar falhas de transporte breves, os operadores podem optar por
`ALERT_REPORTS_CSV_REQUEST_RETRY = True` (padrão: `False`). Isso permite **uma** nova tentativa
em falhas transitórias de conexão/leitura e em HTTP 429, 500, 502, 503 ou 504. Outros
status HTTP não são repetidos. O recuo é de 0,5 segundo, estendido a no máximo 2 segundos
para um `Retry-After` numérico; atrasos maiores, inválidos ou baseados em data não são repetidos
na hora. As duas tentativas e o recuo compartilham a tolerância de timeout da requisição inicial e
respeitam o orçamento de execução restante. Requisições sem limite não são repetidas.
Uma requisição que consome o timeout inteiro **não** ganha outro timeout completo.
Timeouts de socket não são cancelamento por tempo de relógio: os limites existentes das tarefas de relatório continuam
interrompendo o trabalho em andamento. Uma consulta que estourou o tempo no servidor pode continuar rodando; então habilitar
novas tentativas pode aumentar a carga no banco. Mantenha as novas tentativas desabilitadas, a menos que sejam adequadas à
sua implantação; desative a configuração para reverter o comportamento de novas tentativas.

Os diagnósticos do worker incluem identificadores do agendamento/gráfico, um caminho de endpoint fixo (sem
query string), categoria do erro, status HTTP, timeout, duração decorrida e tentativa.
Em erros HTTP, no máximo 4097 bytes da resposta são lidos, para aplicar um limite de 4096 bytes.
Só tipos de erro reconhecidos do Superset, de até quatro erros JSON, são mantidos;
mensagens livres, campos extras e corpos não JSON ou grandes demais são ocultados ou
omitidos. Cookies, cabeçalhos de autenticação, URLs, SQL e payloads de consulta não são
incluídos nesses diagnósticos de transporte. Um HTTP 400 continua, portanto, sendo uma falha a
investigar, e não motivo para repetir a mesma requisição.

<a id="check-the-playwright-and-chromium-installation"></a>

### Confira a instalação do Playwright e do Chromium

Para tirar um screenshot, o worker acessa o dashboard ou gráfico com um Chromium headless controlado pelo Playwright e então tira o screenshot. Se você consegue enviar um gráfico como CSV, XLSX ou texto, mas não como PNG, o problema pode estar no navegador. Se o pacote Playwright não estiver instalado, as tentativas de screenshot falham com um erro que inclui `Playwright is required for screenshots`. Se o Playwright estiver instalado, mas o Chromium estiver ausente ou falhar ao iniciar, o erro inclui `Failed to launch the headless browser for screenshots`, seguido do erro de inicialização subjacente.

Se você mesmo cuida da instalação do navegador headless, confirme que o Chromium inicia no ambiente do worker. Abra o Python no ambiente do worker e rode:

```python
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    print(browser.version)
    browser.close()
```

Isso deve imprimir a versão do Chromium.

<a id="send-a-test-email"></a>

### Envie um e-mail de teste

Um sintoma de conexão inválida com o servidor de e-mail é o erro `[Errno 110] Connection timed out` nos logs quando o relatório tenta enviar.

Confirme com um teste que sua configuração de e-mail de saída está correta. Aqui está o teste mais simples, para um serviço SMTP sem autenticação rodando na porta 25. Se você envia via SSL, por exemplo, estude como o [código do Superset envia e-mails](https://github.com/apache/superset/blob/master/superset/utils/core.py#L818) e teste com esses comandos e argumentos.

Abra o Python no ambiente do worker, troque todos os valores de exemplo e rode:

```python
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

from_email = 'superset_emails@example.com'
to_email = 'your_email@example.com'
msg = MIMEMultipart()
msg['From'] = from_email
msg['To'] = to_email
msg['Subject'] = 'Superset SMTP config test'
message = 'It worked'
msg.attach(MIMEText(message))
mailserver = smtplib.SMTP('smtpmail.example.com', 25)
mailserver.sendmail(from_email, to_email, msg.as_string())
mailserver.quit()
```

Isso deve enviar um e-mail.

Correções possíveis:

- Alguns provedores de nuvem desabilitam o envio de e-mail SMTP sem autenticação para evitar spam. Por exemplo, a [Azure bloqueia a porta 25 por padrão em algumas máquinas](https://learn.microsoft.com/en-us/azure/virtual-network/troubleshoot-outbound-smtp-connectivity). Libere essa porta ou use outro método de envio.
- Use outro conjunto de credenciais SMTP que você confirme funcionar nesse ambiente.

<a id="browse-to-your-report-from-the-worker"></a>

### Acesse o relatório a partir do worker

O worker pode não estar conseguindo alcançar o relatório. Ele usa o valor de `WEBDRIVER_BASEURL` para acessar o relatório. Se essa rota for inválida, ou apresentar um desafio de autenticação que o worker não consegue passar, o screenshot do relatório falha.

Verifique isso tentando fazer `curl` na URL de um relatório que aparece nos logs de erro do worker. Por exemplo, no ambiente do worker, rode `curl http://superset:8088/dashboard/1/`. As respostas podem variar conforme o dashboard exista — por exemplo, talvez você precise trocar o `1` na URL. Se houver nos logs uma URL de um screenshot de relatório que falhou, é um bom ponto de partida. O objetivo é descobrir um valor válido para `WEBDRIVER_BASEURL` e saber se algo como HTTPS ou autenticação está redirecionando o worker.

Em uma implantação com medidas de autenticação como HTTPS e Single Sign-On, pode fazer sentido o worker acessar diretamente a aplicação Superset rodando no mesmo local, evitando a necessidade de login. Por exemplo, você poderia usar `WEBDRIVER_BASEURL="http://superset:8088"` em uma implantação com docker compose e definir `"force_https": False,` no seu `TALISMAN_CONFIG` — adequado apenas para um ambiente de desenvolvimento isolado ou quando o HTTPS é exigido por um proxy confiável na frente do Superset.

<a id="duplicate-report-deliveries"></a>

### Entregas duplicadas de relatórios

Em algumas configurações de implantação, um relatório agendado pode ser entregue mais de uma vez perto do horário planejado. Isso costuma acontecer quando mais de um processo é responsável por rodar o agendamento de alertas e relatórios (por exemplo, vários agendadores ou instâncias do Celery beat). Para evitar e-mails ou notificações duplicados:

- Garanta que só **um único processo agendador/beat** esteja configurado para disparar alertas e relatórios em um ambiente.
- Se você roda **vários workers Celery**, verifique se continua havendo só um componente responsável por agendar as tarefas de relatórios (os workers devem executar tarefas, não agendá-las por conta própria).
- Revise a configuração de implantação/orquestração (por exemplo, systemd, Docker ou Kubernetes) para garantir que o agendador de alertas e relatórios **não seja iniciado em vários lugares por engano**.

<a id="scheduling-queries-as-reports"></a>

## Agendando consultas como relatórios

Você pode, opcionalmente, permitir que os usuários agendem consultas diretamente no SQL Lab. Isso é feito acrescentando
metadados extras às consultas salvas, que são então lidos por um agendador externo (como o
[Apache Airflow](https://airflow.apache.org/)).

Para permitir consultas agendadas, adicione o seguinte a `SCHEDULED_QUERIES` no arquivo de configuração:

```python
SCHEDULED_QUERIES = {
    # This information is collected when the user clicks "Schedule query",
    # and saved into the `extra` field of saved queries.
    # See: https://github.com/mozilla-services/react-jsonschema-form
    'JSONSCHEMA': {
        'title': 'Schedule',
        'description': (
            'In order to schedule a query, you need to specify when it '
            'should start running, when it should stop running, and how '
            'often it should run. You can also optionally specify '
            'dependencies that should be met before the query is '
            'executed. Please read the documentation for best practices '
            'and more information on how to specify dependencies.'
        ),
        'type': 'object',
        'properties': {
            'output_table': {
                'type': 'string',
                'title': 'Output table name',
            },
            'start_date': {
                'type': 'string',
                'title': 'Start date',
                # date-time is parsed using the chrono library, see
                # https://www.npmjs.com/package/chrono-node#usage
                'format': 'date-time',
                'default': 'tomorrow at 9am',
            },
            'end_date': {
                'type': 'string',
                'title': 'End date',
                # date-time is parsed using the chrono library, see
                # https://www.npmjs.com/package/chrono-node#usage
                'format': 'date-time',
                'default': '9am in 30 days',
            },
            'schedule_interval': {
                'type': 'string',
                'title': 'Schedule interval',
            },
            'dependencies': {
                'type': 'array',
                'title': 'Dependencies',
                'items': {
                    'type': 'string',
                },
            },
        },
    },
    'UISCHEMA': {
        'schedule_interval': {
            'ui:placeholder': '@daily, @weekly, etc.',
        },
        'dependencies': {
            'ui:help': (
                'Check the documentation for the correct format when '
                'defining dependencies.'
            ),
        },
    },
    'VALIDATION': [
        # ensure that start_date <= end_date
        {
            'name': 'less_equal',
            'arguments': ['start_date', 'end_date'],
            'message': 'End date cannot be before start date',
            # this is where the error message is shown
            'container': 'end_date',
        },
    ],
    # link to the scheduler; this example links to an Airflow pipeline
    # that uses the query id and the output table as its name
    'linkback': (
        'https://airflow.example.com/admin/airflow/tree?'
        'dag_id=query_${id}_${extra_json.schedule_info.output_table}'
    ),
}
```

Essa configuração se baseia no
[react-jsonschema-form](https://github.com/mozilla-services/react-jsonschema-form) e adiciona um
item de menu chamado "Schedule" ao SQL Lab. Ao clicar nele, abre-se um modal em que
o usuário pode adicionar os metadados necessários para agendar a consulta.

Essas informações podem então ser obtidas no endpoint `/api/v1/saved_query/` e usadas para
agendar as consultas que têm `schedule_info` nos metadados JSON. Para agendadores além do
Airflow, campos adicionais podem ser facilmente acrescentados à configuração acima.

> **Dica n8n:** um workflow agendado no n8n pode ler `GET /api/v1/saved_query/`, filtrar as consultas com
> `schedule_info` e executá-las via `POST /api/v1/sqllab/execute/` — veja [n8n + API REST](../../user-docs/integracoes/n8n-api.md).

<a id="microsoft-teams-configuration"></a>

## Configuração do Microsoft Teams

O Teams é um destino de notificação opcional, desabilitado por padrão, para
alertas sem anexo em canais padrão. Cada implantação suporta um
tenant Microsoft e uma identidade de bot. Relatórios agendados, canais privados/compartilhados,
mensagens diretas e anexos de arquivos não são suportados.

<a id="install-and-configure"></a>

### Instale e configure

Instale o extra nas imagens do servidor web e do worker Celery, usando a mesma
release do Superset da implantação:

```bash
pip install 'apache-superset[teams]==<your-superset-version>'
superset db upgrade
```

Configure os dois processos com as mesmas configurações de servidor. Carregue o valor do segredo
de um cofre de segredos da implantação, em vez de colocá-lo no controle de versão:

```python
import os

FEATURE_FLAGS = {
    "ALERT_REPORTS": True,
}
ALERT_REPORTS_TEAMS = {
    "tenant_id": os.environ["TEAMS_TENANT_ID"],
    "application_id": os.environ["TEAMS_APPLICATION_ID"],
    "credential": os.environ["TEAMS_CLIENT_SECRET"],
    "destinations": [
        {
            "key": "ops",
            "label": "Operations alerts",
            "team_id": os.environ["TEAMS_OPS_TEAM_ID"],
            "channel_id": os.environ["TEAMS_OPS_CHANNEL_ID"],
        },
    ],
}
```

As chaves de destino precisam ser identificadores únicos e estáveis, com 1 a 128 letras, dígitos,
sublinhados ou hífens, começando por letra ou dígito. Mantenha as chaves estáveis ao
mudar o roteamento. Cada destino exige um rótulo, um ID de team e um ID de canal.
Aprove apenas canais padrão no tenant configurado. Chaves ou canais duplicados
e campos de configuração desconhecidos são rejeitados. Um mapeamento vazio deixa o
Teams não configurado.

Em `team_id`, use o ID de thread do Teams, por exemplo `19:example@thread.tacv2`,
e não o GUID do grupo do Microsoft 365 exibido como Team ID no Graph ou no centro de administração
do Teams. No Teams, abra **Mais opções (…) > Obter link para a equipe**.
Copie o valor entre `/l/team/` e `/conversations` e decodifique-o da URL
(`%3A` vira `:` e `%40` vira `@`). Não use o parâmetro `groupId` do link.
Em `channel_id`, use **Obter link para o canal** e decodifique da URL o valor logo
após `/l/channel/`. Veja os [formatos de link do Teams](https://learn.microsoft.com/en-us/microsoftteams/platform/concepts/build-and-test/deep-link-teams) da Microsoft.
O callback de instalação compara `team_id` de forma exata. Um GUID de grupo faz com que
os eventos de instalação retornem 403 e deixa o destino sem uma instalação
ativa.

Mescle `ALERT_REPORTS` às suas feature flags existentes. O Teams é habilitado por uma configuração
`ALERT_REPORTS_TEAMS` válida e pelo extra `teams` instalado. Reinicie o servidor
web e os workers após mudar a configuração ou fazer a rotação de um segredo. Aplique a migração
antes de aceitar eventos de instalação. A configuração do agendador, do broker e do worker
das instruções anteriores de Alertas e Relatórios continua valendo; o SDK do Teams
não roda outro servidor web. Alertas do Teams sem anexo não precisam de
navegador nem de worker de screenshots.

<a id="register-the-microsoft-app"></a>

### Registre o app da Microsoft

Use um aplicativo do Microsoft Entra restrito à sua organização e um registro de Azure
Bot com o mesmo application ID e tenant. Crie um client secret
e coloque o **valor** dele em `TEAMS_CLIENT_SECRET`. Habilite o canal Microsoft Teams
no registro do bot. Defina o messaging endpoint como
`https://superset.example/api/v1/teams/events/`, usando o seu host HTTPS público e
qualquer prefixo de URL da implantação. Veja a
[orientação de registro de bots](https://learn.microsoft.com/en-us/azure/bot-service/bot-service-quickstart-registration?view=azure-bot-service-4.0) da Microsoft.

Empacote o app somente de notificações para o catálogo de apps do Teams da sua organização.
O bot precisa suportar apenas o escopo team e ter `isNotificationOnly` habilitado;
veja a [referência do manifest](https://learn.microsoft.com/en-us/microsoftteams/platform/resources/schema/manifest-schema#bots).
Este exemplo usa a versão 1.22 do manifest, que suporta os campos necessários:

```json
{
  "$schema": "https://developer.microsoft.com/json-schemas/teams/v1.22/MicrosoftTeams.schema.json",
  "manifestVersion": "1.22",
  "version": "1.0.0",
  "id": "cccccccc-cccc-4ccc-8ccc-cccccccccccc",
  "developer": {
    "name": "Your organization",
    "websiteUrl": "https://superset.example/",
    "privacyUrl": "https://superset.example/privacy",
    "termsOfUseUrl": "https://superset.example/terms"
  },
  "name": { "short": "Superset Alerts" },
  "description": {
    "short": "Superset alert notifications",
    "full": "Receive configured Superset alerts in approved standard Teams channels."
  },
  "icons": { "outline": "outline.png", "color": "color.png" },
  "accentColor": "#20A7C9",
  "bots": [
    {
      "botId": "bbbbbbbb-bbbb-4bbb-8bbb-bbbbbbbbbbbb",
      "scopes": ["team"],
      "isNotificationOnly": true,
      "supportsFiles": false
    }
  ]
}
```

Troque o `id` do pacote por um novo UUID e o `botId` pelo seu application
ID configurado. Troque as URLs de exemplo pelas páginas publicadas da sua organização. Inclua
o `manifest.json`, um ícone de contorno transparente 32×32 e um ícone colorido 192×192 na
raiz do ZIP do app. Peça ao administrador do Teams que aprove o pacote e permita
a instalação nas equipes selecionadas. Instale-o em cada equipe aprovada depois que o
callback estiver acessível. Configure no servidor os identificadores reais de equipe e canal de cada
canal padrão; rótulos de exibição e nomes de grupos do Microsoft 365 não são
IDs de roteamento. Não adicione escopos pessoais ou de chat em grupo, suporte a arquivos nem
capacidades de canais privados/compartilhados.

Instalar o app atualiza o registro de instalação da equipe, mas não
aprova nenhum destino. Configure a lista de permitidos separadamente. Desinstalar marca
a instalação como inativa; reinstalar atualiza a URL de serviço verificada e
reativa o mesmo registro. Se uma instalação inicial aconteceu antes de o roteamento do callback
estar pronto, remova e reinstale o app para gerar um novo evento.
Eventos de ciclo de vida exigem um timestamp de origem com fuso. Eventos mais antigos são
confirmados sem mudar o estado da instalação, e a remoção vence em caso de empate de timestamp.
Registros de remoção são mantidos mesmo quando o evento de instalação ainda não chegou.

<a id="route-the-callback"></a>

### Roteie o callback

Seu ingress precisa encaminhar `POST /api/v1/teams/events/` (incluindo a barra
final) para o Flask, preservando o cabeçalho Authorization e o corpo JSON. O callback
aceita corpos de até 256 KiB, ou um limite de corpo menor da implantação, e retorna 413
para requisições grandes demais, antes da interpretação do JSON, da autenticação do SDK ou de acesso ao banco.
Não passe esse caminho por um redirecionamento de login do navegador nem por um desafio de SSO no ingress. Mantenha
a terminação TLS e a URL pública configurada consistentes. As outras rotas do Superset mantêm
os requisitos normais de autenticação e CSRF; não isente a API inteira.
O callback valida o token do conector da Microsoft, o aplicativo, o tenant, a equipe aprovada
e a URL de serviço assinada antes de alterar instalações.

Permita conectividade de saída do servidor web para as chaves de assinatura do conector e
dos workers para a obtenção de tokens no Entra e para a URL de serviço verificada do Bot Framework.
Use os endpoints da nuvem pública da Microsoft suportados por este adaptador. Trocar
a identidade do bot exige configuração correspondente nos processos web e worker
e uma nova instalação verificada para essa identidade.

<a id="create-a-teams-alert"></a>

### Crie um alerta do Teams

1. Instale o app em cada equipe aprovada assim que o callback estiver acessível.
2. Em **Alerts & reports**, crie um alerta e desabilite os anexos.
3. Escolha **Teams** como método de notificação e selecione um destino aprovado
   pelo rótulo de exibição. Adicione outro método de notificação Teams para notificar outro
   canal.
4. Salve o alerta e confira os logs de execução após a entrega.

Cada alerta cria uma postagem separada no canal, com o nome, a descrição
opcional e um link **Open in Superset**, quando a inclusão de links está habilitada.
Erros de execução mostram uma mensagem genérica de falha, em vez de diagnósticos SQL.

Você pode salvar um alerta antes de instalar o bot, mas a entrega exige uma instalação
ativa. Destinos salvos que deixaram de estar configurados continuam visíveis
como indisponíveis. Restaure a chave estável do destino ou selecione um substituto.
As credenciais são gerenciadas na configuração da implantação, e não no editor de alertas.

<a id="configure-a-recipient-through-the-api"></a>

### Configure um destinatário pela API

Use o tipo de destinatário `Teams`, `recipient_config_json` contendo apenas
`{"target": "ops"}` e `report_format="NONE"`. Troque `ops` por uma chave de destino
configurada. A criação, a atualização e a validação na entrega aplicam as mesmas
restrições, inclusive em atualizações parciais de alertas salvos.

A API protegida de destinos retorna chaves, rótulos e disponibilidade da instalação,
sem credenciais nem detalhes de roteamento.

<a id="troubleshooting"></a>

### Solução de problemas

| Sintoma | Verifique |
| --- | --- |
| O Teams não aparece no editor | Instale o extra, habilite `ALERT_REPORTS`, forneça uma configuração válida do Teams, escolha um alerta e desabilite os anexos. |
| O destino diz "Bot installation required" | Verifique se o bot está instalado na equipe configurada e se o callback recebeu o evento de instalação. Salvar é permitido antes da instalação; a entrega exige um registro ativo. |
| O destino salvo diz "Unavailable" | Restaure a chave estável original ou escolha um substituto aprovado. Mudanças de configuração não reescrevem destinatários salvos. |
| O callback retorna 404 | Verifique se `ALERT_REPORTS_TEAMS` está configurado, o caminho/prefixo do ingress e se a requisição chegou a esta implantação. |
| O callback retorna 503 | Verifique se o SDK opcional está instalado e se a configuração da implantação passa na validação. Um worker de callback ocupado retorna 503 depois de esperar no máximo um segundo pelo lock de autenticação. |
| O callback retorna 401 ou 403 | Verifique a autenticação do token do conector, os IDs de aplicativo/tenant do bot, a equipe aprovada, a URL de serviço assinada e se o ingress preservou o Authorization. Cookies do navegador não autenticam esta rota. |
| A entrega falha na autorização | Verifique o status da instalação, o valor/validade do segredo, o registro do bot e o acesso ao canal. Um segundo 401 após uma renovação, ou um 403, encerra a entrega. |
| Salvar falha após uma mudança de configuração | Restaure a integração/chave ou remova/substitua explicitamente os destinatários do Teams. Atualizações parciais validam o agendamento mesclado, incluindo formato e tipo de agendamento. |
| A entrega estoura o tempo ou esgota as novas tentativas | Verifique a conectividade com o Entra e o Bot Framework e o contexto de execução do worker. O orçamento de 60 segundos para novas tentativas inclui a obtenção do token e a limpeza e é limitado pelo prazo de execução. Use um worker prefork suportado, com `working_timeout` finito e `ALERT_REPORTS_WORKING_TIME_OUT_KILL=True` para o limite externo da tarefa. |
| Aparece uma postagem duplicada no canal | Uma resposta pode se perder depois de o Teams aceitar uma postagem. Novas tentativas limitadas podem criar outra postagem raiz; a entrega não é exatamente uma vez. |

Use os logs de execução de alertas existentes para inspecionar sucessos e falhas. Não copie
tokens de acesso, credenciais, respostas brutas do SDK nem diagnósticos SQL em mensagens de canal
ou relatos de problemas. Faça a rotação de credenciais pela configuração da implantação;
não há página de gestão de credenciais no navegador.

<a id="delivery-timeouts-and-retries"></a>

### Timeouts e novas tentativas de entrega

A entrega permite até quatro tentativas dentro de um orçamento cooperativo de 60 segundos para novas tentativas,
limitado pelo prazo de execução restante do relatório. As requisições têm timeouts de socket
de no máximo 10 segundos. A limitação de taxa respeita o atraso de nova tentativa da Microsoft, e
uma autenticação expirada pode ser renovada uma vez. Uma resposta perdida pode causar postagens duplicadas.

Timeouts de socket não limitam a resolução de DNS nem uma resposta de streaming inteira. Para
um limite de tempo externo, use um worker Celery prefork com
[suporte a limites de tempo](https://docs.celeryq.dev/en/stable/userguide/workers.html#time-limits),
mantenha `ALERT_REPORTS_WORKING_TIME_OUT_KILL=True` e defina um `working_timeout`
finito no agendamento. Esses limites cobrem a tarefa de alerta inteira, incluindo a execução da consulta
e a entrega. O encerramento forçado da tarefa não garante a limpeza de recursos.

**Recursos**

- [Tutorial: Automated Alerts and Reporting via Slack/Email in Superset](https://dev.to/ngtduc693/apache-superset-topic-5-automated-alerts-and-reporting-via-slackemail-in-superset-2gbe)
- [Blog: Integrating Slack alerts and Apache Superset for better data observability](https://medium.com/affinityanswers-tech/integrating-slack-alerts-and-apache-superset-for-better-data-observability-fd2f9a12c350)
