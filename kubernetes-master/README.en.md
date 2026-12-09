# ☸️ Kubernetes Master (`v0.0.1-beta.1`)

> **Language / Idioma:** [🇧🇷 Português](README.md) | 🇺🇸 English
> **Author:** Charles Corrêa · **Version:** [`0.0.1-beta.1`](VERSION) (Beta) · **License:** MIT

Full-spectrum specialist for **Kubernetes Core, Multi-Cloud, Edge, Local Clusters, Security, FinOps, and Kubernetes MCP Servers** — engineered for Day-0/Day-1 planning, static YAML/Helm security auditing, cost optimization, and Read-Only-First MCP cluster operations.

---

## 🎯 Covered Platforms & Tooling

- **Hyperscalers & Enterprise:** Google **GKE** (Autopilot, Dataplane V2, Fleet Management, Config Sync, Policy Controller), Microsoft **Azure AKS**, Amazon **EKS / EKS Distro**, Oracle **OKE**, and **Red Hat OpenShift Kubernetes Engine (4.20)**.
- **Agile, Edge & Local Clouds:** **DigitalOcean (DOKS)**, **Akamai/Linode (LKE + Edge Gateway)**, **Magalu Cloud (MKS)**, **Hostinger VPS (K3s)**, **Kind**, **Minikube**, and **Podman Play Kube**.
- **Kubernetes MCP Servers:** `manusa/kubernetes-mcp-server`, `Flux159/mcp-server-kubernetes`, `Azure/aks-mcp`, `rohitg00/kubectl-mcp-server`, `weibaohui/k8m`, `weibaohui/kom`, `kubernetes-mcp-guard`, `k8s-guardian`, `metoro-mcp-server`, `rad-security`, `rancher-mcp-server`, `multicluster-mcp-server`.

---

## 🛠️ Included Scripts & Templates

| File | Purpose |
| :--- | :--- |
| [`scripts/k8s_doctor.py`](scripts/k8s_doctor.py) | Inventories local CLIs (`kubectl`, `helm`, `kind`, `az`, `gcloud`, `aws`, `oci`, `doctl`, `mgc`, `oc`) and current context safely (`--json`). |
| [`scripts/k8s_manifest_auditor.py`](scripts/k8s_manifest_auditor.py) | Audits YAML/JSON manifests for privilege escalation, missing requests/limits, missing probes, `:latest` tags, and DB `Deployment` misuse. |
| [`templates/deployment-hardened.yaml`](templates/deployment-hardened.yaml) | Hardened `Deployment`, `Service`, `HPA`, `PodDisruptionBudget`, and `NetworkPolicy`. |
| [`templates/mcp-kubernetes-config.json`](templates/mcp-kubernetes-config.json) | Ready-to-use Read-Only Kubernetes MCP server configuration template. |

---

## Instalação / Installation

- **Linux / macOS:** `npx skills@latest add CharlesCorreaDev/skills-ai --skill=kubernetes-master` or copy `kubernetes-master/` into `~/.agents/skills/kubernetes-master`.
- **Windows (PowerShell):** `npx skills@latest add CharlesCorreaDev/skills-ai --skill=kubernetes-master` or `Copy-Item -Recurse -Force .\kubernetes-master "$HOME\.agents\skills\kubernetes-master"`.
