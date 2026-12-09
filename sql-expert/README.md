# 🗄️ SQL Expert (`v0.0.10-beta.1`)

> **Idioma / Language:** 🇧🇷 Português | [🇺🇸 English](README.en.md)
> **Autor:** Charles Corrêa · **Versão:** [`0.0.10-beta.1`](VERSION) (Beta) · **Licença:** MIT

Especialista universal em **SQL independente de banco de dados**, projetado para escrever, revisar, traduzir, otimizar planos de execução, blindar contra SQL Injection e conduzir migrações entre motores relacionais (OLTP), analíticos (OLAP/Lakehouse) e modelos NoSQL/Key-Value.

---

## 🎯 Bancos & Motores Cobertos

- **Padrão Universal:** ANSI SQL (DDL, DML, DQL, DCL, TCL, CTEs, Window Functions, `MERGE`).
- **Relacionais OLTP:** Firebird (`3.0`, `4.0`, `5.0`), PostgreSQL (`15`–`19`), MySQL (`8.x`/`8.4+`), MariaDB (`11.x`), SQL Server (`2019`/`2022`/`2025`) & Azure SQL, Oracle (`19c+`), SQLite (`3.47+`), IBM DB2 e Altibase.
- **Analíticos, Big Data & Federação:** ClickHouse, Google BigQuery, Google Cloud SQL, Apache Spark SQL, Apache Doris, Apache Drill, Apache Calcite / Avatica e **Teradata**.
- **Operações DBA, QA & MCPs DB:** Auditoria estruturada (`CRITICAL`/`WARNING`/`SUGGESTION`/`INFO`), migrações *Zero-Downtime* (Expand & Contract), PITR, TLS, Analytics Tracking, Data Reports e padrões seguros de servidores MCP de banco (`Postgres DBA`, `PG Analytics`, `SqlAugur`, `DBPilot`, `dbatools`, `DBackup`, `Oracle DBA Agentic Skills`, `Teradata MCP`, `Redis MCP`).
- **Equivalências NoSQL / KV & Cloud Free:** MongoDB (MQL & Aggregation Pipeline), Redis (`HASH`, `ZSET`, `JSON`, `RediSearch`), **Apache Cassandra (CQL)** e **AWS Free Tier Databases** (DynamoDB Always Free, RDS 12 meses, ElastiCache).
- **Ferramentas de BI & Camada Semântica:** Apache Superset, Metabase, Power BI (Star Schema & Query Folding), Looker/Looker Studio, Grafana, Redash, Tableau e **dbt**.
- **Bibliotecas de Dados, Drivers & DTOs:** **Flow PHP** (`flow-php/flow`), **DuckDB**, **Polars**, **SQLGlot**, **PHP PDO**, **Python PEP 0249**, **Go `database/sql`**, **.NET ADO.NET**, **Java/Apps Script JDBC**, **Rails Active Record** e padrão **DTO** imutável.

---

## 🛠️ Utilitários CLI Inclusos

| Arquivo | Função |
| :--- | :--- |
| [`scripts/sql_linter.py`](scripts/sql_linter.py) | Audita queries SQL para detectar comandos destrutivos sem `WHERE`, `SELECT *`, risco de injeção e anti-patterns (`--json` suportado). |
| [`scripts/sql_translator.py`](scripts/sql_translator.py) | Traduz expressões comuns entre dialetos (`firebird`, `postgresql`, `mysql`, `mssql`, `oracle`, `sqlite`). |
| [`templates/sql-padrao-seguro.sql`](templates/sql-padrao-seguro.sql) | Modelos comentados de paginação keyset, CTEs, Window Functions, `MERGE` e queries parametrizadas. |

---

## 📚 Guias de Referência (`references/`)

1. [Fundamentos ANSI SQL](references/ansi-sql-fundamentos.md)
2. [Firebird 3.0–5.0 & Migração para PostgreSQL](references/firebird-3-4-5-e-migracao.md)
3. [PostgreSQL 15–19, MySQL, MariaDB & SQLite](references/postgres-mysql-mariadb-sqlite.md)
4. [SQL Server 15–17, Azure SQL, Oracle 19c+, IBM DB2 & Altibase](references/mssql-oracle-db2-altibase.md)
5. [ClickHouse, BigQuery, Spark SQL, Doris, Drill & Calcite](references/olap-clickhouse-bigquery-spark-doris-drill-calcite.md)
6. [Ferramentas de BI, Camada Semântica & Modelagem Star Schema](references/bi-e-camada-semantica.md)
7. [Bibliotecas de Dados & ETL (Flow PHP, DuckDB, Polars, SQLGlot)](references/bibliotecas-dados-e-flow-php.md)
8. [Drivers de Banco, Conexões Seguras & DTOs](references/drivers-conectores-e-dto.md)
9. [Equivalências SQL ↔ MongoDB & Redis](references/nosql-mongodb-e-redis.md)
10. [Matriz de Portabilidade entre Dialetos](references/matriz-portabilidade-dialetos.md)
11. [Performance, SARGability & Segurança](references/performance-tuning-e-seguranca.md)
12. [Otimização Profunda, Tuning & Escalabilidade](references/otimizacao-e-escalabilidade.md)
13. [Segurança, Blindagem SQL, RLS & Compliance LGPD](references/seguranca-e-compliance-sql.md)
14. [LGPD (Brasil), Privacidade Mundial & Prevenção de Vazamentos](references/privacidade-lgpd-global-e-prevencao-vazamentos.md)
15. [Arquitetura de Banco, Backups, Events, Triggers & Replicação](references/arquitetura-automacao-backups-triggers-replicacao.md)
16. [DBA Operações, Zero-Downtime & Teradata](references/dba-operacoes-e-migracoes-zero-downtime.md)
17. [Magalu Cloud DBaaS & SQL no Kubernetes](references/magalu-cloud-dbaas-e-kubernetes-sql.md)
18. [Servidores MCP de Banco, Analytics Tracking & Data Reports](references/mcps-db-agentes-e-analytics-reports.md)
19. [Apache Cassandra (CQL) & AWS Free Tier Databases](references/cassandra-cql-e-aws-free-databases.md)
20. [Supabase (PostgreSQL, RLS, Supavisor, SDKs & PHP)](references/supabase-postgres-sdk-e-php.md)
21. [Fontes Oficiais](references/fontes-oficiais.md)

---

## Instalação / Installation

> Para o guia detalhado por agente (`Antigravity`, `Claude Code`, `Cursor`, `Gemini CLI`, `Codex`), consulte [`install.md`](install.md).

### 🐧 Linux
```bash
git clone https://github.com/CharlesCorreaDev/skills-ai.git
cp -r skills-ai/sql-expert ~/.agents/skills/sql-expert
# ou via CLI de skills:
npx skills@latest add CharlesCorreaDev/skills-ai --skill=sql-expert
```

### 🍎 macOS
```bash
git clone https://github.com/CharlesCorreaDev/skills-ai.git
cp -r skills-ai/sql-expert ~/.agents/skills/sql-expert
# ou via CLI de skills:
npx skills@latest add CharlesCorreaDev/skills-ai --skill=sql-expert
```

### 🪟 Windows (PowerShell)
```powershell
git clone https://github.com/CharlesCorreaDev/skills-ai.git
Copy-Item -Recurse -Force .\skills-ai\sql-expert "$HOME\.agents\skills\sql-expert"
# ou via CLI de skills:
npx skills@latest add CharlesCorreaDev/skills-ai --skill=sql-expert
```
