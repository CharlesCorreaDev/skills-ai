# 🔄 Equivalências SQL ↔ MongoDB & Redis

> **Autor:** Charles Corrêa · **Versão:** `0.0.1-beta.1`

## 1. SQL ↔ MongoDB (MQL & Aggregation Pipeline)

| Conceito SQL | Equivalente MongoDB |
| :--- | :--- |
| `TABLE` / `ROW` / `COLUMN` | `Collection` / `Document` / `Field` |
| `WHERE status = 'PAGO' AND total > 100` | `db.pedidos.find({ status: "PAGO", total: { $gt: 100 } })` |
| `SELECT cliente_id, COUNT(*), SUM(total) ... GROUP BY cliente_id` | `$group: { _id: "$cliente_id", qtd: { $sum: 1 }, soma: { $sum: "$total" } }` |
| `HAVING soma > 500` | `$match` **após** `$group` |
| `LEFT JOIN` entre coleções | `$lookup` (+ `$unwind` com `preserveNullAndEmptyArrays: true`) |
| `ORDER BY criado_em DESC LIMIT 20 OFFSET 40` | `.sort({ criado_em: -1 }).skip(40).limit(20)` |

- **Regra de ouro de índices compostos no MongoDB (ESR):** ordene campos do índice como **Equality → Sort → Range**, espelhando a lógica de B-Tree composta no SQL.
- **Embed vs. Reference:** Incorpore subdocumentos quando há relação 1:1 ou 1:N limitada lida junta; referencie com `$lookup` apenas quando crescer sem limite ou for atualizado independentemente.

---

## 2. SQL ↔ Redis (Estruturas em Memória & Cache)

| Padrão SQL | Estrutura / Comando Redis |
| :--- | :--- |
| Tabela chave-valor simples (`id -> json`) | `SET user:42 '{"nome":"Ana"}' EX 300` ou `JSON.SET` |
| Registro por colunas (`SELECT nome, saldo FROM contas WHERE id = 42`) | `HSET conta:42 nome "Ana" saldo 1500` / `HGETALL conta:42` |
| Ranking / Leaderboard (`ORDER BY score DESC LIMIT 10`) | `ZADD ranking 950 "user:42"` → `ZREVRANGE ranking 0 9 WITHSCORES` |
| Fila FIFO (`SKIP LOCKED`) | `LPUSH` + `BRPOP` ou **Redis Streams** (`XADD` / `XREADGROUP`) |
| Contagem única aproximada (`COUNT(DISTINCT)`) | **HyperLogLog** (`PFADD` / `PFCOUNT`) |
| Consulta secundária por atributos | **RediSearch / Redis Query Engine** (`FT.CREATE` / `FT.SEARCH`) |

- **Cache-Aside com SQL:** Leia do Redis; em *miss*, consulte o banco SQL via *prepared statement*, grave no Redis com TTL (`EX`) e invalide/atualize na mutação SQL após `COMMIT`.
