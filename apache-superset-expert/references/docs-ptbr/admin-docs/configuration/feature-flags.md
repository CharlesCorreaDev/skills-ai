# Feature flags

O Superset usa feature flags para controlar a disponibilidade de recursos. As feature flags permitem
liberar gradualmente novas funcionalidades e são uma forma de habilitar recursos experimentais.

Para habilitar uma feature flag, adicione-a ao seu `superset_config.py`:

```python
FEATURE_FLAGS = {
    "ENABLE_TEMPLATE_PROCESSING": True,
}
```

<a id="runtime-semantic-layer-availability"></a>

## Disponibilidade das camadas semânticas em tempo de execução

`SEMANTIC_LAYERS` tem padrão `False`. As duas APIs de camadas semânticas são registradas
na inicialização, e cada requisição permitida à API avalia a decisão ativa da flag. Hosts podem usar
`IS_FEATURE_ENABLED_FUNC` e `GET_FEATURE_FLAGS_FUNC` para fornecer decisões em tempo de execução;
mudar a configuração estática continua exigindo reinício. Inicialize as permissões
com o passo normal de atualização `superset init`. Habilitar a flag em tempo de execução não
concede permissões nem exige outra sincronização de permissões.

As permissões dos endpoints são verificadas antes de `SEMANTIC_LAYERS`: quem chama sem acesso recebe 401 ou 403 em qualquer estado, e quem tem permissão recebe 404 quando `SEMANTIC_LAYERS` está desabilitado. A permissão é decidida por endpoint: `/connections/` aceita `can_read` em `Database` ou em `SemanticLayer`. Uma concessão `can_read` do papel Public em `SemanticView` permite requisições anônimas ao endpoint de estrutura, sujeitas às permissões de datasource da view. Habilitar a flag nunca contorna as verificações de acesso no nível do recurso. O `OPTIONS` automático retorna 200 com os métodos HTTP permitidos em qualquer estado, sem executar um handler semântico nem avaliar a disponibilidade.

Quando `SEMANTIC_LAYERS` está desabilitado, consultas e metadados de views semânticas retornam "Semantic layers are not enabled." Gráficos salvos continuam listados, mas seus
dados e imagens em cache ficam indisponíveis; os dashboards omitem os metadados de datasets
de views semânticas. Salvar gráficos que usam views semânticas é recusado. Screenshots/thumbnails de dashboards, novos ou em cache, retornam 404 se algum gráfico
usar uma view semântica. O aquecimento em lote legado registra um erro de indisponibilidade por gráfico
e continua o processamento. Ferramentas MCP de fonte dupla continuam atendendo datasets comuns,
e listagens de métricas sem escopo omitem views semânticas. As ferramentas MCP exclusivamente semânticas
ficam indisponíveis, enquanto as listagens de gráficos marcam os gráficos afetados com um
`unavailable_reason`. Consultas a datasets comuns continuam disponíveis, e a importação/exportação
semântica mantém a recusa existente com o recurso desligado.

Consultas em segundo plano avaliam a disponibilidade quando o worker as executa. Os controles do
navegador refletem a flag de bootstrap em um carregamento completo de página, depois que o payload de bootstrap
em cache expira (até 60 segundos com um `CACHE_CONFIG` configurado); páginas desatualizadas
continuam encontrando a recusa no servidor. Os provedores já precisam estar carregados via
`ENABLE_EXTENSIONS`, que continua sendo uma configuração de inicialização. Durante uma atualização gradual,
espere até que todos os processos web e workers tenham as proteções de tempo de execução antes de habilitar
o recurso por um hook do host. Desabilite a flag para reverter a disponibilidade
sem excluir camadas semânticas, views ou gráficos armazenados.

<a id="lifecycle"></a>

## Ciclo de vida

As feature flags passam por estágios de ciclo de vida:

| Estágio         | Descrição                                                                            |
| --------------- | ------------------------------------------------------------------------------------ |
| **Development** | Recursos experimentais em desenvolvimento ativo. Podem estar incompletos ou instáveis. |
| **Testing**     | Recursos completos, mas em teste. Utilizáveis, mas podem ter bugs.                   |
| **Stable**      | Recursos prontos para produção. Seguros para todas as implantações.                  |
| **Deprecated**  | Recursos com remoção programada. Migre para outra solução.                           |

---

## Development

Estes recursos são experimentais e estão em desenvolvimento ativo. Use apenas em ambientes de desenvolvimento.

| Flag | Padrão | Descrição |
| --- | --- | --- |
| `AG_GRID_TABLE_ENABLED` | `False` | Habilita o plugin de visualização Table V2 (AG Grid) |
| `ALERT_REPORT_DYNAMIC_EXECUTOR` | `False` | Habilita os campos "Run As" por agendamento em Alertas e Relatórios (SIP-209). Quando habilitado, cada alerta/relatório registra as credenciais de qual usuário (RBAC, tokens OAuth2 de banco) são usadas na execução, e os alertas podem indicar outro usuário para a consulta da condição do alerta. Admins podem escolher qualquer usuário; não admins ficam restritos à própria conta. Agendamentos sem valor continuam usando a resolução de ALERT_REPORTS_EXECUTORS. |
| `ALERT_REPORT_TABS` | `False` | Habilita a interface experimental de abas em Alertas e Relatórios |
| `CANVAS` | `False` | Habilita o Canvas, a próxima geração de dashboards, e o Widget Framework que ele posiciona: widgets orientados por schema, entregues por extensões, e instâncias de widgets salvas (SIPs: apache/superset#44989 e apache/superset#44875) |
| `CHART_PLUGINS_EXPERIMENTAL` | `False` | Habilita plugins de gráficos experimentais |
| `CSV_UPLOAD_PYARROW_ENGINE` | `False` | Engine experimental PyArrow para interpretar CSV (pode ter problemas com datas/nulos) |
| `DATASET_FOLDERS` | `False` | Permite agrupar métricas e colunas em pastas no construtor de gráficos |
| `DATE_RANGE_TIMESHIFTS_ENABLED` | `False` | Habilita deslocamentos de tempo por intervalo de datas (ex.: "2015-01-03 : 2015-01-04") além dos deslocamentos relativos (ex.: "1 day ago") |
| `ENABLE_ADVANCED_DATA_TYPES` | `False` | Habilita o suporte a tipos de dados avançados |
| `ENABLE_EXTENSIONS` | `False` | Habilita extensões do Superset para funcionalidades customizadas sem modificar o core |
| `ENABLE_I18N_ASSET_TRANSLATIONS` | `False` | Habilita a tradução de metadados de ativos criados por usuários (nomes de gráficos e títulos de dashboards, além de strings com template SQL envolvidas em ``{{ i18n() }}``) pelo ``TRANSLATION_HOOK`` configurável. Só tem efeito quando há mais de um idioma configurado em ``LANGUAGES``. Veja o SIP-161. |
| `FAB_API_KEY_ENABLED` | `False` | Habilita autenticação por API key via SecurityManager do FAB. Quando habilitado, os usuários podem criar/gerenciar API keys na página User Info |
| `GRANULAR_EXPORT_CONTROLS` | `False` | Habilita controles granulares de exportação (can_export_data, can_export_image, can_copy_clipboard) em vez da permissão única can_csv |
| `MATRIXIFY` | `False` | Habilita o recurso Matrixify para layouts de gráficos em matriz |
| `MOBILE_CONSUMPTION_MODE` | `False` | Serve uma experiência móvel somente de consumo (dashboards, lista de dashboards e página inicial) em telas pequenas; as outras telas mostram "não suportado no celular". Os recursos de autoria ficam ocultos no celular quando habilitado. |
| `OPTIMIZE_SQL` | `False` | Tenta otimizar consultas SQL — por enquanto só predicate pushdown é suportado |
| `PARTITION_FILTER_MAPPING` | `False` | Mapeia uma coluna de negócio de um dataset para sua coluna física de partição, para que engines que exigem um predicado de partição explícito possam podar partições. Filtros na coluna mapeada são espelhados na coluna de partição no momento da consulta; portanto, habilitar isso muda o SQL que os gráficos emitem, e não apenas guarda configuração. |
| `PRESTO_EXPAND_DATA` | `False` | Expande tipos aninhados do Presto em colunas/arrays extras. Experimental; não funciona com todos os tipos aninhados. |
| `SEMANTIC_LAYERS` | `False` | Habilita camadas semânticas e mostra views semânticas ao lado dos datasets |
| `SEMANTIC_LAYER_CONTAINMENT_CACHE` | `False` | Habilita o cache de contenção mantido pelo Superset para provedores semânticos que aderirem. Exige DATA_CACHE_CONFIG compartilhado e DISTRIBUTED_COORDINATION_CONFIG com Redis. ([docs](cache.md#semantic-containment-cache)) |
| `TABLE_V2_TIME_COMPARISON_ENABLED` | `False` | Habilita a comparação de tempo na Table V2 |
| `TABLE_V2_TREE_MODE_ENABLED` | `False` | Mostra o modo de consulta Tree na Table V2 (tabela AG Grid) |

---

## Testing

Estes recursos estão completos, mas ainda em teste. Podem ser usados, mas podem ter bugs.

| Flag | Padrão | Descrição |
| --- | --- | --- |
| `ALERT_REPORTS` | `False` | Habilita a funcionalidade de Alertas e Relatórios ([docs](https://superset.apache.org/docs/configuration/alerts-reports)) |
| `ALERT_REPORTS_FILTER` | `False` | Habilita filtros em Alertas e Relatórios |
| `ALERT_REPORTS_RETRY` | `False` | Habilita nova tentativa automática para execuções de relatórios que falharam |
| `ALERT_REPORT_SLACK_V2` | `True` | Habilita a integração Slack V2 para Alertas e Relatórios. Padrão True; o caminho legado Slack v1 está descontinuado e será removido na próxima versão principal. Os operadores precisam conceder ao bot do Slack os escopos `channels:read` e `groups:read` para que destinatários v1 existentes sejam atualizados automaticamente no próximo envio. Sem esses escopos, uploads de arquivos falham (o Slack desativou o endpoint `files.upload` em 2025) e só envios de texto via `chat_postMessage` continuam funcionando pelo caminho legado. |
| `ALERT_REPORT_WEBHOOK` | `False` | Habilita a integração por webhook em Alertas e Relatórios |
| `ALLOW_FULL_CSV_EXPORT` | `False` | Permite que os usuários exportem o CSV completo do tipo de visualização tabela. Atenção: pode causar problemas de memória/processamento no servidor com datasets grandes. |
| `ASSIGN_CREATOR_GROUPS_AS_VIEWERS` | `False` | Compartilha um dashboard ou gráfico recém-criado, somente leitura, com todos os grupos a que o criador pertence, a menos que o payload de criação indique visualizadores explicitamente. Exige ENABLE_VIEWERS. Restringe o acesso: um ativo sem visualizadores recai nas permissões do datasource; um com visualizadores fica limitado aos editores e visualizadores, e dashboards também precisam ser publicados antes que esses visualizadores ganhem acesso. |
| `AWS_DATABASE_IAM_AUTH` | `False` | Habilita autenticação AWS IAM em conexões de banco (Aurora, Redshift). Permite assumir papéis entre contas via STS AssumeRole. Nota de segurança: quando habilitado, garanta que o papel IAM do Superset tenha permissões sts:AssumeRole restritas, para evitar acesso não autorizado. |
| `CACHE_IMPERSONATION` | `False` | Habilita cache por chave de impersonation em datasources com impersonation de usuário |
| `DATE_FORMAT_IN_EMAIL_SUBJECT` | `False` | Permite que os usuários especifiquem, opcionalmente, formatos de data no assunto dos e-mails ([docs](https://superset.apache.org/docs/configuration/alerts-reports)) |
| `DYNAMIC_PLUGINS` | `False` | Habilita o carregamento dinâmico de plugins |
| `EMBEDDED_CREDENTIAL_FALLBACK` | `False` | Permite que uma conexão de banco carregue um usuário com senha ou par de chaves usado apenas em requisições de convidados de embedding, enquanto os usuários logados continuam se autenticando individualmente via OAuth2. Exige EMBEDDED_SUPERSET. |
| `ENABLE_DASHBOARD_DOWNLOAD_WEBDRIVER_SCREENSHOT` | `False` | Gera screenshots (PDF/JPG) de dashboards usando o web driver. Depende de ENABLE_DASHBOARD_SCREENSHOT_ENDPOINTS. |
| `ENABLE_DASHBOARD_SCREENSHOT_ENDPOINTS` | `False` | Habilita endpoints para gerar em cache e recuperar screenshots de dashboards via webdriver. Exige Celery e THUMBNAIL_CACHE_CONFIG. |
| `ENABLE_SUPERSET_META_DB` | `False` | Permite que usuários adicionem um banco superset:// que consulta entre bancos. Experimental, com potenciais riscos de segurança/desempenho. Veja SUPERSET_META_DB_LIMIT. ([docs](https://superset.apache.org/user-docs/databases/supported/superset-meta-database)) |
| `ENABLE_VIEWERS` | `False` | Controle de acesso de visualizadores por sujeito para dashboards e gráficos. Quando habilitado, visualizadores podem ser atribuídos pela interface e pela API. Uma lista de visualizadores não vazia é sempre aplicada, mesmo com esta flag desligada (papéis legados de DASHBOARD_RBAC são migrados para visualizadores); desligar a flag só impede adicionar novos visualizadores, e os existentes ainda podem ser removidos. |
| `ESTIMATE_QUERY_COST` | `False` | Habilita a estimativa de custo de consultas. Suportado em Presto, Postgres, BigQuery e Oracle. Exige `cost_estimate_enabled: true` no atributo `extra` do banco. |
| `GLOBAL_ASYNC_QUERIES` | `False` | Habilita consultas assíncronas para dashboards e Explore via WebSocket. Exige Redis 5.0+ e workers Celery. ([docs](https://superset.apache.org/docs/contributing/misc#async-chart-queries)) |
| `IMPERSONATE_WITH_EMAIL_PREFIX` | `False` | Ao fazer impersonation de um usuário, usa o prefixo do e-mail em vez do nome de usuário |
| `RLS_IN_SQLLAB` | `False` | Aplica regras de RLS às consultas do SQL Lab. Exige análise/manipulação das consultas. Pode quebrar consultas ou permitir contornar a RLS. Use com cuidado! |
| `SOFT_DELETE` | `True` | Chave temporária de implantação / desligamento de emergência da exclusão lógica (desligado = exclusão física legada). É uma parada de emergência, não um rollback limpo: passar de ON para OFF ressuscita linhas já excluídas logicamente. Mantida nesta versão como alavanca de retorno; será removida (junto com seus dois pontos de controle — o roteamento de BaseDAO.delete e o listener de visibilidade do do_orm_execute) quando houver confiança após a virada. |
| `SSH_TUNNELING` | `False` | Permite que os usuários habilitem túnel SSH ao criar uma conexão de banco. O engine do banco precisa suportar túneis SSH. ([docs](https://superset.apache.org/docs/configuration/setup-ssh-tunneling)) |
| `TAGGING_SYSTEM` | `True` | Habilita o sistema de tags para organizar ativos |
| `USE_ANALOGOUS_COLORS` | `False` | Usa cores análogas nos gráficos |
| `VERSION_HISTORY` | `True` | Habilita os painéis de histórico de versões de gráficos e dashboards e seus endpoints de API. O histórico só se acumula enquanto ``ENABLE_VERSIONING_CAPTURE`` também está ligado; com a captura desligada, o painel mostra histórico vazio ou desatualizado, por isso os dois vêm com padrões iguais e devem ser alterados juntos. |

---

## Stable

Estes recursos estão prontos para produção e são seguros para habilitar.

| Flag | Padrão | Descrição |
| --- | --- | --- |
| `ALERTS_ATTACH_REPORTS` | `True` | Quando habilitado, alertas enviam e-mail/Slack com screenshot E link. Quando desabilitado, alertas enviam só o link; relatórios continuam enviando screenshot. Aviso de descontinuação: esta flag foi substituída pela configuração "Enable attachments for alerts" na interface de configuração de Alertas e Relatórios (SIP-209). A flag só é usada como fallback enquanto essa configuração não for salva. |
| `ALLOW_ADHOC_SUBQUERY` | `False` | Permite subconsultas ad hoc no SQL Lab |
| `CACHE_QUERY_BY_USER` | `False` | Habilita cache por chave de usuário no cache do Superset |
| `CSS_TEMPLATES` | `True` | Habilita os CSS Templates no menu Settings e nos formulários de dashboard |
| `DASHBOARD_VIRTUALIZATION` | `True` | Habilita a virtualização de dashboards para melhor desempenho |
| `DASHBOARD_VIRTUALIZATION_DEFER_DATA` | `False` | Suporta virtualização simultânea de dados e do dashboard para desempenho no backend |
| `DATAPANEL_CLOSED_BY_DEFAULT` | `False` | Painel de dados fechado por padrão no construtor de gráficos |
| `DISABLE_EMBEDDED_SUPERSET_LOGOUT` | `False` | Oculta o botão de logout em contextos incorporados (ex.: com SSO em iframes) ([docs](https://superset.apache.org/docs/configuration/networking-settings#hiding-the-logout-button-in-embedded-contexts)) |
| `DRILL_BY` | `True` | Habilita o drill-by nos gráficos |
| `DRUID_JOINS` | `False` | Habilita JOINs no Druid (exige versão do Druid com suporte a JOIN) |
| `EMBEDDABLE_CHARTS` | `True` | Habilita o compartilhamento de gráficos por embedding |
| `EMBEDDED_SUPERSET` | `False` | Habilita a funcionalidade de Superset incorporado (embedded) |
| `ENABLE_FACTORY_RESET_COMMAND` | `False` | Habilita o comando de CLI de reset de fábrica |
| `ENABLE_TEMPLATE_PROCESSING` | `False` | Habilita templates Jinja em consultas SQL |
| `ESCAPE_MARKDOWN_HTML` | `False` | Escapa HTML nos componentes Markdown (em vez de renderizá-lo) |
| `FILTERBAR_CLOSED_BY_DEFAULT` | `False` | Barra de filtros fechada por padrão ao abrir o dashboard |
| `FORCE_GARBAGE_COLLECTION_AFTER_EVERY_REQUEST` | `False` | Força a coleta de lixo após cada requisição |
| `LISTVIEWS_DEFAULT_CARD_VIEW` | `False` | Usa a visualização em cards como padrão nas listagens |
| `MENU_HIDE_USER_INFO` | `False` | Oculta as informações do usuário no menu de navegação |
| `SLACK_ENABLE_AVATARS` | `False` | Usa avatares do Slack para os usuários. Exige adicionar slack-edge.com ao TALISMAN_CONFIG. |
| `SQLLAB_BACKEND_PERSISTENCE` | `True` | Habilita a persistência no backend do estado das consultas do SQL Lab |
| `SQLLAB_FORCE_RUN_ASYNC` | `False` | Força o SQL Lab a rodar de forma assíncrona via Celery, independentemente das configurações do banco |
| `THUMBNAILS` | `False` | Expõe o endpoint de API que calcula thumbnails ([docs](https://superset.apache.org/docs/configuration/cache)) |

---

## Deprecated

Estes recursos têm remoção programada. Planeje migrar para outra solução.

| Flag | Padrão | Descrição |
| --- | --- | --- |
| `DRILL_TO_DETAIL` | `True` | Habilita o drill-to-detail nos gráficos |

---

<a id="adding-new-feature-flags"></a>

## Adicionando novas feature flags

Ao adicionar uma nova feature flag em `superset/config.py`, inclua as seguintes anotações:

```python
# Description of what the feature does
# @lifecycle: development | testing | stable | deprecated
# @docs: https://superset.apache.org/docs/... (optional)
# @category: runtime_config | path_to_deprecation (optional, for stable flags)
"MY_NEW_FEATURE": False,
```

Esta documentação é gerada automaticamente a partir das anotações em
[config.py](https://github.com/apache/superset/blob/master/superset/config.py).
As tabelas acima foram geradas do mesmo arquivo de dados do site oficial (`static/feature-flags.json`), com as descrições traduzidas.
