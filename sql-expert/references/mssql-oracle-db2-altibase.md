# 🏢 SQL Server (v15–v17 / Azure SQL), Oracle 19c+, IBM DB2 & Altibase

> **Autor:** Charles Corrêa · **Versão:** `0.0.1-beta.1`

## 1. Microsoft SQL Server (2019 / 2022 / 2025) & Azure SQL

| Versão | Recursos Chave em T-SQL & Engine |
| :--- | :--- |
| **SQL Server 2019 (v15)** | Intelligent Query Processing (Batch Mode on Rowstore, Table Variable Deferred Compilation), UTF-8 nativo em `CHAR`/`VARCHAR`, `STRING_AGG` (desde 2017). |
| **SQL Server 2022 (v16)** | `IS [NOT] DISTINCT FROM` (comparação *null-safe*), `GENERATE_SERIES()`, `GREATEST()`/`LEAST()`, `DATETRUNC()`, `DATE_BUCKET()`, Parameter Sensitive Plan (PSP) optimization, Azure Synapse Link. |
| **SQL Server 2025 (v17)** | Tipo nativo **`VECTOR`** + `VECTOR_DISTANCE()` + índice **DiskANN**, **`AI_GENERATE_EMBEDDINGS`**, tipo **`JSON`** nativo, funções **RegEx** nativas em T-SQL, **Optimized Locking** (reduz bloqueios e escalação de locks), compressão de backup **`ZSTD`**. |

- **Idiomatismos T-SQL:**
  - Identificadores: `[tabela]` ou `"tabela"` (`QUOTED_IDENTIFIER ON`).
  - Paginação: `SELECT TOP (10) ...` ou ANSI `ORDER BY id OFFSET 20 ROWS FETCH NEXT 10 ROWS ONLY`.
  - Retorno de DML: `OUTPUT INSERTED.id, DELETED.status` (antes do `VALUES` ou `WHERE`).
  - Lateral Join: `CROSS APPLY` (`INNER`) e `OUTER APPLY` (`LEFT`).
  - **Azure SQL / Cloud SQL for SQL Server:** Atenção a limites de DTUs/vCores, *read-scale out* (`ApplicationIntent=ReadOnly`) e ausência de acesso direto ao filesystem local (use Azure Blob Storage / GCS para backups).

---

## 2. Oracle Database (19c+)

- **Tabela dummy:** `SELECT SYSTIMESTAMP FROM DUAL;` (obrigatório `FROM DUAL` antes do Oracle 23ai).
- **Paginação moderna (12c+/19c):** `ORDER BY id OFFSET 20 ROWS FETCH NEXT 10 ROWS ONLY` (evite o legado `ROWNUM <= 10` em queries com `ORDER BY` sem subquery).
- **Hierarquias:** Suporta tanto `WITH RECURSIVE` (11gR2+ recursive subquery factoring) quanto `START WITH ... CONNECT BY PRIOR ...`.
- **Null handling:** `NVL(a, b)`, `NVL2(x, se_nao_nulo, se_nulo)` ou `COALESCE(a, b)` (ANSI — preferível por fazer curto-circuito).
- **JSON (19c+):** `JSON_VALUE()`, `JSON_QUERY()`, `JSON_TABLE()` e dot-notation (`tabela.col_json.campo`) em colunas `BLOB`/`CLOB`/`VARCHAR2` com constraint `IS JSON`.
- **Atenção crítica:** No Oracle clássico, **string vazia `''` equivale a `NULL`**! Nunca escreva `WHERE col = ''` — use `WHERE col IS NULL`.

---

## 3. IBM DB2

- **Tabela dummy:** `SELECT CURRENT TIMESTAMP FROM SYSIBM.SYSDUMMY1;`
- **Paginação:** `FETCH FIRST 20 ROWS ONLY` ou `OFFSET 20 ROWS FETCH FIRST 10 ROWS ONLY`.
- **Windows & OLAP:** Suporte completo a `OVER (PARTITION BY ... ORDER BY ...)`; indexar chaves de partição/ordenação evita *sort spills* no tablespace temporário.
- **JSON:** `JSON_VAL()`, `JSON_EXISTS()` e `JSON_TABLE()`.

---

## 4. Altibase (RDBMS Híbrido In-Memory + Disco)

- **Arquitetura:** SGBD híbrido transacional ACID/MVCC onde tabelas quentes residem em **tablespaces In-Memory** (índices por ponteiro físico direto sem overhead de RID) e dados frios em **tablespaces em disco**, consultáveis na mesma query SQL.
- **Dialeto:** Compatível com ANSI SQL-92/99 e projetado com alta compatibilidade com **Oracle PL/SQL** (tipos, funções e ferramentas de migração).
