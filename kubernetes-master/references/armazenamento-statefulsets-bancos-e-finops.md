# 💾 Storage, StatefulSets, Bancos SQL & FinOps

> **Autor:** Charles Corrêa · **Versão:** `0.0.1-beta.1`

## 1. Storage & Bancos de Dados no Kubernetes

- **CSI & `StorageClass`:** Prefira volumes SSD gerenciados por CSI com `volumeBindingMode: WaitForFirstConsumer` (evita criar disco em Zona A enquanto o pod é agendado na Zona B).
- **Política de Retenção (`reclaimPolicy`):** Para bancos ou dados críticos, exija **`Retain`** (nunca `Delete` acidental ao apagar o PVC!).
- **DBaaS na VPC vs. Operators SQL:**
  - **DBaaS na VPC** (Cloud SQL, Azure SQL/PG, RDS, Magalu Cloud DBaaS) é o padrão recomendado para menor risco operacional.
  - Quando rodar banco dentro do K8s, use **Operators maduros** (**CloudNativePG**, **Percona/MySQL Operator**, **MariaDB Operator**) sobre **`StatefulSet`** + pooler (**PgBouncer** / **ProxySQL**) + backups contínuos WAL/dumps em Object Storage S3. Consulte [`../../sql-expert/references/magalu-cloud-dbaas-e-kubernetes-sql.md`](../../sql-expert/references/magalu-cloud-dbaas-e-kubernetes-sql.md).

---

## 2. FinOps, Rightsizing & Escalonamento

1. **Rightsizing de `requests` e `limits`:**
   - `requests` define o quanto o scheduler reserva (custo direto!). `requests` superdimensionados geram nós ociosos; ausência de `limits` de memória causa *OOMKill* em cadeia no nó.
   - Use **Vertical Pod Autoscaler (VPA)** em modo `Off`/`Recommend` primeiro para calibrar CPU/RAM reais antes de automatizar.
2. **Escalonamento Horizontal:**
   - **HPA (`autoscaling/v2`):** CPU/Memória ou métricas customizadas (Prometheus/KEDA para filas SQS/RabbitMQ/Kafka).
   - **Cluster Autoscaler / Karpenter / GKE Autopilot:** Combina nós *On-Demand* (para Control Plane / StatefulSets / sistema) com nós **Spot / Preemptible** (para workers stateless tolerantes a interrupção com `PDB`).
3. **Métricas de Custo (GKE Cost Optimization / Kubecost / OpenCost):** Monitore custo por `namespace`, `team` e `workload` via labels padronizadas (`app.kubernetes.io/part-of`, `team`, `cost-center`).
