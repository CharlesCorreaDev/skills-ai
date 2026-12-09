# ☁️ Magalu Cloud (DBaaS / Object Storage) & SQL no Kubernetes

> **Autor:** Charles Corrêa · **Versão:** `0.0.8-beta.1`  
> **Fontes Oficiais:** [docs.magalu.cloud](https://docs.magalu.cloud/) · [DBaaS](https://docs.magalu.cloud/docs/dbaas/overview) · [Kubernetes (MKS)](https://docs.magalu.cloud/docs/containers-manager/kubernetes/overview) · [Object Storage](https://docs.magalu.cloud/docs/storage/object-storage/overview)

---

## 1. Magalu Cloud DBaaS (PostgreSQL & MySQL Gerenciados no Brasil)

Para aplicações com foco em **baixa latência no Brasil**, **faturamento em reais** e **residência de dados nacional (LGPD)**, o **Magalu Cloud DBaaS** provisiona instâncias gerenciadas de **MySQL** e **PostgreSQL** em rede privativa (VPC):

- **Alta Disponibilidade & Failover:** Clusters multi-zona com replicação automática e failover transparente.
- **Backups & Snapshots Automatizados:** Snapshots gerenciados e exportações/arquivamento de dumps para o **Object Storage** (API compatível com **S3**).
- **Segurança de Rede:** Acesso restrito por **VPC**, sub-redes privadas, *Security Groups*, **Turia IAM** e conexões TLS obrigatórias.
- **Automação via CLI (`mgc`) & Terraform:**
  ```bash
  mgc auth login
  mgc dbaas instances list
  mgc dbaas snapshots list --instance-id <INSTANCE_ID>
  mgc object-storage buckets list
  ```

---

## 2. Bancos de Dados SQL no Kubernetes (DBaaS vs. Operators)

| Abordagem | Quando Escolher | Cuidados Obrigatórios |
| :--- | :--- | :--- |
| **DBaaS Externo na VPC** *(Magalu DBaaS, Cloud SQL, RDS)* | **Padrão recomendado** para a maioria das equipes: backups, failover e upgrades gerenciados fora do ciclo dos pods. | Conecte via IP privado/VPC peering, TLS e `NetworkPolicy` restrita. |
| **Kubernetes Operator** *(CloudNativePG, Percona/MySQL Operator, MariaDB Operator)* | Quando precisa de controle total GitOps, portabilidade multi-cloud ou clusters efêmeros de QA/staging. | Use sempre **`StatefulSet`** (nunca `Deployment`), `PersistentVolumeClaim` em SSD (`reclaimPolicy: Retain`), `PodDisruptionBudget` e backups WAL/dumps contínuos em Object Storage S3. |

### Checklist de Produção SQL em Kubernetes
1. **Nunca use `Deployment`** nem `emptyDir` para bancos SQL — perda garantida de dados ao reiniciar o pod.
2. **Pooler na frente do banco:** Evite que dezenas de réplicas de microsserviços esgotem `max_connections`; use **PgBouncer** (nativo no CloudNativePG `Pooler` CRD) ou **ProxySQL**.
3. **Credenciais & Rotação:** Use Kubernetes `Secrets` com criptografia *at-rest* no etcd ou **External Secrets Operator** / cofre externo; nunca versione senhas nos manifestos YAML.
4. **Probes & Graceful Shutdown:** Configure `readinessProbe`/`livenessProbe` leves (`pg_isready`) e `terminationGracePeriodSeconds` suficiente para flush limpo de transações/checkpoints.
