<a id="number-formatting"></a>

# Formatação de números

A maioria dos tipos de gráfico expõe um controle **Number format** (rotulado **D3 Format**, **Y Axis Format** ou semelhante, conforme o gráfico) onde quer que uma métrica ou eixo numérico possa ser formatado. Ele fica na aba **Customize** ou no editor em popover da métrica, conforme o tipo de gráfico. Selecionar um dos presets nativos abaixo aplica essa formatação aos valores que o Superset renderiza no gráfico.

Quando o gráfico de um controle de formato de eixo tem **Comparison display** definido como **Percentage** (ex.: comparações período a período), as opções desse controle ficam restritas a presets de porcentagem, ocultando `SMART_NUMBER`, `~g` e os presets de duração/memória/comprimento.

Você também pode digitar diretamente no controle uma [string de formato D3](https://github.com/d3/d3-format) customizada, se nenhum preset atender.

<a id="built-in-presets"></a>

## Presets nativos

<a id="general"></a>

### Gerais

| Chave | Descrição |
| --- | --- |
| `SMART_NUMBER` | Formatação adaptativa — escolhe automaticamente uma precisão razoável conforme o valor |
| `~g` | Valor original, usando o especificador de formato geral do D3 (remove zeros à direita; pode mudar para notação exponencial em valores muito grandes ou pequenos) |

<a id="d3-format-strings"></a>

### Strings de formato D3

Estes são [especificadores de formato D3](https://github.com/d3/d3-format#locale_format) puros. O dropdown mostra uma prévia ao vivo de cada um sobre um valor de exemplo.

| Especificador | O que faz |
| --- | --- |
| `,d` | Inteiro, com milhares agrupados por vírgula |
| `.1s` | Notação com prefixo SI, 1 dígito significativo |
| `.3s` | Notação com prefixo SI, 3 dígitos significativos |
| `,.1%` | Porcentagem, 1 casa decimal, agrupada |
| `.2%` | Porcentagem, 2 casas decimais |
| `.3%` | Porcentagem, 3 casas decimais |
| `.4r` | Arredondado para 4 dígitos significativos |
| `,.1f` | Ponto fixo, 1 casa decimal, agrupado |
| `,.2f` | Ponto fixo, 2 casas decimais, agrupado |
| `,.3f` | Ponto fixo, 3 casas decimais, agrupado |
| `+,` | Agrupado, sempre mostrando o sinal |
| `$,.2f` | Moeda, 2 casas decimais, agrupado |

> **Nota da tradução:** os separadores seguem o locale configurado no Superset (padrão: vírgula para milhares e ponto para decimais). Para o padrão brasileiro, configure o locale D3 (`D3_FORMAT`) no `superset_config.py`.

<a id="duration"></a>

### Duração

| Chave | Descrição |
| --- | --- |
| `DURATION` | Duração em ms (`66000` => `1m 6s`) |
| `DURATION_SUB` | Duração em ms, com precisão abaixo de um segundo (`1.40008` => `1ms 400µs 80ns`) |
| `DURATION_COL` | Duração em ms, separada por dois-pontos (`10500` => `0:00:10.5`) |

<a id="memory"></a>

### Memória

| Chave | Descrição |
| --- | --- |
| `MEMORY_DECIMAL` | Memória em bytes, decimal (`1024B` => `1.024kB`) |
| `MEMORY_BINARY` | Memória em bytes, binário (`1024B` => `1KiB`) |
| `MEMORY_TRANSFER_RATE_DECIMAL` | Taxa de transferência em bytes, decimal (`1024B` => `1.024kB/s`) |
| `MEMORY_TRANSFER_RATE_BINARY` | Taxa de transferência em bytes, binário (`1024B` => `1KiB/s`) |

<a id="distance--length"></a>

### Distância / comprimento

| Chave | Descrição |
| --- | --- |
| `LENGTH` | Comprimento em metros, convertido para quilômetros (`12345m` => `12.35km`) |
| `LENGTH_CM_KM` | Comprimento em centímetros, convertido para quilômetros (`12345678cm` => `123.46km`) |
| `LENGTH_CM_M` | Comprimento em centímetros, convertido para metros (`12345cm` => `123.45m`) |

Use-os quando os valores de uma métrica estão armazenados em metros ou centímetros, mas ficam mais legíveis em uma unidade maior — por exemplo, distâncias percorridas, comprimentos de cabos/tubos ou variações de altitude.

<a id="currency"></a>

## Moeda

Alguns tipos de gráfico também expõem formatação específica de moeda, incluindo um modo dinâmico que lê a moeda do valor de uma coluna. Veja [Formatação dinâmica de moeda](./creating-your-first-dashboard.md#dynamic-currency-formatting) para detalhes.

<a id="exact-decimals-in-sql-lab"></a>

## Decimais exatos no SQL Lab

O SQL Lab exibe resultados `DECIMAL` e `NUMERIC` do banco como texto exato
em ponto fixo, incluindo zeros à direita e nunca em notação científica. As respostas
JSON usam strings para que o navegador não arredonde valores como
`12345678901234567890.123456789012345678`. A ordenação continua numérica e
compara todos os dígitos; exportações CSV, inclusive as em streaming, mantêm esses
dígitos e também usam notação de ponto fixo para decimais finitos. Extensões que sobrescrevem
`sqleditor.extension.resultTable` substituem a tabela nativa nos resultados do SQL Lab
e nas prévias de tabelas. Elas recebem strings decimais, mas não o comparador nativo,
então precisam implementar a própria ordenação decimal exata. As consultas de gráficos e
datasets compartilham o carregador de result set: colunas Decimal que recaem em strings
(por exemplo, Decimals misturados com floats) também usam notação de ponto fixo, com
Decimals não finitos convertidos em null. A serialização dos demais resultados de gráficos e a
formatação de números dos gráficos não mudam.
