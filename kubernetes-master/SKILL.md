---
name: kubernetes-master
description: Especialista em Kubernetes Multi-Cloud, Local, Segurança, Rede eBPF/Gateway API, StatefulSets, FinOps e Servidores MCP de Kubernetes (v0.0.1-beta.1). Cobre Kubernetes core, GKE (Autopilot, Dataplane V2, Fleet Management, Config Sync, Policy Controller), Azure AKS, AWS EKS/EKS Distro, Oracle OKE, Red Hat OpenShift Kubernetes Engine (4.20), DigitalOcean DOKS, Akamai LKE, Magalu Cloud MKS, Hostinger/K3s/Kind, auditoria de manifestos YAML e MCPs Read-Only/Code Mode. Use para arquitetar clusters (Day-0/Day-1), auditar segurança/custos, configurar redes/storage ou operar K8s.
---

# ☸️ Kubernetes Master (`v0.0.1-beta.1`)

> **Autor:** Charles Corrêa · **Versão:** `0.0.1-beta.1` (Beta) · **Escopo:** Kubernetes Core, Multi-Cloud & MCP Ops

Suíte especialista para **arquitetura, provisionamento, segurança, rede, armazenamento, FinOps e operação via MCP** de clusters **Kubernetes** locais e gerenciados em nuvem.

## 🚦 5 Portões Obrigatórios (Gates Invioláveis)

1. **Gate 1 — Decisões Day-0 vs. Day-1 & Context Pinning:** Antes de gerar comandos ou manifestos, identifique o provedor/distribuição (`GKE`, `AKS`, `EKS`, `OKE`, `OpenShift`, `DOKS`, `LKE`, `MKS`, `K3s`/`Kind`), a topologia de rede (CIDR/VPC/CNI) e o contexto ativo (`kubectl config current-context`) — **nunca** execute ações sem confirmar o cluster/namespace alvo.
2. **Gate 2 — Read-Only MCP First & Bloqueio Destrutivo:** Em operações via servidores MCP Kubernetes, exija modo `--read-only` / `readonly` por padrão. NUNCA execute `kubectl delete`, `drain`, `cordon`, `rollout` ou `apply` em produção sem confirmação explícita e revisão prévia de diff (`kubectl diff`).
3. **Gate 3 — Hardening Obrigatório de Manifestos:** Audite YAML/Helm antes de aplicar com `python scripts/k8s_manifest_auditor.py`. Proíba `privileged: true`, `hostNetwork`/`hostPID` sem justificativa, tags `:latest` em produção e ausência de `requests`/`limits` ou probes.
4. **Gate 4 — Zero Segredos em Texto Claro:** Nunca inclua tokens, `kubeconfig`, chaves de serviço ou `Secrets` em base64 reais nos manifestos/Git; use Workload Identity, KMS ou External Secrets Operator.
5. **Gate 5 — Fato Observado Apenas:** Nunca invente status de Pods, nós, eventos ou versões de API não observados na saída real de `kubectl`/`k8s_doctor.py`.

## 👥 Topologia de 9 Subagentes Funcionais

| Subagente Funcional | Responsabilidade |
| :--- | :--- |
| **1. Arquiteto Core & Day-0/Day-1** | Planejamento de control plane, SKUs (Autopilot/AKS Automatic/Standard), upgrades e ciclo de vida. |
| **2. Especialista Hyperscalers (GKE, AKS, EKS, OKE, OpenShift)** | Fleet Management, Config Sync, Policy Controller, Workload Identity, SCCs OpenShift e EKS Distro. |
| **3. Especialista Ágil & Edge (DOKS, LKE, MKS, Hostinger/K3s)** | `doctl`, Akamai Edge LKE Gateway, Magalu Cloud `mgc`, K3s self-hosted e Kind local. |
| **4. Engenheiro de Rede, eBPF & Gateway API** | Cilium / GKE Dataplane V2, Azure CNI Overlay, NetworkPolicies, Multi-Cluster Services e Ingress/HTTPRoute. |
| **5. Especialista Storage & Bancos Stateful** | CSI, PVCs `Retain`, `StatefulSets`, Operators SQL (CloudNativePG) em parceria com `sql-expert`. |
| **6. Guardião de Segurança, RBAC & Policy-as-Code** | Pod Security Standards (`restricted`), RBAC mínimo, OPA Gatekeeper/Policy Controller e auditoria YAML. |
| **7. Arquiteto FinOps & Escalabilidade** | HPA, VPA, Cluster Autoscaler/Karpenter, Spot nodes, rightsizing de requests/limits e métricas de custo. |
| **8. Orquestrador de MCPs K8s & Code Mode** | Seleção/configuração segura de MCPs Read-Only (`manusa`, `Flux159`, `aks-mcp`, `kubectl-mcp-server`, `k8m`) + `code-mode-builder`. |
| **9. Auditor SRE, Troubleshooting & Ecossistema** | `k8s_doctor.py`, diagnóstico de CrashLoopBackOff/Pending/OOMKilled e integração com as 13 skills. |

## ⚡ Utilitários CLI Inclusos

```bash
python scripts/k8s_doctor.py --json
python scripts/k8s_manifest_auditor.py --file templates/deployment-hardened.yaml --strict
```

## 📚 Referências Modulares (Carregamento Sob Demanda)

- [Kubernetes Core, Workloads & Decisões Day-0/Day-1](references/arquitetura-core-workloads-e-day0.md)
- [Hyperscalers & Enterprise (GKE, AKS, EKS, Oracle OKE, Red Hat OpenShift)](references/provedores-cloud-gke-aks-eks-oke-openshift.md)
- [Clouds Ágeis, Edge & Local (DOKS, Akamai LKE, Magalu MKS, Hostinger, K3s, Kind)](references/provedores-ageis-doks-lke-mks-hostinger-local.md)
- [Rede, eBPF/Cilium, Gateway API & Segurança Zero-Trust](references/rede-ebpf-gateway-api-e-seguranca.md)
- [Storage, StatefulSets, Bancos SQL & FinOps](references/armazenamento-statefulsets-bancos-e-finops.md)
- [Servidores MCP Kubernetes & Compactação Code Mode](references/servidores-mcp-kubernetes-e-codemode.md)
- [Integração no Ecossistema de Skills & Fontes Oficiais](references/integracao-ecossistema-e-fontes.md)
- [Template Hardened](templates/deployment-hardened.yaml) · [Config MCP K8s](templates/mcp-kubernetes-config.json) · [Instalação](install.md)

## ⚙️ Limite de Recursos (Máx. 35% CPU & RAM)

- **Abrangência Global:** Válido para **toda e qualquer tarefa, neste ou em qualquer outro projeto**.
- **Detecção Dinâmica Obrigatória (Nunca Fixe Hardware):** Antes de rodar subagentes, builds, scripts paralelos ou lotes CLI, consulte a CPU lógica e a RAM total da máquina atual (`nproc` + `free -m` no Linux; `sysctl -n hw.ncpu hw.memsize` no macOS; `Win32_Processor.NumberOfLogicalProcessors` + `Win32_OperatingSystem.TotalVisibleMemorySize` no Windows) e calcule `max_workers = max(1, floor(logical_cpus * 0.35))` e `max_ram_mb = floor(total_ram_mb * 0.35)`.
- **Execução Segura:** Proibido abrir 1 janela/processo por item em paralelo; processe em 1 processo sequencial ou em lotes `<= max_workers`, limitando runtimes/builds ao teto de 35% (`-j<max_workers>`, `GOMAXPROCS=<max_workers>`, `NODE_OPTIONS=--max-old-space-size=<max_ram_mb>`).
- **Zero Janelas Novas & Instalação em 1 Processo Sequencial (Windows / Linux / macOS):** execute tudo **headless/inline na sessão atual**. Windows: proibido `Start-Process` sem `-NoNewWindow`/`-WindowStyle Hidden`, `cmd /c start`, `wt`/`wt.exe` e `subprocess` sem `CREATE_NO_WINDOW` (+ `STARTUPINFO`/`SW_HIDE`). Linux: proibido `gnome-terminal`, `konsole`, `xfce4-terminal`, `xterm`, `x-terminal-emulator`, `kitty`, `alacritty` e loops disparando processos com `&`. macOS: proibido `open -a Terminal`/`iTerm` e `osascript` abrindo janelas. Instalações em lote (`npx skills`, `npm`, `pip`, `git clone`) = **1 único comando/clone/script sequencial**, nunca 1 janela/processo por skill ou diretório-alvo; injete `NODE_OPTIONS=--max-old-space-size=<max_ram_mb>` e `GOMAXPROCS=<max_workers>` no `env` dos subprocessos.
