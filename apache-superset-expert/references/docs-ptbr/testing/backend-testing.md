<a id="backend-testing"></a>

# Testes de backend

🚧 **Em breve** 🚧

Guia completo para testar o backend Python do Superset, suas APIs e interações com o banco.

<a id="topics-to-be-covered"></a>

## Tópicos a serem cobertos:

- Configuração e fixtures do pytest
- Boas práticas de testes unitários
- Testes de integração com bancos de dados
- Testes de endpoints de API
- Estratégias e padrões de mock
- Testes de operações assíncronas com Celery
- Diretrizes de testes de segurança
- Testes de desempenho e carga
- Preparação e limpeza do banco de testes
- Requisitos de cobertura

<a id="quick-commands"></a>

## Comandos rápidos

```bash
# Run all backend tests
pytest

# Run specific test file
pytest tests/unit_tests/specific_test.py

# Run with coverage
pytest --cov=superset

# Run tests in parallel
pytest -n auto

# Run only unit tests
pytest tests/unit_tests/

# Run only integration tests
pytest tests/integration_tests/
```

<a id="testing-alerts--reports-with-celery-and-mailhog"></a>

## Testando Alertas e Relatórios com Celery e MailHog

A funcionalidade de Alertas e Relatórios depende do Celery para agendar e executar tarefas. Para testá-la localmente, você precisa de Redis (broker de mensagens), Celery Beat (agendador), um Celery Worker (executor) e um servidor SMTP para receber as notificações por e-mail.

<a id="prerequisites"></a>

### Pré-requisitos

- Redis rodando em `localhost:6379`
- [MailHog](https://github.com/mailhog/MailHog) instalado (servidor SMTP local com interface web para ver os e-mails capturados)
- Playwright e Chromium instalados, para as capturas de tela dos relatórios

### superset_config.py

Seu `CeleryConfig` **precisa** incluir `beat_schedule`. Quando você define uma classe `CeleryConfig` customizada no `superset_config.py`, ela substitui totalmente a padrão. Se omitir `beat_schedule`, o Celery Beat inicia, mas nunca agenda nenhuma tarefa de relatório.

```python
from celery.schedules import crontab
from superset.tasks.types import ExecutorType

REDIS_HOST = "localhost"
REDIS_PORT = "6379"

class CeleryConfig:
    broker_url = f"redis://{REDIS_HOST}:{REDIS_PORT}/0"
    result_backend = f"redis://{REDIS_HOST}:{REDIS_PORT}/0"
    broker_connection_retry_on_startup = True
    imports = (
        "superset.sql_lab",
        "superset.tasks.scheduler",
        "superset.tasks.thumbnails",
        "superset.tasks.cache",
    )
    worker_prefetch_multiplier = 10
    task_acks_late = True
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

# SMTP settings pointing to MailHog
SMTP_HOST = "localhost"
SMTP_PORT = 1025
SMTP_STARTTLS = False
SMTP_SSL = False
SMTP_USER = ""
SMTP_PASSWORD = ""
SMTP_MAIL_FROM = "superset@localhost"

# Must match where your frontend is running
WEBDRIVER_BASEURL = "http://localhost:9000/"

ALERT_REPORTS_EXECUTORS = [ExecutorType.EDITOR]

FEATURE_FLAGS = {
    "ALERT_REPORTS": True,
}
```

> **Nota:** não inclua `"superset.tasks.async_queries"` em `CeleryConfig.imports`, a menos que precise de Global Async Queries. Esse módulo acessa `current_app.config` no momento da importação e derruba o worker com o erro "Working outside of application context".

<a id="starting-the-services"></a>

### Iniciando os serviços

Inicie o MailHog e depois o Celery Beat e o Worker em terminais separados:

```bash
# Terminal 1 - MailHog (SMTP on :1025, Web UI on :8025)
MailHog

# Terminal 2 - Celery Beat (scheduler)
celery --app=superset.tasks.celery_app:app beat --loglevel=info

# Terminal 3 - Celery Worker (executor)
celery --app=superset.tasks.celery_app:app worker --concurrency=1 --loglevel=info
```

Use `--concurrency=1` para limitar o uso de recursos na sua máquina de desenvolvimento.

<a id="verifying-the-setup"></a>

### Verificando a configuração

1. O **Beat** deve registrar `Scheduler: Sending due task reports.scheduler (reports.scheduler)` uma vez por minuto
2. O **Worker** deve registrar `Scheduling alert <name> eta: <timestamp>` para cada relatório ativo
3. Crie um relatório de teste em **Settings > Alerts & Reports** com o agendamento cron `* * * * *`
4. Confira **http://localhost:8025** (interface web do MailHog) — o e-mail deve chegar em 1–2 minutos

<a id="troubleshooting"></a>

### Solução de problemas

| Problema                                                   | Solução                                                                                                                       |
| ---------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| O Beat não mostra saída                                    | Garanta que `beat_schedule` está definido no `CeleryConfig` e que `--loglevel=info` está ativo                                 |
| "Report Schedule is still working, refusing to re-compute" | Execuções anteriores travaram. Resete com: `UPDATE report_schedule SET last_state = 'Not triggered' WHERE id = <id>;`          |
| Acúmulo de tarefas sobrecarregando o worker                | Limpe o Redis: `redis-cli FLUSHDB` e reinicie o Beat e o Worker                                                                |
| Timeout na captura de tela                                 | Garanta que o dev server do frontend está rodando e que `WEBDRIVER_BASEURL` corresponde à URL dele                             |

---

_Esta documentação está em desenvolvimento ativo. Volte em breve para novidades!_
