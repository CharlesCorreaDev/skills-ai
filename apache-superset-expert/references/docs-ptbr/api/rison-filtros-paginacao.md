# Parâmetro `q`: Rison, filtros, ordenação e paginação

[← API](README.md)

Os endpoints de listagem (`GET /api/v1/<recurso>/`), `_info`, `related` e `distinct` recebem um único parâmetro de query chamado **`q`**, codificado em [Rison](https://github.com/Nanonid/rison) — um formato compacto, parecido com JSON, pensado para caber em URLs. O Flask-AppBuilder (base da API) também aceita **JSON** no `q` quando o Rison falha no parse (`FAB_API_ALLOW_JSON_QS = True`, o padrão), o que facilita clientes em linguagens sem biblioteca Rison.

## Estrutura (`get_list_schema`)

| Chave | Tipo | Descrição |
|---|---|---|
| `columns` / `select_columns` | array de string | Colunas a retornar |
| `filters` | array de `{col, opr, value}` | Filtros (combinados com AND) |
| `order_column` | string | Coluna de ordenação |
| `order_direction` | `asc` \| `desc` | Direção |
| `page` | inteiro | Página, **começando em 0** |
| `page_size` | inteiro | Itens por página (limitado por `FAB_API_MAX_PAGE_SIZE`, padrão 100) |
| `keys` | array | Metadados extras: `list_columns`, `order_columns`, `label_columns`, `description_columns`, `list_title`, `none` |

A resposta das listagens traz `count` (total de registros que batem com o filtro), `ids` e `result`.

## Rison × JSON

| Rison | JSON equivalente |
|---|---|
| `(page:0,page_size:25)` | `{"page":0,"page_size":25}` |
| `!(a,b)` | `["a","b"]` |
| `!t` / `!f` / `!n` | `true` / `false` / `null` |
| `'texto com espaço'` | `"texto com espaço"` |
| `'it!'s'` | `"it's"` (`!` escapa `'` e `!`) |

Exemplo — dashboards cujo título contém "vendas", ordenados pela última alteração:

```text
Rison:
(filters:!((col:dashboard_title,opr:ct,value:vendas)),order_column:changed_on_delta_humanized,order_direction:desc,page:0,page_size:25)

JSON:
{"filters":[{"col":"dashboard_title","opr":"ct","value":"vendas"}],"order_column":"changed_on_delta_humanized","order_direction":"desc","page":0,"page_size":25}
```

```bash
curl -G "$SUPERSET_URL/api/v1/dashboard/" \
  -H "Authorization: Bearer $TOKEN" \
  --data-urlencode "q=(filters:!((col:dashboard_title,opr:ct,value:vendas)),page:0,page_size:25)"
```

> Sempre aplique URL-encoding ao valor de `q` (`--data-urlencode`, `urlencode`, `encodeURIComponent`, etc.).

## Operadores de filtro

Operadores padrão do Flask-AppBuilder (nem todos valem para todas as colunas):

| `opr` | Significado |
|---|---|
| `eq` / `neq` | Igual / diferente |
| `gt` / `lt` | Maior / menor que |
| `ct` / `nct` | Contém / não contém (case-insensitive em muitos bancos) |
| `sw` / `nsw` | Começa / não começa com |
| `ew` / `new` | Termina / não termina com |
| `rel_o_m` / `nrel_o_m` | Relação um-para-muitos igual / diferente (ex.: `col:database,opr:rel_o_m,value:1`) |
| `rel_m_m` | Relação muitos-para-muitos (ex.: `col:owners,opr:rel_m_m,value:5`) |

O Superset também registra **filtros customizados** por recurso (ex.: `dashboard_is_favorite`, `title_or_slug`, `chart_all_text`, `dashboard_tags`…). Para descobrir exatamente quais colunas e operadores um recurso aceita na sua versão:

```bash
curl -G "$SUPERSET_URL/api/v1/dashboard/_info" \
  -H "Authorization: Bearer $TOKEN" \
  --data-urlencode "q=(keys:!(filters))"
```

A resposta traz `filters` com, para cada coluna, a lista `[{name, operator}]` suportada.

## Paginando tudo

```text
page = 0
repita:
    resp = GET /api/v1/chart/?q=(page:{page},page_size:100)
    processa resp.result
    se (page + 1) * 100 >= resp.count: pare
    page += 1
```

Todos os [exemplos de cliente](exemplos/) trazem uma função de paginação pronta.

## Outros usos de `q`

| Endpoint | Exemplo de `q` |
|---|---|
| `GET /<recurso>/export/` | `!(1,2,3)` — lista de IDs a exportar (retorna ZIP) |
| `DELETE /<recurso>/` (bulk) | `!(10,11)` — IDs a excluir |
| `GET /<recurso>/related/<col>` | `(filter:joao,page:0,page_size:20)` |
| `GET /<recurso>/distinct/<col>` | `(filter:abc)` |
| `GET /chart/favorite_status/` | `!(1,2,3)` |
