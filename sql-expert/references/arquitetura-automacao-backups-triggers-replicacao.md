# 🏛️ Arquitetura de Banco, Backups, Events, Triggers & Replicação

> **Autor:** Charles Corrêa · **Versão:** `0.0.7-beta.1`

## 1. Arquitetura de Banco de Dados (Decisões Estruturais)

- **Escolha de Chaves Primárias:** Prefira `BIGINT GENERATED ALWAYS AS IDENTITY` ou **`UUIDv7`** (ordenado no tempo — evita fragmentação de páginas B-Tree causada por `UUIDv4` aleatório).
- **Tipos Monetários & Temporais:** Use **sempre** `NUMERIC(18,2)`/`DECIMAL` ou inteiros em centavos (`BIGINT`) para dinheiro — **jamais** `FLOAT`/`DOUBLE`; para datas/eventos use `TIMESTAMPTZ` em UTC.
- **Estratégias Multi-Tenant:**
  1. **Shared Table + `tenant_id` + RLS:** Melhor custo/escala para centenas/milhares de clientes (exige índice composto com `tenant_id` e Row-Level Security ativa).
  2. **Schema-per-Tenant:** Isolamento lógico intermediário (atenção ao limite de objetos no catálogo acima de ~1.000 schemas).
  3. **Database-per-Tenant:** Isolamento físico máximo e backup/restore individualizado (maior custo operacional).

---

## 2. Estratégia de Backups (3-2-1 + PITR) & Comandos Oficiais

Regra **3-2-1**: **3** cópias, **2** mídias distintas, **1** cópia *off-site*/imutável, **testada periodicamente em restore real**.

| SGBD | Backup Lógico | Backup Físico / Incremental / PITR |
| :--- | :--- | :--- |
| **PostgreSQL** | `pg_dump -Fc -Z 6 -f backup.dump db` | `pg_basebackup -D /bkp -Fp -Xs -P` + arquivamento WAL (`pgBackRest` / PITR contínuo; incremental nativo no PG 17+). |
| **Firebird (3–5)** | `gbak -b -v host:db.fdb backup.fbk` | `nbackup -B 0 db.fdb full.nbk` → `-B 1` / `-B 2` incremental físico sem parar o banco (paralelo no FB 5.0). |
| **MySQL / MariaDB** | `mysqldump --single-transaction --routines --triggers db > bkp.sql` | `mariabackup` / Percona XtraBackup + **binary logs** para PITR. |
| **SQL Server** | `BACPAC` / scripts | `BACKUP DATABASE db TO DISK = '...' WITH COMPRESSION, CHECKSUM;` + `BACKUP LOG` para PITR. |
| **SQLite** | `.dump` | `sqlite3 app.db ".backup 'app_safe.db'"` ou `VACUUM INTO 'app_safe.db';` (seguro com WAL ativo). |

---

## 3. Automação: Events, Jobs, Migrations & Triggers

### A. Events & Jobs Agendados
- **MySQL / MariaDB (`CREATE EVENT`):** Exige `SET GLOBAL event_scheduler = ON;` para executar expurgos, fechamentos ou agregações recorrentes no banco.
- **PostgreSQL (`pg_cron`):** Agenda `REFRESH MATERIALIZED VIEW CONCURRENTLY`, `DROP` de partições antigas e `VACUUM`/`ANALYZE` direto no banco.
- **SQL Server / Oracle:** **SQL Server Agent Jobs** e **`DBMS_SCHEDULER`** para rotinas de manutenção, índices e ETL interno.

### B. Migrations Seguras & Versionadas
- Use ferramentas com histórico auditável (**Flyway**, **Liquibase**, **Doctrine Migrations**, **Alembic**, **Rails Migrations**).
- Cada migração deve ter versão única, checksum imutável, execução **Expand & Contract** para zero-downtime e validação prévia via `python scripts/sql_linter.py --file <migration.sql> --strict`.

### C. Triggers: Quando Usar vs. Quando Evitar
- **Use para:** trilha de auditoria imutável (`INSERT` em tabela de histórico), normalização leve de campos em `BEFORE INSERT OR UPDATE` e invariantes críticas que nenhuma aplicação pode burlar.
- **Evite para:** regras de negócio complexas, chamadas HTTP/filas externas dentro da transação ou cascatas ocultas entre dezenas de triggers.
- **Exemplo Firebird (Auditoria resiliente com Transação Autônoma):**
  ```sql
  CREATE OR ALTER TRIGGER trg_pedidos_audit FOR pedidos
  ACTIVE AFTER UPDATE POSITION 0
  AS
  BEGIN
      IF (OLD.status IS DISTINCT FROM NEW.status) THEN
      IN AUTONOMOUS TRANSACTION DO
          INSERT INTO pedidos_audit (pedido_id, status_ant, status_novo, alterado_em)
          VALUES (NEW.id, OLD.status, NEW.status, CURRENT_TIMESTAMP);
  END
  ```

---

## 4. Replicação & Alta Disponibilidade (HA)

- **PostgreSQL:** *Streaming Replication* física (standby quente para failover automático via Patroni + read replica) e **Logical Replication** (`PUBLICATION`/`SUBSCRIPTION`) para replicação seletiva ou migração entre versões com mínimo downtime.
- **MySQL / MariaDB:** Replicação assíncrona/semi-síncrona via **GTID** ou **Group Replication / Galera Cluster** (multi-primary).
- **SQL Server:** **Always On Availability Groups (AG)** (síncrono para HA local, assíncrono para DR remoto).
- **Firebird 4.0 / 5.0:** Replicação nativa embutida (síncrona e assíncrona via journal de segmentos).
- **Regra de monitoramento:** Acompanhe continuamente o *replication lag* (bytes e segundos) e teste failover em ambiente controlado antes de confiar na HA.
