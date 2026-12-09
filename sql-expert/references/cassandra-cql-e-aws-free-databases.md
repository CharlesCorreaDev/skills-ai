# Apache Cassandra (CQL) & AWS Free Tier Databases

> **Autor:** Charles Corrêa | **Skill:** `sql-expert` (`v0.0.9-beta.1`)  
> **Fontes Oficiais:** [Apache Cassandra Docs (latest)](https://cassandra.apache.org/doc/latest/) · [AWS Free Tier — Databases](https://aws.amazon.com/pt/free/database/)

---

## 1. Apache Cassandra & CQL (Cassandra Query Language)

O **Apache Cassandra** é um banco NoSQL *wide-column* distribuído, *masterless* (sem ponto único de falha, arquitetura em anel com *Consistent Hashing* e *VNodes*) otimizado para **altíssima taxa de escrita, baixa latência previsível e escalabilidade linear multi-datacenter**.

> [!IMPORTANT]
> Apesar da sintaxe parecer SQL (`SELECT`, `INSERT`, `CREATE TABLE`), **CQL não é SQL relacional**: não há `JOIN`, não há `GROUP BY` livre e não há subqueries. Você modela **as tabelas a partir das queries de leitura** (*Query-First Design*).

### 1.1 Arquitetura & Consistência Ajustável (Tunable Consistency)
- **Replication Factor (`RF`):** quantidade de réplicas de cada partição (padrão produção: `RF = 3` por datacenter usando `NetworkTopologyStrategy`; evite `SimpleStrategy` em produção).
- **Fórmula de Consistência Forte:** $R + W > RF$ (tipicamente `LOCAL_QUORUM` na leitura e na escrita com `RF = 3`, onde 2 de 3 réplicas confirmam sem atravessar WAN).
- **Níveis principais:** `ONE`, `LOCAL_ONE`, `QUORUM`, `LOCAL_QUORUM`, `EACH_QUORUM`, `ALL`.

### 1.2 Chave Primária Composta: Partition Key vs. Clustering Columns
```sql
CREATE KEYSPACE IF NOT EXISTS telemetry
WITH replication = {
  'class': 'NetworkTopologyStrategy',
  'sa-east-1': 3
};

CREATE TABLE telemetry.events_by_device_month (
    tenant_id   uuid,
    bucket_ym   text,        -- Ex.: '2026-12' (evita partições infinitas!)
    created_at  timeuuid,
    device_id   text,
    payload     text,
    PRIMARY KEY ((tenant_id, bucket_ym), created_at, device_id)
) WITH CLUSTERING ORDER BY (created_at DESC, device_id ASC)
  AND default_time_to_live = 7776000; -- 90 dias (TTL automático sem DELETE manual)
```
- **`(tenant_id, bucket_ym)` — Partition Key:** define em quais nós do cluster o dado é gravado. Use **bucketing temporal** (`bucket_ym`) para manter cada partição abaixo de ~100 MB / ~100 mil linhas.
- **`created_at, device_id` — Clustering Columns:** definem a ordenação física em disco (SSTables) dentro da partição, permitindo range queries eficientes (`WHERE tenant_id = ? AND bucket_ym = ? AND created_at >= ?`).

### 1.3 Recursos Modernos (Cassandra 4.x / 5.0) & Regras de Ouro
- **SAI (Storage-Attached Indexes — Cassandra 5.0+):** substitui os antigos índices secundários (`2i`), suportando buscas numéricas, texto e vetoriais (`VECTOR<FLOAT, N>` / ANN) com menor overhead.
- **Lightweight Transactions (LWT):** `INSERT ... IF NOT EXISTS` ou `UPDATE ... IF status = 'PENDING'` usam consenso Paxos (ou Accord em versões recentes) — têm latência ~4x maior; use apenas onde atomicidade estrita for indispensável.
- **Anti-Patterns Fatais em Produção:**
  1. **`ALLOW FILTERING`:** faz full cluster/partition scan; reprovado em produção.
  2. **`BATCH` entre múltiplas partições:** `LOGGED BATCH` não é transação ACID de performance — sobrecarrega o coordinator. Use `BATCH` apenas para manter múltiplas tabelas desnormalizadas sincronizadas ou dentro da **mesma partition key**.
  3. **Tombstones em excesso:** `DELETE` frequente ou gravar `null` explicitamente gera lápides (*tombstones*) que degradam leituras. Prefira **`USING TTL`** ou reestruture a tabela.

### 1.4 Equivalência Rápida SQL → Cassandra CQL
| Conceito SQL | Equivalente no Cassandra (CQL) |
| :--- | :--- |
| `JOIN` entre tabelas | **Desnormalização:** 1 tabela por padrão de consulta (`orders_by_user`, `orders_by_id`) |
| `AUTO_INCREMENT` | `uuid()` ou `timeuuid` (`now()`) gerado na borda/aplicação |
| `ON DELETE` / limpeza periódica | `USING TTL <segundos>` ou `default_time_to_live` na tabela |
| Índice composto para `ORDER BY` | `CLUSTERING ORDER BY (...)` definido no `CREATE TABLE` |

---

## 2. AWS Free Tier — Bancos de Dados (`aws.amazon.com/pt/free/database/`)

A AWS divide seus benefícios gratuitos em **3 categorias distintas**. Confundir *"12 meses grátis"* ou *"teste gratuito"* com *"Sempre Gratuito (Always Free)"* é a principal causa de faturas inesperadas.

### 2.1 Matriz dos Principais Serviços de Banco no Free Tier AWS

| Serviço AWS | Tipo de Oferta Gratuita | Quota Gratuita Exata | Armadilhas que Geram Cobrança |
| :--- | :--- | :--- | :--- |
| **Amazon DynamoDB** | **Sempre Gratuito (Always Free)** | **25 GB** storage + **25 WCU** + **25 RCU** provisionados (~200M req/mês) + **2,5M** leituras Streams | Modo **On-Demand**, Global Tables, DAX, backups PITR contínuos e tráfego Cross-Region |
| **Amazon RDS** *(PostgreSQL, MySQL, MariaDB, SQL Server Express)* | **12 Meses Grátis** *(contados da criação da conta AWS)* | **750 h/mês** Single-AZ (`db.t3.micro` / `db.t4g.micro`) + **20 GB** GP2 SSD + **20 GB** backup | **Multi-AZ**, instâncias `small`+, Read Replicas, GP3/io1 fora do padrão, **IPv4 público** (cobrado por hora) e snapshots > 20 GB |
| **Amazon ElastiCache** *(Redis OSS / Valkey / Memcached)* | **12 Meses Grátis** | **750 h/mês** nó `cache.t3.micro` / `cache.t4g.micro` | Cluster Mode / múltiplos nós / réplicas ou snapshots extras |
| **Amazon MemoryDB / DocumentDB / Timestream / Keyspaces (Cassandra)** | **Teste Gratuito (Free Trial)** *(ex.: 30 dias ou 750h no 1º mês)* | Varia por serviço (ex.: Keyspaces 30M writes/reads por 3 meses; DocumentDB 750h por 1 mês) | Passado o período curto de trial, **cobra integralmente** por hora/requisição/armazenamento |

### 2.2 Checklist Anti-Fatura na AWS
1. **Crie um AWS Budget de `$1.00` (Zero-Spend / Cost Budget)** com alerta por e-mail antes de provisionar qualquer banco.
2. **Para SQL relacional grátis nos primeiros 12 meses:** use **RDS Single-AZ `db.t4g.micro` (ARM/Graviton)** com **20 GB GP2**, **sem Multi-AZ** e **sem Publicly Accessible** (acesse pela VPC/EC2/SSM Session Manager para economizar até a taxa de IPv4 público!).
3. **Para banco `$0/mês` permanente na AWS (após 12 meses):** use **Amazon DynamoDB (Always Free — 25 GB / 25 RCU / 25 WCU)** ou combine com serviços gratuitos contínuos de outras nuvens (ex.: **Cloudflare D1 `5 GB`**, **Cloudflare R2 `10 GB`**).
4. **750 horas/mês são somadas entre instâncias:** 1 RDS ligada 24x7 = ~744h (grátis); 2 RDS ligadas simultaneamente = ~1.488h (paga metade!).

---

## 3. Outras Ferramentas & Bancos de Dados Online (DBaaS / Serverless Free Tiers)

Comparativo prático de bancos online gerenciados com planos gratuitos úteis para desenvolvimento, MVPs e produção leve (verifique sempre a política atual de pausa por inatividade e limites de egress):

| Plataforma / Ferramenta | Motor | O que Oferece no Plano Gratuito | Ponto de Atenção |
| :--- | :--- | :--- | :--- |
| **Supabase** | PostgreSQL (+ `pgvector`, Auth, Storage) | 2 projetos ativos, `500 MB` DB, APIs REST/GraphQL automáticas | Pausa automática após ~7 dias sem atividade no Free |
| **Neon** | PostgreSQL Serverless | *Database branching* (estilo Git), *scale-to-zero* e quota gratuita de storage/compute | Cold start leve ao acordar de *scale-to-zero* |
| **Cloudflare D1** | SQLite Edge | `5 GB` storage, `5M` leituras/dia, `100k` escritas/dia | Ideal integrado a Cloudflare Workers/Pages |
| **Turso (libSQL)** | SQLite / libSQL Edge | Bancos distribuídos com réplicas embarcadas e tier gratuito | Focado em leituras rápidas na borda |
| **TiDB Cloud Serverless** | MySQL-compatível (HTAP) | Cluster serverless compatível com MySQL + quota gratuita mensal | Excelente quando precisa de SQL MySQL sem gerenciar servidor |
| **MongoDB Atlas (`M0`)** | MongoDB | Cluster compartilhado `512 MB` **Always Free** | Sem backup automatizado PITR no `M0` |
| **Upstash** | Redis / Vector / QStash | Tier gratuito serverless por comando/requisição (HTTPS/REST + Redis TLS) | Latência e cota de comandos diários/mensais |
| **Oracle Cloud (OCI) Always Free** | Autonomous DB + VMs ARM/AMD | **2 Autonomous Databases** (`20 GB` cada) + VMs ARM para rodar PostgreSQL/Firebird/MySQL próprio | Requer atenção à verificação de conta e limites da região Home |
| **Google Cloud Always Free** | BigQuery & Firestore | BigQuery (`1 TB/mês` queries + `10 GB` storage) + Firestore (`1 GB`) | Cuidado com queries sem `LIMIT`/partição no BigQuery |
| **Azure Always Free** | Cosmos DB / SQL | Cosmos DB (`1000 RU/s` + `25 GB`) Always Free; Azure SQL Free offer | Verificar sempre limites de região e tipo de oferta na criação |

### Playgrounds SQL Online (Estudo, Prototipação & Benchmark)
- **DuckDB WASM Shell** (`shell.duckdb.org`), **SQLite Fiddle** (`sqlite.org/fiddle`), **DB Fiddle** (`db-fiddle.com`) e **Crunchy Data Postgres Playground**.
- **Regra de Segurança (LGPD):** **nunca** cole dumps reais de clientes, tokens, CPFs ou schemas confidenciais em playgrounds públicos online — use apenas dados sintéticos.
