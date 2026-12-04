<a id="creating-your-first-dashboard"></a>

## Criando seu primeiro dashboard

Esta seção é voltada a usuários finais que vão usar o Superset
no fluxo de análise e exploração de dados
(analistas de dados, analistas de negócio, cientistas
de dados etc.).

> **Dica:** além deste site, a [Preset.io](http://preset.io/) mantém uma documentação atualizada para
> usuários finais em [docs.preset.io](https://docs.preset.io/).

Este tutorial é para quem quer criar gráficos e dashboards no Superset. Vamos mostrar
como conectar o Superset a um novo banco de dados e configurar uma tabela desse banco para análise.
Você também vai explorar os dados expostos e adicionar uma visualização a um dashboard, para ter uma
ideia da experiência completa do usuário.

<a id="connecting-to-a-new-database"></a>

### Conectando a um novo banco de dados

O Superset não tem uma camada de armazenamento própria para guardar seus dados; ele se conecta ao
seu banco de dados ou data store existente que fala SQL.

Primeiro, precisamos adicionar as credenciais de conexão ao seu banco para
consultar e visualizar os dados dele. Se você usa o Superset localmente via
[Docker Compose](../../admin-docs/installation/docker-compose.md), pode
pular esta etapa, pois um banco Postgres chamado **examples** já vem incluído e
pré-configurado no Superset.

No menu **+** no canto superior direito, selecione Data e depois a opção _Connect Database_:

<img src="https://superset.apache.org/img/tutorial/tutorial_01_add_database_connection.png" width="600" />
<br />
<br />

Depois selecione o tipo de banco no modal que aparece:

<img src="https://superset.apache.org/img/tutorial/tutorial_02_select_database.png" width="600" />
<br />
<br />

Depois de escolher o banco, você pode configurar várias opções avançadas nesta janela,
ou, para este passo a passo, clicar no link abaixo de todos esses campos:

<img src="https://superset.apache.org/img/tutorial/tutorial_03a_database_connection_string_link.png" width="600" />
<br />
<br />

Observação: se você está tentando conectar a outro banco rodando localmente (no host ou em outro contêiner) e recebe a mensagem `The port is closed.`, ajuste o HOST para `host.docker.internal`

Depois de clicar nesse link, você só precisa informar duas coisas (o nome do banco e a SQLAlchemy URI):

<img src="https://superset.apache.org/img/tutorial/tutorial_03b_connection_string_details.png" width="600" />
<br />
<br />

Como indica o texto abaixo do formulário, consulte a documentação do SQLAlchemy sobre
[como criar URIs de conexão](https://docs.sqlalchemy.org/en/12/core/engines.html#database-urls)
para o seu banco de destino.

Clique no botão **Test Connection** para confirmar que tudo funciona de ponta a ponta. Se a conexão estiver ok, salve a configuração
clicando no botão **Connect** no canto inferior direito do modal:

Fechar a janela de conexão inicia uma sessão nova na próxima vez que você adicionar um banco.
Um salvamento pendente ainda pode ser concluído no servidor e atualizar a lista de bancos, mas
a resposta dele não preenche nem fecha a nova janela de conexão. Confira a lista de bancos
antes de tentar de novo um salvamento que estava pendente quando você fechou a janela. No
assistente de conexão, **Back** na etapa de credenciais volta para a seleção do banco
mesmo com um salvamento pendente; isso não cancela uma requisição de criação ou atualização já
enviada ao servidor.

Parabéns, você acabou de adicionar uma nova fonte de dados ao Superset!

<a id="sharing-a-database-connection"></a>

### Compartilhando uma conexão de banco

Ao adicionar um novo banco, você pode compartilhar a conexão com outros usuários do Superset. Conexões compartilhadas aparecem na lista de bancos dos outros usuários, facilitando a colaboração sobre os mesmos dados sem que cada um precise configurar a mesma conexão.

Para compartilhar uma conexão, habilite a opção **Share connection with other users** na aba **Advanced** do modal de conexão antes de salvar. Você pode mudar o compartilhamento depois, editando a conexão.

<a id="registering-a-new-table"></a>

### Registrando uma nova tabela

Agora que você configurou uma fonte de dados, pode selecionar as tabelas específicas (chamadas de **Datasets** no Superset)
que deseja expor para consulta no Superset.

Navegue até **Data ‣ Datasets** e clique no botão **+ Dataset** no canto superior direito.

<img src="https://superset.apache.org/img/tutorial/tutorial_08_sources_tables.png" />

Uma janela modal deve aparecer. Selecione **Database**,
**Schema** e **Table** nos dropdowns. No exemplo a seguir,
registramos a tabela **cleaned_sales_data** do banco **examples**.

<img src="https://superset.apache.org/img/tutorial/tutorial_09_add_new_table.png" />

Para terminar, clique no botão **Add** no canto inferior direito. O dataset deve aparecer na lista de datasets.

Quando Semantic Layers está habilitado, a página de criação de gráficos chama datasets e views semânticas
de **datasources**. O link **Add a datasource** abre a lista de Datasources, onde **New**
oferece os dois tipos. O link vizinho **create a semantic view** abre diretamente o formulário
de criação de view semântica. Com Semantic Layers desabilitado, o link abre o formulário de criação de dataset.

<a id="organizing-datasets-into-folders"></a>

### Organizando datasets em pastas

A listagem de Datasets suporta **pastas** para organizar datasets em grupos. Para criar e gerenciar pastas:

1. Na lista **Datasets**, clique no painel **Folders** na barra lateral esquerda.
2. Clique em **+ New Folder** para criar uma pasta de nível superior, ou arraste uma pasta existente para aninhá-la.
3. Arraste linhas de datasets para uma pasta para movê-las, ou clique com o botão direito em um dataset e selecione **Move to folder**.

As pastas são uma ajuda de organização por usuário — não afetam as permissões de acesso aos datasets nem como outros usuários os veem.

<a id="uploading-files-via-the-os-file-manager-pwa"></a>

### Upload de arquivos pelo gerenciador de arquivos do sistema (PWA)

Quando o Superset é instalado como **Progressive Web App (PWA)** pelo navegador, o sistema operacional passa a oferecer o Superset como opção ao abrir arquivos CSV, Excel (`.xls`/`.xlsx`) e Parquet. Dar duplo clique ou clicar com o botão direito em um arquivo suportado e escolher "Abrir com Superset" leva direto ao fluxo de upload desse arquivo.

Para instalar o Superset como PWA, procure o ícone de instalação na barra de endereço do navegador (Chrome, Edge) ao acessar sua instância do Superset via HTTPS. A instalação como PWA exige HTTPS e um manifest válido — o administrador precisa confirmar que o manifest do app é servido corretamente.

<a id="customizing-column-properties"></a>

### Customizando as propriedades das colunas

Depois de registrar o dataset, você pode configurar as propriedades das colunas,
definindo como cada coluna deve ser tratada no fluxo do Explore:

- A coluna é temporal? (deve ser usada para fatiar dados em gráficos de séries temporais?)
- A coluna pode ser filtrada?
- A coluna é dimensional?
- Se for uma coluna de data/hora, como o Superset deve interpretar
  o formato? (usando o [padrão de string ISO-8601](https://en.wikipedia.org/wiki/ISO_8601))

<img src="https://superset.apache.org/img/tutorial/tutorial_column_properties.png" />

Na aba **Columns** do editor de datasets, use **Default time filter**, ao lado de
**Default datetime column**, para definir o intervalo dos filtros de tempo que o Explore adiciona
para este dataset — por exemplo, em um gráfico novo ou quando você adiciona uma coluna de data/hora
aos filtros. Abrir um gráfico salvo não muda o intervalo dele.
**Use instance default** herda a configuração do administrador, e **No filter**
significa um intervalo ilimitado. Autores de gráficos podem mudar o intervalo antes de salvar
seus gráficos.

<a id="snowflake-column-name-casing"></a>

#### Maiúsculas e minúsculas em nomes de colunas no Snowflake

Em datasets físicos do Snowflake, o Superset usa o uso automático de aspas em identificadores
do dialeto, independentemente de **Normalize column names**. Metadados em minúsculas, como
`species`, são referenciados sem aspas e resolvem para o `SPECIES` em maiúsculas do Snowflake.
Nomes em maiúsculas e em caixa mista mantêm as aspas do dialeto. Se uma coluna física
foi criada com um nome em minúsculas sensível a maiúsculas/minúsculas, use uma coluna calculada com uma
expressão explicitamente entre aspas, como `"species"`.

Em datasets virtuais e datasources de consultas do SQL Lab, o Superset coloca entre aspas os nomes
exatos das colunas do resultado nas referências de colunas, nos fallbacks de métricas adhoc e nos caminhos
de timestamp do `TableColumn` (granularidades de tempo baseadas em coluna, séries temporais legadas e
filtros temporais). Isso preserva aliases sensíveis a maiúsculas/minúsculas, como
`SELECT species AS "species" FROM iris`, nesses caminhos.

O eixo X do Explore (`BASE_AXIS`) em um `Query` do SQL Lab usa um caminho separado,
`Query.adhoc_column_to_sqla`, que monta a expressão com `literal_column`.
Esse caminho não mudou em relação ao master: uma expressão de timestamp em minúsculas, como
`ts`, ainda compila para `DATE_TRUNC('MONTH', ts)` sem aspas em uma granularidade mensal.

<a id="superset-semantic-layer"></a>

### Camada semântica do Superset

O Superset tem uma camada semântica fina que traz muitas facilidades para os analistas.
A camada semântica do Superset pode armazenar 2 tipos de dados calculados:

1. Métricas virtuais: você pode escrever consultas SQL que agregam valores
   de várias colunas (ex.: `SUM(recovered) / SUM(confirmed)`) e disponibilizá-las
   como colunas (ex.: `recovery_rate`) para visualização no Explore.
   Funções de agregação são permitidas e recomendadas em métricas.

<img src="https://superset.apache.org/img/tutorial/tutorial_sql_metric.png" />

Nesta tela, você também pode certificar métricas para o seu time, se quiser.

1. Colunas calculadas virtuais: você pode escrever consultas SQL que
   customizam a aparência e o comportamento
   de uma coluna específica (ex.: `CAST(recovery_rate as float)`).
   Funções de agregação não são permitidas em colunas calculadas.

<img src="https://superset.apache.org/img/tutorial/tutorial_calculated_column.png" />

**Recursos**

- [Using Metrics and Calculated Columns](https://docs.preset.io/docs/using-metrics-and-calculated-columns) — guia aprofundado da camada semântica
- [Blog: Understanding the Superset Semantic Layer](https://preset.io/blog/understanding-superset-semantic-layer/)
- [Blog: Unlocking the Power of Virtual Datasets](https://preset.io/blog/unlocking-the-power-of-virtual-datasets-in-apache-superset/)

<a id="finding-charts-by-semantic-view"></a>

### Encontrando gráficos por view semântica

Com Semantic Layers habilitado, o filtro **Datasource** da lista de gráficos inclui
views semânticas além de datasets. Selecione uma view para encontrar os gráficos criados a partir dela.

<a id="integer-precision-in-semantic-views"></a>

### Precisão de inteiros em views semânticas

As respostas de dados de gráficos de views semânticas preservam valores inteiros de 64 bits com sinal mesmo quando a mesma
coluna contém nulos, inclusive em resultados de comparação de tempo. Inteiros fora do
intervalo de inteiros seguros do JavaScript são retornados como strings exatas; nulos continuam nulos.
Isso vale para valores fornecidos como inteiros pelo provedor semântico, e não para valores
já arredondados para ponto flutuante.

Cálculos de gráficos como contribuição, janelas móveis ou diferenças convertem
colunas de métricas para ponto flutuante primeiro, como fazem com datasets SQL, então
os resultados seguem o arredondamento normal de ponto flutuante. Resultados de gráficos em cache
anteriormente podem manter valores arredondados até a consulta ser atualizada.

<a id="native-filters-on-semantic-views"></a>

### Filtros nativos em views semânticas

Quando a feature flag `SEMANTIC_LAYERS` está habilitada, o Superset pode se conectar a camadas semânticas externas
(como dbt Semantic Layer ou Cube) e expor suas views semânticas como fontes de dados ao lado dos
Datasets comuns. Views semânticas podem ser usadas como alvo de filtros ao adicionar um filtro nativo (de dashboard),
da mesma forma que um Dataset.

Para adicionar um filtro em uma view semântica:

1. Abra o dashboard, clique no menu **⋮** (mais opções) e selecione **Edit dashboard**.
2. Abra a Filter Bar e clique em **+ Add/Edit Filters**.
3. Adicione um novo filtro e, no dropdown de datasource, selecione uma view semântica. As views semânticas aparecem
   junto com os datasets e podem ser identificadas pelo tipo.
4. Selecione uma das dimensões da view semântica no campo **Column**, da mesma forma que você selecionaria uma
   coluna de um dataset.
5. Configure as demais opções do filtro (tipo de filtro, valor padrão, escopo etc.) e clique em **Save**.

Qualquer gráfico do dashboard alimentado pela mesma view semântica é filtrado pela
dimensão selecionada quando o filtro é aplicado.

Quando uma view semântica expõe várias variantes de granularidade de tempo de uma dimensão,
filtros e intervalos de tempo usam a variante bruta (não agregada), se houver. Caso contrário,
o padrão é a granularidade conhecida mais fina suportada (de segundo a ano), seguida
de outras representações de granularidade em ordem lexical. A mesma preferência vale para
metadados de colunas e agrupamento sem uma granularidade correspondente explícita.

Escolher uma granularidade suportada para agrupar não muda o operando do filtro: um
gráfico agrupado por mês com limite inferior em 15 de janeiro ainda filtra a dimensão de tempo
bruta a partir de 15 de janeiro, em vez de testar buckets mensais contra esse limite.
Sem variante bruta, a variante preferida disponível é usada; o Superset não
sintetiza dados de origem mais finos. Os provedores devem expor no máximo um ID de dimensão por
nome e granularidade; IDs conflitantes geram um erro de ambiguidade. Ordenação e limites de
séries usam a granularidade de agrupamento selecionada, enquanto filtros e limites de tempo mantêm o
padrão. Em dashboards, um dataset ambíguo mostra o erro só nos gráficos que usam
esse dataset; os outros datasets continuam carregando. As seleções de compatibilidade usam a
mesma identidade padrão e rejeitam catálogos ambíguos. Na consulta principal,
filtros de data independentes permanecem separados dos limites de tempo gerados pelo gráfico,
incluindo filtros em uma segunda coluna de data ou um intervalo diferente na mesma coluna.
Comparações com deslocamento de séries temporais e consultas de limite de grupo com limites internos separados
substituem todos os intervalos temporais no eixo de tempo selecionado pelos seus limites de comparação ou
internos. Intervalos independentes em outras colunas de data permanecem nessas consultas.

Views semânticas aplicam filtros a dimensões, não a métricas. Um filtro de métrica definido
pelo gráfico retorna um erro de cliente que nomeia a métrica; selecione uma dimensão ou
remova esse predicado. Ele não é traduzido automaticamente em um filtro HAVING.

Cross-filters e filtros nativos do dashboard podem ter como alvo gráficos de outros datasets.
Se a coluna não for uma dimensão da view semântica (inclusive nomes de métricas),
o gráfico ainda renderiza e informa o filtro como **Incompatible**. Um filtro
definido pelo gráfico em uma coluna que a view não tem mais retorna um erro de cliente
que nomeia a coluna; edite os filtros do gráfico e selecione uma dimensão. Filtros de dimensões
compatíveis continuam se aplicando, e a resposta informa as colunas aplicadas e as rejeitadas,
para que os predicados pulados fiquem visíveis.

O selo **Incompatible filters** e a seção de detalhes se aplicam apenas a gráficos de views semânticas.
Gráficos de datasets SQL mantêm o comportamento do selo de filtros aplicados.

> **Nota:** as views semânticas e o suporte de filtros nativos a elas fazem parte do recurso experimental Semantic Layers
> e exigem a feature flag `SEMANTIC_LAYERS` habilitada.

<a id="viewing-provider-requests-for-semantic-views"></a>

### Vendo as requisições ao provedor de views semânticas

Com a feature flag experimental `SEMANTIC_LAYERS` habilitada, você pode inspecionar as requisições ao provedor
que produziram os dados de um gráfico de view semântica:

1. Rode o gráfico e espere os dados carregarem.
2. No Explore, abra o menu de mais opções do gráfico e selecione **View query**. Em um dashboard, selecione
   **View query** no menu do cabeçalho do gráfico.
3. Selecione **Copy** abaixo de um bloco exibido para copiar o texto completo, incluindo os cabeçalhos
   de tipo de requisição. Requisições longas têm rolagem e não são truncadas ao copiar.

View query mostra as requisições da última execução concluída do gráfico na sessão atual. Depois de
mudar filtros ou outras configurações do gráfico, deixe o gráfico rodar de novo para inspecionar as requisições atualizadas.
Abrir View query não executa uma consulta nem oferece prévia antes de o gráfico rodar.

As requisições são exibidas literalmente, na ordem informada, com cabeçalhos que identificam o tipo, como
SQL, JSON ou GraphQL. Tipos reconhecidos recebem destaque de sintaxe; os demais aparecem como texto
simples. O texto não é reformatado, e um bloco pode conter várias requisições da mesma execução.

Se não houver relatório de execução disponível, a mensagem é **The provider query will be available after the chart
runs.** Rode o gráfico para disponibilizar as requisições informadas. Se houver relatório de execução, mas sem
texto de requisição nem erro para uma entrada, a mensagem é **No provider query is available for this run.** Isso pode
ocorrer quando um provedor não informa o texto da requisição; não significa que o gráfico não retornou dados.

Se a execução falhar, View query mostra a mensagem de erro do gráfico. Em respostas com
requisições e erros, cada erro aparece junto com as requisições informadas.

O View query para gráficos de datasets comuns não mudou.

<a id="creating-charts-in-explore-view"></a>

### Criando gráficos na visualização Explore

O Superset tem 2 interfaces principais para explorar dados:

- **Explore**: construtor de visualizações sem código. Selecione o dataset, o gráfico,
  customize a aparência e publique.
- **SQL Lab**: IDE SQL para limpar, juntar e preparar dados para o fluxo do Explore

Por ora, vamos focar na visualização Explore para criar gráficos.
Para iniciar o fluxo do Explore a partir da aba **Datasets**, clique no nome
do dataset que vai alimentar o gráfico.

<img src="https://superset.apache.org/img/tutorial/tutorial_launch_explore.png" />
<br />
<br />

Agora você tem à disposição um fluxo poderoso para explorar dados e iterar em gráficos.

- A visualização **Dataset**, à esquerda, tem a lista de colunas e métricas
  do dataset que você selecionou.
- A prévia **Data**, abaixo da área do gráfico, também dá um contexto útil dos dados.
- Com as abas **Data** e **Customize**, você pode mudar o tipo de visualização,
  selecionar a coluna temporal, escolher a métrica para agrupar e customizar
  a estética do gráfico.

Conforme customiza o gráfico pelos dropdowns, clique no botão **Run**
para ver o resultado.

<img src="https://superset.apache.org/img/tutorial/tutorial_explore_run.jpg" />

No screenshot a seguir, montamos um gráfico de barras de séries temporais agrupado para visualizar
as vendas trimestrais por linha de produto, apenas clicando em opções dos dropdowns.

<img src="https://superset.apache.org/img/tutorial/tutorial_explore_settings.jpg" />

<a id="creating-a-slice-and-dashboard"></a>

### Criando um slice e um dashboard

Para salvar o gráfico, clique primeiro no botão **Save**. Você pode:

- Salvar o gráfico e adicioná-lo a um dashboard existente
- Salvar o gráfico e adicioná-lo a um novo dashboard

No screenshot a seguir, salvamos o gráfico em um novo "Superset Duper Sales Dashboard":

<img src="https://superset.apache.org/img/tutorial/tutorial_save_slice.png" />

Para publicar, clique em **Save and goto Dashboard**.

Nos bastidores, o Superset cria um slice e guarda todas as informações necessárias
para criar o gráfico em sua camada fina de dados
(a consulta, o tipo de gráfico, as opções selecionadas, o nome etc.).

<img src="https://superset.apache.org/img/tutorial/tutorial_first_dashboard.png" style="width: 100%; max-width: 500px" />

Para redimensionar o gráfico, clique primeiro no botão Edit Dashboard no canto superior direito.

<img src="https://superset.apache.org/img/tutorial/tutorial_edit_button.png" width="300" />

Depois, clique e arraste o canto inferior direito do gráfico até que o layout se encaixe
na posição desejada da grade.

<img src="https://superset.apache.org/img/tutorial/tutorial_chart_resize.png" style="width: 100%; max-width: 500px" />

Clique em **Save** para gravar as mudanças.

Parabéns! Você conectou, analisou e visualizou dados no Superset. Há muitas
outras opções de configuração de tabelas e de visualização, então comece a explorar e a criar
seus próprios slices e dashboards.

<a id="manage-access-to-dashboards"></a>

### Gerenciando o acesso a dashboards

O acesso a dashboards é gerenciado por editores e permissões. O acesso de quem não é editor pode ser controlado
por permissões de datasets, ou por visualizadores do dashboard quando `ENABLE_VIEWERS` está habilitado.

Para detalhes sobre como configurar o acesso a dashboards, veja a seção
[Dashboard Access Control](../../admin-docs/security/security.md#dashboard-access-control) da
documentação de segurança.

<img src="https://superset.apache.org/img/tutorial/tutorial_dashboard_access.png" />

<a id="publishing-a-dashboard"></a>

### Publicando um dashboard

Se quiser disponibilizar o dashboard para outros usuários, clique no botão `Draft` ao lado do
título do dashboard.

<img src="https://superset.apache.org/img/tutorial/publish_button_dashboard.png" />

> **Atenção:** dashboards em rascunho só ficam visíveis para editores do dashboard e administradores. Dashboards publicados ficam visíveis
> para usuários com acesso aos datasets subjacentes ou, quando `ENABLE_VIEWERS` está habilitado, para usuários
> com acesso de visualizador direto ou por um papel ou grupo atribuído.

<a id="opening-a-shared-dashboard-view"></a>

### Abrindo uma visualização compartilhada de dashboard

Links compartilhados de dashboards podem incluir filtros salvos. Enquanto esses filtros carregam, a
página exibe "Loading the view shared with you…". Se a requisição falhar ou estourar
o tempo, o Superset tenta de novo uma vez e depois abre a visualização padrão com um aviso. Use
**Try again** para recarregar os filtros compartilhados originais. Links de filtros expirados mostram um
aviso sem botão de nova tentativa; peça um novo link a quem enviou.

Depois de um fallback, atualizar a página tenta o link original de novo até você mudar
um filtro. Aplicar um filtro nativo ou clicar em um gráfico para fazer cross-filter dispensa o
aviso e cria uma nova chave de filtro salva, sem sobrescrever o estado compartilhado.
Copiar ou enviar por e-mail um permalink pelo menu Share do dashboard enquanto o fallback
está ativo compartilha a visualização padrão e exibe um toast de aviso. Links de âncora de abas e títulos
e a API de permalink do embedding não exibem esse aviso.

<a id="mark-a-dashboard-as-favorite"></a>

### Marcando um dashboard como favorito

Você pode marcar um dashboard como favorito clicando no ícone de estrela ao lado do título. Isso facilita encontrá-lo na lista de dashboards ou na página inicial.

<a id="customizing-dashboard"></a>

### Customizando o dashboard

Os erros de acesso a dashboards distinguem dashboards inexistentes (**404 Not Found**) de
dashboards existentes que você não pode ver (**403 Forbidden**). A página do dashboard mostra
uma mensagem de permissão separada para uma resposta 403. Abrir um dashboard diretamente
no navegador renderiza a página de erro do dashboard com o status HTTP correspondente;
requisições à API retornam respostas de erro em JSON.

Os parâmetros de URL abaixo podem ser usados para mudar a forma como o dashboard é renderizado:

- `standalone`:
  - `0` (padrão): o dashboard é exibido normalmente
  - `1`: a navegação superior fica oculta
  - `2`: navegação superior + título ficam ocultos
  - `3`: navegação superior + título + abas de nível superior ficam ocultos
- `show_filters`:
  - `0`: renderiza o dashboard sem a Filter Bar
  - `1` (padrão): renderiza o dashboard com a Filter Bar se os filtros nativos estiverem habilitados
- `expand_filters`:
  - (padrão): renderiza o dashboard com a Filter Bar expandida se houver filtros nativos
  - `0`: renderiza o dashboard com a Filter Bar recolhida
  - `1`: renderiza o dashboard com a Filter Bar expandida

Por exemplo, na build local de desenvolvimento, o endereço a seguir desabilita a
navegação superior e remove a Filter Bar:
`http://localhost:8088/superset/dashboard/my-dashboard/?standalone=1&show_filters=0`

<a id="table-chart-features"></a>

### Recursos do gráfico Table

O tipo de gráfico **Table** tem vários recursos avançados que vale conhecer:

<a id="client-side-paging"></a>

#### Paginação no cliente

Com a paginação no servidor desabilitada, ordenar ou buscar em uma Table a leva de volta à primeira
página. Mudar os critérios da consulta, como um filtro de dashboard, também volta à
primeira página, mesmo que as linhas retornadas sejam idênticas. Atualizar a mesma consulta,
inclusive com valores alterados pelo auto-refresh, ou atualizar o destaque da seleção de cross-filter
preserva a página selecionada (a menos que ela não exista mais).
Tables paginadas no servidor também voltam à primeira página ao mudar a ordenação. Isso vale
tanto para Tables de datasets quanto de views semânticas.

<a id="conditional-formatting"></a>

#### Formatação condicional

Regras de formatação condicional destacam células com base nos seus valores. As regras podem ser aplicadas a:

- **Colunas numéricas** — colore células acima/abaixo de um limite, ou usa um gradiente em um intervalo
- **Colunas de texto** — destaca células que correspondem a valores ou padrões de texto específicos
- **Colunas booleanas** — colore células `true` ou `false`, ou `null`/`not null`

Cada regra tem uma opção **"Use gradient"**: ligada, aplica opacidade variável (mais clara = mais longe do limite); desligada, aplica preenchimento sólido com opacidade total, qualquer que seja o valor.

Em regras numéricas, os campos opcionais **"Min bound"** / **"Max bound"** permitem sobrescrever a faixa de cores detectada automaticamente com valores fixos, em vez de depender do mínimo/máximo encontrado nos dados — útil quando você quer cores consistentes entre dashboards ou atualizações de dados.

Defina **"Bound unit"** como **"% of column"** para expressar os limites como porcentagens do máximo da coluna ou de **"Column sum"**, que soma os valores absolutos da coluna para que positivos e negativos não se cancelem, gerando um denominador instável. Um máximo não positivo ou soma zero recai na faixa automática dos dados. Um centro percentual baseado em **"Column sum"** ainda precisa cair dentro da faixa de cores para ativar cores divergentes. Essa opção não está disponível com paginação no servidor, porque o navegador só recebe uma página de linhas e não consegue calcular um denominador estável da coluna inteira; regras de porcentagem existentes também usam a faixa automática enquanto a paginação no servidor estiver habilitada.

Para uma escala divergente, defina um **"Center value"** junto com **"Low color"**, **"Mid color"** e **"High color"**. Valores abaixo e acima do centro são interpolados em direção à cor da ponta correspondente. Desligar **"Use gradient"** desativa essa interpolação e aplica a cor base como preenchimento sólido.

A cor de cada regra é definida por um seletor de cores completo, e não por um dropdown fixo de presets. Escolha qualquer cor customizada, ou use as amostras de preset **Colors**, que referenciam tokens do tema (success, warning, error e suas variantes de fundo), de modo que a cor da regra se atualiza automaticamente se o tema ativo mudar, inclusive ao alternar entre modo claro e escuro.

Quando uma regra tem como alvo uma coluna com comparação de tempo ativa, aparece também o preset **Trend colors**, que colore células de verde para aumento e vermelho para queda (ou o inverso).

<a id="html-rendering-in-table-cells"></a>

#### Renderização de HTML nas células

As células do gráfico Table podem renderizar HTML bruto, permitindo formatação rica como hiperlinks, selos coloridos e ícones diretamente nos dados. Habilite isso por coluna no painel **Column Configuration** do gráfico, ligando **Render HTML**.

> **Cuidado:** só habilite a renderização de HTML em colunas com dados que você controla. Renderizar HTML não confiável pode expor os usuários a riscos de cross-site scripting (XSS).

<a id="column-header-tooltips"></a>

#### Tooltips nos cabeçalhos de colunas

Os cabeçalhos de colunas exibem uma tooltip com a **Description** da coluna definida no editor de datasets quando o usuário passa o mouse sobre eles. Mantenha as descrições das colunas atualizadas para melhorar a compreensão dos gráficos.

<a id="multi-level-header"></a>

#### Cabeçalho em vários níveis

Os tipos de gráfico **Table** e **AG Grid Interactive Table** podem agrupar cabeçalhos de colunas sob rótulos pai compartilhados. Abra a aba **Customize** e procure a seção **Multi-level header**. Use **Column groups** para aninhar colunas relacionadas — por exemplo, várias métricas de vendas sob um cabeçalho **Vendas**.

Para criar um grupo:

1. Clique em **Add group**.
2. Informe um **Name**. Um grupo não pode ser salvo sem nome.
3. Selecione uma ou mais **Columns**. Uma coluna só pode pertencer a um grupo. Métricas percentuais (`%metric`) continuam agrupáveis de forma independente e não ficam reservadas pela métrica base correspondente.
4. Opcionalmente, defina **Label position** (esquerda, centro ou direita) e **Table side** (esquerda ou direita) para controlar onde fica o cabeçalho do grupo.
5. Clique em **Apply**.

Depois que um grupo é salvo, clique no rótulo numerado (**Group 1**, **Group 2**, …) para editá-lo. Arraste a alça de um grupo para reordenar os grupos. Durante a edição, **Add subgroup** aninha outro cabeçalho sob o grupo atual (até três níveis). Subgrupos têm os mesmos requisitos de nome e colunas que os grupos de nível superior.

Quando **Advanced Analytics** → **Time Comparison** está habilitado em uma consulta **Aggregate** com **Calculation type** definido como **Values**, o Superset cria automaticamente um grupo por métrica (`Main`, `#`, `△`, `%`). Esses grupos usam o rótulo da métrica no dataset, travam nome e colunas e desaparecem quando a comparação de tempo é desligada. Você ainda pode adicionar grupos manuais separados para outras colunas, inclusive métricas percentuais.

No gráfico Table padrão, **Allow columns to be rearranged** fica oculto enquanto houver grupos de cabeçalho ou comparação de tempo ativos, para que a ordem das colunas do corpo continue alinhada ao cabeçalho agrupado.

<a id="display-controls"></a>

#### Controles de exibição

No modo de visualização do dashboard (sem entrar no modo de edição), gráficos com opções de exibição configuráveis expõem um painel **Display Controls**, acessível pelo menu de contexto do gráfico. Ele traz controles como Time Grain, Time Column e visibilidade de camadas para os tipos de gráfico aplicáveis — facilitando ajustar a visualização de um gráfico sem ir ao Explore.

### AG Grid Interactive Table

O tipo de gráfico **AG Grid Interactive Table** é a grade de dados completa do Superset, adequada a datasets grandes e paginados em que o gráfico Table padrão não basta.

<a id="server-side-column-filters"></a>

#### Filtros de coluna no servidor

O AG Grid suporta filtros de coluna no servidor, que consultam o dataset inteiro — não só a página carregada. Os filtros são aplicados antes de os dados serem enviados ao navegador, então os resultados estão corretos mesmo com milhões de linhas.

**Tipos de filtro disponíveis:**

| Tipo de coluna | Opções de filtro                                          |
| -------------- | --------------------------------------------------------- |
| Texto          | Contém, igual a, começa com, termina com                  |
| Número         | Igual, diferente, menor que, maior que, entre             |
| Data           | Antes, depois, entre, em branco                           |
| Conjunto       | Selecionar de uma lista de valores distintos              |

**Lógica E / OU:** cada coluna permite combinar várias condições com E ou OU. Filtros de colunas diferentes são sempre combinados com E.

**Interação com a paginação:** filtros no servidor rodam como cláusulas WHERE na consulta SQL subjacente, então a paginação sempre opera sobre o conjunto de resultados já filtrado.

<a id="time-shift-time-comparison"></a>

#### Time Shift (comparação de tempo)

O AG Grid Interactive Table suporta **Time Shift** (comparação de tempo), com o mesmo comportamento do gráfico Table padrão. Na seção **Advanced Analytics** → **Time Comparison** da configuração do gráfico, informe uma expressão de deslocamento (ex.: `1 year ago`, `minus 7 days`) para adicionar colunas de comparação com os valores do período deslocado. Sobrescritas de intervalo de tempo no nível do dashboard se aplicam tanto ao período base quanto ao de comparação.

Quando a comparação de tempo está ativa no modo **Aggregate** / **Values**, a seção **Customize** → **Multi-level header** agrupa automaticamente as colunas de comparação de cada métrica. Veja [Cabeçalho em vários níveis](#multi-level-header) para criar grupos adicionais manualmente.

#### Show Summary

A caixa **Show summary** fica no topo da seção **Visual formatting** da aba **Customize**, nos modos de consulta **Aggregate** e **Raw Records**. Habilitá-la fixa uma linha de resumo no fim da grade sempre que houver algo a resumir: pelo menos uma métrica no modo **Aggregate**, ou pelo menos uma coluna numérica elegível no modo **Raw Records**. Caso contrário, nenhuma linha de resumo é adicionada.

- No modo **Aggregate**, a linha de resumo aplica a agregação de cada métrica (ou o override **Summary aggregation**, quando disponível) sobre todo o dataset filtrado.
- No modo **Raw Records**, a linha de resumo usa por padrão um `SUM` no servidor para cada coluna numérica baseada em uma coluna física ou calculada do dataset; o controle **Summary aggregation** permite trocar para `AVG`. Células não numéricas e colunas montadas a partir de expressões SQL livres ficam em branco.

Mudar **Summary aggregation** atualiza a linha de resumo automaticamente; você não precisa clicar em **Update chart**.

Nos dois modos, o resumo é calculado sobre todo o conjunto de resultados, independentemente do limite de linhas e da paginação do gráfico, e reflete os filtros do dashboard e do gráfico. Ele não reflete os filtros de coluna no servidor do próprio AG Grid (a interface de filtro por coluna no cabeçalho da grade), que ficam fora da consulta de resumo.

<a id="json-values"></a>

#### Valores JSON

Uma célula de texto que contém um objeto ou array JSON mantém um ícone à direita. Um formato de coluna que muda o texto exibido mantém esse texto. Em uma coluna que quebra linhas, o JSON se estende por linhas extras. Em uma coluna que trunca células longas, ele aparece em uma linha e se expande enquanto o ponteiro está sobre a célula. Clicar no texto seleciona a linha e pode aplicar um cross-filter. Clicar no ícone, ou pressionar Enter com a célula focada, abre o valor em um diálogo, com um controle para copiar o texto original.

**Customize** → **Options** → **JSON in cell** adiciona uma seta à esquerda e mantém o valor em uma linha. Clicar na seta expande e recolhe o JSON na linha. O ícone à direita continua abrindo o diálogo.

<a id="dynamic-currency-formatting"></a>

### Formatação dinâmica de moeda

Valores de métricas dos gráficos podem exibir moedas de forma dinâmica, em vez de usar um código de moeda fixo. Para habilitar:

1. Abra o editor do seu dataset (**Datasets → Edit**).
2. Na aba **Advanced**, defina **Currency Code Column** com o nome de uma coluna do dataset que contenha códigos de moeda ISO 4217 (ex.: `BRL`, `USD`, `EUR`).
3. Na configuração do gráfico no Explore, abra a seção **Number format** da métrica e selecione **Auto-detect** para a moeda.

Com o Auto-detect ativo, cada linha usa o código de moeda da coluna designada, então um único gráfico pode exibir valores em várias moedas — cada um formatado corretamente para a sua moeda.

<a id="echarts-option-editor"></a>

### Editor de opções do ECharts

Nos tipos de gráfico baseados em ECharts (linha, barra, área, dispersão, pizza e outros), o Explore inclui um **ECharts Option Editor** avançado, que aceita overrides em JSON bruto da configuração do ECharts subjacente.

Acesse pela aba **Customize** → seção **ECharts Options**, no fim do painel. O JSON digitado é mesclado em profundidade sobre a configuração do ECharts gerada pelo Superset, então você pode sobrescrever opções específicas sem reescrever a configuração inteira.

**Exemplo:** mudar a posição da legenda e adicionar um título customizado:

```json
{
  "legend": { "orient": "vertical", "right": "5%", "top": "middle" },
  "title": { "text": "My Custom Title", "left": "center" }
}
```

Um objeto `series` é mesclado em todas as séries do gráfico, inclusive as de previsão. Use-o para estilizar todas as séries de uma vez, por exemplo com um contorno tracejado:

```json
{
  "series": {
    "itemStyle": { "borderType": "dashed", "borderWidth": 2, "borderColor": "#333" }
  }
}
```

> **Cuidado:** overrides de opções do ECharts ignoram a camada de validação do Superset. Chaves de opção inválidas são ignoradas silenciosamente pelo ECharts. Overrides que conflitam com opções geradas pelo Superset (ex.: um array `series`, que substitui as séries geradas) podem produzir resultados inesperados.

<a id="table-chart-exporting-filtered-data"></a>

### Gráfico Table: exportando dados filtrados

Quando a **Search Box** está visível em um gráfico Table, a ação **Download** exporta apenas as linhas visíveis após aplicar o filtro de busca — e não o dataset completo. Isso corresponde à saída visual e é intencional. Para exportar o dataset completo independentemente da busca, use a opção **Download as CSV** no menu de três pontos do gráfico no dashboard ou na barra de ferramentas do gráfico no Explore antes de aplicar um filtro de busca.

<a id="exporting-a-chart-as-an-image-or-pdf"></a>

### Exportando um gráfico como imagem ou PDF

Além das opções de exportação de dados brutos (CSV, JSON, Excel), o menu de três pontos de um gráfico — em um dashboard ou na barra de ferramentas do gráfico no Explore — oferece algumas formas de exportar um retrato visual do gráfico:

- **Export screenshot (jpeg)** — screenshot JPEG do gráfico com um clique.
- **Export screenshot (png)** — abre um submenu com as opções **Transparent background** e **Solid background**. A opção sólida usa a cor de fundo do tema atual. O PNG gera uma imagem de qualidade maior que o JPEG.
- **Export as PDF** — baixa o gráfico como arquivo PDF.

O menu dropdown fica oculto por um instante enquanto o screenshot ou o PDF é capturado, para não aparecer no arquivo exportado. No Explore, essas opções de imagem e PDF ficam no submenu **Export All Data** e também no submenu **Export current view**, quando o tipo de gráfico suporta a exportação da visualização atual.

Esses itens de menu respeitam suas permissões: o menu de exportação do dashboard só aparece se você pode baixar, e as opções de imagem/PDF ficam desabilitadas se você não tem permissão de exportar imagens.

<a id="sharing-a-specific-tab"></a>

### Compartilhando uma aba específica

Quando um dashboard tem abas, cada aba ganha uma URL própria para compartilhamento. Navegue até a aba que quer compartilhar e copie a URL da barra de endereço — a âncora da aba vai codificada na URL, para que quem abrir o link caia direto nessa aba.

Quando você volta a um dashboard com filtros nativos selecionados, esses valores se aplicam aos gráficos
no escopo configurado de cada filtro. Um filtro com escopo em uma aba não se aplica a gráficos
fora desse escopo.

### Auto-refresh

Dashboards podem ser configurados para se atualizar automaticamente em um intervalo fixo, sem interação do usuário. Abra um dashboard, clique no menu **⋮** (mais opções) no canto superior direito e selecione **Set auto-refresh interval**. Escolha um intervalo (ex.: a cada 10 segundos, 1 minuto ou 10 minutos). A configuração vale por sessão e é reiniciada quando você fecha a aba.

> **Nota:** o auto-refresh dispara uma recarga completa de dados de todos os gráficos do dashboard. Em dashboards com consultas pesadas, escolha intervalos maiores para não sobrecarregar o banco.

<a id="last-queried-timestamp"></a>

### Data/hora da última consulta

Os gráficos podem exibir "Last queried at", indicando quando os dados foram buscados pela última vez. Isso é útil em dashboards com auto-refresh para confirmar que os dados estão atualizados. Habilite em **Dashboard Properties → Styling → Show last queried time**.

<a id="saving-a-chart-to-a-specific-tab"></a>

### Salvando um gráfico em uma aba específica

Ao salvar ou adicionar um gráfico a um dashboard a partir do Explore, você pode escolher em qual aba ele vai ficar, usando o dropdown em árvore de abas no modal "Add to dashboard".

**Recursos**

- [Dashboard Customization](https://docs.preset.io/docs/dashboard-customization) — opções avançadas de estilo e layout de dashboards
- [Blog: BI Dashboard Best Practices](https://preset.io/blog/bi-dashboard-best-practices/)
