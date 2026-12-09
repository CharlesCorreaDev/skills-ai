# 📊 Motores Analíticos, Big Data & Federação SQL

> **Autor:** Charles Corrêa · **Versão:** `0.0.1-beta.1`  
> **Escopo:** ClickHouse · Google BigQuery · Apache Spark SQL · Apache Doris · Apache Drill · Apache Calcite / Avatica

---

## 1. ClickHouse (Colunar Real-Time)

- **Modelo:** Orientado a colunas (`MergeTree`, `ReplacingMergeTree`, `SummingMergeTree`). `UPDATE`/`DELETE` tradicionais (`ALTER TABLE ... UPDATE/DELETE`) são mutações pesadas assíncronas — evite padrão OLTP de atualizar linha a linha.
- **Idiomatismos úteis:**
  - `LIMIT n BY grupo` (top-N por grupo sem precisar de `ROW_NUMBER()`).
  - `ARRAY JOIN` para explodir arrays em linhas.
  - `JSONExtractString(col, 'campo')` / `JSONExtractInt` (via `simdjson`) ou tipo nativo `JSON`.
  - `FINAL` após o nome da tabela em `ReplacingMergeTree` (com custo extra de CPU) quando precisa de deduplicação imediata em leitura.

---

## 2. Google BigQuery (Serverless OLAP)

- **Padrão:** GoogleSQL (ANSI 2011+ com extensões).
- **Destaques:**
  - **`QUALIFY`:** Filtra resultado de Window Function diretamente sem CTE/subquery (`QUALIFY ROW_NUMBER() OVER (...) = 1`).
  - **`UNNEST()` + `STRUCT` / `ARRAY`:** Modela dados aninhados/repetidos com custo muito menor que múltiplos `JOIN`s.
  - **Tipo `JSON` nativo:** Acesso por ponto (`payload.usuario.id`) e coerção segura com `LAX_INT64()`, `SAFE_CAST()`.
- **Governança de Custo:** Nunca use `SELECT *` em tabelas colunares faturadas por byte lido; filtre sempre pela coluna de **particionamento** (`DATE(ts)`) e aproveite **clustering**.

---

## 3. Apache Spark SQL

- **Execução distribuída:** Catalyst optimizer + shuffles entre executores.
- **Cuidados:**
  - `OFFSET` em tabelas grandes força coleta/ordenação global cara; prefira filtros por partição ou cursor.
  - `PARTITION BY` com alta assimetria (*data skew*, ex.: muitos `NULL`s) trava um único executor.
  - Explode arrays com `LATERAL VIEW explode(arr) t AS item` ou `posexplode()`; JSON via `from_json(col, schema)` e `get_json_object()`.

---

## 4. Apache Doris (MPP Real-Time)

- **Arquitetura:** **FE** (Frontend — metadados, protocolo compatível com **MySQL**, parser e CBO) + **BE** (Backend — armazenamento colunar segmentado e execução vetorizada).
- **Destaques SQL:** Protocolo MySQL familiar + extensões analíticas `QUALIFY`, `SELECT * EXCEPT(col)`, views materializadas, multi-catalog (Hive, Iceberg, JDBC) e tipos `BITMAP`, `HLL` (HyperLogLog) e `VARIANT`.

---

## 5. Apache Drill (Schema-Free Distribuído)

- **Arquitetura:** Nós simétricos **Drillbits** coordenados via ZooKeeper, sem esquema prévio obrigatório.
- **SQL em Semi-Estruturados:** Consulta direto JSON, Parquet, Avro e diretórios (`SELECT user.id FROM dfs.root.\`/logs/*.json\``) usando `FLATTEN()` e `KVGEN()` sem criar `CREATE TABLE` antes.

---

## 6. Apache Calcite & Avatica (Framework de Query & Wire Protocol)

- **Apache Calcite:** Motor modular de **Parser** (JavaCC + dialeto Babel multi-banco), **Validator**, **Otimizador baseado em custo (CBO)** sobre árvores relacionais (`RelNode`) e **Adapters** para consultar fontes heterogêneas com SQL (usado por Flink, Hive, Druid, etc.). Não armazena dados próprios.
- **Avatica:** Subprojeto do Calcite para drivers JDBC/Go finos comunicando via **JSON ou Protocol Buffers sobre HTTP**.
