# Changelog

## [0.0.2-beta.1] - 2026-12-10

### Fixed
- Regra **Zero Janelas Novas & Execução Sequencial** (Windows/Linux/macOS) e `headless-shim` (`CREATE_NO_WINDOW`) em scripts Python (#8, #9).

Todas as mudanças notáveis da skill `kubernetes-master` serão documentadas neste arquivo seguindo o padrão [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/) e [Semantic Versioning 2.0.0](https://semver.org/lang/pt-BR/).

## [0.0.1-beta.1] - 2026-12-09

### Adicionado
- Lançamento inicial em estágio **Beta (`0.0.1-beta.1`)** da suíte **Kubernetes Master**, autoria de **Charles Corrêa**.
- Topologia com **9 subagentes funcionais** e **5 portões invioláveis** (Day-0 vs Day-1, Context Pinning, Read-Only MCP First, Hardening YAML e Zero Segredos).
- **7 guias modulares em `references/`** cobrindo:
  - Kubernetes Core, Workloads & Day-0/Day-1.
  - **GKE** (Autopilot, Dataplane V2, Fleet Management, Config Sync, Policy Controller, Multi-Cloud AWS), **Azure AKS** (Automatic/Standard, CNI Overlay), **AWS EKS / EKS Distro**, **Oracle OKE** e **Red Hat OpenShift Kubernetes Engine (4.20)**.
  - **DigitalOcean DOKS**, **Akamai/Linode LKE + Edge Gateway**, **Magalu Cloud MKS**, **Hostinger VPS K3s**, **Kind** e **Minikube**.
  - Rede eBPF/Cilium, Gateway API, RBAC, Workload Identity, OPA Gatekeeper e Pod Security Standards.
  - StorageClasses, PVCs `Retain`, `StatefulSets`/Operators SQL e FinOps/Cost Optimization.
  - Catálogo curado e arquitetura segura para **Servidores MCP Kubernetes** (`manusa/kubernetes-mcp-server`, `Flux159/mcp-server-kubernetes`, `Azure/aks-mcp`, `rohitg00/kubectl-mcp-server`, `weibaohui/k8m`, `kubernetes-mcp-guard`, etc.) + integração com `mcp-builder` e `code-mode-builder`.
- Scripts Python 3.9+ stdlib (`scripts/k8s_doctor.py` e `scripts/k8s_manifest_auditor.py`) e templates prontos (`templates/deployment-hardened.yaml`, `templates/mcp-kubernetes-config.json`).
- Documentação bilíngue (`README.md`, `README.en.md`, `install.md`) e integração com o ecossistema de 13 skills.
