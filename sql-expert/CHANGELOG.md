# Changelog

## [0.0.12-beta.1] - 2026-12-10

### Fixed
- Regra **Zero Janelas Novas & Execução Sequencial** (Windows/Linux/macOS) e `headless-shim` (`CREATE_NO_WINDOW`) em scripts Python (#8, #9).

Todas as mudanças notáveis da skill `sql-expert` serão documentadas neste arquivo seguindo o padrão [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/) e [Semantic Versioning 2.0.0](https://semver.org/lang/pt-BR/).

## [0.0.11-beta.1] - 2026-12-10

### Adicionado
- **Conhecimento Legado Firebird 1.5–2.5 (`references/firebird-25-e-legado.md`):**
  - Arquitetura (`SuperServer`, `Classic`, `SuperClassic`, ODS `11.2`, `Dialect 1` vs `Dialect 3`, migração `gbak`).
  - Tabela de compatibilidade (`BOOLEAN`, `GEN_ID` / `NEXT VALUE FOR`, `FIRST/SKIP` vs `ROWS`, `EXECUTE BLOCK`, `TYPE OF COLUMN`, `IN AUTONOMOUS TRANSACTION DO`, `MON$`/`RDB$`).

## [0.0.10-beta.1] - 2026-12-09

### Adicionado
- **Guia Completo Supabase (`references/supabase-postgres-sdk-e-php.md`):**
  - Arquitetura PostgreSQL + PostgREST + Supavisor (`6543` Transaction vs. `5432` Session) + Realtime, Segurança (RLS com `(SELECT auth.uid())`, `anon` vs. `service_role`, Security Advisor) e Observability.
  - Referência de SDKs (`@supabase/supabase-js`, `@supabase/ssr` + Middleware, `supabase-py`, REST/Management API, `supabase` CLI) e ecossistema PHP (**`rafaelwendel/phpsupabase`**, **`GridPHP` Supabase Admin CRUD Builder** e PHP PDO PostgreSQL com `ATTR_EMULATE_PREPARES`).
- Atualização de `SKILL.md`, `README.md`, `README.en.md`, `references/fontes-oficiais.md` e `VERSION` (`0.0.10-beta.1`).

---

## [0.0.9-beta.1] - 2026-12-09

### Adicionado
- **Guia de Apache Cassandra (CQL) & AWS Free Tier Databases (`references/cassandra-cql-e-aws-free-databases.md`):**
  - **Apache Cassandra (CQL):** arquitetura masterless, `NetworkTopologyStrategy`, consistência ajustável (`LOCAL_QUORUM`, $R+W>RF$), modelagem *Query-First* (Partition Key + Clustering Columns + bucketing temporal), SAI (Cassandra 5.0+), TTL, LWT (Paxos) e anti-patterns (`ALLOW FILTERING`, `LOGGED BATCH` cross-partition, tombstones).
  - **AWS Free Tier Databases (`aws.amazon.com/pt/free/database/`) & Ferramentas Online:** matriz detalhada separando **Always Free** (DynamoDB 25 GB / 25 WCU / 25 RCU), **12 Meses Grátis** (RDS 750h/mês Single-AZ `t3.micro`/`t4g.micro` + 20 GB SSD, ElastiCache 750h/mês), **Free Trials** (Keyspaces, DocumentDB, Timestream, MemoryDB) e comparativo de **bancos DBaaS/serverless online** (Supabase, Neon, Cloudflare D1, Turso, TiDB Cloud Serverless, MongoDB Atlas M0, Upstash, OCI Always Free, GCP BigQuery/Firestore, Azure Cosmos DB e playgrounds SQL com regra LGPD).
- Atualização de `SKILL.md`, `README.md`, `README.en.md`, `references/fontes-oficiais.md` e `VERSION` (`0.0.9-beta.1`).

---

## [0.0.8-beta.1] - 2026-12-09

### Adicionado
- **Guia de Magalu Cloud (DBaaS / Object Storage) & SQL no Kubernetes (`references/magalu-cloud-dbaas-e-kubernetes-sql.md`):**
  - Cobertura do **Magalu Cloud DBaaS** (MySQL e PostgreSQL gerenciados no Brasil, multi-zona, failover, snapshots, `mgc dbaas`, Object Storage S3-compatível, VPC/Turia IAM e residência LGPD).
  - Guia de **Bancos SQL no Kubernetes**: DBaaS na VPC vs. Operators (**CloudNativePG**, MySQL/MariaDB Operator), `StatefulSet`, PVCs `Retain`, pooler PgBouncer/ProxySQL e backups contínuos S3.
- Atualização de `SKILL.md`, `README.md`, `README.en.md`, `references/fontes-oficiais.md` e `VERSION` (`0.0.8-beta.1`).

---

## [0.0.7-beta.1] - 2026-12-09

### Adicionado
- **Guia de LGPD Brasileira, Privacidade Mundial & Prevenção de Vazamentos (`references/privacidade-lgpd-global-e-prevencao-vazamentos.md`):**
  - LGPD (Lei nº 13.709/2018), GDPR/CCPA, pseudonimização vs. anonimização, direito ao esquecimento preservando integridade fiscal e tabela completa de **"O Que NÃO Fazer"** contra vazamentos.
- **Guia de Arquitetura de Banco, Backups, Events, Migrations, Triggers & Replicação (`references/arquitetura-automacao-backups-triggers-replicacao.md`):**
  - Arquitetura de chaves (`UUIDv7` vs `UUIDv4`), tipos monetários, multi-tenancy, backups 3-2-1 + PITR (`pg_dump`/`pg_basebackup`, `gbak`/`nbackup`, `mysqldump`/`mariabackup`, `BACKUP DATABASE`, SQLite `.backup`), `CREATE EVENT`/`pg_cron`/`DBMS_SCHEDULER`, migrations versionadas, triggers (PG/Firebird autônomo) e replicação/HA.
- Atualização de `SKILL.md`, `README.md`, `README.en.md` e `VERSION` (`0.0.7-beta.1`).

---

## [0.0.6-beta.1] - 2026-12-09

### Adicionado
- **Subagente Dedicado 9 — Especialista em Segurança & Compliance SQL** em `SKILL.md` (consolidando topologia em **10 Subagentes Funcionais**).
- **Novo Guia `references/seguranca-e-compliance-sql.md`:**
  - Blindagem contra SQL Injection (bind parameters + whitelist de identificadores), segregação de papéis (`app_ro`, `app_rw`, `db_migrator`), Row-Level Security (RLS) multi-tenant, TLS `verify-full`, TDE/KMS/envelope encryption, mascaramento LGPD e auditoria (`pgaudit`/`SEC$`).
- Atualização de `SKILL.md`, `README.md`, `README.en.md` e `VERSION` (`0.0.6-beta.1`).

---

## [0.0.5-beta.1] - 2026-12-09

### Adicionado
- **Subagente Dedicado 8 — Especialista em Otimização, Tuning & Escalabilidade** em `SKILL.md` (expandindo a topologia para 9 subagentes funcionais).
- **Novo Guia `references/otimizacao-e-escalabilidade.md`:**
  - Leitura de planos de execução por SGBD (`EXPLAIN (ANALYZE, BUFFERS, WAL)`, `SET PLAN ON`/`RDB$PROFILER`, `STATISTICS IO, TIME`, `DBMS_XPLAN`, `EXPLAIN QUERY PLAN`).
  - Estratégias de escalabilidade: Connection Pooling (`PgBouncer`, `ProxySQL`), Particionamento Declarativo (Range/List/Hash + Partition Pruning), Read Replicas & tratamento de *replication lag*, Sharding & offload analítico, contenção/locks/`SKIP LOCKED`/`fillfactor` (HOT updates) e cache multicamada com proteção contra *Cache Stampede*.
- Atualização de `SKILL.md`, `README.md`, `README.en.md` e `VERSION` (`0.0.5-beta.1`).

---

## [0.0.4-beta.1] - 2026-12-09

### Adicionado
- **Guia de Drivers de Banco de Dados, Conexões Seguras & DTOs (`references/drivers-conectores-e-dto.md`):**
  - Cobertura de **PHP PDO**, **Python DB-API 2.0 (PEP 0249)**, **Go `database/sql`**, **.NET ADO.NET**, **Java JDBC / Google Apps Script JDBC**, **Ruby on Rails Active Record** e padrão **DTO (Data Transfer Object)** imutável com exemplos parametrizados.
- Atualização de `SKILL.md`, `README.md`, `README.en.md`, `references/fontes-oficiais.md` e `VERSION` (`0.0.4-beta.1`).

---

## [0.0.3-beta.1] - 2026-12-09

### Adicionado
- **Guia de Operações DBA, Auditoria Estruturada, Zero-Downtime & Teradata (`references/dba-operacoes-e-migracoes-zero-downtime.md`):**
  - Relatório padrão de auditoria SQL/schema em 4 severidades (`CRITICAL`, `WARNING`, `SUGGESTION`, `INFO`).
  - Migrações Zero-Downtime (**Expand & Contract** com `CONCURRENTLY`/`NOT VALID`/`ONLINE`/`INSTANT`), PITR, TLS obrigatório e notas de dialeto **Teradata**.
- **Guia de Servidores MCP de Banco, Analytics Tracking & Data Reports (`references/mcps-db-agentes-e-analytics-reports.md`):**
  - Padrões de segurança para MCPs de banco (*Read-Only Default*, validação AST, limites de saída e *tier-gated approval*) + catálogo curado (`Postgres DBA`, `PG Analytics`, `SqlAugur`, `DBPilot`, `dbatools`, `DBackup`, `Oracle DBA Agentic Skills`, `Teradata MCP`, `Redis MCP`, `dba-architect`, `dbeast`, `openocta-db-ops-skills`).
  - Disciplina de **Analytics Tracking** (esquema de eventos, UTM e auditoria de captura), **Data Reporting** executivo (`MoM`/`YoY`, coortes, *freshness*) e QA multi-agente.
- Atualização de `SKILL.md`, `README.md`, `README.en.md`, `references/fontes-oficiais.md` e `VERSION` (`0.0.3-beta.1`).

---

## [0.0.2-beta.1] - 2026-12-09

### Adicionado
- **Guia de Ferramentas de BI & Camada Semântica (`references/bi-e-camada-semantica.md`):**
  - Cobertura de **Apache Superset** (integrado com `apache-superset-expert`), **Metabase**, **Microsoft Power BI** (Star Schema & Query Folding), **Looker / Looker Studio**, **Grafana** (`$__timeFilter`, `$__interval`), **Redash**, **Tableau** e **dbt** (`staging → intermediate → marts`).
- **Guia de Bibliotecas de Dados & ETL (`references/bibliotecas-dados-e-flow-php.md`):**
  - Documentação completa do **Flow PHP** (`flow-php/flow`, DataFrames em streaming, `etl-adapter-postgresql`, `etl-adapter-doctrine`, `doctrine-dbal-bulk`, `etl-adapter-parquet`, `arrow-ext`, `pg-query-ext`), além de **DuckDB**, **Polars**, **SQLGlot**, **OpenSpout**, **Doctrine DBAL**, **SQLAlchemy** e **Drizzle/Kysely**.
- Atualização de `SKILL.md`, `README.md`, `README.en.md`, `references/fontes-oficiais.md` e `VERSION` (`0.0.2-beta.1`).

---

## [0.0.1-beta.1] - 2026-12-09

### Adicionado
- Lançamento inicial em estágio **Beta (`0.0.1-beta.1` / `beta 0.0.0.1`)** da suíte **SQL Expert**, autoria de **Charles Corrêa**.
- Cobertura unificada independente de banco de dados em **9 guias modulares (`references/`)**:
  - ANSI SQL completo (DDL, DML, DQL, DCL, TCL, CTEs recursivas, Window Functions, `MERGE`, paginação keyset).
  - **Firebird 3.0, 4.0 e 5.0** (`INT128`, `DECFLOAT`, `TIME ZONE`, `SKIP LOCKED`, índices parciais, tabelas `RDB$`/`MON$`/`SEC$`/`PLG$`) e guia completo de armadilhas na migração **Firebird → PostgreSQL** (MVCC/VACUUM, `SUSPEND`/`RETURN NEXT`, blocos anônimos, pacotes, transações por conexão).
  - **PostgreSQL 15–19** (`JSON_TABLE`, `MERGE ... RETURNING`, AIO, `uuidv7()`, `REPACK CONCURRENTLY`, `pg_plan_advice`, `IGNORE NULLS`), **MySQL**, **MariaDB** e **SQLite 3.47+**.
  - **SQL Server (v15/2019, v16/2022, v17/2025)**, **Azure SQL**, **Oracle 19c+**, **IBM DB2** e **Altibase**.
  - **ClickHouse**, **Google BigQuery**, **Google Cloud SQL**, **Apache Spark SQL**, **Apache Doris**, **Apache Drill** e **Apache Calcite / Avatica**.
  - Equivalências práticas **SQL ↔ MongoDB** e **SQL ↔ Redis**.
- Scripts Python 3.9+ stdlib determinísticos:
  - `scripts/sql_linter.py`: auditor estático de segurança e boas práticas (detecta `DELETE`/`UPDATE` sem `WHERE`, `SELECT *`, `DROP`/`TRUNCATE`, concatenação insegura e hints específicos de dialeto).
  - `scripts/sql_translator.py`: assistente determinístico de tradução entre dialetos (paginação `FIRST/SKIP` ↔ `TOP` ↔ `LIMIT/OFFSET` ↔ `FETCH FIRST`, `NVL`/`IFNULL`/`COALESCE`, concatenadores `||`/`+`, `IIF`/`CASE`, `GEN_ID`/sequences).
- Documentação bilíngue (`README.md` e `README.en.md`), `install.md` e templates SQL seguros em `templates/`.
