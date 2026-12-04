<a id="partition-filter-mapping"></a>

# Mapeamento de filtros de partição

Tabelas em engines da família Hadoop costumam ser particionadas por uma coluna *técnica* — um inteiro
epoch, uma chave de região em minúsculas — pela qual nenhum analista filtraria. A menos que a consulta
traga um predicado nessa coluna, o engine varre todas as partições.

O mapeamento de filtros de partição transforma isso em uma configuração do dataset, em vez de uma tarefa gráfico a gráfico. O
dono do dataset indica a coluna de partição, a coluna de negócio cujos filtros devem ser
espelhados nela e uma transformação de valor. O Superset então acrescenta um predicado equivalente na
coluna de partição a toda consulta. Os autores de gráficos não mudam nada; as consultas passam a podar partições.

> **Cuidado — experimental:** este recurso fica atrás da feature flag `PARTITION_FILTER_MAPPING` e vem desligado por padrão.

<a id="enabling-it"></a>

## Habilitando

```python
FEATURE_FLAGS = {
    "PARTITION_FILTER_MAPPING": True,
}
```

Configure-a como um **booleano estático**. Um callable colocado em `FEATURE_FLAGS` *não* é
avaliado: o `FeatureFlagManager` guarda os valores configurados sem alteração, então
`"PARTITION_FILTER_MAPPING": lambda: False` resolve para um objeto função verdadeiro e **liga**
o recurso. A resolução por requisição vem só de `GET_FEATURE_FLAGS_FUNC` e
`IS_FEATURE_ENABLED_FUNC`, e, para esta flag, ambos precisam dar a mesma resposta para todos os
usuários: uma flag que resolve diferente por usuário ou tenant permitiria que um usuário com o recurso
desligado lesse um resultado de gráfico em cache produzido com SQL podado por um usuário com o recurso ligado.

<a id="supported-engines"></a>

### Engines suportados

A flag é necessária, mas não suficiente: o engine do banco do dataset também precisa suportar
o mapeamento de filtros de partição. **Hive** e **Impala** suportam, assim como os engines cujas specs
herdam deles:

- **Apache Spark SQL** (`spark://`), via Hive
- **Databricks Interactive Cluster** (`databricks+pyhive://`), via Hive
- **Ascend** (`ascend://`), via Impala

As tabelas deles são organizadas em diretórios de partição, então um predicado na coluna de partição
é o que permite ao engine pular trabalho. Nos outros, o conceito não existe ou o engine
poda sozinho, e um mapeamento não mapearia nada.

Em qualquer outro engine — Trino, Presto, PostgreSQL, MySQL, Snowflake, BigQuery e os demais —
o mapeamento de filtros de partição fica inerte, mesmo com a flag ligada. Isso inclui os outros conectores
Databricks: **Databricks** (o conector Python Databricks SQL), **Databricks (legacy)**
(`databricks+connector://`) e **Databricks SQL Endpoint** (`databricks+pyodbc://`). Só
o conector Databricks Interactive Cluster, baseado em Hive, o suporta. Nesses engines:

- O editor de datasets não mostra as configurações de mapeamento de partição.
- Nenhum filtro é espelhado. As consultas rodam exatamente como rodariam sem mapeamento.
- O Explore não mostra o indicador de poda de partições.

Isso inclui um mapeamento guardado em um dataset desse tipo antes de o suporte do engine passar a ser
exigido, trazido por uma importação ou deixado para trás quando o dataset foi apontado para outro
banco. Esse mapeamento continua no banco de metadados, mas é ignorado. O Superset registra um
aviso na primeira vez que cada worker o resolve (`Ignoring partition filter mapping on
dataset ...`), nomeando o dataset, a coluna de partição e o engine. Aponte o dataset
de volta para um banco com engine suportado e o mapeamento volta a valer.

Uma engine spec adere definindo `supports_partition_filter_mapping = True`.

<a id="configuring-a-mapping"></a>

## Configurando um mapeamento

Na aba **Columns** do editor de datasets, em *Default Column Settings*, escolha uma
**Partition column**. Por padrão, o mapeamento segue a coluna de data/hora padrão do dataset;
então reapontar essa coluna move o mapeamento junto. Defina um override explícito se quiser
fixá-lo em outra coluna.

Expanda a linha da coluna mapeada em *Column Settings* e defina a **transformação de valor**: uma
expressão SQL com o placeholder `:value`, que representa o valor do filtro sendo
espelhado. A caixa **Transform preserves ordering** fica logo abaixo dela.

Nenhum padrão do engine consegue inferir como o seu pipeline agrupa uma chave de partição numérica.
Informe a expressão que de fato a preenche, incluindo unidades e fuso horário.

| Coluna mapeada | Chave de partição armazenada | Transformação |
|---|---|---|
| Segundos epoch (`BIGINT`, formato de data/hora `epoch_s`) | Segundos epoch do início da hora | `CAST(floor(:value / 3600) * 3600 AS BIGINT)` |
| Segundos epoch (`BIGINT`, formato de data/hora `epoch_s`) | Segundos epoch do início do dia em UTC | `CAST(floor(:value / 86400) * 86400 AS BIGINT)` |
| `TIMESTAMP` em UTC, com conversão epoch em UTC na sessão do banco | Segundos epoch do início da hora | `CAST(floor(unix_timestamp(:value) / 3600) * 3600 AS BIGINT)` |
| `TIMESTAMP` em UTC, com conversão epoch em UTC na sessão do banco | Segundos epoch do início do dia em UTC | `CAST(floor(unix_timestamp(:value) / 86400) * 86400 AS BIGINT)` |
| `country` (`VARCHAR`) | `region_key` em minúsculas | `lower(:value)` |

Os exemplos com timestamp usam sintaxe Hive/Impala. Confirme as configurações de conversão tanto na
sessão da consulta quanto na de avaliação da transformação; `unix_timestamp` pode depender do fuso da sessão.
Os exemplos com epoch numérico evitam essa conversão. Use o piso matemático, inclusive para
epochs negativos. Entradas em milissegundos precisam ser convertidas para segundos antes dessas expressões;
chaves de dia do calendário local não são intercambiáveis com buckets fixos de 86.400 segundos em UTC.
Uma sessão em fuso diferente de UTC desloca esses limites: em IST (UTC+05:30), a receita horária com
timestamp cai na chave de hora errada, cinco ou seis horas antes, e os filtros espelhados
deixam de achar as linhas correspondentes. A receita diária coloca as linhas da madrugada no dia anterior.
(No Brasil, UTC−3, o efeito é o mesmo no sentido contrário.)
Defina a sessão de avaliação em UTC ou use as
receitas com epoch numérico.

O `unix_timestamp(:value)` puro não é sugerido nem espelhado em mapeamentos de temporal para numérico
no Hive/Impala e nas subclasses de suas engine specs. Ele produz um instante,
e não um limite de hora/dia, e pode excluir silenciosamente linhas correspondentes. Expressões existentes
continuam editáveis; substitua-as pela expressão de partição real do pipeline.
Nos mesmos engines, uma transformação de uma coluna de timestamp ou texto para uma chave numérica é
também avaliada em dois instantes, com 2.843 segundos de diferença, dentro de uma hora. Uma coluna de texto é consultada
em cada layout comum (`2001-01-01 10:00:00`, `2001-01-01T10:00:00`,
`2001-01-01T10:00:00Z` e no próprio formato de data/hora, se definido), esteja ou não marcada
como data/hora. Um formato de data/hora cuja saída contenha aspas ou barra invertida que o engine
leria de outra forma é pulado, em vez de enviado. Se alguma das respostas tiver exatamente essa diferença em segundos, milissegundos,
microssegundos ou nanossegundos, a transformação retorna instantes brutos, qualquer que seja a grafia:
`CAST(unix_timestamp(:value) AS BIGINT)`, `unix_timestamp(:value) + 0`,
`floor(unix_timestamp(:value))` e `utc_to_unix_micros(:value)` são todos recusados. Uma chave
que realmente guarda instantes epoch brutos também é recusada; as consultas então varrem todas as partições,
mas retornam as linhas corretas. Essa verificação não detecta um tamanho de bucket ou fuso errado, então
confira toda transformação com **Validate against data**.

Os limites de intervalo de tempo do dataset já passam pelo ajuste de fuso/deslocamento de horas do Superset
antes do espelhamento. Não converta esses limites do fuso do dataset uma segunda vez.
O predicado de partição acrescentado continua visível em **View query**.

A transformação pertence à coluna para a qual foi escrita, então mover o mapeamento a limpa.
Isso acontece quando você muda a coluna de data/hora padrão, move o mapeamento para outra
coluna ou limpa a coluna de partição. O editor pede confirmação antes. **Cancel**
deixa tudo como estava. Selecionar a coluna antiga de novo não restaura a transformação.

O editor só diz que os filtros serão espelhados depois que o engine confirmar a transformação.
Essa confirmação vem de uma prévia ou da última verificação armazenada. Até lá, ele diz que a
poda não foi confirmada. Um novo filtro de dashboard em um dataset mapeado só começa com o
intervalo *Last week* depois dessa mesma confirmação.
A confirmação significa que a transformação produziu um filtro nessa coluna de partição, e não que
ela corresponde aos seus dados; para isso, use **Validate against data**.

Cada confirmação pertence a um dataset, coluna mapeada e coluna de partição; então uma transformação
que funciona em uma coluna não diz nada sobre o mesmo texto em outra. O ícone de partição do Explore
segue a mesma confirmação: até que um gráfico ou prévia nesse mapeamento tenha levado um
espelhamento, ele fica oculto, e uma confirmação registrada com a página aberta aparece depois de
recarregar. Ele informa o mapeamento, então um filtro cujo valor a consulta se recusa a espelhar ainda pode
mostrá-lo; **View query** continua sendo a referência.

<a id="validate-against-stored-data"></a>

### Validar contra os dados armazenados

A prévia automática informa **Expression evaluated — data not checked**. Isso significa que
o Superset conseguiu avaliar a expressão e montar um predicado, e não que ela corresponde aos seus dados.

Em um dataset físico com chave epoch numérica, informe de uma a três **chaves de partição existentes**
(números inteiros dentro do intervalo de 64 bits) e escolha **Validate against data**. A
seção não aparece para uma chave de partição de texto, e um botão desabilitado diz o que falta. O Superset lê no máximo 50 linhas de cada
partição selecionada e compara cada valor de negócio transformado com a chave armazenada
na mesma linha. Ele aplica suas permissões de acesso a dados e a segurança em nível de linha. Ele não
roda uma consulta de contagem total nem infere partições de amostra a partir da expressão candidata.

- **Matched sampled rows** informa as linhas verificadas e as partições cobertas. É uma
  evidência sobre essa amostra, e não prova para todas as linhas, cargas retroativas ou ingestões futuras.
- **Partition mismatch found** mostra o valor de negócio, a chave armazenada e a saída da transformação.
  Uma saída encontrada em outra partição ainda falha na comparação da mesma linha.
- **Validation inconclusive** nomeia cada chave selecionada que não teve linhas verificáveis ou cuja
  avaliação/consulta falhou. Valores de negócio NULL não estabelecem correspondência.
- **Filters will not be mirrored** significa que o próprio mapeamento recusa a transformação, por
  exemplo uma que responde instantes epoch brutos. Nenhuma linha é amostrada: linhas exatamente no limite
  da hora corresponderiam e mostrariam como válida uma transformação que o espelhamento recusa.

Escolha partições com timestamps de negócio fora dos limites, como 10:47:23, e repita
em datas relevantes e em transições de fuso horário. A leitura fica restrita às chaves selecionadas;
um limite de linhas não garante uma varredura barata dentro de uma partição grande. Os limites de consulta
existentes do warehouse continuam valendo. Mudar a candidata limpa a validação exibida.
A validação não grava um veredito global, não muda o comportamento dos gráficos nem anula a recusa
de segurança do epoch puro. Antes de habilitar um mapeamento em produção, compare IDs e contagens de linhas dos gráficos com
e sem os predicados de partição, incluindo igualdade, IN e intervalos de bucket parcial.

<a id="transform-preserves-ordering"></a>

### A transformação preserva a ordem

Filtros de intervalo — incluindo o intervalo de tempo do Explore, o caso mais importante — só são
espelhados quando você marca **Transform preserves ordering**.

A monotonicidade é uma propriedade da *transformação*, e não do tipo de dado da coluna.
`CAST(floor(unix_timestamp(:value) / 3600) * 3600 AS BIGINT)` preserva a ordem. `hour(:value)`,
`date_format(:value, 'dd')` e `dayofweek(:value)` são transformações de partição perfeitamente razoáveis
em uma coluna `TIMESTAMP`, e nenhuma delas preserva: `hour('2026-01-01 23:00')`
é maior que `hour('2026-01-02 01:00')`, mesmo o primeiro instante sendo anterior. Espelhar
um intervalo por uma delas retornaria silenciosamente números errados, então o Superset pede que você
declare isso, em vez de adivinhar.

Uma transformação de *bucketing* preserva a ordem e é o caso comum, não
uma exceção: `to_char(:value, 'YYYYMMDD')`, `date(:value)` e
`CAST(floor(unix_timestamp(:value) / 86400) * 86400 AS BIGINT)` mapeiam um dia inteiro para uma
chave de partição, que é exatamente o que uma tabela particionada por dia quer. Marque a
caixa para elas.

Uma ressalva se a coluna de partição for **temporal** e a transformação responder com *texto*: um
espelho como `part_date = '20260115'` compara uma coluna de data com uma string, o que é uma
coerção implícita que o banco precisa de fato ter. **PostgreSQL e Redshift** têm, tanto na grafia
ISO quanto na sem separadores, então uma chave de dia em texto é espelhada neles. O Trino não tem
nenhuma comparação de varchar com data, o BigQuery só converte um *literal* canônico `YYYY-MM-DD`,
e o Snowflake lê uma string só de dígitos como segundos epoch — nesses, o predicado faria
a consulta inteira falhar, em vez de só perder a poda; então o Superset o recusa e a prévia
diz por quê. Qualquer outro engine também recusa, até ser confirmado e declarado.

Se a coluna de partição é temporal e a transformação retorna texto, a solução robusta é
fazer o tipo de retorno da transformação coincidir com a coluna: `date(:value)` ou
`cast(... as date)`, em vez de `to_char(...)`. Uma coluna de partição *numérica* — o
formato epoch, como `CAST(floor(unix_timestamp(:value) / 3600) * 3600 AS BIGINT)` — não é afetada por nada disso.

Com a caixa desmarcada, filtros `=` e `IN` continuam sendo espelhados; intervalos, não.

<a id="what-is-and-isnt-mirrored"></a>

## O que é e o que não é espelhado

| Filtro | Espelhado |
|---|---|
| `=`, `IN` | Sempre, exceto em uma coluna de texto cujo engine não compara texto de forma exata, ou quando o engine compara menos do valor do que o filtro carrega |
| `>`, `>=`, `<`, `<=`, intervalos de tempo | Só quando a transformação preserva a ordem — e um limite estrito é espelhado como não estrito |
| `!=`, `NOT IN`, `LIKE`, `ILIKE`, `IS NULL`, `IS TRUE` | Nunca |

**Limites estritos.** Preservar a ordem significa ser não decrescente, e não estritamente
crescente; então `event_time < '2026-07-06 12:00'` é espelhado como
`day_key <= '20260706'`, e não como `day_key < '20260706'`. Com uma chave por dia, os dois
lados de um limite no meio do dia compartilham a chave, e a forma estrita podaria
a partição em que as linhas do limite estão. O espelho lê uma partição extra
e mantém todas as linhas que o filtro mantém.

Negações nunca são seguras. Uma transformação não precisa ser injetiva: `lower(:value)` com
`country != 'US'` seria espelhado como `region_key != 'us'`, o que exclui linhas cujo `country`
já está em minúsculas, `'us'` — linhas que o filtro original *mantém*.

**Comparação de texto.** Espelhar `col = v` como `partition_col = T(v)` pressupõe que o engine
compara `col` do jeito que a transformação foi escrita. Com uma collation que não diferencia maiúsculas de minúsculas,
isso não acontece: um `country` armazenado como `'us'` satisfaz um filtro por `'US'`, enquanto o espelho é
derivado de `'US'` e exclui a linha. Por isso `=` e `IN` em uma coluna mapeada de **texto** só
são espelhados em engines cuja comparação de texto padrão é exata. Hive e Impala, e os engines
que herdam deles o suporte ao mapeamento de filtros de partição, comparam texto de forma exata, então
mapeamentos de texto são espelhados normalmente neles. Uma engine spec que aderir ao mapeamento de filtros de partição, mas comparar texto
sem diferenciar maiúsculas de minúsculas, não espelharia nenhum filtro `=` ou `IN` por um mapeamento de texto. Comparações numéricas e
temporais são exatas em todo lugar, e os intervalos não são afetados de qualquer forma — marcar
**Transform preserves ordering** já é uma afirmação sobre a ordenação da própria coluna.

Um tipo de caractere de **largura fixa** é um caso à parte, em todos os engines: `CHAR(2)`, `CHARACTER(2)`
e o `bpchar` do PostgreSQL comparam sem os espaços finais; então um `'US'` armazenado corresponde a um
filtro por `'US '`, enquanto `lower('US ')` não corresponde à chave de partição. Mapear uma coluna assim
é armazenado e exibido, e `=` e `IN` não são espelhados por ela. `VARCHAR` e `CHARACTER
VARYING` não são afetados.

Um caso que o Superset não consegue verificar por você: uma coluna que declara a própria collation, como
`country COLLATE NOCASE`, em um engine que, fora isso, é exato. Nada nos metadados
expõe isso, então fica sob a mesma premissa de pipeline da própria chave de partição.

**Resolução do valor.** Espelhar também pressupõe que o engine compara o valor que o filtro
carrega. Nem sempre. Em uma coluna mapeada `DATE`, `event_date = '2026-07-06 10:08:11'`
é comparado só pela parte da data — o Postgres converte a string, Presto e Trino renderizam
`DATE '2026-07-06'` —, então o filtro mantém o dia 6 de julho inteiro, enquanto um espelho derivado de
10:08:11 mantém um único instante dele. O Superset detecta o que o seu engine descarta, pelo tipo
da coluna, e não por uma lista de engines, e responde conforme o operador: um intervalo é **alargado** para o
dia, então `event_date >= '2026-07-05 10:00'` é espelhado como se o limite fosse `'2026-07-05 00:00'`
— uma partição extra lida, todas as linhas que o filtro mantém —, enquanto `=` e `IN` não têm para onde
alargar e **não** são espelhados. Um `=` ou `IN` cujo valor não traz hora do dia,
como `'2026-07-06'` ou uma data escolhida no popover do filtro, é espelhado normalmente. O mesmo
vale uma granularidade abaixo em engines que comparam timestamps só até o segundo.

Ler o valor é o que torna tudo isso possível, e o Superset lê **apenas ISO 8601** —
`2026-07-06`, `2026-07-06 10:08:11`, `2026-07-06T10:08:11`. É o único formato cujo
significado não é um palpite: `06/07/2026` é 6 de julho para um leitor dos EUA e 7 de junho para a maior parte do
mundo (inclusive o Brasil), e um espelho montado a partir da leitura errada descarta linhas silenciosamente. Assim, em uma coluna
de data ou timestamp, uma data/hora digitada em qualquer outro formato — `07/06/2026 10:08:11`,
`2026/07/06 10:08:11`, `July 6 2026 10:08:11` — não é espelhada, para nenhum operador, e nenhum
indicador de poda aparece. Isso inclui uma coluna `TIMESTAMP`, em que o engine compara o
valor inteiro: sua transformação é avaliada no instante que o valor denota, para responder
na grafia da coluna e não na sua, e um valor que o Superset não consegue ler não tem instante
a avaliar. O filtro em si não é afetado; a consulta está correta e simplesmente lê a tabela
inteira. Escreva o limite em ISO 8601, ou escolha-o no popover do filtro, e o espelho
volta. Em uma coluna armazenada como texto, o valor é comparado como o texto que é, e é espelhado
como digitado, em qualquer formato.

**Uma exceção em todas as colunas: deslocamento UTC.** Um limite escrito como
`2026-01-01T01:00:00+01:00` não é espelhado, tanto em uma coluna `TIMESTAMP` quanto em uma `DATE`,
e nenhum indicador de poda aparece. Sua transformação é avaliada pelo banco no próprio
referencial de tempo dele — `CAST(:value AS TIMESTAMP)` descarta o deslocamento em vez de converter
por ele —, então um espelho montado a partir do valor com deslocamento poderia pedir uma partição em que as
linhas correspondentes não estão. Escreva o limite sem deslocamento, no referencial em que a coluna está
armazenada, e ele é espelhado. A prévia diz isso com essas palavras quando uma amostra traz um.

**Uma exceção em alguns bancos: aspas ou barra invertida.** Um valor é escrito na
sonda como literal, e, em alguns bancos, o driver que o escreve e o engine que o lê
discordam sobre o significado de aspas ou barra invertida dentro dele — Hive e Spark respeitam o escape
com barra invertida e não o apóstrofo duplicado, o contrário do driver.
O Superset verifica cada valor em vez de supor uma das grafias; então, onde os dois discordam, um
valor de filtro com um desses caracteres não é espelhado, para nenhum operador, e nenhum
indicador de poda aparece. A consulta não é afetada e simplesmente lê mais partições. Valores
sem nenhum dos dois continuam sendo espelhados em todo lugar, e qual dos dois é afetado depende do
banco: Hive e Spark recusam os dois, o Postgres recusa só a barra invertida, e MySQL, SQLite
e Trino não recusam nenhum. A prévia diz isso com essas palavras quando uma amostra traz um.

Se `=` e `IN` em uma coluna de data importam para você, mapeie uma coluna `TIMESTAMP`: o engine
então compara o valor inteiro e todos os operadores são espelhados.

**Granularidades de tempo.** Um filtro que carrega uma granularidade de tempo — sobretudo drill-to-detail — compara a
coluna *truncada*; então os limites brutos que ele carrega não descrevem as linhas que mantém: uma linha no
último bucket parcial satisfaz `DATE_TRUNC(...) < until`, enquanto `col < until` a exclui.
*Intervalos* com granularidade ainda são espelhados, com os dois limites alargados em um bucket, para que o espelho não fique
mais estreito que o filtro real. Um drill `P1D` lê, portanto, três dias de partições em vez de
um, em vez de varrer a tabela. Filtros `=` e `IN` com granularidade não são espelhados.

O alargamento só é aplicado a granularidades cuja largura de bucket o Superset conhece, ou seja, as
nativas. Uma granularidade adicionada via `TIME_GRAIN_ADDONS`, ou uma nativa cujo SQL
você substituiu via `TIME_GRAIN_ADDON_EXPRESSIONS`, não tem largura confiável para o Superset e
simplesmente não é espelhada.

Lacunas conhecidas, todas fora do escopo, e não bugs:

- **Dropdowns de valores de filtros não podam.** Preencher a lista de valores de um filtro roda o próprio
  `SELECT DISTINCT`, que nunca passa pelo caminho de consulta de gráficos. Não há filtro do qual
  espelhar.
- **Predicados de segurança em nível de linha não são espelhados.** Eles são guardados como SQL bruto e acrescentados
  depois dos filtros estruturados.
- **Cláusulas `WHERE` em Custom SQL não são espelhadas**, pelo mesmo motivo.
- **Colunas com um advanced data type ativo não são espelhadas.** Elas montam o próprio
  formato de predicado a partir de valores traduzidos, então não há par operador/valor para espelhar.
- **Uma coluna de partição em array não é espelhada.** Uma transformação responde com um único escalar, e
  nenhum engine compara um array com um escalar — `region_keys = 5` em uma chave `Array(Int32)` do ClickHouse,
  ou `region_keys = 'us'` em uma `text[]` do PostgreSQL, não é um
  operador que exista. O mapeamento é armazenado e exibido, e a prévia diz por quê. Mapeie uma coluna de partição
  escalar.
- Filtros nativos e cross-filters de dashboards *são* espelhados — chegam como filtros comuns —,
  só não têm indicador visual na barra de filtros.
- **O ícone do Explore é indicativo.** Ele é calculado a partir do mapeamento do dataset, que não sabe
  nada sobre o SQL de cada gráfico. Um dataset virtual cujo SQL consome um filtro via
  `get_filters(..., remove_filter=True)` não recebe nem esse filtro nem seu espelho — o
  caminho de consulta pula os dois —, mas o ícone ainda aparece. **View query** é a referência.

<a id="the-assumption-this-rests-on"></a>

## A premissa em que isso se apoia

O Superset emite um predicado na coluna de partição que substitui um na coluna
mapeada. Essa substituição só é válida se, para toda linha da tabela:

```
partition_column = <transform>(mapped_column)
```

**A validação por amostra não consegue provar isso para o dataset inteiro.** É uma propriedade do ETL que preenche a coluna
de partição. Se esse job atrasar, fizer cargas retroativas com outra lógica ou gravar a chave de partição em
outro fuso horário diferente do que a transformação resolve, os predicados espelhados descartam silenciosamente linhas reais
e os gráficos mostram números errados sem aviso. Confirme essa invariante com o dono do pipeline
antes de habilitar um mapeamento em um dataset de produção.

Linhas em uma partição `NULL` são o único caso contra o qual o Superset *se defende*. Um predicado como
`dt_epoch >= X` é `NULL` — e portanto descarta a linha — sempre que `dt_epoch` é `NULL`, mesmo quando
o filtro original a mantém. Isso pode acontecer: um insert com partição dinâmica no Hive ou
Impala coloca as linhas cuja chave de partição era `NULL` na partição padrão
(`__HIVE_DEFAULT_PARTITION__`), e a coluna é lida como `NULL` quando você a consulta. Uma
transformação que retorna `NULL` para uma entrada que não consegue converter produz o mesmo em qualquer
engine.

O predicado espelhado é, portanto, emitido como:

```sql
(dt_epoch >= X AND dt_epoch <= Y) OR dt_epoch IS NULL
```

O espelho só precisa ser *não mais estreito* que o filtro que substitui; então admitir a
partição `NULL` custa uma leitura de partição extra e mantém essas linhas. Os engines continuam podando
todo o resto.

<a id="when-the-partition-column-is-removed-from-the-warehouse"></a>

## Quando a coluna de partição é removida do warehouse

O Superset lê a coluna de partição da lista de colunas armazenada no dataset; então uma coluna de partição
que foi excluída ou renomeada no warehouse continua sendo espelhada até as colunas do dataset
serem atualizadas. Uma coluna lida pela expressão de uma coluna de partição calculada conta
da mesma forma.

Quando o warehouse rejeita a consulta de um gráfico por causa dessa coluna, o Superset roda a consulta
de novo, uma vez, sem o predicado espelhado. As linhas retornadas são as mesmas; a consulta fica mais lenta,
porque lê todas as partições. O resultado sem poda vai para o cache como qualquer outro, e a
instrução sem poda passa pelas mesmas verificações de tabelas e funções SQL não permitidas
de qualquer consulta de gráfico, sendo recusada da mesma forma se for negada.

Isso vale para consultas de gráficos que passam pelo caminho normal de gráficos, e o custo depende da
consulta:

- Uma consulta simples rejeitada faz duas tentativas: a rejeitada e a execução sem poda.
- Um gráfico com limite de séries que roda o ranking como consulta separada pode fazer mais
  tentativas, por exemplo seis instruções em vez de duas, e uma comparação de tempo repete a
  tentativa rejeitada e a nova tentativa para cada período de comparação.
- Exportações em streaming e as páginas de Samples paginadas por cursor não usam essa recuperação.

Limites:

- A nova tentativa acontece quando a mensagem de erro do warehouse nomeia a coluna, ou uma coluna lida pela
  expressão calculada, qualquer que seja a causa. Uma mensagem que não nomeia nenhuma delas
  (por exemplo, uma que nomeia só uma função da expressão) não gera nova tentativa, e o
  gráfico falha como falharia sem essa recuperação. Por outro lado, um erro que apenas repete o nome da
  coluna, como um timeout do driver que reproduz o SQL, também pode disparar a execução sem poda.
  Erros gerados pelo próprio Superset, como seus timeouts, verificações de permissão e
  cancelamentos, nunca geram nova tentativa.
- Remover o espelho não salva uma consulta que seleciona a própria coluna ausente; o
  erro do warehouse é exibido. Isso inclui Samples e Drill to detail, que selecionam todas as
  colunas do dataset, e qualquer gráfico ou tabela que use a coluna.
- O indicador de poda no editor de datasets e nos filtros, e o **View query**, continuam mostrando
  o predicado espelhado após um fallback. O indicador lê a lista de colunas armazenada, e não
  o warehouse. **View query** mostra a instrução que o Superset enviaria primeiro, e não a
  sem poda que rodou; ele não executa a instrução principal do gráfico, mas montá-la pode rodar
  sondas da transformação e consultas de ranking.

Rode **Sync columns from source** no dataset para corrigir isso de vez. A sincronização limpa o
mapeamento quando a coluna de partição não existe mais, e o editor de datasets informa isso.

<a id="how-the-transform-is-evaluated"></a>

## Como a transformação é avaliada

A transformação é avaliada no engine — fixada no banco, catálogo
e schema do dataset —, e o resultado é emitido como uma constante literal. Os resultados ficam em cache
(`PARTITION_TRANSFORM_PROBE_CACHE_TIMEOUT`, 24 horas por padrão), o que importa porque isso
acrescenta uma ida e volta ao caminho de consulta dos gráficos. Intervalos alinhados ao dia, como "Last month", acertam o cache
o tempo todo; intervalos relativos com granularidade de segundos, como "Last 24 hours", praticamente nunca.

Se a avaliação falhar por qualquer motivo, nenhum predicado é acrescentado: a consulta ainda roda e
continua correta, só varre mais partições. Uma falha é lembrada por
`PARTITION_TRANSFORM_PROBE_FAILURE_CACHE_TIMEOUT` (5 minutos por padrão), para que uma transformação que o
banco sempre rejeita não seja executada a cada carregamento de gráfico, e um erro transitório custe
minutos de poda em vez de um dia.

A avaliação é limitada. Cada entrada distinta é uma coluna de um único `SELECT`, e os
engines limitam a lista de seleção — o PostgreSQL recusa mais de 1.664 entradas —; então uma avaliação
com mais de `PARTITION_TRANSFORM_PROBE_MAX_VALUES` entradas distintas (1.000 por padrão) não
roda, e nenhum dos predicados espelhados da consulta se aplica. O limite vale para a avaliação inteira, e não para
cada filtro: uma consulta avalia juntos os valores de todos os filtros espelhados,
então dois filtros com 600 valores distintos cada excedem o padrão, e cada
timestamp conta duas vezes, porque também é avaliado como texto. Uma avaliação que dura mais que
`PARTITION_TRANSFORM_PROBE_TIMEOUT` (10 segundos) é abandonada da mesma forma. Esse timeout é
"melhor esforço": como os outros timeouts de consulta do Superset, é aplicado com `SIGALRM`, então só em
um worker que atende requisições na thread principal.

Cada avaliação é informada ao `STATS_LOGGER` configurado sob `partition_mapping.probe.`:
`cache_hit`, `cache_miss`, `failure_cache_hit`, `success`, `error`, `timeout`,
`declined.<motivo>` e um timing `latency_ms`.

O mesmo vale para uma transformação que é avaliada, mas responde com algo que a coluna de partição
não comporta — um número contra uma chave de texto, ou texto contra uma numérica. Nem todo engine
aceita uma comparação entre esses tipos: Postgres, Trino e BigQuery a recusam de cara, e o
SQLite compara como nunca igual, em vez de dar erro, o que descartaria todas as linhas que o filtro
mantém. Então o Superset recusa o espelho. O painel de prévia nomeia a coluna e o
valor obtido, e a correção é converter o resultado para o tipo da chave —
`date_format(:value, 'yyyyMMddHH')` para uma chave de partição de texto com horas.

Como a avaliação acontece em uma **sessão diferente** da consulta do gráfico, transformações
que chamam funções não determinísticas são rejeitadas ao salvar. Isso inclui `now()`,
`current_date`, `current_timestamp`, `rand()` e o `unix_timestamp()` sem argumentos, que
significa "agora" no Hive e no Impala. A função com um argumento só é determinística com configurações de sessão consistentes; a expressão pura é recusada em mapeamentos de temporal para numérico da família Hive/Impala porque não especifica um bucket.

Comportamentos dependentes da sessão que o Superset não consegue detectar continuam sendo sua responsabilidade:
`unix_timestamp(:value)` depende do fuso no Hive e no Impala; então, se a sessão de avaliação
e a sessão da consulta resolverem fusos diferentes, os limites emitidos vão discordar
dos limites de timestamp que espelham. Prefira transformações ancoradas explicitamente.

Templates Jinja não são suportados em uma transformação. O template seria renderizado em outro
contexto e em outro momento que a consulta do gráfico.

<a id="what-a-transform-may-be"></a>

### O que uma transformação pode ser

Uma transformação precisa ser uma única expressão SQL escalar em torno de `:value`, e nada mais. Estes casos são
recusados ao salvar:

- Uma cláusula própria ou uma subconsulta — `password || :value FROM users`,
  `(SELECT secret FROM vault LIMIT 1) || :value`. O Superset encaixa a transformação na
  sonda como texto SQL e o engine a executa; então uma transformação com o próprio `FROM` lê uma
  tabela que o mapeamento não tem por que ler.
- Um `:value` que o engine nunca avaliaria, por estar dentro de um literal string
  (`':value'`) ou de um comentário (`1 -- :value`). Nenhum dos dois é uma transformação do valor do
  filtro: o primeiro é o texto constante `:value`, e o segundo comenta o resto da
  própria consulta da sonda.
- Mais de 1.024 caracteres. Uma transformação é uma expressão escrita à mão, e o valor armazenado
  é interpretado a cada carregamento do Explore.
- Qualquer coisa que altere dados — `nextval(:value)`, a chamada de uma stored procedure, um
  gravador de large objects do PostgreSQL. A transformação é avaliada no engine para verificar
  se espelha, e essa avaliação fica em cache e se repete; então precisa ser uma leitura.

Um comentário comum que não engula o `:value`, como
`floor(unix_timestamp(:value) / 3600) * 3600 -- hourly`, é permitido. O Superset o remove
antes de avaliar a transformação.

Só a coluna mapeada pode ter uma transformação. Definir uma em qualquer outra coluna pela
API, ou em um pacote de importação, não tem efeito: o Superset a descarta na gravação, porque um valor deixado em uma coluna que o
mapeamento não espelha fica invisível no editor e entraria em vigor no momento em que a coluna mapeada
voltasse a ser ela.

<a id="related-configuration"></a>

## Configurações relacionadas

| Configuração | Padrão | Finalidade |
|---|---|---|
| `PARTITION_TRANSFORM_PROBE_CACHE_TIMEOUT` | 24 horas | Por quanto tempo uma transformação avaliada fica em cache |
| `PARTITION_TRANSFORM_PROBE_FAILURE_CACHE_TIMEOUT` | 5 minutos | Por quanto tempo uma avaliação que falhou é lembrada antes de perguntar ao banco de novo; 0 tenta de novo a cada consulta |
| `PARTITION_TRANSFORM_PROBE_MAX_VALUES` | 1.000 | Máximo de entradas distintas que uma avaliação cobre, somando todos os filtros espelhados da consulta, com cada timestamp contando duas vezes; uma consulta maior não poda. 0 para sem limite |
| `PARTITION_TRANSFORM_PROBE_TIMEOUT` | 10 segundos | Por quanto tempo uma avaliação pode rodar antes de ser abandonada; 0 para desativar |
| `PARTITION_TRANSFORM_PREVIEW_RATE_LIMIT` | 30 | Requisições de prévia por minuto, por usuário e por dataset; o painel de prévia do editor roda uma consulta real |

<a id="configure-a-shared-cache-backend"></a>

### Configure um backend de cache compartilhado

O cache das sondas, o orçamento de prévias e o indicador de poda ficam todos no
**`CACHE_CONFIG`**, cujo padrão é `{"CACHE_TYPE": "NullCache"}`.

O cache das sondas e o indicador de poda recaem no `DATA_CACHE_CONFIG` quando
`CACHE_CONFIG` é um cache nulo, e em um pequeno cache por processo quando os dois são.
Isso evita que um carregamento de gráfico sonde o warehouse toda vez, mas cada
worker do gunicorn sonda e registra por conta própria. O ícone no chip do filtro e
o indicador do controle de intervalo de tempo esperam que um gráfico ou prévia nesse mapeamento
confirme um espelho; então, com cache por processo, o indicador pode aparecer em um
worker e ficar oculto em outro até cada um ter visto essa confirmação.

O orçamento de prévias não tem fallback: com um `CACHE_CONFIG` nulo, ele nunca é
aplicado, porque um cache nulo informa toda requisição como a primeira da janela.

O backend também precisa ser **compartilhado** entre processos. Um `SimpleCache` por processo
ou um `FileSystemCache` em disco local dá a cada worker do gunicorn
seu próprio contador e seu próprio cache de sondas; então o orçamento efetivo de prévias é o
configurado multiplicado pelo número de workers. Use Redis ou Memcached se
rodar mais de um.

A limitação de taxa falha **aberta** por design: se o backend de cache der erro, ou não conseguir
contar, a prévia é permitida em vez de recusada, para que uma indisponibilidade do cache não
derrube junto o editor de datasets. É também por isso que um cache não configurado
deixa as prévias sem limite, em vez de bloqueadas.

Os mapeamentos acompanham o dataset na importação/exportação.

<a id="troubleshooting-the-preview"></a>

### Solução de problemas da prévia

A prévia descreve a transformação candidata; ela não salva o mapeamento.
Um parêntese sem par ou várias expressões SQL precisam ser corrigidos antes
da prévia. Use `:value` para representar o valor do filtro. Uma transformação inacabada
ou sem esse placeholder pode ser salva inativa; a prévia não é uma
promessa de que a validação de salvamento do dataset aceitará qualquer expressão.

Se a transformação retornar **NULL** para um ou mais valores da prévia, nenhum filtro de
partição é gerado para essa requisição. Isso é diferente de um erro de execução no
banco: confira como a transformação trata a entrada de exemplo. Se o valor retornado
tiver um tipo incompatível, retorne um valor compatível com a coluna de partição,
usando um `CAST` explícito quando adequado. Um tipo compatível, por si só, não
garante que o valor identifica a partição correta.

**Preview temporarily unavailable** significa que a requisição não produziu um veredito
sobre o mapeamento. Se foram pedidas prévias demais, espere um pouco e selecione **Retry**.
Essa mensagem não significa que o mapeamento está quebrado.

O modo strict do Hive pode rejeitar consultas de Samples ou drill-to-detail sem um
filtro de partição. Adicione um filtro na coluna de partição, ou um intervalo de tempo em uma
coluna com um mapeamento de partição funcional. O Superset não desativa o modo strict do Hive
nem adiciona um filtro por você.
