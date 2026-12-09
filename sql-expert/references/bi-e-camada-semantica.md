# 📈 Ferramentas de BI, Camada Semântica & Modelagem Analítica

> **Autor:** Charles Corrêa · **Versão:** `0.0.2-beta.1`

Conectar ferramentas de BI diretamente a tabelas transacionais normalizadas (3FN) sem camada semântica ou modelagem analítica gera joins lentos, métricas inconsistentes e risco de sobrecarga em produção.

---

## 1. Principais Ferramentas de BI & Boas Práticas SQL

| Ferramenta | Recursos SQL / Semânticos | Boas Práticas Essenciais | Documentação Oficial |
| :--- | :--- | :--- | :--- |
| **Apache Superset** *(+ Preset)* | Datasets virtuais, SQL Lab, templates Jinja, métricas certificadas, Row-Level Security (RLS) e cache Redis/Celery. *(Veja também [`apache-superset-expert`](../../apache-superset-expert/SKILL.md).)* | Prefira datasets sobre views/marts prontos; habilite cache por dataset e limite `ROW_LIMIT` no SQL Lab. | [superset.apache.org](https://superset.apache.org/) |
| **Metabase** | Modelos (*Models*), SQL com variáveis `{{filtro}}` e *Field Filters*, *Snippets* SQL reutilizáveis, segmentos e métricas. | Use *Field Filters* conectados a colunas indexadas em vez de concatenar texto; evite `SELECT *` em modelos pesados. | [metabase.com/docs/latest](https://www.metabase.com/docs/latest/) |
| **Microsoft Power BI** | Import (VertiPaq), DirectQuery, Composite Models, Power Query (M) e DAX. | Modele em **Star Schema** (Fato + Dimensões); preserve **Query Folding** no Power Query para empurrar filtros/joins para o SQL antes de importar. | [learn.microsoft.com/en-us/power-bi](https://learn.microsoft.com/en-us/power-bi/) · [Guidance](https://learn.microsoft.com/en-us/power-bi/guidance/) |
| **Looker / Looker Studio** | Looker: camada semântica **LookML** e *Persistent Derived Tables* (PDTs). Looker Studio: conectores diretos e *data blending*. | No Looker Studio, faça joins, agregações e casts **no SQL/BigQuery/dbt a montante**, evitando *blending* pesado na camada visual. | [support.google.com/looker-studio](https://support.google.com/looker-studio/) |
| **Grafana** | Macros temporais (`$__timeFilter(coluna)`, `$__interval`, `$__timeGroup`) e variáveis de painel. | Sempre filtre pela coluna temporal indexada/particionada usando `$__timeFilter(...)` e agregue no banco por bucket temporal. | [grafana.com/docs](https://grafana.com/docs/grafana/latest/) |
| **Redash & Tableau** | Redash: parâmetros `{{param}}` e Query Results Data Source. Tableau: Extracts (Hyper) vs Live, Relationships. | Use *Extracts* ou tabelas agregadas para painéis executivos de alta concorrência; evite Custom SQL com subqueries aninhadas em modo Live. | [redash.io/help](https://redash.io/help/) · [help.tableau.com](https://help.tableau.com/) |
| **dbt (data build tool)** | Transformação SQL modular (`staging → intermediate → marts`), testes de schema (`unique`, `not_null`, `relationships`), modelos incrementais e linhagem. | Padronize a lógica de negócio no dbt antes do BI para que Superset, Power BI e Metabase leiam a mesma verdade única. | [docs.getdbt.com](https://docs.getdbt.com/guides/best-practices) |

---

## 2. Padrão Star Schema & Camadas Analíticas para BI

```text
[OLTP / APIs / Arquivos]
         │ (ETL: Flow PHP, Airbyte, dlt, Spark)
         ▼
   [Staging / Bronze]   ──► Limpeza, tipos corretos, deduplicação
         │
         ▼
 [Intermediate / Silver] ──► Joins de negócio, regras canônicas
         │
         ▼
   [Marts / Gold (Star Schema)] ──► Tabela Fato (eventos/valores) + Dimensões (tempo, cliente, produto)
         │
         ▼
[BI: Superset / Metabase / Power BI / Grafana / Looker]
```

### Regras de Ouro para Queries de BI
1. **Leia de Réplicas, Warehouses ou Marts:** Nunca aponte dashboards abertos direto para o banco OLTP primário sem réplica de leitura ou tabela materializada.
2. **Star Schema > Tabelas Únicas Gigantes ou 3FN Profunda:** Tabelas Fato enxutas ligadas por chaves substitutas a Dimensões pequenas maximizam compressão colunar (VertiPaq/ClickHouse/Parquet/BigQuery).
3. **Empurre Filtros Temporais e Granularidade para o SGBD:** Garanta que `WHERE data >= ... AND data < ...` seja SARGable e use partições quando disponível.
4. **Métricas Certificadas na Camada Semântica:** Defina fórmulas de receita líquida, churn e ticket médio uma única vez (dbt / LookML / Superset Dataset / Power BI Model) — nunca duplicadas em dezenas de gráficos.
