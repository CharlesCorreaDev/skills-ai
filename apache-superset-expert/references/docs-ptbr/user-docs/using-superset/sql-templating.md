<a id="sql-templating"></a>

# Templates SQL

O Superset suporta [templates Jinja](https://jinja.palletsprojects.com/) em consultas do SQL Lab e em datasets virtuais. Isso permite escrever SQL dinâmico, que responde a filtros, ao contexto do usuário e a parâmetros de URL.

> **Nota:** os templates SQL precisam ser habilitados pelo administrador com a feature flag `ENABLE_TEMPLATE_PROCESSING`.
> Para opções avançadas de configuração, veja o [Guia de configuração de templates SQL](../../admin-docs/configuration/sql-templating.md).

<a id="using-jinja-in-calculated-columns"></a>

## Usando Jinja em colunas calculadas

As macros Jinja estão disponíveis nas expressões de colunas calculadas do editor de datasets — não só em consultas do SQL Lab e datasets virtuais. Isso permite que expressões de coluna referenciem o usuário atual ou o contexto dinâmico.

**Exemplo: coluna calculada restrita ao usuário**

```sql
CASE WHEN sales_rep = '{{ current_username() }}' THEN amount ELSE 0 END
```

**Exemplo: exibição condicional conforme o papel**

Como `current_user_roles()` retorna uma lista Python, teste a pertinência ao papel com uma condicional
Jinja no momento do template, em vez de comparar com a representação em string da lista:

```sql
{% if 'Finance' in current_user_roles() %}revenue{% else %}NULL{% endif %} AS finance_revenue
```

> **Nota:** a feature flag `ENABLE_TEMPLATE_PROCESSING` precisa ser habilitada pelo administrador para que o Jinja em colunas calculadas funcione.

<a id="basic-usage"></a>

## Uso básico

Os templates Jinja usam chaves duplas `{{ }}` para expressões e `{% %}` para blocos de lógica.

<a id="using-parameters"></a>

### Usando parâmetros

Você pode definir parâmetros no SQL Lab pelo menu **Parameters**, em JSON:

```json
{
  "my_table": "sales",
  "start_date": "2024-01-01"
}
```

Depois, referencie-os na consulta:

```sql
SELECT *
FROM {{ my_table }}
WHERE order_date >= '{{ start_date }}'
```

<a id="conditional-logic"></a>

### Lógica condicional

Use os blocos de lógica do Jinja para SQL condicional:

```sql
SELECT *
FROM orders
WHERE 1 = 1
{% if start_date %}
  AND order_date >= '{{ start_date }}'
{% endif %}
{% if end_date %}
  AND order_date < '{{ end_date }}'
{% endif %}
```

<a id="available-macros"></a>

## Macros disponíveis

O Superset oferece macros nativas para casos de uso comuns.

<a id="user-context"></a>

### Contexto do usuário

| Macro                        | Descrição                                   |
| ---------------------------- | ------------------------------------------- |
| `{{ current_username() }}`   | Retorna o nome de usuário logado            |
| `{{ current_user_id() }}`    | Retorna o ID da conta do usuário logado     |
| `{{ current_user_email() }}` | Retorna o e-mail do usuário logado          |
| `{{ current_user_roles() }}` | Retorna um array com os papéis do usuário   |

**Exemplo: filtragem de linhas por usuário**

```sql
SELECT *
FROM sales_data
WHERE sales_rep = '{{ current_username() }}'
```

Quando essas macros de contexto de usuário aparecem nas regras de segurança em nível de linha de um dataset,
as sugestões de valores de coluna e as anotações baseadas em gráficos incluem os predicados de RLS
renderizados em suas chaves de cache. Usuários que compartilham um template de regra não compartilham
esses resultados em cache quando os predicados renderizados diferem.

**Exemplo: acesso por papel**

```sql
SELECT *
FROM users
WHERE role IN {{ current_user_roles()|where_in }}
```

<a id="filter-values"></a>

### Valores de filtros

Acesse nas consultas os valores dos filtros de dashboards e gráficos:

| Macro                           | Descrição                                 |
| ------------------------------- | ----------------------------------------- |
| `{{ filter_values('column') }}` | Retorna os valores do filtro como lista   |
| `{{ get_filters('column') }}`   | Retorna os filtros com seus operadores    |

**Exemplo: usando valores de filtro**

```sql
SELECT product, SUM(revenue) as total
FROM sales
WHERE region IN {{ filter_values('region')|where_in }}
GROUP BY product
```

O filtro `where_in` converte a lista para o formato SQL: `('value1', 'value2', 'value3')`.
Sinais de porcentagem são preservados como dados literais: `{{ ['50%', '%%']|where_in }}` é renderizado
como `('50%', '%%')`, e não como padrão `LIKE`.

<a id="time-filters"></a>

### Filtros de tempo

`get_time_filter()` é a forma padrão de referenciar o intervalo de tempo selecionado em um dataset virtual.
Retorna um objeto `TimeFilter` com `from_expr` e `to_expr` — expressões SQL já formatadas,
que devem ser usadas diretamente em cláusulas `WHERE`, sem aspas.

| Macro                             | Descrição                                               |
| --------------------------------- | ------------------------------------------------------- |
| `{{ get_time_filter('column') }}` | Retorna o filtro de tempo com `from_expr` e `to_expr`   |

**Exemplo: dataset virtual filtrado por tempo**

```sql
{% set time_filter = get_time_filter("order_date", default="Last 7 days") %}
SELECT *
FROM orders
WHERE order_date >= {{ time_filter.from_expr }}
  AND order_date < {{ time_filter.to_expr }}
```

<a id="url-parameters"></a>

### Parâmetros de URL

Passe valores customizados pela query string da URL:

```sql
SELECT *
FROM orders
WHERE country = '{{ url_param('country') }}'
```

Acesse com: `superset.example.com/sqllab?country=US`

<a id="reusing-dataset-definitions"></a>

### Reutilizando definições de datasets

Consulte datasets existentes pelo ID:

```sql
-- Query a dataset (ID 42) as a table
SELECT * FROM {{ dataset(42) }} LIMIT 100

-- Include computed metrics
SELECT * FROM {{ dataset(42, include_metrics=True) }}
```

Reutilize definições de métricas entre consultas:

```sql
SELECT
  category,
  {{ metric('total_revenue') }} as revenue
FROM sales
GROUP BY category
```

<a id="testing-templates-in-sql-lab"></a>

## Testando templates no SQL Lab

Algumas variáveis, como `filter_values()`, só funcionam quando há filtros aplicados a partir de dashboards ou gráficos. Para testar no SQL Lab:

**Opção 1: defina parâmetros de teste**

Adicione ao menu Parameters:

```json
{
  "_filters": [{ "col": "region", "op": "IN", "val": ["US", "EU"] }]
}
```

**Opção 2: use `{% set %}`**

```sql
{% set start_date = "2024-01-01" %}
SELECT * FROM orders WHERE date >= '{{ start_date }}'
```

<a id="common-patterns"></a>

## Padrões comuns

<a id="dynamic-table-selection"></a>

### Seleção dinâmica de tabela

```sql
{% set table_name = url_param('table') or 'default_table' %}
SELECT * FROM {{ table_name }}
```

<a id="user-specific-data-access"></a>

### Acesso a dados por usuário

```sql
SELECT *
FROM sensitive_data
WHERE department IN (
  SELECT department
  FROM user_permissions
  WHERE username = '{{ current_username() }}'
)
```

<a id="time-based-partitioning"></a>

### Particionamento por tempo

```sql
{% set time_filter = get_time_filter("event_date", remove_filter=True) %}
SELECT *
FROM events
WHERE event_date >= {{ time_filter.from_expr }}
  AND event_date < {{ time_filter.to_expr }}
```

Usar `remove_filter=True` aplica o filtro na consulta interna, para melhor desempenho.

<a id="tips"></a>

## Dicas

- Use o filtro `|where_in` para converter listas em cláusulas SQL `IN`
- Use `|tojson` para serializar arrays como strings JSON
- Teste as consultas com valores de parâmetros explícitos antes de depender do contexto de filtros
- Para necessidades de template complexas, pergunte ao administrador sobre macros Jinja customizadas
- **O Format SQL entende Jinja**: o botão "Format SQL" do SQL Lab preserva corretamente a sintaxe de template `{{ }}` e `{% %}` e aplica o dialeto SQL do banco selecionado ao formatar.

**Recursos**

- [Guia do administrador: configuração de templates SQL](../../admin-docs/configuration/sql-templating.md)
- [Blog: Intro to Jinja Templating in Apache Superset](https://preset.io/blog/intro-jinja-templating-apache-superset/)
