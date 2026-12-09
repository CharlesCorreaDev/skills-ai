# ☸️ Kubernetes Master (`v0.0.1-beta.1`)

> **Idioma / Language:** 🇧🇷 Português | [🇺🇸 English](README.en.md)
> **Autor:** Charles Corrêa · **Versão:** [`0.0.1-beta.1`](VERSION) (Beta) · **Licença:** MIT

Especialista completo em **Kubernetes Core, Multi-Cloud, Edge, Local, Segurança, FinOps e Servidores MCP Kubernetes** — projetado para planejar decisões Day-0/Day-1, auditar manifestos YAML/Helm, otimizar custos e operar clusters com segurança Read-Only First.

---

## 🎯 Provedores, Motores & MCPs Cobertos

- **Hyperscalers & Enterprise:** Google **GKE** (Autopilot, Dataplane V2, Fleet Management, Config Sync, Policy Controller), Microsoft **Azure AKS**, Amazon **EKS / EKS Distro**, Oracle **OKE** e **Red Hat OpenShift Kubernetes Engine (4.20)**.
- **Clouds Ágeis, Edge & Local:** **DigitalOcean (DOKS)**, **Akamai/Linode (LKE + Edge Gateway)**, **Magalu Cloud (MKS)**, **Hostinger VPS (K3s)**, **Kind**, **Minikube** e **Podman Play Kube**.
- **Servidores MCP Kubernetes:** `manusa/kubernetes-mcp-server`, `Flux159/mcp-server-kubernetes`, `Azure/aks-mcp`, `rohitg00/kubectl-mcp-server`, `weibaohui/k8m`, `weibaohui/kom`, `kubernetes-mcp-guard`, `k8s-guardian`, `metoro-mcp-server`, `rad-security`, `rancher-mcp-server`, `multicluster-mcp-server` e outros.

---

## 🛠️ Scripts & Templates Inclusos

| Arquivo | Função |
| :--- | :--- |
| [`scripts/k8s_doctor.py`](scripts/k8s_doctor.py) | Audita ferramentas locais (`kubectl`, `helm`, `kind`, `az`, `gcloud`, `aws`, `oci`, `doctl`, `mgc`, `oc`) e contexto ativo sem expor segredos (`--json`). |
| [`scripts/k8s_manifest_auditor.py`](scripts/k8s_manifest_auditor.py) | Audita manifestos YAML/JSON quanto a segurança (`privileged`, root, `hostNetwork`) e confiabilidade (`requests`/`limits`, probes, `:latest`, `StatefulSet` para bancos). |
| [`templates/deployment-hardened.yaml`](templates/deployment-hardened.yaml) | Modelo endurecido com `Deployment`, `Service`, `HPA`, `PodDisruptionBudget` e `NetworkPolicy`. |
| [`templates/mcp-kubernetes-config.json`](templates/mcp-kubernetes-config.json) | Configuração pronta de servidores MCP Kubernetes em modo Read-Only. |

---

## 📚 Guias de Referência (`references/`)

1. [Kubernetes Core, Workloads & Day-0/Day-1](references/arquitetura-core-workloads-e-day0.md)
2. [Hyperscalers & Enterprise (GKE, AKS, EKS, OKE, OpenShift)](references/provedores-cloud-gke-aks-eks-oke-openshift.md)
3. [Clouds Ágeis, Edge & Local (DOKS, LKE, MKS, Hostinger, K3s, Kind)](references/provedores-ageis-doks-lke-mks-hostinger-local.md)
4. [Rede eBPF/Cilium, Gateway API & Segurança](references/rede-ebpf-gateway-api-e-seguranca.md)
5. [Storage, StatefulSets, Bancos SQL & FinOps](references/armazenamento-statefulsets-bancos-e-finops.md)
6. [Servidores MCP Kubernetes & Code Mode](references/servidores-mcp-kubernetes-e-codemode.md)
7. [Integração no Ecossistema & Fontes Oficiais](references/integracao-ecossistema-e-fontes.md)

---

## Instalação / Installation

> Para detalhes de configuração por agente (`Antigravity`, `Claude Code`, `Cursor`, `Gemini CLI`, `Codex`) e MCPs, leia [`install.md`](install.md).

### 🐧 Linux
```bash
git clone https://github.com/CharlesCorreaDev/skills-ai.git
cp -r skills-ai/kubernetes-master ~/.agents/skills/kubernetes-master
npx skills@latest add CharlesCorreaDev/skills-ai --skill=kubernetes-master
```

### 🍎 macOS
```bash
git clone https://github.com/CharlesCorreaDev/skills-ai.git
cp -r skills-ai/kubernetes-master ~/.agents/skills/kubernetes-master
npx skills@latest add CharlesCorreaDev/skills-ai --skill=kubernetes-master
```

### 🪟 Windows (PowerShell)
```powershell
git clone https://github.com/CharlesCorreaDev/skills-ai.git
Copy-Item -Recurse -Force .\skills-ai\kubernetes-master "$HOME\.agents\skills\kubernetes-master"
npx skills@latest add CharlesCorreaDev/skills-ai --skill=kubernetes-master
```
