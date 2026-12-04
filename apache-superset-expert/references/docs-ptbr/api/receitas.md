# Receitas da API

[← API](README.md)

Exemplos em `curl` (assumem `$SUPERSET_URL`, `$TOKEN` e, para escritas, `$CSRF` + `cookies.txt` — veja [autenticacao.md](autenticacao.md)). Para o mesmo fluxo em código, use os clientes de [Python](exemplos/python.md), [PHP](exemplos/php.md), [Node.js](exemplos/nodejs.md), [Go](exemplos/go.md) ou [Rust](exemplos/rust.md) — todos expõem `request(método, caminho, ...)`.

```bash
# variáveis auxiliares usadas abaixo
AUTH=(-H "Authorization: Bearer $TOKEN")
WRITE=(-b cookies.txt -H "X-CSRFToken: $CSRF" -H "Referer: $SUPERSET_URL" -H "Content-Type: application/json")
```

## 1. Dados de um gráfico salvo

```bash
# JSON (usa o query_context salvo com o gráfico)
curl -s "${AUTH[@]}" "$SUPERSET_URL/api/v1/chart/123/data/?format=json"

# CSV, forçando ir à fonte (ignora cache)
curl -s "${AUTH[@]}" "$SUPERSET_URL/api/v1/chart/123/data/?format=csv&force=true" -o grafico.csv

# Aplicando os valores padrão dos filtros de um dashboard
curl -s "${AUTH[@]}" "$SUPERSET_URL/api/v1/chart/123/data/?filters_dashboard_id=10"
```

> Se o gráfico foi criado antes do Superset salvar `query_context`, a resposta é `400`. Abra e salve o gráfico novamente no Explore.

## 2. Consulta ad hoc via `POST /api/v1/chart/data`

Monta a consulta do zero sobre um dataset (sem precisar de gráfico salvo):

```bash
curl -s "${AUTH[@]}" "${WRITE[@]}" -X POST "$SUPERSET_URL/api/v1/chart/data" -d '{
  "datasource": {"id": 42, "type": "table"},
  "queries": [{
    "columns": ["uf"],
    "metrics": [{"expressionType": "SQL", "sqlExpression": "SUM(valor)", "label": "total"}],
    "filters": [{"col": "ano", "op": "==", "val": 2026}],
    "orderby": [[{"expressionType": "SQL", "sqlExpression": "SUM(valor)", "label": "total"}, false]],
    "row_limit": 1000
  }],
  "result_format": "json",
  "result_type": "full"
}'
```

`result_format`: `json`, `csv`, `xlsx`, `arrow`. `result_type`: `full`, `results`, `query` (retorna só o SQL gerado), `samples`, `columns`…

## 3. SQL Lab

```bash
# síncrono
curl -s "${AUTH[@]}" "${WRITE[@]}" -X POST "$SUPERSET_URL/api/v1/sqllab/execute/" \
  -d '{"database_id": 1, "schema": "public", "sql": "SELECT uf, SUM(valor) FROM vendas GROUP BY 1", "runAsync": false, "queryLimit": 5000}'

# assíncrono (requer Celery + RESULTS_BACKEND): a resposta traz query.resultsKey
curl -s "${AUTH[@]}" "${WRITE[@]}" -X POST "$SUPERSET_URL/api/v1/sqllab/execute/" \
  -d '{"database_id": 1, "sql": "SELECT ...", "runAsync": true, "client_id": "abc123xyz"}'
curl -s "${AUTH[@]}" -G "$SUPERSET_URL/api/v1/sqllab/results/" --data-urlencode "q=(key:'RESULTS_KEY')"

# estimar custo / formatar SQL
curl -s "${AUTH[@]}" "${WRITE[@]}" -X POST "$SUPERSET_URL/api/v1/sqllab/format_sql/" -d '{"sql": "select a,b from t where x=1"}'
```

O usuário precisa da permissão `can_execute_sql_query on SQLLab` e de acesso ao banco (`database_access`).

## 4. Criar um dataset

```bash
# físico
curl -s "${AUTH[@]}" "${WRITE[@]}" -X POST "$SUPERSET_URL/api/v1/dataset/" \
  -d '{"database": 1, "schema": "public", "table_name": "vendas"}'

# virtual (SQL)
curl -s "${AUTH[@]}" "${WRITE[@]}" -X POST "$SUPERSET_URL/api/v1/dataset/" \
  -d '{"database": 1, "schema": "public", "table_name": "vw_vendas_uf", "sql": "SELECT uf, SUM(valor) total FROM vendas GROUP BY uf"}'

# sincronizar colunas após mudança na tabela
curl -s "${AUTH[@]}" "${WRITE[@]}" -X PUT "$SUPERSET_URL/api/v1/dataset/42/refresh"
```

## 5. Exportar e importar (backup / promoção entre ambientes)

```bash
# exportar dashboards 1, 2 e 3 (com gráficos, datasets e bancos)
curl -s "${AUTH[@]}" -G "$SUPERSET_URL/api/v1/dashboard/export/" --data-urlencode "q=!(1,2,3)" -o dashboards.zip

# exportar TUDO
curl -s "${AUTH[@]}" "$SUPERSET_URL/api/v1/assets/export/" -o tudo.zip

# importar em outro ambiente (multipart); senhas de bancos via "passwords"
curl -s "${AUTH[@]}" -b cookies.txt -H "X-CSRFToken: $CSRF" -H "Referer: $SUPERSET_URL" \
  -X POST "$SUPERSET_URL/api/v1/dashboard/import/" \
  -F "formData=@dashboards.zip" \
  -F "overwrite=true" \
  -F 'passwords={"databases/Producao.yaml": "senha_do_banco"}'
```

## 6. Incorporar (embed) um dashboard

```bash
# 1) habilitar embedding no dashboard 10 e definir domínios permitidos
curl -s "${AUTH[@]}" "${WRITE[@]}" -X POST "$SUPERSET_URL/api/v1/dashboard/10/embedded" \
  -d '{"allowed_domains": ["https://portal.suaempresa.com.br"]}'
# => result.uuid é o ID usado no SDK e no guest token

# 2) gerar guest token (no SEU backend)
curl -s "${AUTH[@]}" "${WRITE[@]}" -X POST "$SUPERSET_URL/api/v1/security/guest_token/" -d '{
  "user": {"username": "cliente_123"},
  "resources": [{"type": "dashboard", "id": "UUID-DO-PASSO-1"}],
  "rls": [{"clause": "cliente_id = 123"}]
}'
```

Pré-requisitos no `superset_config.py`: `FEATURE_FLAGS = {"EMBEDDED_SUPERSET": True}`, `GUEST_ROLE_NAME` com as permissões de leitura, e CORS/`TALISMAN_CONFIG` permitindo o domínio do portal.

## 7. Regra de RLS

```bash
curl -s "${AUTH[@]}" "${WRITE[@]}" -X POST "$SUPERSET_URL/api/v1/rowlevelsecurity/" -d '{
  "name": "Filial POA vê só POA",
  "filter_type": "Regular",
  "tables": [42],
  "subjects": [7],
  "clause": "filial = '\''POA'\''",
  "group_key": "filial"
}'
```

`filter_type`: `Regular` (aplica a regra a quem está em `subjects`) ou `Base` (aplica a todos, **exceto** quem está em `subjects`). Regras com o mesmo `group_key` são combinadas com OR; grupos diferentes, com AND.

## 8. Aquecer cache (ex.: após carga do DW)

```bash
curl -s "${AUTH[@]}" "${WRITE[@]}" -X PUT "$SUPERSET_URL/api/v1/dataset/warm_up_cache" \
  -d '{"db_name": "dw", "table_name": "vendas", "dashboard_id": 10}'

curl -s "${AUTH[@]}" "${WRITE[@]}" -X PUT "$SUPERSET_URL/api/v1/chart/warm_up_cache" \
  -d '{"chart_id": 123, "dashboard_id": 10}'
```

## 9. Auditoria

```bash
# últimas ações (requer permissão em Log)
curl -s "${AUTH[@]}" -G "$SUPERSET_URL/api/v1/log/" \
  --data-urlencode "q=(order_column:dttm,order_direction:desc,page:0,page_size:50)"

# atividade recente do usuário atual
curl -s "${AUTH[@]}" "$SUPERSET_URL/api/v1/log/recent_activity/"
```
