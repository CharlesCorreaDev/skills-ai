# ☁️ Administração Multi-Cloud, IaC (Terraform/Ansible) & FinOps

> **Autor:** Charles Corrêa · **Versão:** `0.0.1-beta.1`

## 1. Matriz de Provedores & Casos Ideais

| Provedor | Pontos Fortes | CLIs / Ferramentas |
| :--- | :--- | :--- |
| **AWS** | Ecossistema completo (EC2, ECS/EKS, RDS, S3, CloudFront, IAM/SSM). | `aws`, `eksctl` |
| **Google Cloud (GCP)** | GKE Autopilot/Dataplane V2, Cloud Run, BigQuery, Cloud SQL, Fleet. | `gcloud` |
| **Microsoft Azure** | AKS, App Service, Azure SQL, Entra ID, integração Microsoft 365. | `az` |
| **Oracle Cloud (OCI)** | Always Free ARM (4 OCPUs / 24 GB RAM), OKE gratuito no control plane. | `oci` |
| **Magalu Cloud** | Baixa latência no Brasil, faturamento em R$, LGPD, MKS, DBaaS e Object Storage S3. | `mgc` |
| **DigitalOcean & Akamai/LKE** | Simplicidade, preços previsíveis, DOKS/LKE sem taxa de control plane. | `doctl`, `linode-cli` |
| **Hostinger** | VPS KVM de baixo custo com Docker/Kiri/K3s para projetos enxutos. | SSH / Panel / API |
| **Cloudflare** | DNS rápido, CDN, WAF, SSL/TLS, Workers, R2 (egress zero) e Zero Trust Tunnel. | `cloudflared`, `wrangler` |

---

## 2. Infraestrutura como Código (IaC) & Governança IAM

- **Terraform / OpenTofu:** State remoto cifrado com locking (S3 + lock, GCS ou Terraform Cloud); nunca altere produção manualmente no console (*clickops*) sem importar para o state.
- **Ansible:** Idempotência para configuração de SO, usuários, `sysctl`, Nginx, Fail2Ban e atualizações em lote; sempre rode `ansible-playbook --check --diff` antes.
- **IAM Menor Privilégio:** Prefira SSO/OIDC (GitHub Actions OIDC → AWS/GCP/Azure) em vez de chaves IAM de longa duração.

## 3. FinOps em Nuvem

1. **Right-sizing contínuo:** Reduza VMs/DBs com CPU < 15% sustentada e elimine volumes órfãos/IPs não associados/snapshots antigos.
2. **Egress Zero & CDN:** Sirva assets estáticos e backups via **Cloudflare R2 / CDN** para cortar custos de transferência de saída.
3. **Spot / Preemptible & Savings:** Use instâncias Spot para workers stateless e *Savings Plans* apenas após estabilizar baseline.
