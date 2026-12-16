# Modelagem de Dados, Queries Otimizadas e Manutenção de Banco de Dados

> **Objetivo:** Guia prático para modelagem relacional, otimização de queries, migrações, observabilidade e manutenção de bancos de dados em produção.

---

## 🗃️ Modelagem de Dados Relacional

### Princípios de Normalização
| Forma Normal | Regra | Quando Aplicar |
|---|---|---|
| **1FN** | Atomosidade: cada célula valor único, sem arrays/repetição | Sempre |
| **2FN** | 1FN + dependência funcional total da PK (sem dependência parcial) | Chaves compostas |
| **3FN** | 2FN + sem dependência transitiva (não-chave → não-chave) | Sempre |
| **BCNF** | 3FN + todo determinante é chave candidata | Chaves candidatas múltiplas |
| **4FN** | Sem dependências multivaloradas independentes | Relacionamentos N:M complexos |
| **5FN** | Decomponível em joins sem perda | Casos raros, complexos |

> **Regra Prática:** Normalize até 3FN/BCNF. Desnormalize **após** medir necessidade (performance comprovada).

### Convenções de Naming
| Objeto | Convenção | Exemplo |
|---|---|---|
| **Tabelas** | snake_case, plural | `orders`, `order_items`, `users` |
| **Colunas** | snake_case | `created_at`, `user_id`, `total_amount` |
| **PK** | `id` (single) ou `table_id` | `id`, `order_id` |
| **FK** | `referenced_table_id` | `user_id`, `product_id` |
| **Índices** | `idx_table_column(s)` | `idx_orders_user_id`, `idx_orders_status_created` |
| **Constraints FK** | `fk_table_referenced` | `fk_orders_user_id` |
| **Constraints UK** | `uk_table_column(s)` | `uk_users_email` |
| **Sequences** | `seq_table_column` | `seq_orders_id` |
| **Triggers** | `trg_table_action` | `trg_orders_updated_at` |
| **Views** | `vw_context` | `vw_active_orders`, `vw_user_summary` |
| **Materialized Views** | `mv_context` | `mv_daily_sales_summary` |

### Tipos de Dados — Escolha Consciente
| Necessidade | Tipo Recomendado | Evite |
|---|---|---|
| **ID (PK)** | `BIGSERIAL` / `UUID` (gen_random_uuid()) | `SERIAL` (32-bit limit) |
| **Moeda/Valores** | `NUMERIC(19,4)` ou `DECIMAL(19,4)` | `FLOAT`, `REAL`, `MONEY` |
| **Timestamp** | `TIMESTAMPTZ` (UTC) | `TIMESTAMP` (sem timezone) |
| **Data** | `DATE` | `TIMESTAMP` para data apenas |
| **Boolean** | `BOOLEAN` | `CHAR(1)`, `INT` |
| **Enum (fixo)** | `ENUM` type ou `CHECK` + `SMALLINT` | `VARCHAR` solto |
| **JSON** | `JSONB` (indexável, binário) | `JSON` (texto), `TEXT` |
| **Texto curto** | `VARCHAR(n)` com limite realista | `TEXT` sem necessidade |
| **Texto longo** | `TEXT` | `VARCHAR(max)` |
| **Binário** | `BYTEA` | `BLOB` (legacy) |

---

## ⚡ Otimização de Queries

### Anatomia de uma Query Lenta
```sql
-- ❌ Ruim: SELECT *, sem índice, JOIN desnecessário
SELECT * FROM orders o
JOIN users u ON o.user_id = u.id
JOIN order_items oi ON o.id = oi.order_id
WHERE u.email = 'x@y.com' AND o.created_at > '2024-01-01';

-- ✅ Bom: Colunas específicas, índice composto, filtros primeiros
SELECT o.id, o.total, o.status, o.created_at
FROM orders o
WHERE o.user_id = (SELECT id FROM users WHERE email = 'x@y.com')
  AND o.created_at > '2024-01-01'
  AND o.status != 'cancelled'
ORDER BY o.created_at DESC
LIMIT 20;
```

### Checklist de Otimização
| Item | Verificação |
|---|---|
| **EXPLAIN ANALYZE** | Executou? `Seq Scan` → índice faltando |
| **Índices** | Colunas em WHERE/JOIN/ORDER BY cobertas? |
| **Seletividade** | Filtro mais seletivo primeiro no WHERE |
| **LIMIT** | Sempre usar em listas (pagination) |
| **SELECT *** | Evitar — lista colunas necessárias |
| **Funções em coluna** | `WHERE lower(email) = ?` → use `lower(email) = lower(?)` + expression index |
| **OR no WHERE** | Prefira `UNION ALL` ou `IN` |
| **Subquery correlacionada** | Prefira `JOIN` ou `LATERAL JOIN` |
| **DISTINCT** | Necessário? Muitas vezes indica JOIN malfeito |
| **OFFSET alto** | Use keyset pagination (`WHERE id > last_id`) |

### Índices — Estratégia
| Tipo | Quando Usar | Exemplo |
|---|---|---|
| **B-Tree (padrão)** | Igualdade, range, ORDER BY | `CREATE INDEX idx_orders_user_created ON orders(user_id, created_at DESC);` |
| **Partial** | Subconjunto frequente | `CREATE INDEX idx_orders_pending ON orders(user_id) WHERE status='pending';` |
| **Expression** | Função na query | `CREATE INDEX idx_users_lower_email ON users(lower(email));` |
| **Composite** | Múltiplas colunas (ordem importa!) | `idx_orders_user_status_created (user_id, status, created_at)` |
| **Covering (INCLUDE)** | Index-only scan | `CREATE INDEX idx_orders_user_total ON orders(user_id) INCLUDE (total, status);` |
| **GIN** | JSONB, arrays, full-text | `CREATE INDEX idx_orders_meta ON orders USING GIN (metadata);` |
| **BRIN** | Tabelas gigantes, dados ordenados fisicamente | `CREATE INDEX idx_orders_created_brin ON orders USING BRIN (created_at);` |

### Armadilhas Comuns
| Armadilha | Sintoma | Solução |
|---|---|---|
| **N+1 Queries** | Loop fazendo query por item | `JOIN` + `GROUP BY` / `jsonb_agg` / `IN` + batch |
| **Índice não usado** | `Seq Scan` no EXPLAIN | Tipos compatíveis? Função na coluna? Estatísticas desatualizadas (`ANALYZE`) |
| **Lock contention** | Deadlocks, waits | Ordem consistente de locks; transações curtas; `NOWAIT`/`SKIP LOCKED` |
| **Tabela inchada (bloat)** | Tamanho >> dados reais | `VACUUM (FULL, ANALYZE)` ou `pg_repack`; autovacuum tuned |
| **Estatísticas desatualizadas** | Plano ruim | `ANALYZE` automático (autovacuum) ou manual |

---

## 🔄 Migrações (Migrations)

### Princípios
| Princípio | Descrição |
|---|---|
| **Imutáveis** | Migration aplicada nunca muda (nova migration para corrigir) |
| **Reversíveis** | `UP` + `DOWN` testados; `DOWN` restaura estado exato |
| **Idempotentes** | Reaplicar não quebra (`IF NOT EXISTS`, `DROP IF EXISTS`) |
| **Pequenas** | Uma mudança lógica por migration |
| **Ordenadas** | Timestamp/sequencial no nome (`20240115_103000_add_user_email_idx.sql`) |
| **Transacionais** | Cada migration em transação (rollback automático em falha) |

### Template de Migration
```sql
-- migrations/20240115_103000_add_order_status_check.sql
-- UP
BEGIN;

-- 1. Add constraint (valida dados existentes primeiro)
DO $$
BEGIN
    IF NOT EXISTS (
        SELECT 1 FROM pg_constraint 
        WHERE conname = 'ck_orders_status_valid'
    ) THEN
        ALTER TABLE orders 
        ADD CONSTRAINT ck_orders_status_valid 
        CHECK (status IN ('pending','confirmed','shipped','delivered','cancelled'));
    END IF;
END $$;

-- 2. Backfill dados legados (se necessário)
UPDATE orders SET status = 'pending' WHERE status IS NULL;

-- 3. NOT NULL (após backfill)
ALTER TABLE orders ALTER COLUMN status SET NOT NULL;

COMMIT;

-- DOWN
BEGIN;
ALTER TABLE orders DROP CONSTRAINT IF EXISTS ck_orders_status_valid;
ALTER TABLE orders ALTER COLUMN status DROP NOT NULL;
COMMIT;
```

### Ferramentas Recomendadas
| Ferramenta | Linguagem | Destaque |
|---|---|---|
| **golang-migrate** | Go/CLI | Simples, versionado, up/down, DSN |
| **Flyway** | Java/CLI | Enterprise, callbacks, repeatable |
| **Alembic** | Python/SQLAlchemy | Integração ORM, autogenerate |
| **Prisma Migrate** | TypeScript/Prisma | Type-safe, schema.prisma |
| **Knex Migrate** | Node.js | Query builder integrado |
| **golang-migrate + Atlas** | Go/CLI | Declarativo, diff schema, lint |

---

## 📊 Observabilidade e Manutenção

### Métricas Essenciais (PostgreSQL)
| Métrica | Query | Alerta |
|---|---|---|
| **Conexões ativas** | `SELECT count(*) FROM pg_stat_activity WHERE state='active';` | > 80% max_connections |
| **Queries lentas** | `SELECT * FROM pg_stat_statements WHERE mean_time > 1000 ORDER BY mean_time DESC LIMIT 10;` | mean_time > 1s |
| **Índices não usados** | `SELECT * FROM pg_stat_user_indexes WHERE idx_scan = 0 AND schemaname='public';` | Existe não-PK não usado |
| **Tabelas com bloat** | `SELECT * FROM pgstattuple('tabela') WHERE dead_tuple_percent > 20;` | dead_tuple_percent > 20% |
| **Locks aguardando** | `SELECT * FROM pg_locks WHERE NOT granted;` | > 0 por > 5s |
| **Replication lag** | `SELECT pg_wal_lsn_diff(pg_current_wal_lsn(), replay_lsn) FROM pg_stat_replication;` | > 100MB |
| **Autovacuum ativo** | `SELECT * FROM pg_stat_progress_vacuum;` | Rodando? |

### Rotinas de Manutenção
| Rotina | Frequência | Comando |
|---|---|---|
| **ANALYZE** | Contínuo (autovacuum) | `ANALYZE [tabela];` |
| **VACUUM** | Contínuo (autovacuum) | `VACUUM (ANALYZE) [tabela];` |
| **VACUUM FULL** | Mensal/trimestral (janela) | `VACUUM FULL (ANALYZE) [tabela];` |
| **REINDEX** | Trimestral | `REINDEX TABLE [tabela];` |
| **pg_repack** | Mensal (online, sem lock) | `pg_repack -t tabela -d db` |
| **Backup lógico** | Diário | `pg_dump -Fc -d db > backup.dump` |
| **Backup físico (PITR)** | Contínuo (WAL archiving) | `pg_basebackup` + WAL archive |
| **Teste restore** | Mensal | `pg_restore -d test_db backup.dump` |

### Autovacuum Tuning (PostgreSQL 14+)
```sql
-- Configuração recomendada para produção
ALTER SYSTEM SET autovacuum_vacuum_scale_factor = 0.05;  -- 5% (padrão 20%)
ALTER SYSTEM SET autovacuum_vacuum_threshold = 50;
ALTER SYSTEM SET autovacuum_analyze_scale_factor = 0.02;
ALTER SYSTEM SET autovacuum_analyze_threshold = 50;
ALTER SYSTEM SET autovacuum_max_workers = 4;
ALTER SYSTEM SET autovacuum_naptime = '30s';
ALTER SYSTEM SET vacuum_cost_limit = 2000;
ALTER SYSTEM SET vacuum_cost_delay = '2ms';
SELECT pg_reload_conf();
```

---

## 🔐 Segurança e Compliance

### Princípios
- **Least Privilege:** Roles com permissões mínimas (`SELECT`, `INSERT`, `UPDATE` apenas tabelas necessárias)
- **Row Level Security (RLS):** `ALTER TABLE tabela ENABLE ROW LEVEL SECURITY;`
- **Column-level encryption:** `pgcrypto` para PII (`pgp_sym_encrypt`, `pgp_sym_decrypt`)
- **Auditoria:** `pgaudit` extension para log de DDL/DML sensível
- **Conexão:** Somente TLS (`sslmode=verify-full`)

### Exemplo RLS
```sql
CREATE POLICY user_isolation ON orders
    FOR ALL TO app_role
    USING (user_id = current_setting('app.current_user_id')::bigint);
    
-- Na conexão da aplicação:
SET app.current_user_id = '123';
```

---

## 📚 Referências

- **PostgreSQL Documentation** — postgresql.org/docs
- **Use The Index, Luke** — use-the-index-luke.com (Markus Winand)
- **PostgreSQL Performance Tuning** — Hans-Jürgen Schönig
- **Database Internals** — Alex Petrov
- **Designing Data-Intensive Applications** — Martin Kleppmann
- **pgMustard** — pgmustard.com (análise EXPLAIN)
- **pgMustard** — pgmustard.com (análise EXPLAIN)
- **pganalyze** — pganalyze.com (monitoramento)
- **pgMustard** — pgmustard.com (análise EXPLAIN)