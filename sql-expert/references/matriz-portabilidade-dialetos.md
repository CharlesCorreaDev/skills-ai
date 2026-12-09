# 🧭 Matriz Comparativa de Dialetos & Portabilidade SQL

> **Autor:** Charles Corrêa · **Versão:** `0.0.1-beta.1`

| Recurso | ANSI SQL | Firebird (3–5) | PostgreSQL (15–19) | MySQL / MariaDB | SQL Server (15–17) | Oracle 19c+ | SQLite 3.47+ |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Aspas de Identificador** | `"col"` | `"col"` | `"col"` | `` `col` `` | `[col]` ou `"col"` | `"col"` | `"col"` |
| **Concatenação** | `a \|\| b` | `a \|\| b` | `a \|\| b` | `CONCAT(a, b)` | `a + b` / `CONCAT(a, b)` | `a \|\| b` | `a \|\| b` |
| **Nulos** | `COALESCE(a, b)` | `COALESCE(a, b)` | `COALESCE(a, b)` | `COALESCE` / `IFNULL` | `COALESCE` / `ISNULL` | `COALESCE` / `NVL` | `COALESCE` / `IFNULL` |
| **Paginação Moderna** | `OFFSET m ROWS FETCH NEXT n ROWS ONLY` | `FIRST n SKIP m` ou `ROWS` ou `OFFSET/FETCH` | `LIMIT n OFFSET m` ou `OFFSET/FETCH` | `LIMIT n OFFSET m` | `OFFSET m ROWS FETCH NEXT n ROWS ONLY` (ou `TOP n`) | `OFFSET m ROWS FETCH NEXT n ROWS ONLY` | `LIMIT n OFFSET m` |
| **Auto-incremento** | `GENERATED ... AS IDENTITY` | `IDENTITY` (3+) / `GEN_ID` | `IDENTITY` / `nextval()` | `AUTO_INCREMENT` | `IDENTITY(1,1)` | `IDENTITY` (12c+) / `SEQUENCE` | `INTEGER PRIMARY KEY` |
| **Upsert** | `MERGE INTO ...` | `UPDATE OR INSERT` / `MERGE` | `INSERT ... ON CONFLICT` / `MERGE` | `ON DUPLICATE KEY UPDATE` | `MERGE` | `MERGE` | `INSERT ... ON CONFLICT` |
| **Retorno em DML** | — | `RETURNING` (multi-linha no 5.0) | `RETURNING` (`OLD`/`NEW` no 18+) | `RETURNING` (MariaDB) | `OUTPUT INSERTED.*` | `RETURNING ... INTO` | `RETURNING` (3.35+) |
| **Fila sem Bloqueio** | — | `SKIP LOCKED` (5.0+) | `FOR UPDATE SKIP LOCKED` | `FOR UPDATE SKIP LOCKED` | `WITH (ROWLOCK, READPAST)` | `FOR UPDATE SKIP LOCKED` | Não aplicável (lock de arquivo) |
| **Índice Parcial** | — | `CREATE INDEX ... WHERE` (5.0+) | `CREATE INDEX ... WHERE` | Não (use índice funcional/generated col) | Filtered Index (`WHERE`) | Index com `CASE` | `CREATE INDEX ... WHERE` |

> 🤖 Use `python scripts/sql_translator.py --from <origem> --to <destino> --sql "..."` para traduções rápidas de expressões comuns.
