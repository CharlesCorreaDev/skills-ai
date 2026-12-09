# 🔐 Segurança, Blindagem SQL, RLS & Compliance (LGPD)

> **Autor:** Charles Corrêa · **Versão:** `0.0.6-beta.1`

## 1. Blindagem Contra SQL Injection (Camada Obrigatória)

- **Regra absoluta:** Todo valor vindo de usuário/API deve ir em **bind parameter** (`$1`, `?`, `:param`, `@param`).
- **Identificadores dinâmicos (`ORDER BY`, nome de coluna/tabela):** Parâmetros bind não substituem identificadores SQL — valide sempre contra uma **whitelist explícita** em código:
  ```python
  ALLOWED_SORT = {"criado_em": "criado_em", "valor": "valor_total"}
  col = ALLOWED_SORT.get(user_sort, "criado_em")
  ```
- **Auditoria estática:** Rode `python scripts/sql_linter.py --file <arquivo.sql> --strict` antes de aplicar scripts.

---

## 2. Princípio do Menor Privilégio (Segregação de `ROLE`s)

Nunca conecte a aplicação como superusuário (`postgres`, `SYSDBA`, `sa`, `root`). Separe em 3 papéis mínimos:
1. **`app_ro`:** Apenas `SELECT` em tabelas/views autorizadas (para BI, MCPs de consulta e réplicas).
2. **`app_rw`:** Apenas `SELECT`, `INSERT`, `UPDATE`, `DELETE` no schema da aplicação — **sem** `DROP`, `ALTER`, `CREATE` ou `TRUNCATE`.
3. **`db_migrator`:** Usado exclusivamente no pipeline de CI/CD de migrações, com credenciais rotacionadas e tempo de sessão limitado.

---

## 3. Row-Level Security (RLS) Multi-Tenant

Evite vazamento entre clientes (*cross-tenant leak*) impondo isolamento diretamente no SGBD:

```sql
-- PostgreSQL: isolamento estrito por tenant_id na sessão
ALTER TABLE pedidos ENABLE ROW LEVEL SECURITY;

CREATE POLICY tenant_isolation ON pedidos
    USING (tenant_id = current_setting('app.current_tenant_id', true)::uuid);
```
*(No SQL Server use `CREATE SECURITY POLICY`; no Oracle use Virtual Private Database / VPD; no Apache Superset configure RLS por dataset.)*

---

## 4. Criptografia em Trânsito, Repouso & Segredos

- **Em trânsito (TLS obrigatório):**
  - PostgreSQL: `sslmode=verify-full` (valida certificado + hostname).
  - MySQL/MariaDB: `--ssl-mode=VERIFY_IDENTITY`.
  - SQL Server: `Encrypt=True;TrustServerCertificate=False`.
- **Em repouso & colunas sensíveis:** Habilite TDE/criptografia de disco no provedor/engine; para campos altamente sensíveis (CPF, chaves), prefira criptografia autenticada na aplicação/KMS (envelope encryption) antes de persistir.
- **Senhas de usuários:** Nunca armazene em texto plano, MD5 ou SHA-1; gere hash **Argon2id** ou **bcrypt** na camada de aplicação.

---

## 5. LGPD, Mascaramento & Auditoria Contínua

- **Ambientes de homologação/dev:** Nunca copie dumps de produção com PII (CPF, e-mail, telefone, cartão) sem **mascaramento/anonimização** prévia.
- **Dynamic Data Masking (DDM):** Disponível nativamente no SQL Server / Azure SQL e via views/extensões (`anon`) no PostgreSQL para ocultar dados parciais de operadores de suporte.
- **Trilha de Auditoria:** Ative `pgaudit` (PostgreSQL), `SQL Server Audit`, `SEC$USERS`/triggers de auditoria (Firebird) e revise logs de `GRANT`/`ALTER`/`DROP`.
