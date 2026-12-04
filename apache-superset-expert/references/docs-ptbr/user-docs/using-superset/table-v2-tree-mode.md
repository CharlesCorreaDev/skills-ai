<a id="table-v2-tree-mode"></a>

## Table V2: modo Tree (árvore)

> **Nota:** o modo Tree está em desenvolvimento e fica atrás da feature flag `TABLE_V2_TREE_MODE_ENABLED`.
> Seu comportamento pode mudar entre versões.

O modo de consulta Tree da Table V2 mostra uma hierarquia a partir de um dataset. Expanda uma linha para ver
seus campos de detalhe e uma tabela com seus filhos. Cada filho pode ser expandido por sua vez;
o último nível pode abrir para mostrar seus campos de detalhe sem outra tabela.

<a id="enable-tree-mode"></a>

### Habilitar o modo Tree

Um operador precisa habilitar as duas flags no `superset_config.py`:

```python
FEATURE_FLAGS = {
    "AG_GRID_TABLE_ENABLED": True,
    "TABLE_V2_TREE_MODE_ENABLED": True,
}
```

Mescle essas entradas às feature flags já existentes da sua implantação. As duas flags
vêm desligadas por padrão. Depois de reiniciar o Superset, escolha **Table V2** e defina
**Query mode** como **Tree**. Aggregate e Raw records mantêm o comportamento existente.

<a id="prepare-one-dataset"></a>

### Prepare um dataset

Todos os níveis usam colunas do mesmo dataset. O gráfico não faz join de
datasets separados. Uma linha do dataset traz os campos do filho e repete os campos dos
seus ancestrais. Por exemplo:

| session_id | session_started_at | channel | step_id | step_started_at | step_name | duration |
| --- | --- | --- | --- | --- | --- | --- |
| S1 | 2026-01-01 09:00:00 | Web | A1 | 2026-01-01 09:00:10 | Start | 10 |
| S1 | 2026-01-01 09:00:00 | Web | A2 | 2026-01-01 09:00:20 | Finish | 20 |
| S2 | 2026-01-01 10:00:00 | App | B1 | 2026-01-01 10:00:10 | Start | 15 |

Use IDs estáveis em todos os níveis. Cada filho tem uma coluna de vínculo contendo o
ID do pai. Em níveis mais profundos, o caminho completo de ancestrais identifica uma linha:
um ID repetido sob ancestrais diferentes tem estado de expansão separado.
Para um ID temporal armazenado em formato customizado, como um ano armazenado como
inteiro, configure o formato de data Python da coluna do dataset para corresponder ao
valor armazenado.

As colunas do pai precisam ser idênticas em todas as linhas do dataset daquele pai,
incluindo a coluna de tempo do nível 1. A consulta do pai agrupa pelas colunas configuradas;
valores repetidos inconsistentes podem gerar várias linhas visíveis com
o mesmo ID. IDs de pai duplicados compartilham seus filhos. Um ID de pai nulo ou vazio
não pode ser expandido.

IDs de filhos não podem ser nulos; IDs nulos são excluídos das consultas de filhos.
As colunas do nível filho precisam ser iguais em todas as linhas do dataset para um mesmo ID de filho;
caso contrário, a contagem e o Load more podem divergir. Isso inclui os campos exibidos e
de detalhe: os totais contam IDs de filhos distintos, enquanto as consultas agrupam pelos
campos projetados. Filhos sem ancestral visível correspondente não são exibidos.

<a id="configure-levels-in-explore"></a>

### Configure os níveis no Explore

Escolha **Table V2**, defina **Query mode** como **Tree** e abra **Levels**. Para o exemplo:

| Configuração | Nível 1 | Nível 2 |
| --- | --- | --- |
| Name / plural | Session / Sessions | Step / Steps |
| ID column | session_id | step_id |
| Linked to Session by | — | session_id |
| Time column | session_started_at | step_started_at |
| Columns | channel | step_name, duration |
| Detail fields | session_started_at | step_started_at |
| Default sort | session_id ascending | step_id ascending |

Defina um nome no singular e, opcionalmente, no plural para cada nível.
Sem nome no plural, o singular é reutilizado. As regiões de detalhe usam o
nome do nível seguido de "details".

Passe o mouse ou foque o ícone de informação de um campo para ver uma breve explicação da configuração.

Use **Add level** para mais níveis. Cada nível filho precisa do próprio ID e da coluna de vínculo
com o pai. O vínculo com o pai deve ser diferente da coluna de ID do próprio filho.
Escolha Columns para a tabela e Detail fields para o bloco chave-valor
expandido. Defina a ordenação padrão de cada nível. Um nível com campos de detalhe
pode ser expandido mesmo sem filhos.

O nível 1 exige uma coluna de tempo. Uma coluna de tempo no filho é obrigatória quando
**Apply date filter to children** está habilitado, e também precisa aparecer nas
Columns ou Detail fields desse nível. Configure o lote inicial de filhos com a
opção de exibidos por pai; o padrão é 100.
Valores digitados abaixo de 1 viram 1, acima de 1000 viram 1000, e um campo
esvaziado volta ao padrão de 100 quando você sai dele.

Em **Query**, defina filtros, o limite de linhas pai e o tamanho da página. O menu **Page Size**
lista 10, 20, 50, 100 e 200 pais por página, em ordem crescente. O
padrão é 50. O limite de linhas pai restringe os pais disponíveis, independentemente dos
limites de filhos e de exportação.
O limite padrão de linhas pai é 10000 e usa o controle de limite de linhas da Table V2.
O tamanho da página é uma configuração exclusiva do Tree, independente de Aggregate e Raw records.
O Tree usa o teto `SQL_MAX_ROW` da instância, independentemente das configurações de
paginação no servidor mantidas. O Tree usa seu próprio tamanho de página e cai para 50 quando o valor
está ausente ou é inválido. Aggregate e Raw records mantêm o tamanho de página do servidor.

<a id="filters-and-date-ranges"></a>

### Filtros e intervalos de datas

Filtros de dashboard que não são de data e os filtros não temporais do próprio gráfico selecionam os
pais de nível superior. Os filhos na tela são buscados para esses caminhos de pais,
respeitando o acesso ao dataset, a segurança em nível de linha e as regras de data. Filtros não temporais
não são reaplicados às linhas filhas na tela.

O intervalo de tempo do gráfico (o primeiro intervalo de tempo nos seus filtros) e os filtros
de tempo do dashboard se aplicam à coluna de tempo do nível 1, qualquer que seja a coluna que nomeiem,
inclusive nas consultas de filhos e de Load more. Isso preserva o intervalo dos pais
selecionados. Um filtro de tempo do dashboard substitui o intervalo de tempo do próprio gráfico.
Quando o filtro do dashboard é limpo ou definido como **No filter**, o gráfico mantém
o próprio intervalo de tempo, como os outros gráficos. Um intervalo **No filter** explícito
no gráfico remove seu limite de data. Qualquer intervalo de tempo adicional que um autor adicione em outra coluna mantém essa coluna e
se aplica igualmente a pais, filhos e exportações.
**Apply date filter to children**, desligado por padrão, aplica adicionalmente o
intervalo do nível 1 à coluna de tempo do nível filho; intervalos em outras colunas não
são levados às colunas de tempo dos filhos. Regras de data habilitadas em ancestrais também são levadas para
níveis mais profundos.

Um filho correspondente nunca restaura um pai excluído. Um pai visível sem
filhos que atendam à regra de data dos filhos continua visível e mostra
"No Steps in the selected range" quando o nome no plural configurado é Steps.
Colunas de contagem de filhos fornecidas pelo dataset não são recalculadas automaticamente para esse
intervalo.

<a id="expand-sort-and-load-more"></a>

### Expandir, ordenar e carregar mais

Abrir a primeira linha carrega o primeiro lote de filhos de **todos os pais daquela
página**, não só da linha aberta. Aberturas seguintes usam os filhos já carregados.
**Load more** busca o próximo lote daquele pai; o status mostra quantos
filhos foram carregados e o total. Uma folha com campos de detalhe não precisa de consulta
de filhos para abrir seus detalhes.

**Expand all** atua na página atual. Quando vários níveis podem ser abertos,
o menu da seta oferece **Expand to Sessions**, **Expand to Steps** e a
ação equivalente para cada nível configurado. O botão principal muda para
**Collapse all**. Não há controle de busca.
O botão principal reflete imediatamente a última ação de expandir ou recolher.
Selecionar no menu o nível mais profundo que pode ser aberto mostra **Collapse all**;
uma seleção parcial mantém **Expand all** enquanto níveis mais profundos continuam fechados.
Recolher enquanto os filhos carregam mantém as linhas fechadas quando as respostas chegam.
Se um refresh acrescentar à página um pai recolhido, o botão volta a mostrar **Expand all**.

Clique no cabeçalho de uma coluna ou pressione Enter em um cabeçalho focado para ordenar aquele nível.
A coluna padrão configurada alterna entre a direção oposta e a
direção configurada. As outras colunas alternam entre crescente, decrescente
e o retorno à ordenação padrão. Se o nível não tiver padrão configurado, todas as
colunas usam o ciclo de três passos, e limpar a ordenação restaura a ordem crescente
por ID. A ordenação dos filhos é compartilhada por todas as tabelas filhas daquele nível na página,
buscando de novo seus primeiros lotes. Mudanças de página ou ordenação dos pais recolhem as linhas.
O auto-refresh mantém as linhas abertas e recarrega seus filhos; o Force refresh manual
as recolhe. Mudar filtros do gráfico ou do dashboard, inclusive o intervalo de tempo,
volta para a primeira página de pais. Um refresh manual com a mesma consulta mantém
a página atual.

Os lotes de filhos têm um teto de consulta de 100.000 linhas, que um limite de consulta menor definido
pelo operador pode restringir ainda mais. Um lote pode ser cortado antes de chegarem os filhos de todos os pais,
especialmente com pais grandes ou expansão profunda. As linhas afetadas mostram
"Couldn't load Steps —" e um botão **Retry** separado. O Retry recarrega só aquele
pai, mantendo a consulta de contagem. Uma falha de Load more também oferece Retry
para aquele próximo lote. As requisições de filhos rodam de forma síncrona mesmo quando as
consultas assíncronas globais estão habilitadas, então os timeouts de consulta da implantação se aplicam.

<a id="exports-and-reports"></a>

### Exportações e relatórios

**Export to .CSV** e **Export to Excel** incluem todos os filhos correspondentes dos
pais em todas as páginas do gráfico, independentemente de quais linhas estão expandidas
ou carregadas na tela.
A saída é plana: uma linha por filho do nível mais profundo, com IDs dos ancestrais,
colunas e campos de detalhe repetidos. Com dois níveis, cada Step ganha uma linha
carregando os campos da sua Session. Linhas idênticas do dataset para um filho geram uma
linha de exportação, como na tela.

Filtros não temporais escolhem os pais. Os filhos seguem os mesmos filtros de data
da tela. A exportação usa a ordenação de pais do usuário e a ordenação padrão configurada
de cada nível filho, e não a ordenação de cabeçalho dos filhos clicada na tela.

Com filtros não temporais, a seleção de pais é limitada pelo limite de linhas do gráfico ou
pelo `SQL_MAX_ROW` do operador, o que for menor. Um engine pode rejeitar uma lista grande
de IDs de pais ou uma instrução SQL grande. Reduza o limite de linhas do gráfico se isso acontecer.
Sem filtros não temporais, uma exportação pode incluir pais além do limite de linhas
do gráfico.

O teto de linhas de exportação é a configuração `SQL_MAX_ROW` do operador (100.000 por padrão).
Como em outras exportações de gráficos do Superset, exportações CSV/Excel e relatórios CSV
agendados param silenciosamente nesse limite. O operador pode aumentar o `SQL_MAX_ROW` para
permitir exportações maiores.

Pais com ID NULL ou vazio não podem ser expandidos na tela. Exportações CSV e Excel
os incluem como linhas pai sem filhos. Exportações normais também
incluem uma linha para cada pai com zero filhos no intervalo de datas de filhos
selecionado. Um CSV em streaming pode omitir pais sem filhos no intervalo.
A seleção do streaming depende do limiar configurado e do limite de linhas pai
ou da estimativa de linhas esperadas, e não de uma contagem de todos os filhos da exportação.

Relatórios CSV agendados usam o mesmo caminho e teto de exportação. Um relatório em texto mostra
só a primeira página de pais, sem filhos. Com todas as linhas recolhidas,
downloads de imagem pelo menu do gráfico contêm a grade de pais sem a barra de ferramentas
e o paginador do Tree.
Relatórios agendados de screenshot começam com as linhas recolhidas, porque o estado de expansão
não é salvo.

<a id="limits"></a>

### Limitações

- Um download de imagem com linhas abertas, ou uma imagem de dashboard, pode mostrar os
  controles de paginação ocultos das grades e um paginador fora do lugar. Uma correção separada
  de exportação de imagens no Superset resolve isso.
- Uma coluna de ID ou de vínculo temporal armazenada como número ou string com formato de data só corresponde aos filhos quando o dataset não tem deslocamento de hora nem de fuso horário.
- IDs temporais armazenados como strings com microssegundos diferentes de zero em um campo `%f` não são suportados.
- **Export Current View** não é oferecido no modo Tree. **Export to full .CSV/Excel**
  é oferecido quando `ALLOW_FULL_CSV_EXPORT` está habilitado e inclui os filhos sob o mesmo teto de exportação.
- O clique direito abre o menu do navegador; **Drill to detail** fica no menu do gráfico.
- Alternar entre o Tree e os outros modos mantém as configurações de ambos. Um gráfico
  salvo guarda as configurações do outro modo como valores não usados.
- O tamanho da página volta para 10 quando a paginação no servidor é desligada e o controle de tamanho de página fica oculto.
- O painel Results mostra só a página de pais, sem uma aba separada de consulta de contagem.
- CSV/Excel trazem todos os filhos de cada pai, até o teto de linhas de exportação; a tela mostra os N primeiros por pai, com **Load more** para mostrar os N seguintes.
- Uma consulta de filhos para vários pais lê os filhos de todos os pais do lote antes de cortar os resultados para o número configurado por pai.
- Se o `SQL_MAX_ROW` do operador for menor que o número de linhas de contagem em um lote de filhos, alguns pais podem não mostrar filhos onde, de outra forma, apareceria **Couldn't load** com um botão **Retry**.
- Limpar um filtro de tempo do dashboard ou escolher **No filter** mantém o intervalo de
  tempo do próprio gráfico.
- Os filhos na tela e nas exportações são limitados pelo caminho do pai, pelo acesso ao
  dataset e pela segurança em nível de linha, pelo intervalo de datas do nível 1 e pelo filtro
  de data opcional dos filhos. Em um dataset virtual, o Jinja (`filter_values`, `get_filters`) enxerga
  filtros não temporais nas consultas de pais na tela e nas exportações. As consultas de filhos
  recebem os IDs dos pais selecionados e os filtros de data.
- As células mostram valores brutos: não há formatos de número (D3 ou moeda),
  formatação condicional, configurações de coluna nem renderização HTML. A aba Customize
  fica vazia no modo Tree.
- Matrixify, Drill by e comparação de tempo não são suportados.
- **View query** mostra só as consultas dos pais, não o SQL dos filhos.
- As consultas de filhos continuam síncronas quando as consultas assíncronas globais estão habilitadas.
- O workbook **Export to Excel** do dashboard grava a primeira página de pais,
  sem filhos, e uma planilha separada com a contagem de pais.
- Um gráfico Tree trocado para o gráfico Table legado mantém o modo de consulta Tree e roda como Aggregate.
- Editar um gráfico Tree pela ferramenta MCP `update_chart` informa sucesso sem mudar o que o gráfico mostra.
- A ferramenta MCP `get_chart_data` retorna só a página de pais para gráficos Tree.
- Um resultado vazio mostra a mensagem "No Rows To Show" da própria grade, e Expand all continua habilitado.
- O modo Tree usa seu próprio paginador, com aparência diferente do paginador de Aggregate e Raw records.
- Um novo nível ordena pela coluna de ID até que outra ordenação padrão seja escolhida.
- Um relatório PNG agendado pode falhar com um screenshot em branco quando só um a três pais correspondem.

<a id="when-tree-mode-is-turned-off"></a>

### Quando o modo Tree está desligado

Um gráfico salvo no modo Tree mostra **Tree mode is turned off**, inclusive quando
nenhum pai corresponde aos filtros. Suas configurações de Levels continuam disponíveis no Explore,
e um autor pode mudar para Aggregate ou Raw records. A API de dados, as exportações CSV/Excel
e os relatórios CSV continuam funcionando, porque a flag controla a renderização no frontend.
Relatórios de imagem e PDF mostram a mensagem de flag desligada. A própria Table V2 ainda exige
`AG_GRID_TABLE_ENABLED`; desabilitar essa flag remove o registro do gráfico.

<a id="keyboard-and-accessibility"></a>

### Teclado e acessibilidade

Use Tab e Shift+Tab para percorrer controles, cabeçalhos, linhas, tabelas filhas
expandidas, Retry e Load more. As setas navegam pelas células da grade. Enter ou Espaço
na célula ou botão de expansão de uma linha alterna a área aberta; o botão anuncia
Expand/Collapse e seu estado de expansão. Os controles de cabeçalho suportam ordenação
pelo teclado. As grades são grades aninhadas com grupos de filhos nomeados, e não uma
única treegrid.

O seletor de tamanho de página e o paginador são acessíveis por teclado; Enter ativa os controles
de página. Carregamento, conclusão e erros disparados pelo usuário são anunciados por
texto de status ao vivo. Depois de um Retry bem-sucedido, o foco vai para o botão de expansão
da linha. O Load more mantém o foco no botão enquanto houver mais filhos
disponíveis. Depois do último lote, o foco vai para a primeira linha nova, e o gráfico
e a página mantêm suas posições de rolagem.
Se o último lote não acrescentar linhas, o foco vai para a última linha filha existente,
e, se você moveu o foco para outro lugar durante o carregamento, ele permanece lá.
