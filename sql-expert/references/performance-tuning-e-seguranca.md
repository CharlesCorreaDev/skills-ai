# ⚡ Performance, SARGability, Índices & Segurança SQL

> **Autor:** Charles Corrêa · **Versão:** `0.0.1-beta.1`

## 1. SARGability (Search ARGument ABLE)

Um predicado é **SARGable** quando permite ao otimizador usar **Index Seek / Index Range Scan** em vez de varrer a tabela inteira (*Full Table Scan* / *Seq Scan*):

| ❌ Não-SARGable (Evite) | ✅ SARGable (Use) |
| :--- | :--- |
| `WHERE YEAR(criado_em) = 2026` | `WHERE criado_em >= '2026-01-01' AND criado_em < '2027-01-01'` |
| `WHERE LOWER(email) = 'a@b.com'` *(sem índice funcional)* | Índice funcional em `(LOWER(email))` ou `CITEXT` / collation CI |
| `WHERE valor * 1.1 > 100` | `WHERE valor > 100 / 1.1` |
| `WHERE nome LIKE '%silva%'` | Full-Text Search / `pg_trgm` GIN (PG) ou busca prefixo `'silva%'` |
| `WHERE COALESCE(status, 'X') = 'PAGO'` | `WHERE status = 'PAGO'` |

## 2. Índices Compostos & Paginação

- **Ordem das colunas no índice `(col_a, col_b, col_c)`:**
  1. Colunas comparadas por **igualdade (`=`)** primeiro;
  2. Coluna de **ordenação (`ORDER BY`)** ou de **intervalo (`>=`, `<`, `BETWEEN`)**.
- **Covering Index (`INCLUDE`):** Em PostgreSQL, SQL Server e Firebird/Oracle (via colunas extras), incluir colunas projetadas no índice permite *Index-Only Scan* sem ler páginas do heap.
- **Paginação Keyset vs. `OFFSET`:** `OFFSET 100000` lê e descarta 100.000 linhas; use paginação por cursor (`WHERE (criado_em, id) < (:ts, :id) ORDER BY criado_em DESC, id DESC`).

## 3. Segurança & Proteção Contra SQL Injection (Gate 2 & Gate 3)

1. **Nunca concatene strings de usuário:** use *prepared statements* (`$1`, `?`, `:nome`, `@nome`).
2. **Identificadores dinâmicos (`ORDER BY` / nome de coluna):** parâmetros bind não substituem nomes de colunas/tabelas — valide contra uma **whitelist estrita** (`ALLOWED_SORT = {"criado_em", "valor"}`).
3. **Princípio do menor privilégio:** contas de aplicação não devem ter `DROP`, `ALTER` ou `SYSDBA`/`sa`/`postgres`.
4. **Auditoria automatizada antes de rodar DDL/DML:**
   ```bash
   python scripts/sql_linter.py --file migracao.sql --dialect postgresql --strict
   ```
