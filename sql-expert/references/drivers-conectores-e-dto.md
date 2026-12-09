# 🔌 Drivers de Banco de Dados, Padrões de Conexão & DTOs

> **Autor:** Charles Corrêa · **Versão:** `0.0.4-beta.1`

Conectar linguagens de programação a bancos SQL exige **prepared statements** (Gate 3), **fechamento determinístico de cursores/transações**, **pooling de conexões** e **desacoplamento via DTOs (Data Transfer Objects)**.

---

## 1. Padrão DTO (Data Transfer Object) em Camadas de Dados

Um **DTO** transporta dados tipados e serializáveis entre a camada de persistência/SQL e a camada de serviço/API **sem expor tabelas internas nem carregar comportamento de ORM**:
- **Imutabilidade:** Prefira `readonly class` (PHP 8.2+), `record` (C# / Java 16+), `@dataclass(frozen=True)` (Python) ou `struct` explícita (Go).
- **Mapeamento Direto:** Converta cada linha de `ResultSet` / `PDO::FETCH_ASSOC` / `cursor` em DTO na fronteira do repositório, evitando retornar arrays associativos soltos ou entidades mutáveis acopladas ao banco.

---

## 2. Drivers & Interfaces Oficiais por Ecossistema

| Ecossistema | Padrão / Driver | Placeholder Bind | Boas Práticas Essenciais |
| :--- | :--- | :--- | :--- |
| **PHP (`PDO`)** | `PDO` (`php.net/manual/pt_BR/book.pdo.php`) | `?` ou `:nome` | Configure `ERRMODE_EXCEPTION`, `ATTR_EMULATE_PREPARES => false` e `FETCH_ASSOC`. Use `beginTransaction()`/`commit()`/`rollBack()`. |
| **Python (`PEP 0249`)** | DB-API 2.0 (`psycopg`, `pymysql`, `sqlite3`, `fdb`) | `?`, `%s`, `:nome` (`paramstyle`) | Nunca formate SQL com `f-string`/`%`; passe parâmetros como tupla/dict em `cursor.execute(sql, params)`. Use `with conn:` e `fetchmany()` para volumes grandes. |
| **Go (`database/sql`)** | `database/sql` (`pkg.go.dev/database/sql`) | `$1` (PG), `?` (MySQL), `@p1` (MSSQL) | `*sql.DB` já é um pool seguro para concorrência (crie 1x por app). Use `QueryContext(ctx, ...)`, `defer rows.Close()` e cheque `rows.Err()`. |
| **.NET (`ADO.NET`)** | `SqlConnection`, `DbCommand`, `DbDataReader` | `@param` | Use `using` determinístico, `cmd.Parameters.Add("@id", SqlDbType.Int).Value = id` (evite `AddWithValue` em strings/tipos variáveis) e `ExecuteReader()` forward-only. |
| **Java (`JDBC`)** | `DataSource` (HikariCP), `PreparedStatement`, `ResultSet` | `?` | Use `try-with-resources` em `Connection`/`PreparedStatement`/`ResultSet` e pooling via `DataSource` em vez de `DriverManager` por request. |
| **Google Apps Script (`Jdbc`)** | `Jdbc.getConnection` / `getCloudSqlConnection` | `?` | Use `prepareStatement()` + `setString`/`setInt` e feche `rs.close()`, `stmt.close()`, `conn.close()` em `try/finally`. |
| **Ruby on Rails (`Active Record`)** | `ActiveRecord::Base` | `?` ou `:nome` | Evite interpolação `where("nome = '#{x}'")`; use hash `where(nome: x)` ou `where("nome = ?", x)`. Previna **N+1** com `includes`/`preload` e processe em lotes com `find_each`. |

---

## 3. Exemplos Seguros (Prepared Statement + Mapeamento DTO)

### PHP (PDO + `readonly class` DTO)
```php
<?php
final readonly class PedidoResumoDTO
{
    public function __construct(
        public int $id,
        public string $status,
        public string $valorTotal,
    ) {}
}

$pdo = new PDO($dsn, $user, $pass, [
    PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
    PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
    PDO::ATTR_EMULATE_PREPARES => false,
]);

$stmt = $pdo->prepare('SELECT id, status, valor_total FROM pedidos WHERE cliente_id = :cid ORDER BY id DESC');
$stmt->execute(['cid' => $clienteId]);

$dtos = array_map(
    static fn(array $r): PedidoResumoDTO => new PedidoResumoDTO((int)$r['id'], $r['status'], (string)$r['valor_total']),
    $stmt->fetchAll()
);
```

### Python (DB-API 2.0 PEP 0249 + `@dataclass(frozen=True)`)
```python
from dataclasses import dataclass

@dataclass(frozen=True)
class PedidoResumoDTO:
    id: int
    status: str
    valor_total: str

with conn.cursor() as cur:
    cur.execute("SELECT id, status, valor_total FROM pedidos WHERE cliente_id = %s ORDER BY id DESC", (cliente_id,))
    dtos = [PedidoResumoDTO(id=row[0], status=row[1], valor_total=str(row[2])) for row in cur.fetchall()]
```

### Go (`database/sql` + `context.Context`)
```go
rows, err := db.QueryContext(ctx, "SELECT id, status, valor_total FROM pedidos WHERE cliente_id = $1 ORDER BY id DESC", clienteID)
if err != nil { return nil, err }
defer rows.Close()

var out []PedidoResumoDTO
for rows.Next() {
    var d PedidoResumoDTO
    if err := rows.Scan(&d.ID, &d.Status, &d.ValorTotal); err != nil { return nil, err }
    out = append(out, d)
}
if err := rows.Err(); err != nil { return nil, err }
```
