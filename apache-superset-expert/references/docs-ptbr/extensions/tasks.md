<a id="global-task-framework"></a>

# Global Task Framework (framework global de tarefas)

O Global Task Framework (GTF) oferece uma forma unificada de gerenciar tarefas em segundo plano. Ele cuida da execução das tarefas, do acompanhamento de progresso, do cancelamento e da deduplicação, tanto na execução síncrona quanto na assíncrona. O framework usa locks distribuídos internamente para garantir operações sem condições de corrida — você não precisa se preocupar com conflitos de criação ou cancelamento concorrentes.

<a id="enabling-gtf"></a>

## Habilitando o GTF

O GTF vem desabilitado e precisa ser habilitado pela feature flag `GLOBAL_TASK_FRAMEWORK` no seu `superset_config.py`:

```python
FEATURE_FLAGS = {
    "GLOBAL_TASK_FRAMEWORK": True,
}
```

Com o GTF desabilitado:

- O item de menu da interface Task List fica oculto
- Os endpoints `/api/v1/task/*` retornam 404
- Chamar ou agendar uma função decorada com `@task` lança `GlobalTaskFrameworkDisabledError`

> **Nota — migração futura:** quando o GTF for considerado estável, ele substituirá as tarefas Celery legadas de funcionalidades nativas como miniaturas e alertas e relatórios. Habilitar esta flag prepara sua instalação para essa migração.

<a id="quick-start"></a>

## Início rápido

<a id="define-a-task"></a>

### Defina uma tarefa

```python
from superset_core.tasks.decorators import task, get_context

@task
def process_data(dataset_id: int) -> None:
    ctx = get_context()

    @ctx.on_cleanup
    def cleanup():
        logger.info("Processing complete")

    data = fetch_dataset(dataset_id)
    process_and_cache(data)
```

<a id="execute-a-task"></a>

### Execute uma tarefa

```python
# Async execution - schedules on Celery worker
task = process_data.schedule(dataset_id=123)
print(task.status)  # "pending"

# Sync execution - runs inline in current process
task = process_data(dataset_id=123)
# ... blocks until complete
print(task.status)  # "success"
```

<a id="async-vs-sync-execution"></a>

### Execução assíncrona vs. síncrona

| Método        | Quando usar                                                                                    |
| ------------- | ---------------------------------------------------------------------------------------------- |
| `.schedule()` | Operações longas, processamento em segundo plano, quando você precisa retornar imediatamente   |
| Chamada direta | Operações curtas, quando a deduplicação importa, quando você precisa do resultado antes de responder |

Os dois modos oferecem os mesmos recursos: deduplicação, acompanhamento de progresso, cancelamento e visibilidade na interface Task List. A diferença é se a execução acontece em um worker Celery (assíncrona) ou inline (síncrona).

<a id="task-lifecycle"></a>

## Ciclo de vida da tarefa

```
PENDING ──→ IN_PROGRESS ────→ SUCCESS
   │             │
   │             ├──────────→ FAILURE
   │             ↓                ↑
   │         ABORTING ────────────┘
   │             │
   │             ├──────────→ TIMED_OUT (timeout)
   │             │
   └─────────────┴──────────→ ABORTED (user cancel)
```

| Status        | Descrição                                                    |
| ------------- | ------------------------------------------------------------ |
| `PENDING`     | Na fila, aguardando execução                                 |
| `IN_PROGRESS` | Em execução                                                  |
| `ABORTING`    | Abort/timeout disparado, handlers de abort rodando           |
| `SUCCESS`     | Concluída com sucesso                                        |
| `FAILURE`     | Falhou com erro, exceção em handler de abort/cleanup, recolhida como órfã ou autoisolamento (self-fence) do worker |
| `ABORTED`     | Cancelada por usuário/admin                                  |
| `TIMED_OUT`   | Excedeu o timeout configurado                                |

<a id="context-api"></a>

## API de contexto

Acesse o contexto da tarefa via `get_context()` dentro de qualquer função `@task`. O contexto oferece métodos para atualizar metadados da tarefa e registrar handlers.

<a id="updating-task-metadata"></a>

### Atualizando metadados da tarefa

Use `update_task()` para informar o progresso e armazenar dados de payload customizados:

```python
@task
def my_task(items: list[int]) -> None:
    ctx = get_context()

    for i, item in enumerate(items):
        result = process(item)
        ctx.update_task(
            progress=(i + 1, len(items)),
            payload={"last_result": result}
        )
```

> 💡 **Dica:** chame `update_task()` uma vez por iteração para melhor desempenho. Escritas frequentes no banco são limitadas (throttled) para reduzir a carga no metastore; então agrupar progresso e payload em uma única chamada garante que ambos sejam persistidos ao mesmo tempo.

<a id="progress-formats"></a>

#### Formatos de progresso

O parâmetro `progress` aceita três formatos:

| Formato           | Exemplo             | Exibição                |
| ----------------- | ------------------- | ----------------------- |
| `tuple[int, int]` | `progress=(3, 100)` | 3 de 100 (3%) com ETA   |
| `float` (0.0–1.0) | `progress=0.5`      | 50% com ETA             |
| `int`             | `progress=42`       | 42 processados          |

> 💡 **Dica:** use o formato de tupla `(atual, total)` sempre que possível. Ele dá a informação mais rica ao usuário: mostra a contagem e a porcentagem, e ainda calcula o ETA automaticamente.

#### Payload

O parâmetro `payload` armazena metadados customizados que ajudam o usuário a entender o que a tarefa está fazendo. Cada chamada a `update_task()` é mesclada ao payload existente (chaves de primeiro nível são adicionadas ou sobrescritas; as que você não passa são preservadas), então uma tarefa pode montar seu payload aos poucos.

Na interface Task List, quando há payload definido, aparece um ícone de informação na coluna **Details**. O usuário pode passar o mouse sobre ele para ver o conteúdo JSON.

<a id="forcing-an-immediate-write"></a>

#### Forçando uma escrita imediata

Por padrão, `update_task()` limita as escritas no banco (agrupando atualizações frequentes para reduzir a carga no metastore, no máximo uma escrita a cada `TASK_PROGRESS_UPDATE_THROTTLE_INTERVAL` segundos, padrão 2). Passe `immediate=True` para ignorar a limitação e gravar de forma síncrona:

```python
ctx.update_task(payload={"result_cache_key": key}, immediate=True)
```

Use isso apenas quando outro consumidor precisar enxergar a atualização assim que a tarefa terminar — por exemplo, uma tarefa dependente que lê o payload de um pré-requisito no instante em que a barreira de dependência é liberada. Para relatar progresso comum, prefira o comportamento padrão, com limitação.

<a id="task-state-public-properties-private-state-and-results"></a>

#### Estado da tarefa: propriedades públicas, estado privado e resultados

O estado de uma tarefa fica em três níveis:

1. **`properties` públicas** — estado de runtime nomeado e configuração de execução
   (`is_abortable`, `progress_*`, `dedupe_count`, `execution_mode`, `timeout`,
   `error_message`). Retornadas pela API REST de tarefas e exibidas na interface Task List.
2. **Propriedades privadas** — estado interno exposto aos consumidores da API
   **apenas em modo debug** (caso contrário, a chave `private` inteira é removida). Têm
   namespaces estruturalmente isolados, para que uma chave livre de um tipo de tarefa nunca
   colida com uma chave do framework:
   - `private.framework` — chaves nomeadas do framework, comuns a toda tarefa: o
     id do job Celery que o reaper de órfãs revoga (`celery_task_id`) e dados de debug de erro
     (`exception_type`, `stack_trace`). Gravadas apenas pelo framework, via
     `task.update_framework_private({...})`.
   - `private.task` — handles internos livres, específicos do tipo de tarefa (ex.: o
     handle de cancelamento no engine da tarefa de consulta chart-data,
     `cancel_query_id`/`cancel_database_id`). Gravados pelo código da tarefa/execução via
     `task.update_task_private({...})`. A tarefa de consulta chart-data substitui seu
     handle quando a consulta passa para outro cursor (ou, no Impala, outra
     instrução) e o limpa (`null`) quando aquele cursor ou instrução termina.
   - `private.subscription` — a contabilidade por cliente de uma
     [política de assinatura](#assinaturas-por-cliente-políticas-de-assinatura)
     (ex.: a lista de consumidores por aba do chart-data). Gravada
     apenas a partir dos hooks da política, via `TaskDAO.merge_subscription_state(task, {...})`;
     o executor nunca a grava, e suas escritas da propriedade inteira preservam o
     valor atual da linha em vez de sobrescrevê-lo.
   Todos os namespaces são mesclados de forma independente (uma escrita em um nunca apaga outro).
3. **Resultados (`payload`)** — saída da tarefa voltada ao usuário final (intermediária/final):
   ex.: um `cache_key` ou uma URL de acompanhamento do engine. Definidos via
   `ctx.update_task(payload=...)` e exibidos no balão de informação da Task List. Em
   modo debug, o balão mostra o estado `private` em uma seção separada abaixo.

Regra prática: status voltado ao usuário → `properties` de primeiro nível; saída voltada ao usuário →
`payload`; encanamento do framework → `private.framework`; handles internos
específicos da tarefa → `private.task`; contabilidade da política de assinatura →
`private.subscription`.

### Handlers

Registre handlers para rodar lógica de limpeza ou responder a pedidos de abort:

| Handler      | Quando roda                        | Caso de uso                                     |
| ------------ | ---------------------------------- | ----------------------------------------------- |
| `on_cleanup` | Sempre (sucesso, falha, abort)     | Liberar recursos, fechar conexões               |
| `on_abort`   | Quando a tarefa é abortada         | Definir flag de parada, cancelar operações externas |

```python
@task
def my_task() -> None:
    ctx = get_context()

    @ctx.on_cleanup
    def cleanup():
        logger.info("Task ended, cleaning up")

    @ctx.on_abort
    def handle_abort():
        logger.info("Abort requested")

    # ... task logic
```

Vários handlers do mesmo tipo executam em ordem LIFO (o último registrado roda primeiro). Os handlers de abort rodam primeiro quando o abort é detectado; depois, os de cleanup rodam quando a tarefa termina. Se a tarefa terminar enquanto seus handlers de abort ainda estão rodando — por exemplo, depois que um handler define uma flag de parada e antes de terminar de cancelar uma consulta —, o framework espera até 30 segundos por eles antes de rodar os handlers de cleanup e definir o status final.

<a id="best-effort-execution"></a>

#### Execução best-effort

**Todos os handlers registrados sempre serão tentados, mesmo que um falhe.** Isso garante que a falha de um handler não impeça os outros de rodar sua lógica de limpeza.

Por exemplo, se você tem três handlers de cleanup e o segundo lança uma exceção:

1. O handler 3 roda ✓
2. O handler 2 lança uma exceção ✗ (registrada em log, mas a execução continua)
3. O handler 1 roda ✓

Se algum handler falhar, a tarefa é marcada como `FAILURE`, com detalhes de erro combinados mostrando todas as falhas.

> 💡 **Dica:** escreva handlers independentes e autocontidos. Não suponha que os handlers anteriores tiveram sucesso nem dependa de estado compartilhado entre handlers.

<a id="making-tasks-abortable"></a>

## Tornando tarefas abortáveis

Quando o usuário clica em **Cancel** na Task List, o sistema decide se **aborta** (para) a tarefa ou se **cancela a assinatura** (remove o usuário de uma tarefa compartilhada). O abort ocorre quando:

- É uma tarefa privada ou de sistema
- É uma tarefa compartilhada e o usuário é o último assinante
- Um admin marca **Force abort** para parar a tarefa para todos os assinantes

Tarefas pendentes sempre podem ser abortadas: elas simplesmente não começam. Tarefas em andamento precisam de um handler de abort para serem abortáveis:

```python
@task
def abortable_task(items: list[str]) -> None:
    ctx = get_context()
    should_stop = False

    @ctx.on_abort
    def handle_abort():
        nonlocal should_stop
        should_stop = True
        logger.info("Abort signal received")

    @ctx.on_cleanup
    def cleanup():
        logger.info("Task ended, cleaning up")

    for item in items:
        if should_stop:
            return  # Exit gracefully
        process(item)
```

**Pontos principais:**

- Registrar `on_abort` marca a tarefa como abortável e inicia o listener de abort
- O handler de abort dispara automaticamente quando o abort é acionado
- Use o padrão de flag para parar o processamento de forma elegante em pontos seguros
- Sem um handler de abort, tarefas em andamento não podem ser abortadas: o botão Cancel da interface Task List fica desabilitado

O framework pula automaticamente a execução se a tarefa foi abortada enquanto estava pendente: não é preciso verificar manualmente no início da tarefa.

> 💡 **Dica:** implemente sempre um handler de abort em tarefas longas. Isso permite que os usuários cancelem tarefas desnecessárias e liberem capacidade dos workers para outras operações.

<a id="per-client-subscriptions-subscription-policies"></a>

### Assinaturas por cliente (políticas de assinatura)

O framework registra assinaturas de tarefas na **granularidade do principal**: uma linha de assinante por
usuário autenticado (ou convidado embedded). A decisão abortar-vs-cancelar-assinatura acima
conta principals. Para a maioria dos tipos de tarefa, isso é exatamente o certo.

Alguns tipos de tarefa precisam de uma granularidade mais fina que o principal. O caso canônico é
o chart-data assíncrono: uma única tarefa `SHARED` é deduplicada entre todas as requisições
para a mesma consulta, então um usuário vendo o mesmo gráfico em **duas abas do navegador** é
um único principal com uma única linha de assinante. Se o cancelamento de qualquer aba (um
cancelamento explícito, ou o teardown ao sair da página) fosse tratado como *o* principal
saindo, ele abortaria a tarefa compartilhada e mataria a consulta ainda pendente da outra aba.

Uma **política de assinatura** permite que um tipo de tarefa refine isso sem que o framework
saiba nada sobre abas (ou qualquer outra granularidade por cliente). Registre uma no
decorator `@task`:

```python
from superset_core.tasks.subscription import TaskSubscriptionPolicy

class MyConsumerPolicy(TaskSubscriptionPolicy):
    def on_subscribe(self, task, *, principal, client_ref):
        # Record this client (e.g. append f"{principal}:{client_ref}" to a list
        # via TaskDAO.merge_subscription_state(task, {...})). Called after the
        # framework has ensured the principal's subscriber row.
        ...

    def on_unsubscribe(self, task, *, principal, client_ref) -> bool:
        # Drop this client. Return True if the principal now has no client left
        # (the framework then proceeds with its normal principal-grain rule:
        # unsubscribe the principal, and abort if it was the last subscriber);
        # return False to keep the principal subscribed because another of its
        # clients is still watching.
        ...

@task(name="my_task", scope=TaskScope.SHARED, subscription_policy=MyConsumerPolicy())
def my_task() -> None:
    ...
```

Os dois hooks rodam no processo da requisição web, dentro do lock que serializa
submit/cancel concorrentes da tarefa, então uma implementação pode fazer
read-modify-write da sua contabilidade com segurança, sem lock extra contra outros
submits/cancels. Mantenha essa contabilidade em `private.subscription` e grave-a
com `TaskDAO.merge_subscription_state(task, {...})`: o executor não segura o
lock de submit/cancel e continua gravando as propriedades da tarefa enquanto roda; por isso
o helper mescla sob um lock de linha e as escritas do próprio executor preservam esse
namespace, enquanto um simples `task.update_task_private({...})` seria sobrescrito
pela próxima escrita do executor e descartaria silenciosamente um cliente que entrou
no meio da execução. `client_ref` é o id opaco por cliente do chamador (no chart-data,
o id da aba do navegador enviado como `tab_id` na requisição); ele **não** é um token de
autorização — o framework autoriza o principal chamador antes de a política rodar, e a política
só grava ou remove entradas restritas àquele principal. Um tipo de tarefa sem política, ou uma
requisição sem `client_ref`, mantém o comportamento simples por principal. Um **Force abort**
de admin sempre aborta, ignorando a política.

## Timeouts

Defina um timeout para abortar automaticamente tarefas que demoram demais:

```python
from superset_core.tasks.decorators import task, get_context
from superset_core.tasks.types import TaskOptions

# Set default timeout in decorator
@task(timeout=300)  # 5 minutes
def process_data(dataset_id: int) -> None:
    ctx = get_context()
    should_stop = False

    @ctx.on_abort
    def handle_abort():
        nonlocal should_stop
        should_stop = True

    for chunk in fetch_large_dataset(dataset_id):
        if should_stop:
            return
        process(chunk)

# Override timeout at call time
task = process_data.schedule(
    dataset_id=123,
    options=TaskOptions(timeout=600)  # Override to 10 minutes
)
```

<a id="how-timeouts-work"></a>

### Como os timeouts funcionam

O cronômetro do timeout começa quando a tarefa começa a executar (status muda para `IN_PROGRESS`). Quando o timeout expira:

1. **Com handler de abort registrado:** a tarefa passa para `ABORTING`, os handlers de abort rodam e depois os de cleanup. O status final depende da execução dos handlers:
   - Se os handlers terminarem com sucesso → status `TIMED_OUT`
   - Se os handlers lançarem exceção, ou ainda estiverem rodando 30 segundos depois do fim da tarefa → status `FAILURE`

2. **Sem handler de abort:** o framework não consegue encerrar a tarefa à força. Um aviso é registrado e a tarefa continua rodando. A interface Task List mostra um indicador de aviso (⚠️) na coluna Details, alertando que o timeout não pode ser aplicado.

<a id="timeout-precedence"></a>

### Precedência de timeout

| Origem                | Prioridade   | Exemplo                            |
| --------------------- | ------------ | ---------------------------------- |
| `TaskOptions.timeout` | Mais alta    | `options=TaskOptions(timeout=600)` |
| `@task(timeout=...)`  | Padrão       | `@task(timeout=300)`               |
| Não definido          | Sem timeout  | A tarefa roda indefinidamente      |

Opções informadas na chamada sempre sobrescrevem os padrões do decorator, permitindo que as tarefas tenham padrões sensatos enquanto os chamadores estendem ou encurtam o timeout em casos específicos.

> ⚠️ **Atenção:** timeouts exigem um handler de abort para serem efetivos. Sem ele, o timeout dispara apenas um aviso e a tarefa continua rodando. Implemente sempre um handler de abort ao usar timeouts.

<a id="deduplication"></a>

## Deduplicação

Use `task_key` para evitar execução duplicada de tarefas:

```python
from superset_core.tasks.types import TaskOptions

# Without key - creates new task each time (random UUID)
task1 = my_task.schedule(x=1)
task2 = my_task.schedule(x=1)  # Different task

# With key - joins existing task if active
task1 = my_task.schedule(x=1, options=TaskOptions(task_key="report_123"))
task2 = my_task.schedule(x=1, options=TaskOptions(task_key="report_123"))  # Returns same task
```

Quando já existe uma tarefa com a mesma chave, o usuário é adicionado como assinante e a tarefa existente é retornada. Esse comportamento é consistente em todos os escopos — tarefas privadas naturalmente têm apenas um assinante, já que sua chave de deduplicação inclui o ID do usuário.

A deduplicação só vale para tarefas ativas (pendentes/em andamento). Quando uma tarefa termina, uma nova tarefa com a mesma chave pode ser criada.

<a id="sync-join-and-wait"></a>

### Entrar e esperar (sync join-and-wait)

Quando uma chamada síncrona entra em uma tarefa existente, ela bloqueia até a tarefa terminar:

```python
# Schedule async task
task = my_task.schedule(options=TaskOptions(task_key="report_123"))

# Later sync call with same key blocks until completion of the active task
task2 = my_task(options=TaskOptions(task_key="report_123"))
assert task.uuid == task2.uuid  # True
print(task2.status)  # "success" (terminal status)
```

<a id="task-dependencies"></a>

## Dependências entre tarefas

Tarefas podem declarar tarefas pré-requisito, formando um grafo acíclico dirigido (DAG). Passe os objetos `Task` dos pré-requisitos (retornados por `.schedule()`) em `depends_on`:

```python
from superset_core.tasks.types import TaskOptions

totals = totals_task.schedule(options=TaskOptions(task_key="totals_123"))

# `dependent` only runs once `totals` has finished successfully.
dependent = dependent_task.schedule(
    options=TaskOptions(depends_on=[totals])
)
```

Passar o objeto `Task` é o padrão canônico. Por conveniência, o `UUID` de um pré-requisito (ou a string do UUID) também é aceito quando você não tem o `Task` em mãos.

**Semântica (`all_success`).** Uma tarefa só roda quando **todos** os pré-requisitos diretos chegam a um `SUCCESS` terminal. Se **qualquer** pré-requisito terminar em um estado terminal diferente de `SUCCESS` (`FAILURE`, `ABORTED` ou `TIMED_OUT`), a dependente **não** roda e passa para `FAILURE`. Isso se propaga transitivamente: como uma dependente que falhou também não é `SUCCESS`, as dependentes dela falham por sua vez; assim, uma falha em qualquer ponto interrompe tudo o que vem depois.

**Modelo de agendamento (adiamento não bloqueante).** Todas as tarefas de um DAG são enfileiradas imediatamente. Quando uma dependente é retirada da fila antes que seus pré-requisitos estejam terminais, ela **não** segura o slot do worker: é reenfileirada por um retry do Celery com backoff curto e crescente (aprox. 1s, 3s, 5s… com teto) e o worker segue para outro trabalho. Enquanto espera, a tarefa permanece `PENDING` (exibida como "waiting on N prerequisites" na Task List). Cada adiamento emite a métrica `gtf.task.dag_deferred`.

> **Nota:** uma dependente adiada não tem heartbeat nem id de job Celery até ser de fato reivindicada (pré-requisitos atendidos), então o reaper de órfãs nunca confunde uma tarefa em espera com trabalho abandonado.

Ciclos (inclusive autodependências) são rejeitados no momento do agendamento. As arestas de dependência são removidas automaticamente quando qualquer uma das tarefas da ponta é expurgada.

**Lendo a saída de um pré-requisito.** Uma dependente lê os payloads publicados pelos pré-requisitos via `ctx.get_dependency_payloads()`, que os retorna na ordem das arestas de dependência. Combine com o pré-requisito gravando seu resultado com `ctx.update_task(payload=..., immediate=True)`, para que o valor esteja gravado (e não retido no buffer de limitação de escrita) quando a barreira de dependência liberar a dependente:

```python
@task
def totals_task() -> None:
    ctx = get_context()
    # immediate=True so the dependent observes this the moment the gate releases.
    ctx.update_task(payload={"result_cache_key": key}, immediate=True)

@task
def dependent_task() -> None:
    ctx = get_context()
    upstream = ctx.get_dependency_payloads()  # [{"result_cache_key": ...}, ...]
```

<a id="task-scopes"></a>

## Escopos de tarefa

```python
from superset_core.tasks.decorators import task
from superset_core.tasks.types import TaskScope

@task  # Private by default
def private_task(): ...

@task(scope=TaskScope.SHARED)  # Multiple users can subscribe
def shared_task(): ...

@task(scope=TaskScope.SYSTEM)  # Admin-only visibility
def system_task(): ...
```

| Escopo    | Visibilidade          | Comportamento do cancelamento                               |
| --------- | --------------------- | ----------------------------------------------------------- |
| `PRIVATE` | Apenas o criador      | Cancela imediatamente                                       |
| `SHARED`  | Todos os assinantes   | O último assinante cancela; os demais cancelam a assinatura |
| `SYSTEM`  | Apenas admins         | Admin cancela                                               |

Em tarefas `SHARED`, "último assinante" é, por padrão, na granularidade do principal; um tipo
de tarefa pode refinar o cancelamento para uma granularidade por cliente (ex.: por aba do navegador)
com uma [política de assinatura](#assinaturas-por-cliente-políticas-de-assinatura).

<a id="task-cleanup"></a>

## Limpeza de tarefas

Tarefas concluídas se acumulam no banco ao longo do tempo. Configure um job agendado de expurgo para remover tarefas antigas automaticamente:

```python
# In your superset_config.py, add to your Celery beat schedule:
CELERY_CONFIG.beat_schedule["prune_tasks"] = {
    "task": "prune_tasks",
    "schedule": crontab(minute=0, hour=0),  # Run daily at midnight
    "kwargs": {
        "retention_period_days": 90,   # Keep tasks for 90 days
        "max_rows_per_run": 10000,     # Limit deletions per run
    },
}
```

O job de expurgo só remove tarefas em estados terminais (`SUCCESS`, `FAILURE`, `ABORTED`, `TIMED_OUT`). Tarefas ativas (`PENDING`, `IN_PROGRESS`, `ABORTING`) nunca são expurgadas.

Veja `superset/config.py` para um exemplo completo de configuração.

<a id="orphan-reaping"></a>

### Recolhimento de órfãs (orphan reaping)

Uma tarefa cujo worker morre no meio da execução (OOM kill, crash, mensagem perdida no broker) ficaria `IN_PROGRESS` para sempre. Para evitar isso, o worker grava um heartbeat de vida enquanto segura a tarefa, e um job beat dedicado, `reap_orphaned_tasks`, recolhe as órfãs:

- **Heartbeat** — a cada `GTF_TASK_HEARTBEAT_INTERVAL` segundos (padrão 15), o worker em execução atualiza `tasks.last_heartbeat`. Essa escrita é deliberadamente fora de banda e não atualiza `changed_on`.
- **Recolhimento** — `reap_orphaned_tasks` marca como `FAILURE` qualquer tarefa ativa cujo heartbeat seja mais antigo que `GTF_ORPHAN_TASK_TIMEOUT` (padrão 60), para desbloquear quem espera e as dependentes; revoga seu job Celery para que uma cópia reentregue (com `task_acks_late`) não rode; e — em engines que suportam cancelamento de consulta, quando o worker morto tinha capturado um handle de cancelamento — cancela fora de banda a consulta abandonada no data warehouse. O handle identifica a operação que o worker estava rodando e é limpo quando ela termina, então o reaper nunca cancela uma operação já encerrada. Uma tarefa ainda em trabalho mantém o heartbeat atualizado e nunca é recolhida, então isso nunca interfere no abort/cleanup cooperativo de um worker vivo.
- **Autoisolamento (self-fencing)** — o reaper trata de um worker *morto*, mas um worker vivo e isolado do metastore (partição de rede, indisponibilidade do metastore) continuaria rodando uma consulta que o reaper já marcou como `FAILURE`. Para evitar esse desperdício, se as escritas de heartbeat de um worker continuarem falhando por mais que `GTF_ORPHAN_TASK_TIMEOUT` — a mesma janela usada pelo reaper —, o próprio worker falha a tarefa por dentro, cancelando qualquer consulta em andamento. Uma única falha de escrita é tolerada; só uma indisponibilidade sustentada que cubra a janela de órfã provoca o isolamento, então uma oscilação passageira nunca mata uma tarefa saudável. Não há repasse a outro worker: a tarefa simplesmente falha.

Habilite o agendamento beat de `reap_orphaned_tasks` em um intervalo curto (ex.: a cada minuto), para que tarefas órfãs — e suas consultas no warehouse — não fiquem pendentes; ele é separado do `prune_tasks` (uma exclusão de retenção mais pesada, que roda com pouca frequência). Mantenha `GTF_ORPHAN_TASK_TIMEOUT` confortavelmente maior que o intervalo de heartbeat (≥ ~3×), para que uma pausa breve ou um trecho intensivo de CPU não seja confundido com um worker morto.

```python
# In your superset_config.py, add to your Celery beat schedule:
CELERY_CONFIG.beat_schedule["reap_orphaned_tasks"] = {
    "task": "reap_orphaned_tasks",
    "schedule": crontab(minute="*", hour="*"),  # Run every minute
}
```

Ao contrário de `prune_tasks`, o reaper não recebe kwargs — ele lê `GTF_ORPHAN_TASK_TIMEOUT` da configuração.

> **Nota — cancelando a consulta subjacente:** para trabalho longo apoiado em uma consulta externa, registre um handler `on_abort` que a cancele (é assim que as tarefas assíncronas de chart-data cancelam a consulta no warehouse em engines que suportam cancelamento). Sem esse handler, um abort/timeout libera a tarefa, mas não consegue parar o trabalho externo. Handlers de abort rodam uma única vez; então, quando o trabalho externo se estende por várias operações, ou quando o handle de uma operação só existe depois que ela começou, faça o handler registrar o abort e cancelar a operação atual, se houver; a tarefa então cancela sozinha uma operação que iniciar depois e para antes da próxima. A tarefa de consulta chart-data faz isso no Impala, que só identifica a operação de uma instrução depois que ela foi enviada.

> 💡 **Dica — coordenação distribuída para notificações mais rápidas:** por padrão, a detecção de abort e o join-and-wait síncrono consultam periodicamente a linha da tarefa no banco de metadados (a cada `TASK_ABORT_POLLING_DEFAULT_INTERVAL` segundos, padrão 10). Configure `DISTRIBUTED_COORDINATION_CONFIG` (Redis/Valkey) e isso passa a ser orientado a eventos: conclusão e abort são sinalizados por **Streams** do Redis, então quem espera acorda quando o sinal chega, em vez de consultar o banco. Como as entradas dos streams são persistidas, quem lê um pouco atrasado, reconecta ou faz failover ainda recebe o sinal. Cada stream de sinal mantém só a entrada mais recente e recebe um TTL, para que streams de tarefas nunca aguardadas não se acumulem; defina a janela de retenção com `DISTRIBUTED_COORDINATION_SIGNAL_TTL` (padrão 24h). Veja [Distributed Coordination Backend](../admin-docs/configuration/cache.md#distributed-coordination-backend) para os detalhes de configuração.

<a id="api-reference"></a>

## Referência da API

<a id="task-decorator"></a>

### Decorator @task

```python
@task(
    name: str | None = None,
    scope: TaskScope = TaskScope.PRIVATE,
    timeout: int | None = None,
    subscription_policy: TaskSubscriptionPolicy | None = None,
)
```

- `name`: identificador da tarefa (padrão: nome da função)
- `scope`: `PRIVATE`, `SHARED` ou `SYSTEM`
- `timeout`: timeout padrão em segundos (pode ser sobrescrito via `TaskOptions`)
- `subscription_policy`: política opcional de assinatura por cliente, que refina a
  decisão de cancelamento por principal (veja
  [Assinaturas por cliente](#assinaturas-por-cliente-políticas-de-assinatura))

<a id="taskcontext-methods"></a>

### Métodos do TaskContext

| Método                           | Descrição                                      |
| -------------------------------- | ---------------------------------------------- |
| `update_task(progress, payload, immediate=False)` | Atualiza progresso e/ou payload customizado (`immediate=True` ignora a limitação de escrita) |
| `get_dependency_payloads()`      | Retorna os payloads das tarefas pré-requisito, na ordem das arestas de dependência |
| `on_cleanup(handler)`            | Registra um handler de cleanup                 |
| `on_abort(handler)`              | Registra um handler de abort (torna a tarefa abortável) |

### TaskOptions

```python
TaskOptions(
    task_key: str | None = None,
    task_name: str | None = None,
    timeout: int | None = None,
    depends_on: list[Task | UUID | str] | None = None
)
```

- `task_key`: chave de deduplicação (também usada como nome de exibição se `task_name` não for definido)
- `task_name`: nome de exibição legível para a interface Task List
- `timeout`: timeout em segundos (sobrescreve o padrão do decorator)
- `depends_on`: tarefas pré-requisito a aguardar antes de rodar. Passe os objetos `Task` agendados (canônico); `UUID` ou string de UUID também são aceitos (veja [Dependências entre tarefas](#dependências-entre-tarefas))

> 💡 **Dica:** forneça um `task_name` descritivo para melhor leitura na Task List. Enquanto `task_key` é usado para deduplicação e pode ser técnico (ex.: `chart_export_123`), `task_name` pode ser amigável (ex.: `"Export Sales Chart 123"`).

<a id="error-handling"></a>

## Tratamento de erros

Deixe as exceções se propagarem: o framework as captura automaticamente e define o status da tarefa como `FAILURE`:

```python
@task
def risky_task() -> None:
    # No try/catch needed - framework handles it
    result = operation_that_might_fail()
```

Em caso de falha, o framework registra:

- `error_message`: mensagem da exceção
- `exception_type`: nome da classe da exceção
- `stack_trace`: traceback completo (visível quando `SHOW_STACKTRACE=True`)

Na interface Task List, tarefas com falha mostram os detalhes do erro ao passar o mouse sobre o status. Com stack traces habilitados, um ícone de bug separado aparece na coluna **Details** para ver o traceback completo.

Os handlers de cleanup ainda rodam depois de uma exceção, para que os recursos possam ser liberados conforme necessário.

> 💡 **Dica:** use mensagens de exceção descritivas. Em ambientes com stack traces ocultos (`SHOW_STACKTRACE=False`), os usuários veem apenas a mensagem de erro e o tipo da exceção ao passar o mouse sobre tarefas com falha. Mensagens claras ajudam os usuários a resolver problemas sem depender de um administrador.
