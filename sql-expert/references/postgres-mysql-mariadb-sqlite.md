# 🐘 PostgreSQL (15–19), MySQL, MariaDB & SQLite

> **Autor:** Charles Corrêa · **Versão:** `0.0.1-beta.1`

## 1. PostgreSQL (Versões 15 a 19)

| Versão | Principais Recursos SQL & Operacionais |
| :--- | :--- |
| **PG 15** | Comando `MERGE` (ANSI SQL), `UNIQUE NULLS NOT DISTINCT` (trata `NULL`s como iguais em índice único), `pg_stat_io` preparando observabilidade. |
| **PG 16** | Construtores SQL/JSON (`JSON_OBJECT`, `JSON_ARRAY`, `IS JSON`), `FULL` e `RIGHT` joins paralelos, `pg_stat_io` completo. |
| **PG 17** | **`JSON_TABLE()`** nativo, **`MERGE ... RETURNING`** + função `merge_action()`, `VACUUM` com estrutura adaptativa reduzindo memória, backup incremental nativo no `pg_basebackup`. |
| **PG 18** | **I/O Assíncrono (AIO)** com `io_uring`/workers, colunas geradas **virtuais** (`GENERATED ALWAYS AS (...) VIRTUAL`), **`uuidv7()`** nativo (ordenação temporal amigável para B-Tree!), autenticação **OAuth 2.0** e acesso explícito a **`OLD` e `NEW` no `RETURNING`**. |
| **PG 19** | **`REPACK (CONCURRENTLY)`** nativo para redução de bloat sem depender de `pg_repack`, `pg_plan_advice`/`pg_stash_advice` para estabilidade de planos, **`INSERT ... ON CONFLICT DO SELECT RETURNING`** (get-or-create atômico) e **`IGNORE NULLS`** em `lead`, `lag`, `first_value`, `last_value`, `nth_value`. |

- **Boas práticas PG:** Prefira `TIMESTAMPTZ` (sempre com fuso), `TEXT` no lugar de `VARCHAR(N)` arbitrário (use `CHECK (length(col) <= N)` se quiser limite), `GENERATED ALWAYS AS IDENTITY` no lugar de `SERIAL`, e `GIN` para `JSONB`/`ARRAY`/FTS.

---

## 2. MySQL (8.0 / 8.4 LTS+) & MariaDB (11.x)

- **Identificadores:** Aspas craseadas (`` `tabela` ``) por padrão (ou `"` se `ANSI_QUOTES` estiver ativo).
- **MySQL 8.x/8.4:** CTEs (`WITH`, `WITH RECURSIVE`), Window Functions, `FOR UPDATE SKIP LOCKED` / `NOWAIT`, `JSON_TABLE()`, `CHECK` constraints efetivos (ignorados antes do 8.0.16), índices invisíveis e descendentes reais.
- **Armadilha clássica MySQL:** `ONLY_FULL_GROUP_BY` ativo no 8.x exige que colunas não agregadas no `SELECT` estejam no `GROUP BY`. Além disso, `UTF8MB4` é obrigatório (evite `utf8`/`utf8mb3` que trunca emojis e caracteres de 4 bytes).
- **MariaDB 11.x:** Diferenciais próprios incluem **System-Versioned Tables (`WITH SYSTEM VERSIONING`)** para auditoria temporal nativa, `SEQUENCE` ANSI (`CREATE SEQUENCE` / `NEXT VALUE FOR`), `RETURNING` em `INSERT`/`UPDATE`/`DELETE`, tipo `INET6` e `UUID` nativo.

---

## 3. SQLite (3.47+)

- **Arquitetura:** Engine embarcada *serverless* em arquivo único. Para aplicações web/desktop concorrentes, habilite sempre:
  ```sql
  PRAGMA journal_mode = WAL;
  PRAGMA synchronous = NORMAL;
  PRAGMA foreign_keys = ON;   -- Desligado por padrão! Sempre ativar por conexão.
  PRAGMA busy_timeout = 5000;
  ```
- **Tipagem:** Tradicionalmente usa *dynamic typing* (afinidade de tipo). Para rigor equivalente a outros SGBDs, crie tabelas com **`STRICT`**:
  ```sql
  CREATE TABLE clientes (
      id INTEGER PRIMARY KEY,
      nome TEXT NOT NULL,
      saldo_centavos INTEGER NOT NULL
  ) STRICT;
  ```
- **Novidades 3.47+:** Operador JSON `->>` aceita índices negativos (da direita para a esquerda), expressões arbitrárias no 2º argumento de `RAISE()`, otimização com **Bloom filters** em subqueries `IN`, eliminação de sort redundante (*order-by-subquery*) e limite de argumentos em UDFs ampliado de 127 para **1.000**.
