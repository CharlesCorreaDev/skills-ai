# 🛡️ DBA Operações, Auditoria SQL, Zero-Downtime & Teradata

> **Autor:** Charles Corrêa · **Versão:** `0.0.3-beta.1`

## 1. Formato Padrão de Auditoria SQL & Schema

Ao auditar scripts `.sql`, schemas ou planos de execução, classifique cada achado em **4 níveis objetivos** (`CRITICAL`, `WARNING`, `SUGGESTION`, `INFO`) usando o formato:

```markdown
#### [CRITICAL] Full Table Scan na tabela `pedidos`
- **Local:** `relatorio_vendas.sql` linha 18
- **Atual:** `SELECT * FROM pedidos WHERE YEAR(criado_em) = 2026;`
- **Problema:** `YEAR()` na coluna indexada quebra SARGability e força varredura completa.
- **Correção:** `SELECT id, cliente_id, valor_total FROM pedidos WHERE criado_em >= '2026-01-01' AND criado_em < '2027-01-01';`
```

---

## 2. Migrações Zero-Downtime (Padrão Expand & Contract)

Alterar tabelas grandes com locks exclusivos derruba aplicações em produção. Siga sempre **4 fases**:

1. **Expand (Adição segura):**
   - Adicione a nova coluna como `NULL` (ou com default metadado rápido em PG 11+/MSSQL/MySQL 8+) sem reescrever a tabela.
   - Crie novos índices sem bloquear escrita:
     - **PostgreSQL:** `CREATE INDEX CONCURRENTLY idx_... ON tabela (col);` (fora de bloco `BEGIN/COMMIT`) e `SET lock_timeout = '3s';`.
     - **PostgreSQL FK/CHECK sem lock longo:** `ALTER TABLE ... ADD CONSTRAINT ... CHECK (...) NOT VALID;` seguido de `ALTER TABLE ... VALIDATE CONSTRAINT ...;`.
     - **MySQL 8+:** `ALGORITHM=INSTANT` ou `ALGORITHM=INPLACE, LOCK=NONE`.
     - **SQL Server (Enterprise/Azure):** `CREATE INDEX ... WITH (ONLINE = ON);`.
2. **Backfill em Lotes:**
   - Preencha dados antigos em pequenos lotes (`1.000`–`10.000` linhas por transação com pausa curta) para não saturar I/O, WAL/binlog ou Autovacuum.
3. **Switch (Aplicação):**
   - Atualize a aplicação para ler e gravar no novo formato; valide consistência.
4. **Contract (Limpeza):**
   - Só remova colunas/índices legados após janela segura de rollback e backup verificado.

---

## 3. Segurança Operacional, Backups (PITR) & TLS

- **TLS Obrigatório:** Exija conexões cifradas em produção (`sslmode=verify-full` no PostgreSQL, `Encrypt=True;TrustServerCertificate=False` no SQL Server, `--ssl-mode=VERIFY_IDENTITY` no MySQL).
- **Backup Antes de Refatorações:** Antes de qualquer `ALTER TABLE` estrutural ou migração em lote, gere snapshot/dump (`pg_dump`/`pg_basebackup`, `gbak`/`nbackup`, `mysqldump`/XtraBackup, `BACKUP DATABASE`).
- **PITR (Point-in-Time Recovery):** Habilite arquivamento contínuo de WAL (PG) ou binlogs/transaction logs (MySQL/MSSQL) para recuperar até o segundo exato antes de um erro humano.
- **Testes de Restauração:** Backup nunca testado em restore não é backup confiável.

---

## 4. Teradata SQL (Notas de Dialeto Analítico Corporativo)

Para ambientes **Teradata** (comuns em bancos, telecom e varejo enterprise):
- **Cláusulas próprias:** `QUALIFY` nativo sobre Window Functions, `SEL` (abreviação de `SELECT`), `SAMPLE n` para amostragem estatística e `TOP n`.
- **Chave Primária Física (`PRIMARY INDEX`):** Define a distribuição dos dados entre os **AMPs** (*Access Module Processors*). Escolha colunas com boa cardinalidade para evitar *AMP skew* (desbalanceamento de nós).
- **Tabelas Voláteis:** `CREATE VOLATILE TABLE ... ON COMMIT PRESERVE ROWS;` reside apenas em spool da sessão sem gravar no Data Dictionary permanente.
