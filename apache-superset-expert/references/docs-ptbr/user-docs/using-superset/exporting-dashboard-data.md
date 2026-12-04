<a id="exporting-dashboard-data-to-excel"></a>

# Exportando dados de dashboards para o Excel

O Superset pode exportar todos os gráficos de um dashboard para um único workbook Excel, com
os dados de cada gráfico em sua própria planilha. A exportação reflete
os filtros aplicados no momento ao dashboard.

A forma como o workbook pronto chega até você depende de a implantação ter
armazenamento de exportação configurado:

- **Com armazenamento de exportação**, um worker em segundo plano monta o workbook. A página
  consulta periodicamente até a conclusão e faz o download automaticamente, e um usuário logado
  com e-mail também recebe um link de download com prazo de validade por e-mail.
  Sessões sem e-mail cadastrado (sessões embedded com guest token e usuários anônimos
  do papel Public) dependem apenas do download por polling.
- **Sem armazenamento de exportação**, o Superset monta o workbook durante a requisição
  e o devolve ao navegador. Esse caminho só suporta exportações de dados dentro de
  `EXCEL_EXPORT_SYNC_MAX_ROWS` (veja [Pré-requisitos](#prerequisites)).

<a id="using-the-export"></a>

## Usando a exportação

Em um dashboard, abra o submenu **... (ações) → Download** e escolha
**Export Data to Excel**. A ação aparece para usuários com a permissão `can_export`
de dashboards. Quando a exportação vai para a fila, você vê uma confirmação
de que ela está sendo preparada; em ambos os casos, o workbook é baixado automaticamente
quando fica pronto.

Uma segunda opção, **Export Images to Excel**, embute cada gráfico que não é tabela como
imagem renderizada (tabelas continuam tabulares), em vez de exportar dados brutos. Como ela
renderiza os gráficos pelo webdriver headless, essa opção só aparece quando as
feature flags de screenshot via webdriver estão habilitadas (veja os pré-requisitos abaixo);
quais tipos de visualização continuam tabulares é controlado por `EXCEL_EXPORT_TABLE_VIZ_TYPES`.
Exportações de imagens sempre rodam em segundo plano e exigem armazenamento de exportação.

Notas sobre o workbook gerado:

- Uma planilha por gráfico, chamada `{chart_id} - {chart title}` (truncada no
  limite de 31 caracteres do Excel; o id do gráfico mantém os nomes únicos).
- Gráficos dentro de abas são incluídos.
- Os dados refletem o estado dos filtros ativos do dashboard no momento da exportação.
- Um gráfico sem query context salvo (os gráficos só guardam um depois de serem
  salvos de novo no Explore) ainda é exportado quando é `table`, `big_number`,
  `big_number_total` ou `pie`, reconstruindo a consulta a partir do form data
  salvo do gráfico. Gráficos de outros tipos, e gráficos que dependem de pós-processamento que a
  reconstrução não consegue reproduzir, são pulados e listados em uma planilha **Export Summary**
  adicionada ao workbook (e no e-mail, quando houver); abra
  o gráfico no Explore e salve-o de novo para incluí-lo da próxima vez, ou configure
  `EXCEL_EXPORT_QUERY_CONTEXT_BUILDER`.
- Tabelas paginadas no servidor reconstruídas usam o limite de linhas completo configurado, e não
  o tamanho de página interativo, começam na primeira linha e não acrescentam planilha de
  contagem de linhas. Downloads diretos contabilizam essa consulta completa contra
  `EXCEL_EXPORT_SYNC_MAX_ROWS`.
- A quantidade de linhas por planilha é limitada da mesma forma que a exportação CSV/Excel
  no nível do gráfico (`ROW_LIMIT`, limitado por `SQL_MAX_ROW`) e nunca excede o máximo
  por planilha do Excel.

<a id="prerequisites"></a>
## Pré-requisitos

Exportações de dados de dashboards não precisam de configuração. Por padrão, o Superset monta o
workbook durante a requisição e o devolve ao navegador. A soma dos
`row_limit` das suas consultas não pode exceder `EXCEL_EXPORT_SYNC_MAX_ROWS` (100.000
por padrão). Uma consulta conta como uma linha quando não agrupa nada e toda métrica
selecionada é um agregado conhecido; uma métrica Custom SQL cujo caráter agregado não pode ser
demonstrado conta pelo seu `row_limit` completo. Consultas sem `row_limit` usam
`ROW_LIMIT`. Mantenha essa configuração dentro do timeout de requisição do seu servidor web.

Um gráfico cujo tamanho não pode ser conhecido antes de rodar fica de fora de um download direto
e é listado na planilha **Export Summary**; o resto do dashboard
continua sendo baixado. Isso abrange consultas que usam grouping sets (tabelas dinâmicas com uma
métrica diferente de um SUM, COUNT, MIN ou MAX simples, como AVG, COUNT DISTINCT,
uma métrica salva ou Custom SQL) e pós-processamento que pode acrescentar linhas (como as
opções Resample e Forecast, ou uma operação customizada em `EXTRA_PANDAS_POSTPROCESSING_OPS`).
O caminho em segundo plano exporta esses gráficos também. Se deixá-los de fora
significar que nenhum gráfico sobra para rodar, o download direto é recusado com uma mensagem
pedindo que o usuário procure um administrador, em vez de devolver um workbook
contendo só a planilha de resumo.

Para exportações de dados maiores e todas as exportações de imagens, configure o caminho em segundo plano:

1. **Um bucket de armazenamento e um backend.** Configure `EXPORT_STORAGE` com
   um `bucket` e um `backend` correspondente ao provedor do bucket. Não há
   padrão implícito:

   ```python
   from superset.utils.s3 import S3ExportStorage       # AWS S3
   # from superset.utils.gcs import GCSExportStorage   # Google Cloud Storage

   EXPORT_STORAGE = {
       "bucket": "my-export-bucket",
       "backend": S3ExportStorage(),
   }
   ```

   Até que os dois estejam definidos, as exportações usam o caminho de download direto descrito acima.

   > **Nota — atualizando a partir de `EXCEL_EXPORT_S3_*`:**
   > `EXCEL_EXPORT_S3_BUCKET`, `EXCEL_EXPORT_S3_KEY_PREFIX` e
   > `EXCEL_EXPORT_S3_CLIENT_KWARGS` foram substituídos por `EXPORT_STORAGE` e não
   > são mais lidos. Leve o bucket e o prefixo para lá, passe os kwargs do cliente para
   > `S3ExportStorage(client_kwargs=...)` e defina `backend` explicitamente: ele não tem
   > padrão, então as exportações voltam ao download direto até que ele seja definido.

2. **A dependência de SDK do backend, nas camadas web e worker** (o
   worker faz upload, o servidor web faz streaming dos downloads). Não é instalada por
   padrão; instale
   `pip install apache-superset[excel-export]` (boto3) para `S3ExportStorage`,
   ou `pip install apache-superset[excel-export-gcs]` (google-cloud-storage)
   para `GCSExportStorage`. Sem ela, as exportações falham.
3. **Um worker Celery em execução.** A exportação em segundo plano roda como tarefa Celery.
   Com `CELERY_CONFIG = None`, as exportações são baixadas diretamente, como se não houvesse
   armazenamento configurado, e um aviso é registrado no log. O Superset não verifica se há um
   worker vivo: se nenhum estiver rodando, a requisição é aceita, nada é
   produzido, e o navegador informa que a exportação está demorando mais do que o
   esperado.
4. **Um transporte SMTP configurado, apenas para entrega por e-mail.** Quando definido (mesmas
   configurações de alertas e relatórios: `SMTP_*`, `EMAIL_REPORTS_SUBJECT_PREFIX`),
   usuários logados com e-mail também recebem o link de download por
   e-mail. O download automático por polling funciona sem ele. O link enviado por e-mail é
   absoluto e montado a partir de `WEBDRIVER_BASEURL_USER_FRIENDLY` (padrão
   `http://0.0.0.0:8080/`); defina-o com a origem pública do seu Superset
   (ex.: `WEBDRIVER_BASEURL_USER_FRIENDLY = "https://superset.example.com/"`),
   ou os destinatários remotos receberão um link inacessível.

**Export Images to Excel** também exige o webdriver headless usado por relatórios agendados
e thumbnails (`WEBDRIVER_*`,
mais as feature flags `ENABLE_DASHBOARD_SCREENSHOT_ENDPOINTS` e
`ENABLE_DASHBOARD_DOWNLOAD_WEBDRIVER_SCREENSHOT`). A opção de menu
fica oculta sem armazenamento de exportação ou quando essas flags estão desligadas. Se o
webdriver estiver inacessível, os gráficos de imagem voltam vazios, embora o caminho de
exportação de dados continue funcionando.

Implantações que sobrescrevem `CELERY_CONFIG` precisam adicionar
`"superset.tasks.export_dashboard_excel"` à tupla `imports`, ou a tarefa
não será registrada.

<a id="configuration-keys"></a>

## Chaves de configuração

| Chave | Padrão | Descrição |
| --- | --- | --- |
| `EXPORT_STORAGE["bucket"]` | não definido | Bucket de destino. Sem ele, exportações de dados elegíveis são baixadas diretamente. |
| `EXPORT_STORAGE["backend"]` | não definido | Instância do backend de armazenamento: `S3ExportStorage()` (`superset.utils.s3`), `GCSExportStorage()` (`superset.utils.gcs`) ou uma implementação customizada de `superset.utils.export_storage.ExportStorage`. Sem ele, exportações de dados elegíveis são baixadas diretamente. |
| `EXPORT_STORAGE["key_prefix"]` | `"dashboard-exports/"` | Prefixo da chave do objeto/blob: `{prefix}{dashboard_id}/{job_id}.xlsx`. Um callable (`() -> str`) é chamado a cada exportação **dentro do worker Celery** (apenas contexto de app, sem contexto de requisição; ler `flask.request` faz toda exportação falhar), então derive prefixos por tenant a partir da configuração de app disponível no worker. |
| `EXCEL_EXPORT_SYNC_MAX_ROWS` | `100000` | Soma máxima dos `row_limit` das consultas para um download direto. Ignorado quando há armazenamento de exportação configurado. |
| `EXCEL_EXPORT_LINK_TTL_SECONDS` | `86400` | Validade do link de download do Superset (24h) enviado no e-mail e na resposta do polling. Cada clique faz streaming do arquivo do armazenamento via Superset. Exportações com guest token limitam o link a uma hora, qualquer que seja esse valor, já que o convidado obtém o arquivo dentro da janela de polling e não tem link por e-mail para revisitar depois. |
| `EXCEL_EXPORT_TABLE_VIZ_TYPES` | `None` | Tipos de visualização mantidos tabulares no modo **Export Images to Excel**; todos os outros tipos são embutidos como imagem. `None` usa o padrão nativo (`table`, `pivot_table`, `pivot_table_v2`). |
| `EXCEL_EXPORT_QUERY_CONTEXT_BUILDER` | `None` | `Callable[[form_data_dict], dict \| None]` opcional para montar o query context de um gráfico que não tenha um salvo, tentado antes da reconstrução nativa a partir do form data. Aponte-o para um serviço que rode o `buildQuery` real do frontend do gráfico para exportar fielmente tipos de visualização que a reconstrução nativa não consegue tratar. Deve retornar `None` quando não conseguir montar com fidelidade, para que a exportação recorra ao fallback. |

As credenciais são resolvidas pela cadeia padrão de cada SDK — no S3, variáveis de
ambiente, configuração compartilhada ou role da instância, com overrides disponíveis via
`S3ExportStorage(client_kwargs={...})` (ex.: `region_name`, ou `endpoint_url`
para MinIO/LocalStack); no GCS, Application Default Credentials. Duas camadas
precisam de acesso ao bucket, o que importa quando rodam com identidades separadas:
o **worker Celery** faz upload do arquivo (escrita, ex.: `s3:PutObject`), enquanto
o **servidor web** faz o streaming no momento do download (leitura, ex.:
`s3:GetObject`; no S3, conceda também `s3:ListBucket`, ou um objeto expirado por lifecycle
aparece como AccessDenied em vez de um "link expirado" limpo). Nenhuma
permissão de assinatura é necessária em nenhuma das camadas: os downloads fazem streaming pelo
Superset, em vez de redirecionar para uma URL de armazenamento assinada.

<a id="security-considerations"></a>

## Considerações de segurança

- O link de download é uma URL do Superset impossível de adivinhar: quem a tiver pode
  baixar o workbook até o link expirar, e todo download faz streaming
  pelo Superset (nunca uma URL de armazenamento assinada transferível). Mantenha o bucket
  **privado**, habilite criptografia e considere uma regra de lifecycle para excluir
  objetos após alguns dias. Reduza `EXCEL_EXPORT_LINK_TTL_SECONDS` se 24 horas
  for tempo demais para os seus dados. Downloads diretos não são armazenados nem têm link.
- A exportação roda com as permissões do usuário que a pediu; a consulta de cada gráfico tem o
  acesso verificado, então os usuários só recebem dados a que têm direito.

<a id="limitations"></a>

## Limitações

- **Sessões embedded com guest token não têm fallback por e-mail.** A exportação roda
  sob as regras de RLS e as claims de recursos do guest token. Com armazenamento de exportação,
  a página consulta até a conclusão e faz o download automaticamente, então a aba do navegador
  precisa ficar aberta até a exportação terminar; sem ele, o workbook é a
  resposta da requisição. **Export Images to Excel** não está disponível para sessões de convidado
  ou anônimas (papel Public): o webdriver não consegue renderizar sem uma
  identidade de usuário real, então o menu a oculta e a API a rejeita para qualquer
  sessão sem id de usuário.
- O modo padrão **Export Data to Excel** exporta apenas dados (sem estilo
  visual). Use **Export Images to Excel** para embutir imagens renderizadas dos gráficos, o que
  exige armazenamento de exportação e a configuração do webdriver descrita acima.
- Exportações agendadas/automatizadas não fazem parte deste recurso.
