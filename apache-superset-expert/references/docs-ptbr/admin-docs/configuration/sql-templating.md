<a id="sql-templating"></a>

# Templates SQL

> **Dica — quer usar templates SQL?** Para um guia voltado ao usuário sobre como escrever templates Jinja no SQL Lab e em datasets virtuais, veja o [Guia do usuário de templates SQL](../../user-docs/using-superset/sql-templating.md). Esta página cobre as opções de configuração do administrador.

<a id="jinja-templates"></a>

## Templates Jinja

O SQL Lab e o Explore suportam [templates Jinja](https://jinja.palletsprojects.com/en/2.11.x/) nas consultas.
Para habilitar os templates, a [feature flag](configuring-superset.md#feature-flags) `ENABLE_TEMPLATE_PROCESSING` precisa estar habilitada no `superset_config.py`.

> **Aviso de segurança**
>
> Embora poderoso, este recurso executa código de template no servidor. No modelo de segurança do Superset, isso é **funcionalidade intencional**, pois usuários com permissão para editar gráficos e datasets virtuais são considerados **usuários confiáveis**.
>
> Se você der essas permissões a usuários não confiáveis, o recurso pode ser explorado como uma vulnerabilidade de **Server-Side Template Injection (SSTI)**. Não habilite `ENABLE_TEMPLATE_PROCESSING` a menos que entenda e aceite plenamente os riscos de segurança associados.
>
> Além disso:
>
> - A macro `url_param()` permite que parâmetros de URL influenciem o SQL renderizado. Sempre valide ou restrinja os valores de `url_param()` nos seus templates, em vez de interpolá-los diretamente.
> - `filter.get('val')` retorna os valores brutos do filtro, sem escape. Use os helpers seguros descritos abaixo (`|where_in`, `| replace("'", "''")`) em vez de concatenar valores diretamente em strings SQL.

> **Dica:** `ENABLE_TEMPLATE_PROCESSING` tem padrão `False`. Só habilite se a sua implantação precisar de templates Jinja e todos os usuários com acesso de edição a datasets/gráficos forem administradores ou usuários internos totalmente confiáveis.

Com os templates habilitados, código Python pode ser embutido em datasets virtuais e
em Custom SQL nos controles de filtros e métricas do Explore. Por padrão, as seguintes variáveis
ficam disponíveis no contexto Jinja:

- `columns`: colunas pelas quais agrupar na consulta
- `filter`: filtros aplicados na consulta
- `groupby`: colunas pelas quais agrupar na consulta (descontinuado)
- `metrics`: expressões de agregação da consulta
- `row_limit`: limite de linhas da consulta
- `row_offset`: deslocamento de linhas da consulta
- `table_columns`: colunas disponíveis no dataset
- `time_column`: coluna temporal da consulta (`None` se indefinida)
- `time_grain`: granularidade de tempo selecionada (`None` se indefinida)

Por exemplo, para adicionar um intervalo de tempo a um dataset virtual, use a macro `get_time_filter`:

```sql
{% set tf = get_time_filter("dttm_col") %}
SELECT *
FROM tbl
WHERE dttm_col > {{ tf.from_expr }} AND dttm_col <= {{ tf.to_expr }}
```

Observe que os parâmetros Jinja são chamados entre chaves _duplas_ na consulta e com
chaves _simples_ (com `%`) nos blocos de lógica.

<a id="understanding-context-availability"></a>

### Entendendo a disponibilidade do contexto

Algumas variáveis Jinja, como `filter`, **só ficam disponíveis quando um gráfico ou dashboard as fornece**. Elas são preenchidas a partir de:

- Filtros de intervalo de tempo aplicados nas telas do Explore/gráfico
- Filtros nativos de dashboards
- Componentes de filtro

Para acrescentar funcionalidades customizadas ao contexto Jinja, é preciso sobrecarregar o contexto Jinja
padrão no seu ambiente, definindo `JINJA_CONTEXT_ADDONS` na configuração do Superset
(`superset_config.py`). Os objetos referenciados nesse dicionário ficam disponíveis para os usuários
onde o contexto Jinja estiver disponível.

```python
JINJA_CONTEXT_ADDONS = {
    'my_crazy_macro': lambda x: x*2,
}
```

Valores padrão para templates Jinja podem ser definidos pelo menu `Parameters` na interface do SQL Lab.
Na interface, você pode atribuir um conjunto de parâmetros em JSON

```json
{
  "my_table": "foo"
}
```

Os parâmetros ficam disponíveis no seu SQL (exemplo: `SELECT * FROM {{ my_table }}`) usando a sintaxe de templates Jinja.
Os parâmetros de template do SQL Lab são guardados com o dataset como `TEMPLATE PARAMETERS`.

Há um parâmetro especial, `_filters`, que pode ser usado para testar os filtros usados no template Jinja.

```json
{
  "_filters": [
    {
      "col": "action_type",
      "op": "IN",
      "val": ["sell", "buy"]
    }
  ]
}
```

```sql
SELECT action, count(*) as times
FROM logs
WHERE action in {{ filter_values('action_type')|where_in }}
GROUP BY action
```

Observe que `_filters` não é guardado com o dataset. Ele só é usado na interface do SQL Lab.

Além dos templates Jinja padrão, o SQL Lab também suporta processadores de template próprios, definindo
`CUSTOM_TEMPLATE_PROCESSORS` na configuração do Superset. Os valores desse dicionário
sobrescrevem os processadores de template Jinja padrão do engine de banco especificado. O exemplo abaixo
configura um processador de template customizado para o Presto, que implementa sua própria lógica de processar macros
com expressões regulares. Ele usa macros no estilo `$`, em vez do estilo `{{ }}` dos templates
Jinja.

Configurando-o com `CUSTOM_TEMPLATE_PROCESSORS`, um template SQL em um banco Presto é
processado pelo customizado, e não pelo padrão.

```python
def DATE(
    ts: datetime, day_offset: SupportsInt = 0, hour_offset: SupportsInt = 0
) -> str:
    """Current day as a string."""
    day_offset, hour_offset = int(day_offset), int(hour_offset)
    offset_day = (ts + timedelta(days=day_offset, hours=hour_offset)).date()
    return str(offset_day)

class CustomPrestoTemplateProcessor(PrestoTemplateProcessor):
    """A custom presto template processor."""

    engine = "presto"

    def process_template(self, sql: str, **kwargs) -> str:
        """Processes a sql template with $ style macro using regex."""
        # Add custom macros functions.
        macros = {
            "DATE": partial(DATE, datetime.utcnow())
        }  # type: Dict[str, Any]
        # Update with macros defined in context and kwargs.
        macros.update(self.context)
        macros.update(kwargs)

        def replacer(match):
            """Expand $ style macros with corresponding function calls."""
            macro_name, args_str = match.groups()
            args = [a.strip() for a in args_str.split(",")]
            if args == [""]:
                args = []
            f = macros[macro_name[1:]]
            return f(*args)

        macro_names = ["$" + name for name in macros.keys()]
        pattern = r"(%s)\s*\(([^()]*)\)" % "|".join(map(re.escape, macro_names))
        return re.sub(pattern, replacer, sql)

CUSTOM_TEMPLATE_PROCESSORS = {
    CustomPrestoTemplateProcessor.engine: CustomPrestoTemplateProcessor
}
```

O SQL Lab também inclui validação de consultas em tempo real, com backends plugáveis. Você pode configurar
qual implementação de validação é usada com qual engine de banco adicionando um bloco como o
abaixo ao arquivo de configuração:

```python
FEATURE_FLAGS = {
    'SQL_VALIDATORS_BY_ENGINE': {
        'presto': 'PrestoDBSQLValidator',
    }
}
```

Os validadores disponíveis e seus nomes estão em
[sql_validators](https://github.com/apache/superset/tree/master/superset/sql_validators).

<a id="available-macros"></a>

## Macros disponíveis

Nesta seção, percorremos as macros Jinja predefinidas do Superset.

<a id="current-username"></a>

### Usuário atual

A macro `{{ current_username() }}` retorna o `username` do usuário logado.

Se o cache estiver habilitado na configuração do Superset, por padrão o valor de `username` é usado
pelo Superset ao calcular a chave de cache. Uma chave de cache é um identificador único que determina se haverá
acerto de cache no futuro e se o Superset pode recuperar dados em cache.

Você pode desativar a inclusão do valor de `username` no cálculo da
chave de cache adicionando o seguinte parâmetro ao seu código Jinja:

```python
{{ current_username(add_to_cache_keys=False) }}
```

<a id="current-user-id"></a>

### ID do usuário atual

A macro `{{ current_user_id() }}` retorna o ID da conta do usuário logado.

Se o cache estiver habilitado na configuração do Superset, por padrão o valor do `id` da conta é usado
pelo Superset ao calcular a chave de cache. Uma chave de cache é um identificador único que determina se haverá
acerto de cache no futuro e se o Superset pode recuperar dados em cache.

Você pode desativar a inclusão do `id` da conta no cálculo da
chave de cache adicionando o seguinte parâmetro ao seu código Jinja:

```python
{{ current_user_id(add_to_cache_keys=False) }}
```

<a id="current-user-email"></a>

### E-mail do usuário atual

A macro `{{ current_user_email() }}` retorna o endereço de e-mail do usuário logado.

Se o cache estiver habilitado na configuração do Superset, por padrão o e-mail é usado
pelo Superset ao calcular a chave de cache. Uma chave de cache é um identificador único que determina se haverá
acerto de cache no futuro e se o Superset pode recuperar dados em cache.

Você pode desativar a inclusão do e-mail no cálculo da
chave de cache adicionando o seguinte parâmetro ao seu código Jinja:

```python
{{ current_user_email(add_to_cache_keys=False) }}
```

<a id="current-user-roles"></a>

### Papéis do usuário atual

A macro `{{ current_user_roles() }}` retorna um array com os papéis do usuário logado.

Se o cache estiver habilitado na configuração do Superset, por padrão os papéis são usados
pelo Superset ao calcular a chave de cache. Uma chave de cache é um identificador único que determina se haverá
acerto de cache no futuro e se o Superset pode recuperar dados em cache.

Você pode desativar a inclusão dos papéis no cálculo da
chave de cache adicionando o seguinte parâmetro ao seu código Jinja:

```python
{{ current_user_roles(add_to_cache_keys=False) }}
```

Você pode converter o array em string JSON adicionando `|tojson` ao seu código Jinja:

```python
{{ current_user_roles()|tojson }}
```

Você pode usar o filtro `|where_in` para usar seus papéis em uma instrução SQL. Por exemplo, se `current_user_roles()` retornar `['admin', 'viewer']`, o template:

```python
SELECT * FROM users WHERE role IN {{ current_user_roles()|where_in }}
```

Será renderizado como:

```sql
SELECT * FROM users WHERE role IN ('admin', 'viewer')
```

<a id="current-user-rls-rules"></a>

### Regras de RLS do usuário atual

A macro `{{ current_user_rls_rules() }}` retorna um array com as regras de RLS aplicadas ao dataset atual para o usuário logado.

Se o cache estiver habilitado na configuração do Superset, a lista de regras de RLS é usada
pelo Superset ao calcular a chave de cache. Uma chave de cache é um identificador único que determina se haverá
acerto de cache no futuro e se o Superset pode recuperar dados em cache.

<a id="custom-url-parameters"></a>

### Parâmetros de URL customizados

A macro `{{ url_param('custom_variable') }}` permite definir parâmetros de URL
arbitrários e referenciá-los no seu código SQL.

**Atenção:** sempre trate os valores de `url_param()` como entrada não confiável. O comportamento de escape varia conforme o contexto e a configuração, então não dependa dele. Restrinja os valores a uma lista explícita de permitidos antes de usá-los no SQL:

```sql
{% set cc = url_param('countrycode') %}
{% if cc not in ('US', 'ES', 'FR') %}{% set cc = 'US' %}{% endif %}
WHERE country_code = '{{ cc }}'
```

Um exemplo concreto:

- Você escreve a seguinte consulta no SQL Lab:

  ```sql
  SELECT count(*)
  FROM ORDERS
  WHERE country_code = '{{ url_param('countrycode') }}'
  ```

- Você hospeda o Superset no domínio www.example.com e envia ao seu
  colega na Espanha a URL do SQL Lab `www.example.com/superset/sqllab?countrycode=ES`
  e ao seu colega nos EUA a URL `www.example.com/superset/sqllab?countrycode=US`
- Para o colega na Espanha, a consulta do SQL Lab será renderizada como:

  ```sql
  SELECT count(*)
  FROM ORDERS
  WHERE country_code = 'ES'
  ```

- Para o colega nos EUA, a consulta do SQL Lab será renderizada como:

  ```sql
  SELECT count(*)
  FROM ORDERS
  WHERE country_code = 'US'
  ```

**Atributos do usuário convidado**

A macro `{{ get_guest_user_attribute('attribute_name') }}` retorna o valor de um atributo específico do contexto do usuário convidado.
Isso é útil com o Superset incorporado, em que guest tokens podem conter atributos customizados que precisam ser
acessados em consultas SQL.

Esta macro só funciona quando o usuário atual é um convidado (autenticado via guest token). Se o usuário atual
não for convidado, ou se o atributo especificado não existir, a macro retorna `None` ou o valor padrão informado.

Se o cache estiver habilitado na configuração do Superset, por padrão o valor resolvido (venha ele
do guest token, de um atributo nulo ou do padrão informado) é usado pelo Superset ao
calcular a chave de cache. Uma chave de cache é um identificador único que determina se haverá acerto de cache no
futuro e se o Superset pode recuperar dados em cache. Incluir o valor resolvido em todos os caminhos garante que dois convidados
cujos tokens renderizam SQL diferente nunca compartilhem uma entrada de cache.

Você pode desativar a inclusão do valor do atributo no cálculo da
chave de cache adicionando o seguinte parâmetro ao seu código Jinja, mas só faça isso
quando o valor não puder afetar os resultados da consulta:

```
{{ get_guest_user_attribute('department', add_to_cache_keys=False) }}
```

Você também pode informar um valor padrão para o caso de o atributo não ser encontrado:

```
{{ get_guest_user_attribute('region', default='US') }}
```

Um exemplo concreto de uso de atributos de convidado em uma consulta:

```sql
SELECT *
FROM sales_data
WHERE region = '{{ get_guest_user_attribute("user_region", default="global") }}'
  AND department = '{{ get_guest_user_attribute("department") }}'
```

> **Aviso de segurança**
>
> Os atributos do guest token vêm da aplicação que incorpora o Superset. Por padrão,
> `get_guest_user_attribute()` faz escape dos valores string — inclusive strings aninhadas dentro
> de arrays e valores de objetos, e padrões informados por quem chama — pela renderização de literais
> do dialeto do banco (o mesmo mecanismo do `url_param()`). Isso cobre caracteres de escape específicos
> do dialeto, como a barra invertida no MySQL/MariaDB, então o exemplo acima é seguro
> para interpolar diretamente. Se você passar `escape_result=False`, ou interpolar valores que não são string
> (números, booleanos), é sua responsabilidade validar ou restringir os
> valores a uma lista de permitidos, já que eles vêm de fora do Superset.
>
> Se um atributo de convidado for um array e você pretende passá-lo pelo filtro `|where_in`
> (por exemplo, `full_name IN {{ get_guest_user_attribute('names')|where_in }}`), chame
> `get_guest_user_attribute('names', escape_result=False)`. O `where_in` já aplica seu
> próprio uso de aspas seguro para o dialeto, então fazer escape duas vezes pode corromper os valores (um valor como
> `O'Brien` voltaria com escape duplo e não corresponderia a nada).
>
> Só valores string individuais recebem escape como literais SQL. Interpolar um array ou objeto
> inteiro diretamente (em vez de usar `|where_in` ou acessar um elemento específico)
> renderiza a forma de string Python dessa estrutura, que não é SQL válido, e as chaves de objetos
> não recebem escape algum. Use `|where_in` para arrays, `|tojson` quando precisar de um valor
> serializado em JSON, ou leia você mesmo chaves/elementos individuais da estrutura.
>
> O mesmo problema de escape duplo descrito acima para `|where_in` vale para `|tojson`:
> passe `escape_result=False` antes de usar `|tojson` (por exemplo,
> `{{ get_guest_user_attribute('profile', escape_result=False)|tojson }}`), já que o JSON
> já cuida das próprias aspas e fazer escape do valor antes o corromperia (uma string
> aninhada como `O'Brien` voltaria alterada como `O''Brien` no JSON serializado).

<a id="explicitly-including-values-in-cache-key"></a>

### Incluindo valores explicitamente na chave de cache

A função `{{ cache_key_wrapper() }}` instrui explicitamente o Superset a adicionar um valor à
lista acumulada de valores usados no cálculo da chave de cache.

Essa função só é necessária quando você quer envolver os valores de retorno das suas próprias funções customizadas
na chave de cache. Veja mais contexto
[aqui](https://github.com/apache/superset/blob/efd70077014cbed62e493372d33a2af5237eaadf/superset/jinja_context.py#L133-L148).

Essa função é a que faz o cache dos valores `user_id` e `username`
nas chamadas `current_user_id()` e `current_username()` (se o cache estiver habilitado).

<a id="filter-values"></a>

### Valores de filtros

Você pode obter o valor de um filtro específico como lista usando `{{ filter_values() }}`.

Isso é útil se:

- Você quer usar um componente de filtro para filtrar uma consulta em que o nome da coluna do componente de filtro não corresponde ao da instrução select
- Você quer poder filtrar dentro da consulta principal por questão de desempenho

Um exemplo concreto:

```sql
SELECT action, count(*) as times
FROM logs
WHERE
    action in {{ filter_values('action_type')|where_in }}
GROUP BY action
```

O filtro `where_in` converte a lista de valores de `filter_values('action_type')` em uma string adequada para uma expressão `IN`.

<a id="filters-for-a-specific-column"></a>

### Filtros de uma coluna específica

A macro `{{ get_filters() }}` retorna os filtros aplicados a uma coluna. Além de
retornar os valores (como faz `filter_values()`), a macro `get_filters()`
retorna o operador especificado na interface do Explore.

Isso é útil se:

- Você quer tratar mais do que o operador IN na sua cláusula SQL
- Você quer gerar condições SQL customizadas para um filtro
- Você quer poder filtrar dentro da consulta principal por questão de velocidade

**Atenção:** `filter.get('val')` retorna o valor bruto do filtro, sem escape. Em filtros com vários valores, use o filtro Jinja `|where_in`, que trata as aspas com segurança. Em operadores de valor único, como `LIKE`, faça escape das aspas simples antes de interpolar:

```sql
{%- if filter.get('op') == 'LIKE' -%}
    AND full_name LIKE '{{ filter.get('val') | replace("'", "''") }}'
{%- endif -%}
```

Um exemplo concreto:

```sql
 WITH RECURSIVE
    superiors(employee_id, manager_id, full_name, level, lineage) AS (
    SELECT
        employee_id,
        manager_id,
        full_name,
    1 as level,
    employee_id as lineage
    FROM
        employees
    WHERE
    1=1

    {# Render a blank line #}
    {%- for filter in get_filters('full_name', remove_filter=True) -%}

    {%- if filter.get('op') == 'IN' -%}
        AND
        full_name IN {{ filter.get('val')|where_in }}
    {%- endif -%}

    {%- if filter.get('op') == 'LIKE' -%}
        AND
        full_name LIKE '{{ filter.get('val') | replace("'", "''") }}'
    {%- endif -%}

    {%- endfor -%}
    UNION ALL
        SELECT
            e.employee_id,
            e.manager_id,
            e.full_name,
    s.level + 1 as level,
    s.lineage
        FROM
            employees e,
        superiors s
        WHERE s.manager_id = e.employee_id
    )

    SELECT
    employee_id, manager_id, full_name, level, lineage
    FROM
    superiors
    order by lineage, level
```

<a id="time-filter"></a>

### Filtro de tempo

A macro `{{ get_time_filter() }}` é a forma padrão de referenciar o intervalo de tempo selecionado
em um dataset virtual. Ela retorna um objeto `TimeFilter` cujas propriedades `from_expr` e `to_expr`
são expressões SQL totalmente formatadas para o início e o fim do intervalo — use-as
diretamente na cláusula `WHERE`, sem aspas.

Colocar o filtro dentro do dataset virtual (em vez de depender de ele ser aplicado
à consulta externa) também dá a muitos engines de banco a oportunidade de otimizar melhor a consulta.

A macro recebe os seguintes parâmetros:

- `column`: nome da coluna temporal. Deixe indefinido para referenciar o intervalo de tempo de um filtro nativo de
  intervalo de tempo do dashboard (quando houver).
- `default`: o valor padrão a usar se o filtro de tempo não estiver presente ou tiver o valor `No filter`
- `target_type`: o tipo temporal de destino como reconhecido pelo banco de destino (ex.: `TIMESTAMP`, `DATE` ou
  `DATETIME`). Se `column` estiver definido, o formato assume por padrão o tipo da coluna. Isso define
  o formato das propriedades `from_expr` e `to_expr` do objeto `TimeFilter` retornado.
- `strftime`: formatação com o método `strftime` de `datetime` para formatos de tempo customizados
  ([veja na documentação os códigos de formato válidos](https://docs.python.org/3/library/datetime.html#strftime-and-strptime-format-codes)).
  Quando definido, `target_type` é ignorado.
- `remove_filter`: quando true, marca o filtro como processado, removendo-o da consulta externa. Útil quando um
  filtro deve valer só para a consulta interna.

O retorno tem as seguintes propriedades:

- `from_expr`: o início do filtro de tempo (se houver)
- `to_expr`: o fim do filtro de tempo (se houver)
- `time_range`: o intervalo de tempo aplicado

Um exemplo concreto usando a tabela `logs` do metastore do Superset:

```
{% set time_filter = get_time_filter("dttm", remove_filter=True) %}
{% set from_expr = time_filter.from_expr %}
{% set to_expr = time_filter.to_expr %}
{% set time_range = time_filter.time_range %}
SELECT
  *,
  '{{ time_range }}' as time_range
FROM logs
{% if from_expr or to_expr %}WHERE 1 = 1
{% if from_expr %}AND dttm >= {{ from_expr }}{% endif %}
{% if to_expr %}AND dttm < {{ to_expr }}{% endif %}
{% endif %}
```

Supondo que estamos criando um gráfico de tabela com um simples `COUNT(*)` como métrica e um filtro de tempo `Last week` na
coluna `dttm`, isso renderizaria a seguinte consulta no Postgres (observe a formatação dos filtros temporais e
a ausência de filtros de tempo na consulta externa):

```
SELECT COUNT(*) AS count
FROM
  (SELECT *,
          'Last week' AS time_range
   FROM public.logs
   WHERE 1 = 1
     AND dttm >= TO_TIMESTAMP('2024-08-27 00:00:00.000000', 'YYYY-MM-DD HH24:MI:SS.US')
     AND dttm < TO_TIMESTAMP('2024-09-03 00:00:00.000000', 'YYYY-MM-DD HH24:MI:SS.US')) AS virtual_table
ORDER BY count DESC
LIMIT 1000;
```

Com o parâmetro `default`, a consulta com template pode ser simplificada, já que os extremos sempre estarão definidos
(para usar um intervalo fixo, você também pode usar algo como `default="2024-08-27 : 2024-09-03"`)

```
{% set time_filter = get_time_filter("dttm", default="Last week", remove_filter=True) %}
SELECT
  *,
  '{{ time_filter.time_range }}' as time_range
FROM logs
WHERE
  dttm >= {{ time_filter.from_expr }}
  AND dttm < {{ time_filter.to_expr }}
```

### Datasets

É possível consultar datasets físicos e virtuais usando a macro `dataset`. Isso é útil se você definiu colunas calculadas e métricas nos datasets e quer reutilizar a definição em consultas ad hoc no SQL Lab.

Para usar a macro, primeiro encontre o ID do dataset. Isso pode ser feito na tela que lista todos os datasets, passando o mouse sobre o dataset desejado e olhando a URL. Por exemplo, se a URL de um dataset for https://superset.example.org/explore/?dataset_type=table&dataset_id=42, o ID é 42.

Com o ID em mãos, você pode consultá-lo como se fosse uma tabela:

```sql
SELECT * FROM {{ dataset(42) }} LIMIT 10
```

Se quiser selecionar também as definições das métricas, além das colunas, passe um argumento nomeado adicional:

```sql
SELECT * FROM {{ dataset(42, include_metrics=True) }} LIMIT 10
```

Como as métricas são agregações, a expressão SQL resultante é agrupada por todas as colunas que não são métricas. Você pode especificar um subconjunto de colunas para agrupar:

```sql
SELECT * FROM {{ dataset(42, include_metrics=True, columns=["ds", "category"]) }} LIMIT 10
```

<a id="metrics"></a>

### Métricas

A macro `{{ metric('metric_key', dataset_id) }}` pode ser usada para obter a sintaxe SQL de uma métrica de um dataset. Isso serve a vários propósitos:

- Sobrescrever o rótulo da métrica no nível do gráfico
- Combinar várias métricas em um cálculo
- Obter a sintaxe de uma métrica no SQL Lab
- Reutilizar métricas entre datasets

Essa macro evita copiar/colar, permitindo centralizar a definição da métrica na camada de datasets.

O parâmetro `dataset_id` é opcional e, se não informado, o Superset usa o dataset atual do contexto (por exemplo, ao usar esta macro no Chart Builder, por padrão a `macro_key` é procurada no dataset que alimenta o gráfico).
O parâmetro pode ser usado no SQL Lab ou ao buscar uma métrica de outro dataset.

<a id="available-filters"></a>

## Filtros disponíveis

O Superset suporta os [filtros nativos do pacote de templates Jinja2](https://jinja.palletsprojects.com/en/stable/templates/#builtin-filters). Também foram implementados filtros customizados:

### Where In

Converte uma lista em uma instrução compatível com SQL. É útil com macros que retornam um array (por exemplo, a macro `filter_values`):

```
Dashboard filter with "First", "Second" and "Third" options selected
{{ filter_values('column') }} => ["First", "Second", "Third"]
{{ filter_values('column')|where_in }} => ('First', 'Second', 'Third')
```

Por padrão, este filtro retorna `()` (como string) quando o valor é nulo. O parâmetro `default_to_none` pode ser definido como `True` para retornar nulo nesse caso:

```
Dashboard filter without any value applied
{{ filter_values('column') }} => ()
{{ filter_values('column')|where_in(default_to_none=True) }} => None
```

### To Datetime

Carrega uma string como objeto `datetime`. É útil para fazer operações com datas. Por exemplo:

```
{% set from_expr = get_time_filter("dttm", strftime="%Y-%m-%d").from_expr %}
{% set to_expr = get_time_filter("dttm", strftime="%Y-%m-%d").to_expr %}
{% if (to_expr|to_datetime(format="%Y-%m-%d") - from_expr|to_datetime(format="%Y-%m-%d")).days > 100 %}
   do something
{% else %}
   do something else
{% endif %}
```

**Recursos**

- [Blog: Intro to Jinja Templating in Apache Superset](https://preset.io/blog/intro-jinja-templating-apache-superset/)
