<a id="semantic-member-selection-versions"></a>

# Versões de seleção de membros semânticos

Provedores semânticos podem declarar `selection_identity_version` ao mudar a
codificação de identidade dos seus membros. O adaptador de IDs estáveis de membros do Cube exige
`cube-member-id-v1`. Implante juntos a biblioteca core, o host, o frontend e o adaptador
Cube compatíveis; não faça rollback para código baseado em título depois de salvar gráficos baseados em ID.

Seleções Cube salvas sem essa versão são recusadas, mesmo que um título salvo
coincida com um ID de membro. Nenhum mapeamento histórico de títulos é recuperado. Abra cada
gráfico no Explore, escolha **Start field selection**, selecione novamente métricas,
dimensões, filtros e ordenação e salve. O reset também limpa a formatação dependente de campos;
ele não sobrescreve o gráfico salvo até que Save seja escolhido. Filtros nativos
e customizações de gráfico têm um reset separado no formulário de configuração, que
limpa campos, pré-filtros, ordenação, padrões e dependências.

Filtros de dashboard mantêm sua própria geração salva. Estado antigo de filtros e
overrides externos de membros sem versão não podem emprestar a versão de um gráfico. Recrie
o estado antigo de permalink/filtros do dashboard após a nova seleção. Sobreposições entre views
são recusadas, a menos que a identidade de origem corresponda à view semântica de destino;
títulos de exibição iguais não provam que os membros são os mesmos.

O marcador é um contrato de compatibilidade, não uma credencial de autorização. Clientes de API
precisam reconstruir suas seleções a partir dos IDs de membro atuais antes de enviar
`extras.semantic_selection_version` em cada consulta. Provedores sem versão obrigatória
mantêm o comportamento existente. Nenhuma migração do banco de metadados nem reescrita
automática de gráficos salvos é feita.

Clientes programáticos precisam selecionar explicitamente os IDs de membro atuais. Consultas da API
chart-data enviam `extras.semantic_selection_version`; consultas de datasource por nome
e requisições `get_table` do MCP enviam `semantic_selection_version` no nível superior.
Descubra o valor nos metadados do datasource (ou em cada métrica externa retornada pelo
`list_metrics` do MCP). O servidor nunca adiciona um marcador ausente a partir dos metadados.
Os controles de consulta do Explore ficam indisponíveis até a inicialização explícita dos campos,
para que assuntos de filtros legados não disparem sugestões de valores antes da nova seleção.

Cláusulas SQL customizadas `WHERE` e `HAVING` não são suportadas em views semânticas.
Remova essas cláusulas ou use filtros de dimensões semânticas. Requisições à API chart-data
com essas cláusulas retornam HTTP 400 antes de consultar o provedor.

Sugestões de valores de filtro e os modos **Members** e **All** em ordem alfabética do Matrixify
usam a versão de identidade armazenada com as seleções do gráfico. Depois de
**Start field selection** e da nova seleção explícita, esses controles podem carregar
valores sugeridos. Seleções antigas não podem emprestar a versão de metadados do datasource
recém-buscados, mesmo que um título antigo seja exatamente igual a um ID de membro atual.

Se a procedência estiver ausente ou desatualizada, as sugestões ficam indisponíveis e os valores salvos
são preservados. Digite os valores manualmente no filtro ou no modo **Members** do Matrixify,
ou faça reset e selecione novamente os campos para restaurar as sugestões.

A API de valores de coluna aceita `semantic_selection_version` como parâmetro de query.
Versões ausentes ou desatualizadas em views versionadas retornam um `result` vazio e
`suggestions_status: "unavailable_versioned_view"` antes de ler valores em cache
ou pedir valores ao provedor. Uma versão correspondente habilita a recuperação
e a busca existentes. Tabelas e views sem versão mantêm o comportamento existente.

A versão é registrada uma vez por gráfico, não por filtro. Uma coluna de filtro adicionada
editando diretamente o form data salvo herda a versão do gráfico; assim, as sugestões são
uma ajuda de usabilidade para seleções compatíveis, e não uma garantia sobre a procedência
de cada filtro. O marcador não é uma checagem de autorização; o acesso ao datasource é
verificado separadamente.

<a id="time-comparison"></a>

## Comparação de tempo

A comparação de tempo ainda não é suportada em views semânticas. Remova o deslocamento de tempo
do controle de comparação do gráfico ou do dashboard para rodar a consulta. Isso inclui
deslocamentos relativos, intervalos herdados e datas de início customizadas, mesmo em gráficos
só com agregados. O host recusa essas consultas antes de ler resultados de gráficos em cache,
para não mostrar valores de comparação incorretos. Comparações em datasets SQL e consultas
semânticas sem deslocamento de tempo não são afetadas.

<a id="resampling-and-forecasting-of-dates"></a>

## Reamostragem e previsão de datas

Views semânticas podem reamostrar um eixo DATE, por exemplo para preencher lacunas diárias entre
observações, ou fazer previsão com **Enable forecast** em Predictive Analytics, quando o Prophet está instalado.
Rótulos de séries DATE, resultados brutos e exportações sem reamostragem ou previsão mantêm
a representação apenas de data. Resultados reamostrados e de previsão usam a mesma representação datetime
dos gráficos de séries temporais de datasets comuns: o CSV mostra datas de calendário para
buckets diários, enquanto as células XLSX incluem o componente de hora meia-noite.

Assim como em datasets comuns, um bucket NULL no eixo de tempo não pode ser reamostrado nem previsto;
filtre as datas NULL antes de aplicar qualquer um dos dois. A reamostragem não habilita comparação de tempo
em views semânticas.

<a id="clearing-dashboard-filters"></a>

## Limpando filtros do dashboard

**Clear all** prepara valores vazios para os filtros no escopo; **Apply** confirma a
limpeza. Filtros semânticos limpos continuam utilizáveis sem aviso de nova seleção,
inclusive filtros que não tinham valor selecionado. Os padrões salvos continuam limpos enquanto
o estado limpo for levado na sessão, na chave de estado do filtro ou no permalink; um
carregamento novo do dashboard sem esse estado restaura os padrões. Filtros obrigatórios
ainda precisam de um valor antes que Apply seja habilitado. Clear all também descarta valores desatualizados
dos filtros no escopo e dispensa o aviso de nova seleção. Os predicados
descartados não são aplicados aos gráficos; o estado aplicado anteriormente continua até
Apply. Para usar as seleções legadas de novo, faça reset e selecione-as explicitamente.

<a id="native-filter-columns"></a>

## Colunas de filtros nativos

O seletor de colunas de filtros nativos lista cada nome de membro semântico uma única vez, mesmo quando
o provedor expõe várias variantes de granularidade de tempo desse membro. Isso corresponde à
lista de colunas do Explore: escolher uma coluna de filtro seleciona o membro, não uma variante
de granularidade. Nomes de membros distintos continuam como escolhas separadas.

O menu **Drill by** também lista cada dimensão uma vez, usando seu rótulo de exibição
quando o provedor fornece um. Selecioná-la continua fazendo drill pelo nome do membro.
Os seletores Column, Time column e Pre-filter nas configurações de filtros nativos de views
semânticas mostram esses rótulos. Quando os rótulos se repetem, o ID do membro aparece em uma
linha separada em cada opção e no valor selecionado. O seletor de assunto de Filters do Explore
mostra as mesmas opções qualificadas e o assunto selecionado; a pílula compacta de filtro salvo
continua usando o rótulo não qualificado. Buscar pelo ID do membro
continua encontrando a opção. Os rótulos também aparecem nas listas de colunas de controles de exibição
e nos rótulos de resultados do Drill by.

<a id="choosing-a-datasource-for-a-new-chart"></a>

## Escolhendo um datasource para um novo gráfico

O seletor de datasource na criação de gráficos, inclusive quando aberto a partir de um dashboard,
identifica cada view semântica pelo nome e por um marcador **Semantic View**. Esses
rótulos também ficam disponíveis para leitores de tela; IDs internos de datasource não são os
nomes das opções.

<a id="dynamic-group-by-display-controls"></a>

## Controles de exibição de group by dinâmico

Controles de exibição de group by dinâmico estão disponíveis para datasets comuns, não para
views semânticas. Em um dashboard só com views semânticas, o controle não aparece
no menu de adicionar. Em um dashboard misto, o seletor de datasource lista apenas datasets
comuns. Controles salvos anteriormente apontando para views semânticas continuam na
configuração do dashboard, mas ficam ocultos para quem visualiza e não alteram as requisições
dos gráficos. No editor, esse controle mostra um aviso e só pode ser removido.

<a id="null-filter-values"></a>

## Valores NULL em filtros

Em views semânticas, um valor NULL selecionado significa valor ausente, e não o resultado
de comparação desconhecido do SQL. Igualdade a NULL e `IN (NULL)` usam `IS NULL`;
desigualdade a NULL e `NOT IN (NULL)` usam `IS NOT NULL`.

Uma seleção mista como `IN ('a', NULL)` significa `IN ('a') OR IS NULL`. Sua forma negativa,
`NOT IN ('a', NULL)`, significa `NOT IN ('a') AND IS NOT NULL`; exclui tanto
`'a'` quanto valores ausentes. Uma seleção IN vazia não corresponde a nenhuma linha, e uma seleção
NOT IN vazia corresponde a todas as linhas, inclusive valores ausentes, como no SQL. Um total
sem agrupamento ainda retorna uma linha, por exemplo uma contagem 0.

Filtros de exclusão (`NOT IN`), diferente (`!=`), `NOT LIKE` e `NOT ILIKE` de gráficos e dashboards
mantêm as linhas com valores ausentes, igual aos datasets comuns. Por exemplo,
`NOT IN ('a')` vira `NOT IN ('a') OR IS NULL`. Selecione NULL explicitamente para
excluir também essas linhas; `!= NULL` continua sendo `IS NOT NULL`.
Essa normalização de filtros do usuário não muda predicados escritos via SDK nem a
semântica de SQL literal. Um provedor que não suporta um operador continua
recusando-o como antes.
Resultados de gráficos em cache de views semânticas e de gráficos de datasets comuns com camadas de anotação são reconstruídos uma vez após a implantação.

Os tipos de valor de filtro do host aceitam valores ausentes (`None`) dentro de seleções em lista
e tuplas de tamanho variável, para que seleções múltiplas preservem membros NULL.

Todo provedor semântico precisa suportar seleções positivas mistas e exclusões que preservam NULL
por meio de predicados OR agrupados. Seleções só com NULL e negativas mistas usam predicados folha
comuns. Os adaptadores de provedores precisam ser atualizados antes do host/SDK, ou junto com eles,
para que seleções mistas preservem as linhas com valores ausentes.

Para autores de adaptadores, veja o [contrato de filtros semânticos](../../extensions/extension-points/semantic-layers.md#filter-expressions).

<a id="numerical-range-filters"></a>

## Filtros de intervalo numérico

Em views semânticas, filtros de intervalo numérico usam os campos **Minimum value** e
**Maximum value** em vez de um slider. Nenhuma consulta é enviada para descobrir
limites. Deixe qualquer um dos campos vazio para uma ponta sem limite; deixe os dois vazios para
remover a restrição, a menos que **Filter value is required** esteja habilitado.
O mínimo não pode exceder o máximo. Valores negativos e decimais são
suportados, e os modos existentes de mínimo, máximo e valor único exato continuam
disponíveis. Filtros de datasets SQL mantêm os limites descobertos e as opções de slider.
