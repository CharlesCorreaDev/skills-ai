# 🔐 Rede eBPF/Cilium, Gateway API & Segurança Zero-Trust

> **Autor:** Charles Corrêa · **Versão:** `0.0.1-beta.1`

## 1. Rede Moderna: eBPF/Cilium & Gateway API

- **Padronize em eBPF onde disponível:** **GKE Dataplane V2** e **Azure CNI Powered by Cilium** substituem cadeias lentas de `iptables` por roteamento e `NetworkPolicy` L3/L4 em **eBPF** no kernel.
- **Gateway API (`GatewayClass` → `Gateway` → `HTTPRoute`) > Legacy Ingress:** Separa papéis entre time de Infraestrutura (`Gateway` / TLS / LoadBalancer) e time de Produto (`HTTPRoute`, canary/traffic splitting, header routing), funcionando de forma portável entre GKE, AKS, EKS, LKE (Envoy Gateway) e Cilium.
- **NetworkPolicy (Default-Deny):** Aplique política padrão bloqueando tráfego L3/L4 não autorizado dentro de namespaces sensíveis, liberando apenas DNS (UDP/TCP 53), Ingress autorizado e portas específicas de banco (ex.: `5432`).

---

## 2. Segurança Zero-Trust & Policy-as-Code

1. **Pod Security Standards (`restricted`):**
   - `runAsNonRoot: true`, `allowPrivilegeEscalation: false`, `readOnlyRootFilesystem: true`, `capabilities.drop: ["ALL"]`, `seccompProfile.type: RuntimeDefault`.
   - Nunca use `privileged: true`, `hostNetwork: true`, `hostPID: true` ou `hostPath` em cargas comuns.
2. **Identidade Sem Segredos Estáticos:**
   - Use **Workload Identity** (GKE / AKS / OCI) ou **IRSA / Pod Identity** (EKS) vinculando `ServiceAccount` do K8s a papéis IAM de nuvem.
   - Para senhas de banco/APIs, use **External Secrets Operator** sincronizando de cofres (AWS Secrets Manager, GCP Secret Manager, Azure Key Vault, HashiCorp Vault).
3. **RBAC Mínimo & Namespaces Isolados:**
   - Separe ambientes (`dev`, `staging`, `prod`) ou tenants por `Namespace` + `ResourceQuota` + `LimitRange` + `RoleBinding` com menor privilégio (evite `cluster-admin` para pipelines/usuários).
4. **Policy-as-Code:** Imponha regras com **Policy Controller / OPA Gatekeeper** ou **Kyverno** (sempre validando primeiro em modo `audit` antes de `enforce`).
