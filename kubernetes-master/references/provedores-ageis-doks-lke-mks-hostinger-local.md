# ⚡ Clouds Ágeis, Edge & Local: DOKS, Akamai LKE, Magalu MKS, Hostinger & K3s/Kind

> **Autor:** Charles Corrêa · **Versão:** `0.0.1-beta.1`

## 1. DigitalOcean Kubernetes (DOKS)

- Control plane gerenciado gratuito (pague apenas pelos Worker Nodes/Load Balancers/Volumes).
- CLI oficial `doctl`:
  ```bash
  doctl auth init
  doctl kubernetes cluster create prod-doks --region nyc1 --size s-2vcpu-4gb --count 3
  doctl kubernetes cluster kubeconfig save prod-doks
  ```

---

## 2. Akamai Connected Cloud / Linode Kubernetes Engine (LKE) & Edge Gateway

- **LKE:** Clusters rápidos com `linode-cli` ou Terraform, sem taxa de control plane (plano padrão) e integração com NodeBalancers e Block Storage.
- **Edge LKE Gateway (`akamai-developers/edge-lke-gateway`):** Padrão de referência combinando **LKE + Envoy Gateway + Gateway API v1 (`GatewayClass`, `Gateway`, `HTTPRoute`)** para roteamento regional de baixa latência (incluindo PoPs LATAM) e injeção de headers na borda.

---

## 3. Magalu Cloud: Managed Kubernetes Service (MKS)

- **Documentação:** [docs.magalu.cloud/docs/containers-manager/kubernetes/overview](https://docs.magalu.cloud/docs/containers-manager/kubernetes/overview)
- Foco em **baixa latência no Brasil**, **faturamento em R$** e **LGPD** (residência nacional), com múltiplos *nodepools*, *Container Registry* com Proxy-Cache, *Block Storage* (PVCs SSD), *Object Storage* compatível com S3, *Turia IAM* e integração direta na mesma VPC com **Magalu Cloud DBaaS** (PostgreSQL/MySQL).
- CLI `mgc`:
  ```bash
  mgc auth login
  mgc kubernetes cluster list
  mgc kubernetes cluster kubeconfig --cluster-id <CLUSTER_ID> > ~/.kube/config-mgc
  ```

---

## 4. Hostinger (VPS KVM + K3s Self-Hosted) & Kubernetes Local

| Cenário | Ferramenta | Uso Recomendado |
| :--- | :--- | :--- |
| **VPS Gerenciada de Baixo Custo** | **Hostinger KVM + K3s** | Máximo hardware/preço; instale K3s (`curl -sfL https://get.k3s.io \| sh -`), proteja porta `6443` via firewall/VPN e use Cloudflare Tunnel se não quiser expor IP público. |
| **Desenvolvimento Local / CI** | **Kind** (sobre Kiri/Docker/Podman) | Clusters multi-nó rápidos em contêineres para testar Helm charts, Operators e CI. |
| **Single-Node Leve / Edge** | **K3s** / **Kiri `kiri k8s start`** | Sobe cluster local k3s integrado em ~20s no Kiri ou em Linux/macOS/WSL 2. |
| **Aprendizado Guiado** | **Minikube** / `podman play kube` | Add-ons prontos (`metrics-server`, `ingress`) e testes locais. |
