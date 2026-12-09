# 🗄️ SQL Expert (`v0.0.10-beta.1`)

> **Language / Idioma:** [🇧🇷 Português](README.md) | 🇺🇸 English
> **Author:** Charles Corrêa · **Version:** [`0.0.10-beta.1`](VERSION) (Beta) · **License:** MIT

Database-agnostic **Universal SQL Specialist** built to write, review, translate, tune execution plans, harden against SQL Injection, and guide cross-engine migrations across OLTP relational databases, OLAP/Lakehouse engines, and NoSQL/Key-Value stores.

---

## 🎯 Supported Engines & Dialects

- **Universal Standard:** ANSI SQL (DDL, DML, DQL, DCL, TCL, CTEs, Window Functions, `MERGE`).
- **OLTP Relational:** Firebird (`3.0`, `4.0`, `5.0`), PostgreSQL (`15`–`19`), MySQL (`8.x`/`8.4+`), MariaDB (`11.x`), SQL Server (`2019`/`2022`/`2025`) & Azure SQL, Oracle (`19c+`), SQLite (`3.47+`), IBM DB2, and Altibase.
- **Analytical, Big Data & Federation:** ClickHouse, Google BigQuery, Google Cloud SQL, Apache Spark SQL, Apache Doris, Apache Drill, and Apache Calcite / Avatica.
- **NoSQL / KV & Cloud Free:** MongoDB (MQL & Aggregation Pipeline), Redis (`HASH`, `ZSET`, `JSON`, `RediSearch`), **Apache Cassandra (CQL)**, and **AWS Free Tier Databases** (DynamoDB Always Free, RDS 12-month free tier, ElastiCache).
- **BI Tooling & Semantic Layers:** Apache Superset, Metabase, Power BI (Star Schema & Query Folding), Looker/Looker Studio, Grafana, Redash, Tableau, and **dbt**.
- **Data Libraries & ETL:** **Flow PHP** (`flow-php/flow`, DataFrames, Doctrine/PostgreSQL/Parquet/CSV/Excel), **DuckDB**, **Polars**, **SQLGlot**, Doctrine DBAL, OpenSpout, SQLAlchemy, and Drizzle/Kysely.

---

## 🛠️ Included CLI Tools

| File | Purpose |
| :--- | :--- |
| [`scripts/sql_linter.py`](scripts/sql_linter.py) | Audits SQL scripts for destructive statements without `WHERE`, `SELECT *`, injection patterns, and dialect gotchas (`--json`). |
| [`scripts/sql_translator.py`](scripts/sql_translator.py) | Translates common expressions across dialects (`firebird`, `postgresql`, `mysql`, `mssql`, `oracle`, `sqlite`). |
| [`templates/sql-padrao-seguro.sql`](templates/sql-padrao-seguro.sql) | Annotated patterns for keyset pagination, CTEs, Window Functions, `MERGE`, and parameterized queries. |

---

## Instalação / Installation

- **Linux / macOS:** `npx skills@latest add CharlesCorreaDev/skills-ai --skill=sql-expert` or copy `sql-expert/` into `~/.agents/skills/sql-expert`.
- **Windows (PowerShell):** `npx skills@latest add CharlesCorreaDev/skills-ai --skill=sql-expert` or `Copy-Item -Recurse -Force .\sql-expert "$HOME\.agents\skills\sql-expert"`.
