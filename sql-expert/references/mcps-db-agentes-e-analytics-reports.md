# 🤖 Servidores MCP de Banco de Dados, Analytics Tracking & Data Reports

> **Autor:** Charles Corrêa · **Versão:** `0.0.3-beta.1`

## 1. Arquitetura Segura para Servidores MCP de Banco de Dados

Ao conectar agentes de IA a bancos reais via **Model Context Protocol (MCP)**, siga os padrões consolidados das principais suítes MCP de DBA:

1. **Read-Only por Padrão:** Perfis de consulta/diagnóstico devem abrir conexão com usuário `READ ONLY` e bloquear `INSERT`, `UPDATE`, `DELETE`, `DROP`, `ALTER` e `TRUNCATE`.
2. **Validação AST antes da Execução:** Ferramentas robustas validam a árvore sintática (AST) da query (ex.: parser oficial T-SQL ou `pg_query`) antes de enviá-la ao banco — não confie apenas em regex simples.
3. **Limites Rígidos de Saída & Tempo:** Imponha `statement_timeout` curto, *rate limiting* e teto de linhas/bytes retornados ao contexto do LLM.
4. **Aprovação Humana por Nível de Risco (*Tier-Gated Approval*):** Operações administrativas (`RMAN`, `Data Guard`, `RAC`, backups, `VACUUM FULL`, `ALTER`, restarts) exigem confirmação explícita por estágio.

### Catálogo de Referência de Servidores MCP de Banco & DBA
| Categoria | Servidores / Ferramentas MCP de Referência | Foco Principal |
| :--- | :--- | :--- |
| **PostgreSQL** | `Postgres DBA`, `PG Analytics` | Diagnóstico read-only, saúde de schema, índices, bloat, qualidade de dados e saída CSV limitada. |
| **SQL Server (T-SQL)** | `SqlAugur`, `dbatools` MCP, `mssql-dba`, `sqlserver-1`, `mssql-20` | Validação AST T-SQL, First Responder Kit / DarlingData, automação PowerShell `dbatools` com gate de risco. |
| **Oracle Database** | `Oracle DBA Agentic Skills`, `oracle-dba`, `mcporacle` | Operações 19c/23ai/26ai via SQLcl, RMAN, Data Guard e RAC com aprovação humana por nível. |
| **Multi-SGBD & Diagnóstico** | `DBPilot`, `dba-architect`, `dbeast`, `openocta-db-ops-skills`, `database-20` | Top SQL, deadlocks, bloqueios, análise de índices ausentes e observabilidade SQL Server/MySQL/PG. |
| **Backup & Storage** | `DBackup` | Gestão auditável de jobs de backup, histórico e restaurações. |
| **NoSQL & Enterprise OLAP** | `Redis MCP` (`redis-4`), `Teradata MCP` (`teradata-1`) | Inspeção/operação Redis e queries/qualidade de dados/RAG em Teradata. |

---

## 2. Analytics Tracking & Qualidade de Dados antes do BI

> Princípio central: **não instrumente tudo sem critério e nunca confie em números de dashboard sem validar a captura.**

- **Modelo de Eventos Limpo:** Padronize eventos em tabelas/streams com `event_id` (UUID/UUIDv7 para idempotência), `event_name` (`snake_case` consistente, ex.: `checkout_completed`), `occurred_at` (`TIMESTAMPTZ` UTC), `actor_id` / `anonymous_id`, `session_id` e `properties` (`JSONB` / `STRUCT`).
- **Disciplina de Atribuição & UTM:** Preserve `utm_source`, `utm_medium`, `utm_campaign`, `utm_content` na sessão inicial e consolide regras de atribuição (first-touch / last-touch) na camada SQL/dbt — nunca em fórmulas soltas no gráfico.
- **Auditoria de Instrumentação:** Antes de criar KPIs no BI, rode queries SQL verificando taxa de `NULL` em chaves críticas, duplicidade de `event_id` e defasagem entre backend (ex.: webhook de pagamento confirmado) e eventos frontend.

---

## 3. Data Reporting Executivo & QA de SQL

- **Estrutura de Relatório de Dados (`data-report`):**
  1. **Resumo Executivo:** 3–5 KPIs principais com variação explícita (`MoM`, `YoY`, meta vs. realizado);
  2. **Decomposição:** Funis de conversão, retenção por coorte ou Pareto 80/20;
  3. **Metadados & Ressalvas:** Janela temporal exata, fuso horário, timestamp da última atualização (*freshness*) e filtros aplicados.
- **QA & Supervisão Multi-Agente em SQL:**
  - Separe papéis: **Autor SQL/ETL** (escreve query/migração) → **Auditor DBA & Security** (checa SARGability, locks, TLS, injection via `sql_linter.py`) → **Engenheiro de QA** (valida em banco efêmero/fixture com casos de borda: `NULL`, fuso horário, duplicatas, volume realista) antes do deploy.
