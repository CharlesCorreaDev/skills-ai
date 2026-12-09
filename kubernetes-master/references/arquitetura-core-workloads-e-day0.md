# ☸️ Kubernetes Core, Workloads & Decisões Day-0 vs. Day-1

> **Autor:** Charles Corrêa · **Versão:** `0.0.1-beta.1` · **Referência Base:** [kubernetes.io/docs/home](https://kubernetes.io/docs/home/)

## 1. Decisões Day-0 (Difíceis de Mudar Depois) vs. Day-1

Seguindo a arquitetura consolidada de clusters produtivos (AKS / GKE / EKS):

| Fase | Decisões Críticas | Por Que Importa |
| :--- | :--- | :--- |
| **Day-0 (Pré-Criação)** | **CNI & Modelo de IP** (Overlay vs. VPC Native/Flat), **CIDRs** sem colisão com VPC/VPN on-premises, **API Server privado vs. público** e **SKU do Cluster** (GKE Autopilot/Standard, AKS Automatic/Standard). | Mudar modelo CNI, CIDRs ou exposição privada depois exige recriar o cluster ou migrar cargas. |
| **Day-1 (Pós-Criação)** | Add-ons de observabilidade, **Gateway API**, **Policy Controller / Gatekeeper**, **External Secrets**, **HPA / VPA / KEDA**, **Config Sync / Argo CD**. | Podem ser habilitados e ajustados continuamente via GitOps sem recriar o cluster. |

---

## 2. Seleção de Workloads

| Recurso | Quando Usar | Não Usar Para |
| :--- | :--- | :--- |
| **`Deployment`** | APIs stateless, frontends, workers de fila sem identidade fixa. | Bancos de dados ou apps que dependem de disco exclusivo por réplica. |
| **`StatefulSet`** | Bancos SQL/NoSQL via Operator, Kafka, Redis Cluster (identidade de rede `pod-0`, `pod-1` e PVC dedicado). | Microsserviços stateless comuns. |
| **`DaemonSet`** | Coletores de logs/métricas (Fluent Bit, Node Exporter), agentes CNI/eBPF e drivers CSI em todo nó. | Aplicações de negócio escaláveis por requisição. |
| **`Job` / `CronJob`** | Migrations versionadas (`Flyway`/`Doctrine`/`Alembic`), backups agendados, ETLs em lote. | Serviços HTTP contínuos. |

---

## 3. Probes, Lifecycle & Resiliência

- **`startupProbe`:** Protege apps lentos na inicialização antes de acionar `livenessProbe`.
- **`readinessProbe`:** Retira o pod do `Service`/LoadBalancer durante aquecimento ou sobrecarga (nunca faça `readinessProbe` derrubar o pod se o banco cair em cascata!).
- **`livenessProbe`:** Reinicia apenas em deadlock real da aplicação.
- **`PodDisruptionBudget (PDB)`:** Garante `minAvailable: 1` (ou `maxUnavailable`) durante upgrades de nós e *node drains*.
- **Graceful Shutdown:** Combine `preStop` sleep curto + tratamento de `SIGTERM` na aplicação para drenar conexões HTTP/SQL antes do `terminationGracePeriodSeconds`.
