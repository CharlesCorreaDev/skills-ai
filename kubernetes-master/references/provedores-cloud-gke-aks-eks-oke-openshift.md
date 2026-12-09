# ☁️ Hyperscalers & Enterprise: GKE, AKS, EKS, Oracle OKE & OpenShift

> **Autor:** Charles Corrêa · **Versão:** `0.0.1-beta.1`

## 1. Google Kubernetes Engine (GKE)

- **Modos:** **Autopilot** (Google gerencia nós, segurança e cobra por recurso de pod; ideal para menor carga operacional) vs. **Standard** (controle fino de node pools, GPUs/TPUs e tuning de kernel).
- **Rede & Observabilidade:** **GKE Dataplane V2** (baseado em **Cilium / eBPF**) entrega *NetworkPolicy* nativa em eBPF e métricas de fluxo em tempo real sem overhead de `iptables`. Não instale eBPF de terceiros conflitante em cima do Dataplane V2.
- **Governança Multi-Cluster & GitOps:**
  - **Fleet Management:** agrupa clusters logicamente entre projetos/regiões e multi-cloud (**GKE Multi-Cloud on AWS**), habilitando **Multi-Cluster Services (MCS)** e gerenciamento por times (*Team Management*).
  - **Config Sync:** sincroniza manifestos declarativos direto do Git (repositório de plataforma separado dos repositórios de apps) evitando *configuration drift*.
  - **Policy Controller (OPA Gatekeeper):** impõe *guardrails* (CIS Benchmarks, exigência de `PDB`, `requests`/`limits`, bloqueio de `privileged`). Teste novas políticas em `audit` antes de mudar para `enforce`.
- **Banco, Storage & ML:** Prefira **Cloud SQL** / **AlloyDB** / **Spanner** via Private Service Connect + **Workload Identity**; para GPU/AI use GKE Autopilot/Standard com drivers gerenciados.

---

## 2. Microsoft Azure Kubernetes Service (AKS)

- **SKUs:** **AKS Automatic** (provisionamento opinativo e seguro por padrão) vs. **AKS Standard** (flexibilidade total de rede, node pools e *Spot* nodes).
- **Rede Day-0:** Prefira **Azure CNI Overlay** (ou **Azure CNI Powered by Cilium** para eBPF) evitando esgotar IPs da VNet, e avalie **Private API Server** + egress controlado (Azure Firewall/NAT Gateway).
- **Identidade & Governança:** **Azure Workload Identity** (sem segredos estáticos em pods), **Azure Policy for AKS** e **Deployment Safeguards**.

---

## 3. Amazon EKS & EKS Distro (AWS)

- **Componentes:** Control plane gerenciado multi-AZ, **Managed Node Groups** / **AWS Fargate** / **Karpenter** (escalonamento just-in-time de nós e *Spot* com consolidação automática).
- **Rede & Identidade:** **Amazon VPC CNI** (IPs nativos da VPC ou prefix delegation), **IAM Roles for Service Accounts (IRSA)** ou **EKS Pod Identity**.
- **EKS Distro:** Distribuição open source idêntica à usada pela AWS para rodar Kubernetes consistente *on-premises* ou em outras nuvens.

---

## 4. Oracle Container Engine for Kubernetes (OKE) & Self-Managed

- **OKE (OCI):** Control plane gratuito no plano básico; excelente custo/benefício combinando **Always Free ARM (Ampere A1 até 4 OCPUs / 24 GB RAM)** com clusters gerenciados e **OCI Workload Identity**.
- **Self-Managed em OCI:** Suporte oficial quando é necessário controle total de versões/kernel sobre instâncias Compute Bare Metal ou VM.

---

## 5. Red Hat OpenShift Kubernetes Engine (OCP 4.20)

- Baseado em **RHEL CoreOS** com ciclo completo integrado (Operator Lifecycle Manager, console corporativo, router/Ingress e **Security Context Constraints — SCCs**).
- **Atenção de Portabilidade:** OpenShift bloqueia containers rodando como root por padrão via `restricted-v2` SCC. Sempre configure `runAsNonRoot: true` e evite `UID` fixo arbitrário quando quiser portar Helm charts para OpenShift (`oc`).
