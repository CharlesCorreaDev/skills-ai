# ⚙️ Bibliotecas de Dados & ETL (Flow PHP, DuckDB, Polars, SQLGlot)

> **Autor:** Charles Corrêa · **Versão:** `0.0.2-beta.1`

Além de escrever SQL puro, engenheiros de dados e backend combinam bibliotecas especializadas para **ETL com memória controlada**, **processamento colunar/Parquet**, **consultas analíticas locais** e **transpilação AST de dialetos**.

---

## 1. Flow PHP (`flow-php/flow` — Framework de Dados & ETL em PHP)

> **Site & Docs:** [flow-php.com/documentation](https://flow-php.com/documentation/) · **GitHub:** [github.com/flow-php/flow](https://github.com/flow-php/flow)

O **Flow PHP** é um framework de processamento de dados e ETL fortemente tipado para PHP (equivalente conceitual a Spark/Polars/Pandas para PHP), operando sobre uma API **DataFrame** em *streaming* via generators com pegada de memória previsível (*bounded memory* + *spill-to-disk* automático em sorts, joins e group-bys).

### Principais Componentes & Adaptadores
- **Core (`flow-php/etl`):** `DataFrame`, `Schema`, `Constraints`, `Filter`, `Select/Drop`, `Rename`, `Join`, `Group By`, `Aggregations`, `Pivot`, `Window Functions`, `Sort`, `Partitioning`, `Caching` e formato nativo `Floe`.
- **Adaptadores de Banco & SQL:**
  - `flow-php/etl-adapter-postgresql` & `flow-php/postgresql` (extração e carga de alta escala no PostgreSQL + extensão opcional `pg-query-ext`).
  - `flow-php/etl-adapter-doctrine` & `flow-php/doctrine-dbal-bulk` (integração com Doctrine DBAL evitando inserts ORM linha-a-linha).
- **Adaptadores Colunares & Arquivos:** `Parquet` (`flow-php/etl-adapter-parquet`, `arrow-ext` em Rust), `CSV`, `Excel`, `Google Sheets`, `JSON`, `XML`, `HTTP`, `ChartJS`, além de bridges para **S3**, **Azure**, **SFTP** e **Symfony PostgreSQL Bundle**.

### Exemplo Conceitual: SQL / Doctrine / PostgreSQL → Transformação → Parquet
```bash
composer require flow-php/etl flow-php/etl-adapter-doctrine flow-php/etl-adapter-parquet
```

```php
<?php
use function Flow\ETL\DSL\{df, ref, lit};
use function Flow\ETL\Adapter\Doctrine\from_dbal_queries;
use function Flow\ETL\Adapter\Parquet\to_parquet;

df()
    ->read(from_dbal_queries(
        $connection,
        'SELECT id, cliente_id, status, valor_total, criado_em FROM pedidos WHERE criado_em >= :inicio ORDER BY id',
        ['inicio' => '2026-01-01']
    ))
    ->filter(ref('status')->equals(lit('PAGO')))
    ->select('id', 'cliente_id', 'valor_total', 'criado_em')
    ->write(to_parquet(__DIR__ . '/mart_pedidos_pagos.parquet'))
    ->run();
```

### Complemento no Ecossistema PHP para Dados & SQL
- **PDO / Doctrine DBAL:** Sempre com *prepared statements* e `PDO::ATTR_EMULATE_PREPARES => false` quando suportado.
- **Laravel Query Builder / Eloquent:** Para volumes altos, evite `->get()` em massa; use `->cursor()` (lazy generator) ou `->chunkById(1000)` para paginação keyset em lotes.
- **OpenSpout (`openspout/openspout`):** Leitura/escrita em streaming de XLSX/CSV/ODS sem estourar memória PHP.

---

## 2. Bibliotecas Modernas em Python & Node.js/TypeScript

| Biblioteca | Linguagem | Especialidade Principal |
| :--- | :--- | :--- |
| **DuckDB** ([duckdb.org](https://duckdb.org/docs/)) | Python / Node / CLI / C++ | Engine SQL OLAP *in-process* (sem servidor). Lê e junta **Parquet, CSV, JSON, Arrow, PostgreSQL e SQLite** diretamente com SQL completo (CTEs, Window Functions, `QUALIFY`, `ASOF JOIN`). |
| **Polars** ([docs.pola.rs](https://docs.pola.rs/)) | Python / Rust / Node | DataFrames colunares multi-thread baseados em Apache Arrow com *lazy execution*, *predicate pushdown* e suporte a `SQLContext`. |
| **SQLGlot** ([sqlglot.com](https://sqlglot.com/)) | Python | Parser e transpilador AST puro Python entre +20 dialetos SQL (PostgreSQL, BigQuery, Spark, ClickHouse, DuckDB, T-SQL, Oracle, MySQL, SQLite) + análise de linhagem de colunas. |
| **PyArrow / Pandas / SQLAlchemy** | Python | Interoperabilidade Arrow/Parquet, pools de conexão e *prepared statements* (`text(...).bindparams(...)`). |
| **Drizzle ORM / Kysely / Prisma** | TypeScript / Node.js | Query builders *type-safe* com parâmetros bind automáticos (eliminam SQL Injection por construção). |
| **Arquero** | JS / TypeScript | Manipulação tabular em memória inspirada em dplyr para Node.js e browsers. |

### Exemplo Rápido: DuckDB Lendo Parquet Gerado pelo Flow PHP
```python
import duckdb

res = duckdb.sql("""
    SELECT cliente_id, COUNT(*) AS pedidos, SUM(valor_total) AS receita
    FROM read_parquet('mart_pedidos_pagos.parquet')
    GROUP BY cliente_id
    ORDER BY receita DESC
    LIMIT 20
""").fetchall()
```
