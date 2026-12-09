# 📐 Fundamentos ANSI SQL, CTEs & Window Functions

> **Autor:** Charles Corrêa · **Versão:** `0.0.1-beta.1` · **Referência Base:** W3Schools SQL & Padrão ANSI/ISO SQL

## 1. Os 5 Subconjuntos do SQL

| Subconjunto | Sigla | Comandos Principais | Uso |
| :--- | :--- | :--- | :--- |
| **Definição de Dados** | **DDL** | `CREATE`, `ALTER`, `DROP`, `TRUNCATE` | Estrutura de tabelas, índices, views, constraints |
| **Manipulação de Dados** | **DML** | `INSERT`, `UPDATE`, `DELETE`, `MERGE` | Inclusão, alteração, remoção e upsert de linhas |
| **Consulta de Dados** | **DQL** | `SELECT`, `WITH` (CTE) | Leitura, junções, agregações e janelas analíticas |
| **Controle de Acesso** | **DCL** | `GRANT`, `REVOKE` | Permissões e papéis (`ROLE`) |
| **Controle Transacional** | **TCL** | `BEGIN`/`START TRANSACTION`, `COMMIT`, `ROLLBACK`, `SAVEPOINT` | Atomicidade e consistência ACID |

## 2. Ordem Lógica de Execução vs. Ordem Escrita

Embora escrevamos `SELECT ... FROM ... WHERE ... GROUP BY ... HAVING ... ORDER BY`, o otimizador avalia logicamente nesta ordem:

1. `FROM` e `JOIN` (define o conjunto de linhas base e aplica condições `ON`)
2. `WHERE` (filtra linhas individuais antes de agrupar — **coloque filtros seletivos aqui**)
3. `GROUP BY` + agregações (`COUNT`, `SUM`, `AVG`, `MIN`, `MAX`)
4. `HAVING` (filtra grupos já agregados)
5. `WINDOW` (`OVER (PARTITION BY ... ORDER BY ...)`)
6. `SELECT` (projeção de colunas e aliases) e `DISTINCT`
7. `ORDER BY` → `OFFSET` / `FETCH` (`LIMIT`)

> 💡 **Regra prática:** Filtre o máximo possível no `WHERE` antes de agrupar; nunca use `HAVING` para condição que não depende de função agregada.

## 3. Joins Essenciais & Armadilhas

- **`INNER JOIN`:** Retorna apenas pares correspondentes nos dois lados.
- **`LEFT JOIN`:** Preserva todas as linhas da tabela à esquerda. **Armadilha clássica:** colocar um filtro na tabela da direita dentro do `WHERE` (ex.: `WHERE b.ativo = 1`) transforma o `LEFT JOIN` em `INNER JOIN` implícito; mova essa condição para o `ON` (`LEFT JOIN b ON b.a_id = a.id AND b.ativo = 1`).
- **`CROSS JOIN`:** Produto cartesiano (use apenas intencionalmente para gerar grades de datas/combinações).
- **`EXISTS` vs. `IN` com `NULL`:** `NOT IN (subquery)` retorna **zero linhas** se a subconsulta devolver qualquer `NULL`; prefira sempre `NOT EXISTS (SELECT 1 FROM ...)` (seguro contra `NULL` e com *short-circuit*).

## 4. CTEs (`WITH` & `WITH RECURSIVE`) e Window Functions

- **CTEs não recursivas:** Melhoram clareza e evitam subqueries aninhadas profundas.
- **CTEs recursivas:** Essenciais para árvores/hierarquias (organogramas, plano de contas, categorias). Defina sempre um caso base + `UNION ALL` + passo recursivo com limite de profundidade para evitar loop infinito.
- **Window Functions (`OVER`):**
  - Ranking: `ROW_NUMBER()`, `RANK()`, `DENSE_RANK()`, `NTILE(n)`
  - Navegação: `LAG(col, 1)`, `LEAD(col, 1)`, `FIRST_VALUE(col)`, `LAST_VALUE(col)`
  - Agregação móvel: `SUM(valor) OVER (PARTITION BY conta ORDER BY data ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)`
  - **Cuidado com `ROWS` vs `RANGE`:** `RANGE` (padrão quando há `ORDER BY` sem frame) agrupa empates na ordenação; para soma acumulada linha a linha determinística, especifique `ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW` com desempate pela PK no `ORDER BY`.
