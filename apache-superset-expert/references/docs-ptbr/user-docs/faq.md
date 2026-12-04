<a id="faq"></a>

# Perguntas frequentes (FAQ)

<a id="how-big-of-a-dataset-can-superset-handle"></a>

## Qual o tamanho de dataset que o Superset aguenta?

O Superset funciona até com bancos de dados gigantescos! Ele atua como uma camada fina sobre os
bancos ou engines de dados subjacentes, que fazem todo o processamento. O Superset apenas visualiza os
resultados da consulta.

O fator-chave para um desempenho aceitável no Superset é o seu banco conseguir executar as consultas
e devolver os resultados numa velocidade aceitável para os usuários. Se o Superset estiver lento,
faça benchmark e otimize o seu data warehouse.

<a id="what-are-the-computing-specifications-required-to-run-superset"></a>

## Quais as especificações de hardware para rodar o Superset?

As especificações da instalação dependem de quantos usuários você tem e de quanto eles usam, e não
do tamanho dos dados. Administradores da comunidade relatam que 8 GB de RAM e 2 vCPUs bastam
para uma instância de porte médio. Para desenvolver o Superset (compilar código, gerar imagens etc.), você pode
precisar de mais recursos.

Monitore o uso de recursos e aumente ou diminua conforme necessário. O uso do Superset tende a
acontecer em picos — por exemplo, quando todos de uma reunião abrem o mesmo dashboard ao mesmo tempo.

Os metadados da aplicação não exigem um banco muito grande, embora
o log cresça com o tempo.

<a id="can-i-join--query-multiple-tables-at-one-time"></a>

## Posso fazer join / consultar várias tabelas ao mesmo tempo?

Não na interface do Explore ou de visualização. Um datasource SQLAlchemy do Superset só pode ser uma tabela
ou uma view.

Ao trabalhar com tabelas, a solução é criar uma tabela que contenha todos os campos
necessários à análise, provavelmente por um processo em lote agendado.

Uma view é uma camada lógica simples que abstrai uma consulta SQL arbitrária como tabela virtual. Isso
permite fazer join e union de várias tabelas e aplicar transformações com expressões SQL
arbitrárias. O limite é o desempenho do banco, já que o Superset na prática roda uma
consulta sobre a sua consulta (view). Uma boa prática é limitar-se a juntar a tabela principal
grande a uma ou mais tabelas pequenas, e evitar _GROUP BY_ quando possível, pois o Superset
fará o próprio _GROUP BY_, e fazer o trabalho duas vezes pode prejudicar o desempenho.

Seja tabela ou view, o desempenho depende da rapidez com que o banco entrega
o resultado aos usuários que interagem com o Superset.

Já no SQL Lab não existe essa limitação. Você pode escrever consultas SQL com join de
várias tabelas, desde que a sua conta no banco tenha acesso a elas.

<a id="how-do-i-create-my-own-visualization"></a>

## Como crio minha própria visualização?

Recomendamos ler as instruções em
[Criando plugins de visualização](../contributing/howtos.md#creating-visualization-plugins).

<a id="can-i-upload-and-visualize-csv-data"></a>

## Posso fazer upload de CSV e visualizar os dados?

Com certeza! Leia as instruções [aqui](using-superset/exploring-data.md) para saber
como habilitar e usar o upload de CSV.

<a id="why-are-my-queries-timing-out"></a>

## Por que minhas consultas estão dando timeout?

Há muitas causas possíveis para uma consulta longa dar timeout.

Para consultas longas no SQL Lab, por padrão o Superset permite que rodem por até 6 horas antes de
serem encerradas pelo Celery. Para aumentar esse tempo, especifique o
timeout na configuração. Por exemplo:

```python
SQLLAB_ASYNC_TIME_LIMIT_SEC = 60 * 60 * 6
```

Se você vê timeouts (504 Gateway Time-out) ao carregar um dashboard ou gráfico do Explore,
provavelmente está atrás de um gateway ou proxy (como o Nginx). Se ele não recebe resposta a tempo
do servidor do Superset (que está processando consultas longas), esses servidores web enviam o status 504
diretamente aos clientes. O Superset tem um limite de timeout no cliente para lidar com isso. Se a consulta não
voltar dentro do timeout do cliente (60 segundos por padrão), o Superset exibe uma mensagem de aviso
para evitar a mensagem de timeout do gateway. Se o seu gateway tem um timeout maior, você pode mudar
o timeout no **superset_config.py**:

```python
SUPERSET_WEBSERVER_TIMEOUT = 60
```

<a id="why-is-the-map-not-visible-in-the-geospatial-visualization"></a>

## Por que o mapa não aparece na visualização geoespacial?

Você precisa criar uma conta gratuita em [Mapbox.com](https://www.mapbox.com), obter uma API key e adicioná-la
ao **.env** na chave MAPBOX_API_KEY:

```python
MAPBOX_API_KEY = "longstringofalphanumer1c"
```

<a id="how-to-limit-the-timed-refresh-on-a-dashboard"></a>

## Como limitar o refresh temporizado de um dashboard?

Por padrão, o refresh temporizado do dashboard reconsulta automaticamente todos os gráficos de
um dashboard conforme um agendamento. Às vezes, porém, você não quer que todos os gráficos sejam
atualizados — principalmente se alguns dados mudam pouco ou rodam consultas pesadas. Para excluir gráficos
específicos do refresh temporizado, adicione a chave `timed_refresh_immune_slices` ao campo JSON
Metadata do dashboard:

```json
{
  "filter_immune_slices": [],
  "expanded_slices": {},
  "filter_immune_slice_fields": {},
  "timed_refresh_immune_slices": [324]
}
```

No exemplo acima, se houver refresh temporizado no dashboard, todos os gráficos exceto o 324 serão
reconsultados automaticamente no agendamento.

O refresh dos gráficos também é escalonado ao longo do período especificado. Você pode desligar esse escalonamento
definindo `stagger_refresh` como false e alterar o período definindo `stagger_time` com um
valor em milissegundos no campo JSON Metadata:

```json
{
  "stagger_refresh": false,
  "stagger_time": 2500
}
```

Aqui, o dashboard inteiro é atualizado de uma vez se o refresh periódico estiver ligado. O stagger time de 2,5
segundos é ignorado.

O botão manual **Refresh dashboard** também pode escalonar as requisições dos gráficos, o que é controlado pela
configuração do servidor `SUPERSET_DASHBOARD_MANUAL_REFRESH_STAGGER_MS` no `superset_config.py`. O padrão
é `0`, que preserva o comportamento original, em que todas as requisições de gráficos disparam ao mesmo tempo quando
o botão é clicado. Para ativar o escalonamento, defina um número positivo de milissegundos; a janela
passa a ser o maior entre esse valor e o metadado `stagger_time` do dashboard, que por sua vez
tem padrão `5000` milissegundos quando não é definido explicitamente. Definir `stagger_refresh` como `false`
no JSON Metadata de um dashboard também desliga o escalonamento no refresh manual, então os gráficos
disparam todos juntos mesmo com a configuração do servidor positiva. Se o backend não fornecer valor
algum — por exemplo, um backend mais antigo, anterior a essa configuração, ou um valor definido explicitamente como `None` —, o
frontend usa o padrão embutido de `5000` milissegundos.

```python
# superset_config.py
# 0 (the default) fires every chart at once; set a positive value to stagger.
SUPERSET_DASHBOARD_MANUAL_REFRESH_STAGGER_MS = 0
```

<a id="why-does-flask-fab-or-superset-freeze-hang-or-not-respond-when-started-my-home-directory-is-nfs-mounted"></a>

## Por que `flask fab` ou o Superset congela, trava ou não responde ao iniciar (meu diretório home está em NFS)?

Por padrão, o Superset cria e usa um banco SQLite em `~/.superset/superset.db`. O SQLite é
conhecido por [não funcionar bem em NFS](https://www.sqlite.org/lockingv3.html), por causa da implementação
defeituosa de lock de arquivos no NFS.

Você pode sobrescrever esse caminho com a variável de ambiente **SUPERSET_HOME**.

Outra alternativa é mudar onde o Superset guarda o banco SQLite, adicionando o seguinte ao
`superset_config.py`:

```python
SQLALCHEMY_DATABASE_URI = 'sqlite:////new/location/superset.db?check_same_thread=false'
```

Leia mais sobre como customizar o Superset com o arquivo de configuração
[aqui](../admin-docs/configuration/configuring-superset.md).

<a id="what-if-the-table-schema-changed"></a>

## E se o schema da tabela mudar?

Schemas de tabelas evoluem, e o Superset precisa refletir isso. É muito comum, no ciclo de vida de um
dashboard, querer adicionar uma nova dimensão ou métrica. Para o Superset descobrir as novas colunas,
basta ir em **Data -> Datasets**, clicar no ícone de edição ao lado do dataset
cujo schema mudou e clicar em **Sync columns from source** na aba **Columns**.
Nos bastidores, as novas colunas são mescladas. Depois disso, talvez você queira editar a
tabela de novo para configurar a aba Columns, marcar as opções adequadas e salvar outra vez.

<a id="what-database-engine-can-i-use-as-a-backend-for-superset"></a>

## Que engine de banco posso usar como backend do Superset?

Esclarecendo: o backend é um banco OLTP usado pelo Superset para guardar suas informações
internas, como a lista de usuários e as definições de dashboards. Embora o Superset suporte uma
[grande variedade de bancos como _fontes_ de dados](https://superset.apache.org/user-docs/databases/#installing-database-drivers),
apenas alguns engines são suportados como backend OLTP / repositório de metadados.

O Superset é testado com backends MySQL, PostgreSQL e SQLite. Recomenda-se instalar
o Superset em um desses servidores de banco em produção. A instalação em outros bancos OLTP
pode funcionar, mas não é testada. Há relatos de que o [Microsoft SQL Server _não_
funciona como backend do Superset](https://github.com/apache/superset/issues/18961). Bancos colunares,
não OLTP, não foram feitos para esse tipo de carga.

<a id="can-i-hide-an-unavailable-druid-database-from-sql-lab"></a>

## Posso ocultar do SQL Lab um banco Druid indisponível?

Sim. Edite a conexão Druid existente e desmarque **Expose database in SQL Lab**.
Mantenha o nome do banco e as configurações de conexão inalterados. Se a verificação de conexão falhar
durante a sincronização de permissões, o Superset salva a opção e registra um aviso, sem
excluir a conexão, os datasets ou os gráficos. Mudanças no nome do banco, nas credenciais
ou em outras configurações de conexão continuam exigindo uma sincronização bem-sucedida.

<a id="how-can-i-configure-oauth-authentication-and-authorization"></a>

## Como configuro autenticação e autorização OAuth?

Veja este
[exemplo de configuração](https://github.com/dpgaspar/Flask-AppBuilder/blob/master/examples/oauth/config.py) do Flask-AppBuilder.

<a id="is-there-a-way-to-force-the-dashboard-to-use-specific-colors"></a>

## Dá para forçar o dashboard a usar cores específicas?

É possível, por dashboard, fornecendo um mapeamento de rótulos para cores no atributo JSON
Metadata, com a chave `label_colors`. Você pode usar a cor hex completa, uma cor nomeada,
como `red`, `coral` ou `lightblue`, ou o índice na paleta de cores atual (0 para a primeira cor, 1 para
a segunda etc.). Exemplo:

```json
{
  "label_colors": {
    "foo": "#FF69B4",
    "bar": "lightblue",
    "baz": 0
  }
}
```

<a id="how-do-i-expand-all-chart-descriptions-on-a-dashboard-by-default"></a>

## Como expandir por padrão todas as descrições de gráficos em um dashboard?

Gráficos podem ter uma descrição em markdown, definida no diálogo **Edit chart properties**, que
fica oculta por padrão e é alternada gráfico a gráfico pelo menu de contexto do gráfico no dashboard. Se
você prefere que a descrição de todos os gráficos venha expandida ao carregar o dashboard, adicione a
chave `expand_all_slices` ao campo JSON Metadata do dashboard:

```json
{
  "expand_all_slices": true
}
```

Gráficos que já foram expandidos ou recolhidos manualmente no dashboard mantêm essa escolha
individual (registrada na chave `expanded_slices`), qualquer que seja a configuração `expand_all_slices`.

<a id="does-superset-work-with-insert-database-engine-here"></a>

## O Superset funciona com [insira aqui o engine de banco]?

A [seção Conectando a bancos de dados](https://superset.apache.org/user-docs/databases/) é a melhor
visão geral dos bancos suportados. Engines que não estão listados nessa página podem funcionar também. Contamos com
a comunidade para contribuir com essa base de conhecimento.

Para um engine ser suportado no Superset pelo conector SQLAlchemy, ele precisa
ter um [dialeto SQLAlchemy](https://docs.sqlalchemy.org/en/13/dialects/) compatível com Python e
um [driver DBAPI](https://www.python.org/dev/peps/pep-0249/) definido. Bancos com suporte
limitado a SQL também podem funcionar. Por exemplo, é possível conectar ao Druid pelo conector
SQLAlchemy, mesmo que o Druid não suporte joins e subconsultas. Outro elemento-chave para
um banco ser suportado é a interface Database Engine Specification do Superset. Essa
interface permite definir configurações e lógica específicas do banco que vão além do
escopo do SQLAlchemy e do DBAPI. Isso inclui recursos como:

- funções SQL de data que permitem ao Superset buscar diferentes granularidades de tempo ao rodar
  consultas de séries temporais
- se o engine suporta subconsultas. Se não suportar, o Superset pode rodar consultas em 2 fases para compensar
  a limitação
- métodos para processar logs e inferir o percentual de conclusão de uma consulta
- detalhes técnicos de como tratar cursores e conexões se o driver não for DBAPI padrão

Além do conector SQLAlchemy, também é possível, embora bem mais trabalhoso, estender o Superset
e escrever seu próprio conector. O único exemplo hoje é o conector do Druid, que
está sendo substituído pelo suporte crescente do Druid a SQL e pela recente disponibilidade de um driver DBAPI e
SQLAlchemy. Se o banco que você pensa integrar tem algum suporte a SQL,
provavelmente é preferível seguir pelo SQLAlchemy. Para que um conector nativo seja viável,
o banco precisa suportar consultas do tipo OLAP e fazer coisas típicas de
SQL básico:

- agregar dados
- aplicar filtros
- aplicar filtros do tipo HAVING
- conhecer schemas e expor colunas e tipos

<a id="does-superset-offer-a-public-api"></a>

## O Superset oferece uma API pública?

Sim, uma API REST pública, cuja superfície formal cresce continuamente. Leia mais sobre essa API e
interaja com ela pelo Swagger [aqui](../api/README.md).

> **Nota da tradução:** a referência completa da API em português, com exemplos em PHP, Python,
> Rust, Go e Node.js, está em [api/README.md](../api/README.md); guias de integração (inclusive
> n8n e MCP) estão em [integracoes/README.md](./integracoes/README.md).

Parte da visão original para o conjunto de endpoints em **/api/v1** foi especificada no
[SIP-17](https://github.com/apache/superset/issues/7259), e houve progresso constante
para cobrir cada vez mais casos de uso.

A API disponível é documentada com [Swagger](https://swagger.io/), e a documentação pode ser
disponibilizada em **/swagger/v1** habilitando a seguinte flag no `superset_config.py`:

```python
FAB_API_SWAGGER_UI = True
```

Há outras formas não documentadas [privadas] de interagir programaticamente com o Superset, que não oferecem
garantias e não são recomendadas, mas podem atender temporariamente ao seu caso:

- usar o ORM (SQLAlchemy) diretamente
- usar a API interna ModelView do FAB (a ser descontinuada no Superset)
- alterar o código-fonte no seu fork

<a id="how-can-i-see-usage-statistics-eg-monthly-active-users"></a>

## Como vejo estatísticas de uso (ex.: usuários ativos por mês)?

Essa funcionalidade não vem com o Superset, mas você pode extrair e analisar os metadados
da aplicação para ver quais ações ocorreram. Por padrão, as atividades dos usuários são registradas na tabela `logs`
do banco de metadados do Superset. Uma empresa publicou um texto sobre [como analisou o uso
do Superset, com consultas de exemplo](https://engineering.hometogo.com/monitor-superset-usage-via-superset-c7f9fba79525).

<a id="what-does-hours-offset-in-the-edit-dataset-view-do"></a>

## O que faz o Hours Offset na tela Edit Dataset?

Na tela Edit Dataset, você pode especificar um deslocamento de tempo. Esse campo permite configurar o
número de horas a somar ou subtrair da coluna de tempo.
Isso pode ser usado, por exemplo, para converter UTC em horário local (ex.: `-3` para Brasília).

<a id="does-superset-collect-any-telemetry-data"></a>

## O Superset coleta dados de telemetria?

O Superset usa o [Scarf](https://about.scarf.sh/) por padrão para coletar dados básicos de telemetria ao instalar e/ou rodar o Superset. Esses dados ajudam os mantenedores a entender melhor quais versões do Superset estão em uso, para priorizar releases de patch/minor e correções de segurança.
Usamos o [Scarf Gateway](https://docs.scarf.sh/gateway/) na frente dos registries de contêineres, o pacote [scarf-js](https://about.scarf.sh/package-sdks) para rastrear instalações via `npm` e um pixel do Scarf para coletar analytics anônimos de visualizações de páginas do Superset.
O Scarf remove dados pessoais (PII) e fornece estatísticas agregadas. Usuários do Superset podem desativar os analytics de várias formas, documentadas [aqui](https://docs.scarf.sh/gateway/#do-not-track) e [aqui](https://docs.scarf.sh/package-analytics/#as-a-user-of-a-package-using-scarf-js-how-can-i-opt-out-of-analytics).
Você também pode desativar o pixel de analytics definindo a variável de ambiente `SCARF_ANALYTICS` como `false`. Ela é lida em tempo de execução; então, defini-la no contêiner do Superset (por exemplo, na configuração do deployment Kubernetes ou no `docker/.env` do Docker Compose) desliga o pixel nas imagens pré-construídas sem recompilar o frontend. Isso só desliga o pixel de visualizações de páginas; os canais Scarf Gateway (registry de contêineres) e `scarf-js` (`npm`) são desativados separadamente, como descrito acima.
Há instruções adicionais de desativação nas páginas de instalação com [Docker Compose](../admin-docs/installation/docker-compose.md) e [Kubernetes](../admin-docs/installation/kubernetes.md).

<a id="does-superset-have-an-archive-panel-or-trash-bin-from-which-a-user-can-recover-deleted-assets"></a>

## O Superset tem um painel de arquivados ou lixeira para recuperar ativos excluídos?

Não. Atualmente não há como recuperar pela interface um dashboard/gráfico/dataset/banco excluído do Superset. Porém, há uma [discussão em andamento](https://github.com/apache/superset/discussions/18386) sobre implementar esse recurso.

Por isso, recomenda-se fazer backups periódicos do banco de metadados. Para recuperar, você pode subir uma instância de recuperação do Superset com a cópia de backup do banco e usar o botão Export Dashboard na interface (ou o comando de CLI `superset export-dashboards`). Depois, importe o arquivo .zip na instância atual do Superset.

Como alternativa, você pode fazer exportações regulares dos ativos de forma programática, como backup.

> **Nota da tradução:** esta resposta é anterior ao recurso de exclusão lógica. Nas versões
> atuais, com a feature flag `SOFT_DELETE`, gráficos, dashboards e datasets excluídos vão para
> [Arquivados recentemente](./using-superset/recently-archived.md) e podem ser recuperados por lá.
> Bancos de dados (conexões) continuam sem lixeira.

<a id="i-ran-a-security-scan-of-the-superset-container-image-and-it-showed-dozens-of-high-and-critical-vulnerabilities-can-you-release-a-version-of-superset-without-these"></a>

## Rodei um scan de segurança na imagem de contêiner do Superset e apareceram dezenas de vulnerabilidades "high" e "critical"! Vocês podem lançar uma versão sem elas?

Você está falando de CVEs de dependências: vulnerabilidades identificadas em softwares que o Superset usa. A maioria dessas CVEs está no kernel do Linux ou no Python, que têm muitas outras pessoas cuidando da segurança.

Tratamos essas CVEs de dependências da melhor forma possível, atualizando regularmente as dependências para versões mais novas. Usamos bots para isso e recebemos com alegria pull requests de humanos que corrijam CVEs de dependências.

A [equipe de segurança](https://superset.apache.org/docs/security/#reporting-security-vulnerabilities) do Superset foca principalmente em vulnerabilidades _no próprio Superset_. Veja a nossa [página de CVEs](https://superset.apache.org/docs/security/cves) para a lista de CVEs passadas do Superset.
