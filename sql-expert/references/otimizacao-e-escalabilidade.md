# 🚀 Otimização Profunda, Tuning & Escalabilidade de Bancos SQL

> **Autor:** Charles Corrêa · **Versão:** `0.0.5-beta.1`

Escalar um banco de dados exige atuar em quatro frentes em ordem de retorno: **(1) Query & Plano de Execução**, **(2) Índices & Estrutura**, **(3) Pooling, Concorrência & Cache** e **(4) Particionamento, Réplicas & Sharding**.

---

## 1. Leitura de Planos de Execução por SGBD

| SGBD | Comando / Ferramenta Oficial | O Que Observar Primeiro |
| :--- | :--- | :--- |
| **PostgreSQL** | `EXPLAIN (ANALYZE, BUFFERS, WAL)` | `Seq Scan` em tabela grande, `actual rows` vs `rows` estimado (estatísticas desatualizadas → `ANALYZE`), `shared read` alto, `Sort Method: external merge Disk` (`work_mem` insuficiente). |
| **Firebird (3–5)** | `SET PLAN ON;` + `MON$IO_STATS` + `RDB$PROFILER` (`5.0`) | `NATURAL` scan onde deveria haver `INDEX (...)`, leituras não indexadas elevadas e procedimentos PSQL lentos no Profiler. |
| **MySQL / MariaDB** | `EXPLAIN ANALYZE` (`8.0.18+`) / `EXPLAIN FORMAT=JSON` | `type: ALL` (full scan), `Using temporary; Using filesort`, cardinalidade estimada errada. |
| **SQL Server** | `SET STATISTICS IO, TIME ON;` + Actual Execution Plan | *Key Lookup* repetitivo (falta `INCLUDE`), *Implicit Conversion* (destrói SARGability), *Spills to TempDB* e *Wait Stats* (`LCK_*`, `PAGEIOLATCH_*`). |
| **Oracle 19c+** | `DBMS_XPLAN.DISPLAY_CURSOR(NULL, NULL, 'ALLSTATS LAST')` | `TABLE ACCESS FULL`, *Nested Loops* com `A-Rows` gigante vs `E-Rows` pequeno. |
| **SQLite** | `EXPLAIN QUERY PLAN` | `SCAN tabela` vs `SEARCH tabela USING INDEX` / `USING COVERING INDEX`. |
| **ClickHouse** | `EXPLAIN indexes = 1` + `system.query_log` | Quantidade de *granules* lidos vs filtrados pela `ORDER BY` (Sorting Key). |

---

## 2. Arquitetura de Escalabilidade (Vertical → Horizontal)

### A. Connection Pooling (Obrigatório em Alta Concorrência)
- Abrir 1 conexão física por requisição satura CPU e memória de processos/threads do SGBD.
- **PostgreSQL:** Use **PgBouncer** em modo `transaction` (ou pooler nativo da aplicação como HikariCP/PDO persistent/sql.DB bem dimensionado).
- **MySQL / MariaDB:** **ProxySQL** para multiplexação de conexões e split automático de leitura/escrita.
- **Dimensionamento inicial:** `connections ≈ (núcleos_CPU * 2) + discos_efetivos` por instância de banco, não milhares de conexões ociosas.

### B. Particionamento Declarativo (Tabelas > Dezenas de Milhões de Linhas)
- **Range por Data (`TIMESTAMPTZ` / `DATE`):** Ideal para pedidos, logs, eventos e extratos financeiros. Garante **Partition Pruning** (o otimizador lê só os meses consultados) e retenção instantânea via `DROP`/`DETACH PARTITION` (sem gerar bloat nem travar Autovacuum com `DELETE` em massa).
- **List / Hash:** List para segregação por `tenant_id` / região; Hash para distribuir carga uniformemente em tabelas sem chave temporal natural.

### C. Réplicas de Leitura (*Read Replicas*) & CQRS Leve
- Direcione dashboards de BI, relatórios e endpoints de listagem pesada para **réplicas assíncronas**.
- **Atenção ao *Replication Lag*:** Após um `INSERT`/`UPDATE` crítico (ex.: usuário acabou de editar o perfil ou pagar um pedido), leia imediatamente do **primário** (*read-your-own-writes*) ou devolva o DTO recém-gravado sem reconsultar a réplica.

### D. Sharding & Motores Analíticos Dedicados
- **Regra pragmática:** Antes de implementar *sharding* horizontal manual em aplicação OLTP (que quebra `JOIN`s e transações ACID cross-shard), esgote: tuning de índices → particionamento → read replicas → offload analítico para **ClickHouse / BigQuery / Apache Doris / DuckDB**.
- Quando o *sharding* for inevitável (ou em engines distribuídas como Citus/Teradata/Doris), escolha uma **Shard Key** presente em quase todas as queries com alta cardinalidade para evitar *hot shards* (*data skew*).

### E. Contenção, Locks & MVCC em Alta Carga
- **Transações Curtas:** Nunca faça chamadas HTTP, envio de e-mail ou espera de usuário entre `BEGIN` e `COMMIT`.
- **Filas sem Bloqueio:** Use `SKIP LOCKED` (PostgreSQL, Firebird 5.0+, MySQL 8+, Oracle) ou `WITH (ROWLOCK, READPAST)` (SQL Server).
- **Prevenção de Deadlocks:** Sempre bloqueie/atualize múltiplos registros na **mesma ordem determinística** (ex.: `ORDER BY id ASC`).
- **Updates Frequentes no PostgreSQL:** Ajuste `fillfactor` (ex.: `70`–`85`) para favorecer **HOT updates** (*Heap-Only Tuples*) sem reescrever índices quando colunas indexadas não mudam.

### F. Cache Multicamada & Materialização
- **Materialized Views:** Pré-calcule agregações pesadas de BI (`REFRESH MATERIALIZED VIEW CONCURRENTLY` no PG).
- **Redis Cache-Aside:** Proteja chaves quentes contra *Cache Stampede* usando TTL com *jitter* aleatório e trava curta (*singleflight*/mutex) na recomputação.
