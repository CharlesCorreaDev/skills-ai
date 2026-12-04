<a id="exploring-data-in-superset"></a>

## Explorando dados no Superset

O Apache Superset permite explorar dados de forma interativa com consultas SQL, construtores visuais de consultas e visualizações ricas, facilitando entender os datasets antes de montar gráficos e dashboards.

Neste tutorial, apresentamos conceitos-chave do Apache Superset explorando um dataset real, com os voos feitos por funcionários de uma organização do Reino Unido em 2011.

Sobre cada voo, temos as seguintes informações:

- O departamento do viajante. Para este tutorial, os departamentos foram renomeados para
  Orange, Yellow e Purple.
- O custo da passagem.
- A classe (Economy, Premium Economy, Business e First Class).
- Se a passagem era só de ida (single) ou ida e volta (return).
- A data da viagem.
- Informações sobre origem e destino.
- A distância entre origem e destino, em quilômetros (km).

<a id="stopping-a-sql-lab-query"></a>

### Parando uma consulta do SQL Lab

O SQL Lab registra o Stop antes de tentar cancelar no engine. Uma vez registrado, a
API de Stop retorna HTTP 200, a interface mostra a consulta como parada, e o `cancel()` de um
handle de consulta assíncrona retorna `True`. Falhas relacionadas ao cancelamento, timeouts posteriores do
worker e falhas ao salvar os metadados do cancelamento não substituem esse resultado.
Pedidos repetidos de Stop preservam o horário original da parada e não tentam de novo
o cancelamento no engine.

O cancelamento no engine é "melhor esforço": se o engine estiver inacessível, não oferecer
handle de cancelamento ou rejeitar o cancelamento, a instrução pode rodar até o fim,
mas o SQL Lab descarta os resultados. A interface ainda mostra "Query was stopped.", e não um
toast de falha na parada. Parar não desfaz mudanças que o engine confirma durante a
execução, incluindo mutações em autocommit, DDL com commit implícito ou commits SQL
explícitos.

Com bancos de metadados PostgreSQL ou MySQL, o Stop e o commit final da transação no banco de destino feito pelo
worker são serializados com um lock na linha da consulta. Se o Stop vencer, o
worker não confirma suas mudanças transacionais. Se o worker vencer, o Stop é
rejeitado com HTTP 422 (`cancel()` retorna `False`), mesmo enquanto o SQL Lab ainda está
preparando os resultados. A resposta contém a consulta registrada, que ainda pode
estar rodando nesse momento. Uma consulta que já terminou também mantém o resultado de
sucesso, falha ou timeout. O SQL Lab atualiza o resultado de uma consulta concluída
sem toast de falha na parada. Se o commit no destino vencer enquanto a consulta ainda está
rodando, o SQL Lab mostra "Failed to stop query.": as mudanças foram confirmadas,
mas a preparação dos resultados não terminou.

Bancos de metadados SQLite não suportam esse lock de linha: um Stop aceito entre a
última verificação de parada do worker e o commit no destino ainda pode deixar mudanças
transacionais confirmadas. Commits no destino e nos metadados não podem ser atômicos entre bancos;
se registrar o marcador de commit no destino falhar após o commit, as mudanças
também podem persistir sem esse marcador. Um estado "parado", portanto, não é uma
garantia geral de que as mudanças no banco foram revertidas.

<a id="semantic-table-time-grains"></a>

### Granularidades de tempo em Tables semânticas

Em gráficos Table e Interactive Table baseados em uma view semântica, o Time Grain se aplica ao agrupar por
uma dimensão temporal. Remover a última dimensão temporal mantém a escolha salva,
mas o frontend omite uma granularidade reconhecida e inativa das requisições agregadas
cujas colunas selecionadas são reconhecidamente não temporais (inclusive sem colunas
de agrupamento). Adicionar de novo a dimensão temporal reutiliza a escolha salva.
Colunas ou valores de granularidade desconhecidos não são normalizados silenciosamente. Gráficos de datasets
comuns e consultas de registros brutos não mudam.

O backend de views semânticas também ignora uma granularidade em um campo reconhecidamente não temporal
quando esse campo não anuncia variantes de granularidade, inclusive em requisições diretas à API
e em query contexts armazenados. Uma granularidade aplicada ao gráfico todo é ignorada quando nenhum
campo temporal é agrupado. Uma granularidade que a view não suporta em um campo de data ou
hora continua sendo recusada, e campos ou tipos desconhecidos continuam passando por validação.
Uma coluna de tempo legada que aponta para um campo não temporal sem variantes de granularidade
continua sendo recusada quando uma granularidade e limites de tempo filtrariam esse campo; o Superset
não redireciona esses limites para outra coluna.

Os dashboards usam os metadados atuais do dataset para classificar as colunas selecionadas. Gráficos
Table e Interactive Table semânticos com uma granularidade salva ou fornecida pelo dashboard aguardam
as requisições de metadados pendentes antes de consultar, inclusive quando adicionados no modo de edição
ou após salvar o dashboard. Se os metadados não puderem ser carregados ou não classificarem uma
coluna selecionada, a requisição mantém a granularidade para a validação normal no backend.

<a id="enabling-data-upload-functionality"></a>

### Habilitando o upload de dados

Talvez você precise habilitar o upload de arquivos CSV ou Excel para o seu banco. A seção a seguir
explica como habilitar isso para o banco examples.

No menu superior, selecione **Settings ‣ Data ‣ Database Connections**. Encontre o banco **examples** na lista e
clique no botão **Edit**.

<img src="https://superset.apache.org/img/tutorial/edit-record.png" />

No modal que aparece, vá para a aba **Advanced** e abra a seção **Security**.
Marque a caixa **Allow file uploads to database**. Por fim, clique no botão **Finish**.

<img src="https://superset.apache.org/img/tutorial/allow-file-uploads.png" />

<a id="loading-csv-data"></a>

### Carregando dados CSV

Baixe o dataset CSV para o seu computador pelo
[GitHub](https://raw.githubusercontent.com/apache-superset/examples-data/master/tutorial_flights.csv).
No menu superior, selecione **Settings ‣ Data ‣ Database Connections**. Depois, **Upload file to database ‣ Upload CSV**.

<img src="https://superset.apache.org/img/tutorial/upload_a_csv.png" />

Em seguida, selecione o arquivo CSV no computador, escolha **Database** e **Schema** e informe o **Table Name**
como _tutorial_flights_.

<img src="https://superset.apache.org/img/tutorial/csv_to_database_configuration.png" />

Depois, digite _Travel Date_ no campo **File settings ‣ Columns to be parsed as dates**.

<img src="https://superset.apache.org/img/tutorial/parse_dates_column.png" />

Deixando todas as outras opções no padrão, clique em **Upload** no fim da página.

> **Dica pt-BR:** para CSVs gerados por Excel em português, ajuste em **File settings** o delimitador
> (geralmente `;`), o separador decimal (`,`) e o encoding (por exemplo, `latin-1`/`cp1252`), se necessário.

<a id="table-visualization"></a>

### Visualização em tabela

Agora _tutorial_flights_ deve aparecer como dataset na aba **Datasets**. Clique no item para
iniciar um fluxo do Explore com esse dataset.

Nesta seção, vamos criar uma visualização em tabela
que mostra o número de voos e o custo por classe.

Por padrão, o Apache Superset mostra só a última semana de dados. No nosso exemplo, queremos visualizar
todos os dados do dataset. Clique na seção **Time ‣ Time Range** e mude
o **Range Type** para **No Filter**.

<img src="https://superset.apache.org/img/tutorial/no_filter_on_time_filter.png" />

Clique em **Apply** para salvar.

Agora, vamos definir as linhas da tabela com a opção **Group by**. Como neste
exemplo queremos entender as diferentes classes (Travel Class), selecionamos **Travel Class** nesse menu.

Depois, podemos definir as métricas que queremos ver na tabela com a opção **Metrics**.

- `COUNT(*)`, que representa o número de linhas da tabela
  (neste caso, a quantidade de voos em cada classe)
- `SUM(Cost)`, que representa o custo total de cada classe

<img src="https://superset.apache.org/img/tutorial/sum_cost_column.png" />

Por fim, clique em **Run Query** para ver os resultados da tabela.

<img src="https://superset.apache.org/img/tutorial/tutorial_table.png" />

Gráficos podem ser salvos a partir de datasets ou de views semânticas acessíveis. Salvar um novo
gráfico exige acesso ao datasource; sobrescrever um gráfico existente também
exige permissão de edição de gráficos. Consultas do SQL Lab precisam primeiro ser salvas como datasets
antes de servir como datasources persistentes de gráficos.

Histogram, Calendar Heatmap, Time-series Table, Time-series Period Pivot,
Nightingale Rose, Horizon e Paired t-test não são suportados em views semânticas.
Esses gráficos exigem observações brutas ou um formato de consulta de séries temporais que as views
semânticas não fornecem. Rodar um deles, inclusive um gráfico salvo em um dashboard, retorna
uma mensagem explicativa em vez dos dados. Use um gráfico de linha ou barras para séries
temporais, ou um gráfico Table com uma dimensão de tempo explícita. Para contagens de frequência,
use um gráfico de barras ou Table com uma métrica de contagem explícita definida pela view
semântica. Imagens de gráficos em cache também são recusadas. Imagens e PDFs novos de dashboards podem
incluir o bloco com a mensagem de recusa; imagens de dashboards em cache antes dessa política são
permitidas e podem mostrar o bloco antigo até expirarem ou serem regeneradas. Essas restrições não se aplicam a datasets
comuns.

Em uma view semântica, a Pivot Table oculta **Series limit**, porque não há colunas
de séries a limitar. Pivot Tables existentes com um Series limit salvo continuam
rodando sem aplicar esse limite. Consultas programáticas a views semânticas com um
`series_limit` positivo e sem colunas de séries rodam sem limite de séries.
Consultas de séries temporais com métricas e pelo menos um valor em `columns` inferem as colunas de séries
a partir de `columns` e mantêm o limite.

Consultas de Pivot Table em views semânticas usam um Cell limit limitado e no máximo nove
níveis de rollup. Duas dimensões de linha e duas de coluna com totais e
subtotais podem precisar de nove níveis; requisições que precisam de mais níveis são recusadas. Se um
nível atingir o limite, o gráfico o recusa mesmo que o nível possa estar
completo, porque não consegue confirmar se existem mais linhas. Adicione filtros ou
remova dimensões.

Linhas e colunas de data podem usar um Time Grain suportado. Dimensões em Custom SQL,
deslocamentos de linhas salvos e agregação de resultados continuam sem suporte em views semânticas.

Para salvar a visualização, clique em **Save** no canto superior esquerdo da tela. No modal seguinte:

- Selecione a opção **Save as**
  e informe o nome do gráfico como Tutorial Table (você poderá encontrá-lo de novo na tela
  **Charts**, acessível pelo menu superior).
- Selecione **Add To Dashboard** e informe
  Tutorial Dashboard. Por fim, selecione **Save & Go To Dashboard**.

Em um gráfico existente, editores do gráfico (inclusive editores extras e administradores)
com permissão de escrita em Chart podem editar o título no Explore e salvar a mudança.
Gráficos gerenciados externamente e prévias de versões mantêm o título somente leitura.

<img src="https://superset.apache.org/img/tutorial/save_tutorial_table.png" />

<a id="dashboard-basics"></a>

### Noções básicas de dashboards

Agora vamos explorar a interface de dashboards. Se você seguiu a seção anterior,
o dashboard já deve estar aberto. Caso contrário, navegue até ele selecionando
Dashboards no menu superior e depois Tutorial dashboard na lista de dashboards.

Nesse dashboard, você deve ver a tabela criada na seção anterior. Selecione **Edit
dashboard** e passe o mouse sobre a tabela. Selecionando o canto inferior direito da tabela
(o cursor também muda), você pode redimensioná-la arrastando e soltando.

<img src="https://superset.apache.org/img/tutorial/resize_tutorial_table_on_dashboard.png" />

Por fim, salve as mudanças selecionando Save changes no canto superior direito.

<a id="pivot-table"></a>

### Pivot Table (tabela dinâmica)

Nesta seção, vamos ampliar a análise com uma visualização mais complexa, a Pivot Table. Ao
fim desta seção, você terá uma tabela que mostra o gasto mensal com voos nos
primeiros seis meses, por departamento e por classe.

Crie um novo gráfico selecionando **+ ‣ Chart** no canto superior direito. Escolha
tutorial_flights de novo como datasource e clique no tipo de visualização para abrir o
menu de visualizações. Selecione a visualização **Pivot Table** (você pode filtrar digitando na
caixa de busca) e depois **Create New Chart**.

<img src="https://superset.apache.org/img/tutorial/create_pivot.png" />

Na seção **Time**, mantenha a Time Column como Travel Date (ela é selecionada automaticamente, já que
só temos uma coluna de tempo no dataset). Depois selecione o Time Grain como mês, já que dados diários
seriam granulares demais para ver padrões. Em seguida, defina o intervalo de tempo como os seis primeiros meses de
2011, clicando em Last week na seção Time Range e, em Custom, escolhendo início e fim em 1º de
janeiro de 2011 e 30 de junho de 2011, respectivamente, digitando as datas ou usando o
widget de calendário (selecionando o nome do mês e depois o ano, você chega mais rápido a datas
distantes).

<img src="https://superset.apache.org/img/tutorial/select_dates_pivot_table.png" />

Depois, na seção **Query**, remova o COUNT(\*) padrão e adicione Cost, mantendo o agregado padrão
SUM. Observe que o Apache Superset indica o tipo da métrica pelo símbolo na
coluna à esquerda da lista (ABC para texto, # para número, um relógio para tempo etc.).

Em **Group by**, selecione **Time**: isso usará automaticamente as seleções de Time Column e Time Grain
definidas na seção Time.

Em **Columns**, selecione primeiro Department e depois Travel Class. Tudo pronto — vamos clicar em **Run Query** para
ver os dados!

<img src="https://superset.apache.org/img/tutorial/tutorial_pivot_table.png" />

Você deve ver os meses nas linhas e Department e Travel Class nas colunas. Publique este gráfico
no Tutorial Dashboard que você criou antes.

Para escolher quanto detalhe o gráfico mostra ao abrir, habilite os subtotais e defina
**Default row expansion depth** ou **Default column expansion depth**. Os controles aparecem nos eixos
com pelo menos dois campos de agrupamento e acompanham os eixos exibidos quando você transpõe a tabela.
**Fully expanded** mostra todos os níveis. A profundidade **1** mostra o primeiro nível de agrupamento, inclusive quando
as métricas são exibidas antes dos grupos. **Collapse rows by default** tem precedência sobre a profundidade das linhas.
Combinar métricas pode omitir os subtotais intermediários necessários para recolher grupos no eixo das métricas.

> **Nota:** os totais e subtotais de linhas e colunas da Pivot Table estão corretos mesmo para métricas não aditivas,
> como razões (`SUM(a)/SUM(b)`), `COUNT_DISTINCT`, `AVG` e percentis, e não só para as aditivas,
> como `SUM` ou `COUNT`. Os totais são derivados no cliente, reduzindo os mesmos resultados detalhados
> usados para montar a tabela, apenas quando todas as métricas selecionadas são aditivas; se alguma métrica
> selecionada não for aditiva, o Superset faz uma consulta ao banco na granularidade de cada total, para todas as
> métricas, de modo que o total reflita a definição de cada métrica avaliada naquele nível, e não uma
> combinação incorreta das células exibidas. Por isso não existe um controle separado de "Aggregation
> function" para os totais na Pivot Table: um total sempre reflete a definição da própria métrica. A linha
> **Show summary** do gráfico Table é diferente: o controle **Summary aggregation**
> pode sobrescrever a agregação de uma métrica simples (para Sum ou Average) apenas na linha de resumo
> — métricas criadas com SQL customizado mantêm a própria agregação de qualquer forma.

Exportações CSV e Excel da Pivot Table, inclusive relatórios tabulares, incluem os totais de
linhas e colunas habilitados. Totais são suportados em dimensões temporais, como um
mês agrupado em colunas, e também em dimensões de texto.

No painel **Options**, o controle **Show values as** exibe cada célula como porcentagem do
total da linha, do total da coluna ou do total geral, em vez do valor real:

> **Nota:** totais e subtotais continuam sendo calculados corretamente primeiro, como descrito acima; **Show values as**
> só muda como os valores já corretos das células, dos totais de linha, de coluna e geral são
> exibidos, não como são calculados. Porém, trocar essa opção exige rodar a consulta de novo: em
> métricas não aditivas, uma opção de porcentagem pode exigir um nível de rollup adicional para o
> denominador, mesmo quando a linha/coluna Total correspondente não está visível; então clique em **Run Query** depois
> de mudar esse controle para ver as porcentagens corretas. Como o resultado é sempre uma porcentagem, um
> formatador customizado por métrica (moeda, casas decimais etc.) não se aplica enquanto uma opção de fração
> estiver selecionada.

<a id="line-chart"></a>

### Gráfico de linhas

Nesta seção, vamos criar um gráfico de linhas para entender o preço médio de uma passagem por
mês em todo o dataset.

Na seção Time, como antes, mantenha a Time Column como Travel Date e o Time Grain como mês, mas desta
vez, em Time range, selecione No filter, já que queremos olhar o dataset inteiro.

Em Metrics, remova a métrica padrão `COUNT(*)` e adicione `AVG(Cost)`, para mostrar o valor médio.

<img src="https://superset.apache.org/img/tutorial/average_aggregate_for_cost.png" />

Depois, clique em **Run Query** para mostrar os dados no gráfico.

Como ficou? Bem, dá para ver que o custo médio sobe em dezembro. Porém, talvez
não faça sentido juntar passagens só de ida e de ida e volta; melhor mostrar duas linhas separadas,
uma para cada tipo de passagem.

Vamos fazer isso selecionando Ticket Single or Return na caixa Group by e clicando em **Run
Query** de novo. Ótimo! Vemos que, em média, passagens só de ida são mais baratas que as de ida e volta, e que o
grande pico de dezembro é causado pelas passagens de ida e volta.

O gráfico já está bom, mas vamos customizá-lo mais na aba Customize
do painel à esquerda. Nesse painel, experimente mudar o Color Scheme, remover o filtro de intervalo
selecionando No no dropdown Show Range Filter e adicionar rótulos com X Axis Label
e Y Axis Label.

<img src="https://superset.apache.org/img/tutorial/tutorial_line_chart.png" />

A seção Chart Options da aba Customize também tem uma caixa **Percent change**. Habilitá-la
rebaseia cada série para a variação percentual a partir de um ponto de base, a mesma visualização interativa que o
gráfico legado nvd3 Time-series Percent Change oferecia. Quando ligada, uma linha de base vertical aparece no
gráfico; arraste-a para qualquer outro ponto para reindexar todas as séries a partir dessa nova base, sem
rodar a consulta de novo.

Quando terminar, publique o gráfico no seu Tutorial Dashboard.

Gráficos Graph exibem categorias SQL `NULL` como `<NULL>` e a string literal `<NULL>` como
`"<NULL>"`, com entradas de legenda selecionáveis de forma independente.

As tooltips do Treemap exibem dimensões SQL `NULL` como `<NULL>`, inclusive em hierarquias
aninhadas. Nomes de dimensões com sinais de menor/maior ou "e comercial" aparecem
como texto literal no título da tooltip.

### Markup

Nesta seção, vamos adicionar texto ao dashboard. Se você já está nele, pode navegar
até o dashboard selecionando Dashboards no menu superior e depois Tutorial dashboard na lista de
dashboards. Entre no modo de edição selecionando **Edit dashboard**.

No painel Insert components, arraste e solte uma caixa Markdown no dashboard. Procure as linhas
azuis, que indicam a âncora onde a caixa ficará.

<img src="https://superset.apache.org/img/tutorial/blue_bar_insert_component.png" />

Agora, para editar o texto, selecione a caixa. Você pode digitar texto em formato markdown (veja
[este Markdown Cheatsheet](https://github.com/adam-p/markdown-here/wiki/Markdown-Cheatsheet) para
mais informações sobre o formato). Você pode alternar entre Edit e Preview pelo menu no
topo da caixa.

<img src="https://superset.apache.org/img/tutorial/markdown.png" />

Para sair, selecione qualquer outra parte do dashboard. Por fim, não esqueça de gravar as mudanças com
**Save changes**.

<a id="publishing-your-dashboard"></a>

### Publicando o dashboard

Se você seguiu todos os passos da seção anterior, deve ter um dashboard
parecido com o abaixo. Se quiser, pode reorganizar os elementos do dashboard
selecionando **Edit dashboard** e arrastando e soltando.

Para disponibilizar o dashboard a outros usuários, basta selecionar Draft ao lado do
título do dashboard, no canto superior esquerdo, para mudá-lo para o estado Published. Você também
pode marcar este dashboard como favorito selecionando a estrela.

<img src="https://superset.apache.org/img/tutorial/publish_dashboard.png" />

<a id="annotations"></a>

### Anotações

Anotações permitem acrescentar contexto ao gráfico. Nesta seção, vamos adicionar uma
anotação ao Tutorial Line Chart que fizemos em uma seção anterior. Especificamente, vamos marcar as
datas em que alguns voos foram cancelados pela Autoridade de Aviação Civil do Reino Unido em resposta à
erupção do vulcão Grímsvötn, na Islândia (23 a 25 de maio de 2011).

Primeiro, adicione uma camada de anotações navegando até Manage ‣ Annotation Layers. Adicione uma nova
camada clicando no sinal de mais verde para criar um registro. Informe o nome Volcanic Eruptions e
salve. Podemos usar essa camada para agrupar várias anotações diferentes.

Depois, adicione uma anotação navegando até Manage ‣ Annotations e crie uma nova anotação
clicando no sinal de mais verde. Selecione a camada Volcanic Eruptions, adicione uma breve descrição,
Grímsvötn, e as datas da erupção (23 a 25 de maio de 2011) e, por fim, salve.

<img src="https://superset.apache.org/img/tutorial/edit_annotation.png" />

Em seguida, navegue até o gráfico de linhas, indo em Charts e selecionando Tutorial Line Chart na
lista. Depois, vá à seção Annotations and Layers e selecione Add Annotation Layer. Nesse
diálogo:

- Dê o nome Volcanic Eruptions à camada
- Mude o Annotation Layer Type para Event
- Defina a Annotation Source como Superset annotation
- Especifique a Annotation Layer como Volcanic Eruptions

<img src="https://superset.apache.org/img/tutorial/annotation_settings.png" />

Clique em **Apply** para ver a anotação no gráfico.

<img src="https://superset.apache.org/img/tutorial/annotation.png" />

Se quiser, mude a aparência da anotação nas configurações da seção Display
configuration. Caso contrário, clique em **OK** e, por fim, em **Save** para salvar o gráfico. Se você mantiver
a seleção padrão de sobrescrever o gráfico, a anotação será salva no gráfico e também
aparecerá automaticamente no Tutorial Dashboard.

<a id="advanced-analytics"></a>

### Advanced Analytics (análises avançadas)

Nesta seção, vamos explorar o recurso Advanced Analytics do Apache Superset, que
permite aplicar transformações adicionais aos dados. Os três tipos de transformação são:

**Montando o gráfico base**

Nesta seção, vamos montar um gráfico base ao qual aplicaremos os diferentes recursos de **Advanced
Analytics**. Comece criando um novo gráfico com o mesmo datasource _tutorial_flights_
e o tipo de visualização **Line Chart**. Na seção Time, defina o Time Range de
1º de outubro de 2011 a 31 de outubro de 2011.

Depois, na seção de consulta, mude as Metrics para a soma de Cost. Clique em **Run Query** para mostrar o
gráfico. Você deve ver o custo total por dia em outubro de 2011.

<img src="https://superset.apache.org/img/tutorial/advanced_analytics_base.png" />

Por fim, salve a visualização como Tutorial Advanced Analytics Base, adicionando-a ao Tutorial
Dashboard.

<a id="rolling-mean"></a>

### Média móvel

Há bastante variação nos dados, o que dificulta identificar alguma tendência. Uma
abordagem é mostrar, em vez disso, uma média móvel da série temporal. Para isso, na
subseção **Moving Average** de **Advanced Analytics**, selecione mean na caixa **Rolling** e
informe 7 em Periods e em Min Periods. O período é o tamanho da janela móvel, expresso
como múltiplo do Time Grain. No nosso exemplo, o Time Grain é dia, então a janela móvel é de 7
dias; assim, em 7 de outubro de 2011 o valor exibido corresponde aos sete primeiros dias de
outubro de 2011. Por último, definindo Min Periods como 7, garantimos que a média seja sempre calculada
sobre 7 dias e evitamos um período de aquecimento.

Depois de exibir o gráfico clicando em **Run Query**, você verá que os dados variam menos
e que a série começa mais tarde, já que o período de aquecimento é excluído.

<img src="https://superset.apache.org/img/tutorial/rolling_mean.png" />

Salve o gráfico como Tutorial Rolling Mean e adicione-o ao Tutorial Dashboard.

<a id="time-comparison"></a>

### Comparação de tempo

Nesta seção, vamos comparar os valores da série temporal com os valores da semana anterior. Comece
abrindo o gráfico Tutorial Advanced Analytics Base, indo em **Charts** no menu superior e
selecionando o nome da visualização na lista (ou encontre o gráfico no Tutorial
Dashboard e selecione Explore chart no menu dessa visualização).

Depois, na subseção Time Comparison de **Advanced Analytics**, informe o Time Shift digitando
"minus 1 week" (essa caixa aceita entrada em linguagem natural, em inglês). Rode a consulta para ver o novo gráfico,
que tem uma série adicional com os mesmos valores, deslocados uma semana para trás.

<img src="https://superset.apache.org/img/tutorial/time_comparison_two_series.png" />

Depois, mude o **Calculation type** para Absolute difference e clique em **Run Query**. Agora
vemos de novo uma única série, desta vez mostrando a diferença entre as duas séries que vimos
antes.

<img src="https://superset.apache.org/img/tutorial/time_comparison_absolute_difference.png" />

Salve o gráfico como Tutorial Time Comparison e adicione-o ao Tutorial Dashboard.

> **Nota — pós-processamento na API:** em requisições à API de dados de gráficos que usam o pós-processamento `compare`, comparações
> de porcentagem e razão tratam bases zero de forma consistente para colunas SQL `DECIMAL` brutas e
> entradas de ponto flutuante. Comparações de diferença absoluta mantêm a aritmética da entrada.

<a id="resampling-the-data"></a>

### Reamostrando os dados

Nesta seção, vamos reamostrar os dados para ter dados semanais em vez de diários.
Como na seção anterior, reabra o gráfico Tutorial Advanced Analytics Base.

Depois, na subseção Python Functions de **Advanced Analytics**, informe 7D, que corresponde a sete
dias, em Rule e median como Method, e mostre o gráfico clicando em **Run Query**.

<img src="https://superset.apache.org/img/tutorial/resample.png" />

Observe que agora temos um único ponto a cada 7 dias. No nosso caso, o valor exibido corresponde à
mediana dos sete pontos diários. Para mais informações sobre o significado das
várias opções desta seção, consulte a
[documentação do Pandas](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.resample.html).

Por padrão, a reamostragem só preenche os períodos entre o primeiro e o último ponto retornados pela
consulta. Se os dados começam depois do início do intervalo selecionado, ou terminam antes do
fim, habilite **Fill the entire time range** para completar a série até cobrir o intervalo inteiro. É
o que você quer quando, por exemplo, faz um gráfico de contagens por hora com imputação Zero e espera que as horas vazias
apareçam como zero ao longo do dia inteiro, e não só em volta das horas que têm dados.

Por fim, salve o gráfico como Tutorial Resample e adicione-o ao Tutorial Dashboard. Vá ao
tutorial dashboard para ver os quatro gráficos lado a lado e comparar os diferentes resultados.

<a id="stopping-chart-queries"></a>

### Parando consultas de gráficos

No Explore, um clique de mouse, toque, caneta ou pressionamento de Enter/Espaço que começa em **Stop** não
atualiza o gráfico se a consulta terminar enquanto o botão está pressionado, inclusive quando
o navegador entrega o clique de liberação sem metadados do ponteiro. Com vários toques
simultâneos, esses cliques seguem a ordem em que os ponteiros foram liberados. Solte e pressione
**Create chart** ou **Update chart** de novo para rodar intencionalmente outra consulta.
Escape cancela uma ativação de Espaço mantida pressionada, inclusive a liberação. Manter Enter pressionado
inicia no máximo uma consulta até você soltar e pressionar de novo. Cancelar um pressionamento
não bloqueia uma ativação posterior e independente por tecnologia assistiva.

<a id="sql-lab-tips"></a>

### Dicas do SQL Lab

**Botão Run/Stop**: um clique de mouse, toque, caneta ou pressionamento de Enter/Espaço que começa em **Stop** não roda o SQL se a consulta terminar enquanto o botão está pressionado. Solte e pressione **Run** de novo para iniciar outra execução. Escape cancela uma ativação de Espaço mantida pressionada, inclusive a liberação posterior; mover o foco para outro lugar também cancela a ativação pelo teclado. Manter Enter pressionado inicia no máximo uma execução, mesmo que ela termine antes de você soltar a tecla. Soltar o ponteiro fora do botão cancela aquele pressionamento. Um clique independente de tecnologia assistiva ou programático ainda executa a ação exibida no botão. Isso também vale para o botão principal de CTAS/CVAS.

**Parando consultas**: um Stop aceito mostra "Query was stopped." mesmo que o cancelamento no engine falhe. Uma consulta concluída atualiza seu resultado sem toast de falha na parada. Um Stop rejeitado após o commit no destino, enquanto a preparação dos resultados ainda está rodando, mostra o toast "Failed to stop query.". Veja [Parando uma consulta do SQL Lab](#stopping-a-sql-lab-query) para as garantias de transação e as limitações por banco de metadados.

**Navegador de schemas e tabelas**: o navegador de tabelas à esquerda usa uma árvore recolhível — clique em um schema para expandir suas tabelas e em uma tabela para ver as colunas e dados de amostra ali mesmo. Isso torna a navegação em schemas grandes muito mais rápida que a antiga lista plana.

**Localizar no editor**: pressione **Ctrl+F** (ou **Cmd+F** no Mac) para abrir o widget de localizar/substituir do Monaco dentro do editor SQL, sem sair do editor.

**Painéis redimensionáveis**: os divisores entre o editor SQL, o navegador de schemas e o painel de resultados podem ser arrastados. Ajuste-os ao seu fluxo de trabalho e ao tamanho da tela.

**Recolher código**: no editor Ace nativo, use as setas ao lado dos números de linha para recolher ou expandir consultas com parênteses em várias linhas e comentários de bloco. Recolher oculta essas linhas sem alterar o SQL.

**Format SQL ciente do dialeto**: o botão **Format SQL** aplica o dialeto SQL do banco selecionado — Trino, Presto, MySQL, PostgreSQL etc. —, em vez de um formatador genérico. Troque para outro banco na barra de ferramentas e formate de novo para obter a saída específica do dialeto. A sintaxe de templates Jinja (`{{ }}`, `{% %}`) é preservada na formatação e não causa erros.

<a id="time-range-natural-language-expressions"></a>

### Expressões de intervalo de tempo em linguagem natural

O seletor de intervalo de tempo **Custom** aceita expressões em linguagem natural (em inglês), além de datas específicas:

- **Relativas**: `Last 7 days`, `Last month`, `Last quarter`, `Last year`
- **Ancoradas**: `previous calendar week`, `previous calendar month`
- **Expressões "first of"**: `first day of this week`, `first day of this month`, `first day of this quarter`, `first day of this year`, `first week of this year`
- **Deslocamentos**: `30 days ago`, `1 year ago`, `next week`

Essas expressões são avaliadas no momento da consulta, então gráficos salvos sempre exibem dados relativos à data atual.

Os intervalos de tempo incluem o timestamp inicial e excluem o final. Se os dois
extremos resolverem para o mesmo timestamp, o seletor avisa que o intervalo está vazio;
você ainda pode aplicá-lo. Para incluir um dia inteiro, use a meia-noite desse dia como
início e a meia-noite do dia seguinte como fim.

<a id="drill-by-categories-in-mixed-charts"></a>

### Drill by em categorias de gráficos mistos

Em um gráfico Mixed Timeseries com eixo X categórico, **Drill by** mantém a
categoria clicada para a consulta selecionada (A ou B), em datasets e views semânticas.
Se o ponto também pertence a um grupo de séries, os dois filtros se aplicam por padrão; o
seletor de escopo permite escolher a categoria ou a série. Os controles da outra
consulta e o comportamento de cross-filter não mudam.

<a id="drill-by-time-buckets"></a>

### Drill by em buckets de tempo

Em gráficos de séries temporais, **Drill by** a partir de um eixo temporal com granularidade mantém o
bucket de tempo clicado, como um dia, semana, mês, trimestre ou ano, em vez de consultar o
intervalo de tempo inteiro do gráfico. O drill retorna exatamente as linhas que a barra ou o
ponto clicado conta: mantém todas as configurações de tempo do gráfico como estão (intervalos de tempo salvos, do dashboard e
legados, filtros Time Range em qualquer coluna de data, a Time Column, incluindo
um filtro de Time Column do dashboard) e adiciona o bucket como correspondência no eixo com granularidade,
como faz o Drill to detail. O backend compara o bucket pelo qual o gráfico agrupou, com
a mesma granularidade, Time Column, Hours offset do dataset e expressão de eixo em Custom SQL, e
nenhum intervalo de tempo o substitui. Um filtro **Time grain** do dashboard sobrescreve a granularidade
salva do gráfico ao determinar o bucket clicado. O breadcrumb usa o rótulo formatado
do bucket, inclusive quando o eixo temporal é forçado a categórico. Gráficos de linha e
área podem fazer drill em um bucket sem habilitar marcadores, e o Mixed Timeseries
usa o bucket da consulta clicada. Drills aninhados adicionam seus filtros ao bucket. Os
downloads do drill e o **Edit chart** usam os mesmos filtros; no Explore, o filtro de bucket
mostra o início do bucket e mantém a granularidade até que a coluna, o operador, o valor
ou o tipo de expressão seja alterado. Escolher um intervalo de datas remove a granularidade do bucket e filtra as datas brutas.
A aba Custom SQL fica indisponível enquanto um filtro carrega uma granularidade de bucket, já que a
comparação de bucket não tem representação portátil em SQL bruto.
Em eixos Custom SQL, timestamps numéricos de bucket inválidos (não finitos ou fora do
intervalo de datetime suportado) retornam um erro de validação da consulta.

<a id="categorical-time-series-axes"></a>

### Eixos categóricos em séries temporais

Em um gráfico de séries temporais de barras, linhas ou área sem Dimensions, clicar em uma categoria
faz cross-filter pela coluna subjacente do eixo X, mesmo quando essa coluna tem um rótulo
de exibição. Drill by e Drill to detail também mantêm a identidade da coluna. Os rótulos de exibição
nos eixos e tooltips não mudam. Isso vale tanto para datasets SQL quanto para views
semânticas; o Mixed Time-series também mantém a identidade da coluna no Drill to detail.

<a id="semantic-view-dashboard-cross-filtering"></a>

### Cross-filter em dashboards com views semânticas

Em gráficos de dashboard baseados em views semânticas, **Add cross-filter** no menu de contexto
de uma categoria aplica a mesma seleção que clicar nessa categoria. **Remove cross-filter**
no menu de contexto limpa essa seleção.

<a id="sunburst-cross-filtering"></a>

### Cross-filter no Sunburst

Cross-filters do Sunburst usam os valores subjacentes da hierarquia, e não os rótulos
formatados dos segmentos. Em níveis temporais com granularidade, selecionar um segmento filtra o
bucket inteiro. A formatação adaptativa de datas inclui o ano nos rótulos de mês e trimestre
para distinguir buckets de anos diferentes; as outras granularidades mantêm rótulos compactos.
Em intervalos de buckets suportados, a seleção substitui o Time Range do gráfico de destino
e também se aplica aos outros filtros de intervalo temporal dele, mesmo em outra coluna de tempo.
Drill to detail e Drill by correspondem ao bucket selecionado, incluindo o Hours
offset do dataset. Seus filtros de igualdade com granularidade sobrevivem a sobrescritas de Time Range
do gráfico ou do dashboard, inclusive granularidades específicas do engine sem aritmética de buckets no frontend.

Em engines sem deslocamentos temporais em SQL, comparações com granularidade (Drill to detail, cross-filters
`IN` / `NOT IN` com granularidade e outras comparações de bucket) usam os limites de agrupamento
originais, sem deslocamento, do bucket exibido, desfazendo o Hours offset (só de exibição) para cada
valor selecionado. Um nível temporal sem granularidade é comparado com o timestamp
armazenado; então, com um Hours offset, o Drill to detail dele não corresponde ao valor exibido.

<a id="downloading-drill-to-detail-and-drill-by-results"></a>

### Baixando resultados de Drill to detail e Drill by

Os modais **Drill to detail** e **Drill by**, disponíveis no menu de contexto de um gráfico, mostram os dados
linha a linha por trás de um gráfico (ou de um ponto de dados específico, quando um é selecionado). Use o botão **Download** na
barra de ferramentas do modal para exportar o conjunto de resultados subjacente como CSV ou Excel (XLSX) sem sair do modal —
a exportação não se limita à página visível na tabela.

Drill by em um segmento filho do Sunburst mantém os filtros dos ancestrais, inclusive
níveis de hierarquia com valor nulo definidos por expressões Custom SQL. Níveis nulos usam
`IS NULL` em vez de uma comparação de igualdade. Níveis de texto em Custom SQL mantêm
strings vazias e zeros à esquerda no drill, e rótulos de hierarquia vazios mantêm
suas posições no breadcrumb do drill by.

Em gráficos Sunburst, fazer drill em um segmento temporal com granularidade filtra o bucket
inteiro, e não um único timestamp. Drill to detail e Drill by comparam o
valor bruto do bucket com a coluna de tempo com granularidade, incluindo o Hours offset do dataset.
O filtro de bucket permanece no nível da hierarquia em que foi feito o drill, mesmo quando uma Time Column salva ou do dashboard
seleciona outra coluna temporal.
O Sunburst aplica a granularidade de tempo selecionada a todos os níveis físicos da hierarquia marcados
como temporais pela consulta de dataset do Explore. Uma Time Column legada também pode identificar
um nível temporal quando nenhuma consulta está salva; isso não desabilita granularidades em outros
níveis marcados pela consulta. O Sunburst não mantém um controle oculto de Time Column no
Explore. Um gráfico salvo pelo MCP sem essa consulta pode, portanto, aplicar granularidade só à sua Time
Column legada, enquanto abri-lo no Explore pode aplicar granularidade a níveis temporais adicionais.
Sunbursts antigos de views semânticas sem consulta temporal salva mantêm as sobrescritas de Time Grain
do dashboard: a view semântica infere o único nível temporal da hierarquia.

Sobrescritas de intervalo de tempo substituem o filtro de intervalo temporal padrão, e não filtros
independentes de igualdade ou pertinência na mesma Time Column. Quando uma sobrescrita de Time Column
substitui outra coluna temporal, o Sunburst mantém os filtros independentes de igualdade
e pertinência na coluna substituída, porque os níveis da hierarquia
independem da Time Column. Cross-filters do dashboard na coluna substituída
são descartados, porque podem carregar valores de um eixo de tempo trocado.
Outros tipos de gráfico, incluindo Table
e gráficos de séries temporais, descartam filtros na coluna substituída, inclusive predicados de drill
que possam carregar o bucket da nova coluna.

Em gráficos de séries temporais e mistos, **Edit chart** preserva um bucket de tempo do drill mesmo
quando o gráfico foi salvo só com uma Time Column legada. O bucket usa a sobrescrita de Time Column
do dashboard, quando presente. Em um eixo temporal forçado a categórico, um clique sem marcador
em uma série Mixed seleciona o mês exibido mesmo quando as duas consultas têm meses diferentes.

Filtros gerados por drill exibem a granularidade ISO entre colchetes (por exemplo, `[P1M]`).
Editar a coluna, o operador, o valor ou o tipo de expressão do filtro limpa a granularidade do bucket;
duplicatas não alteradas a mantêm.

Filtros de intervalo temporal da API com granularidade comparam os limites com a coluna do eixo X
com granularidade. Com uma sobrescrita de Time Column, o intervalo segue a Time Column
selecionada, em vez de adicionar um segundo intervalo no eixo X original.

**Recursos**

- [Chart Walkthroughs](https://docs.preset.io/docs/chart-walkthroughs) — guias detalhados da maioria dos tipos de gráfico
- [Blog: Why Apache ECharts is the Future of Apache Superset](https://preset.io/blog/2021-4-1-why-echarts/)
- [Blog: ECharts Time-Series Visualizations in Superset](https://preset.io/blog/echarts-time-series-visualizations-in-superset/)
- [Blog: Finding New Insights with Drill By](https://preset.io/blog/drill-by/)
- [Blog: From Drill Down to Drill By](https://preset.io/blog/drill-down-and-drill-by/)
- [Blog: Cross-Filtering in Apache Superset](https://preset.io/blog/cross-filtering-in-Superset-and-Preset/)

<a id="dynamodb-time-filters"></a>

### Filtros de tempo no DynamoDB

Strings de timestamp do DynamoDB usadas em filtros de tempo precisam usar o separador ISO 8601 `T`,
por exemplo `2019-01-02T04:15:00`. O Superset renderiza os limites nesse
formato e preserva frações de segundo. Normalize timestamps separados por espaço
antes de aplicar intervalos de tempo; misturar separadores pode deslocar até resultados de dias inteiros.
Use convenções consistentes de fuso horário e precisão para timestamps armazenados e limites.

<a id="filters-from-other-datasources-on-semantic-view-charts"></a>

### Filtros de outros datasources em gráficos de views semânticas

Em dashboards mistos, filtros Value e Numerical range que têm como alvo datasets comuns,
e cross-filters só de predicado vindos de gráficos de datasets comuns, não são aplicados a
gráficos de views semânticas que exigem identidades de membros versionadas. O indicador de filtros
do gráfico lista esses filtros como incompatíveis, mesmo quando os nomes das colunas
coincidem. Isso vale também para dashboards incorporados. Um filtro Value obrigatório e vazio
em um dataset comum também não é aplicado: ele não deixa um gráfico de view semântica
vazio até que um valor seja escolhido. O indicador ainda o marca como incompatível.

Predicados de outra view semântica também não são aplicados quando a origem configurada
do filtro e todas as origens de seleção carimbadas concordam sobre essa view estrangeira
e sua versão. Eles aparecem como incompatíveis, mesmo que as duas views usem o mesmo
identificador de membro. O mapeamento de membros entre views não é inferido por nomes iguais.

Filtros da mesma view com a versão atual continuam se aplicando. Versões desatualizadas da mesma view,
procedência ausente ou conflitante, sobrescritas de Time column e Dynamic group by
mantêm a validação existente.
Restrinja o escopo desses controles para longe de gráficos incompatíveis. Filtros de dashboard não substituem
a segurança em nível de linha no servidor nem as restrições de acesso de convidados.
