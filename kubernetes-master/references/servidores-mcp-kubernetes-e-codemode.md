# 🤖 Servidores MCP Kubernetes, Segurança Read-Only & Code Mode

> **Autor:** Charles Corrêa · **Versão:** `0.0.1-beta.1`

## 1. Arquitetura Segura para MCPs Kubernetes (Gate 2)

Expor um cluster Kubernetes para agentes de IA exige contenção em múltiplas camadas:

1. **Read-Only por Padrão:** Sempre inicie o servidor MCP com flags restritivas (`--read-only`, `--access-level readonly`, `ALLOW_ONLY_READONLY_TOOLS=true`).
2. **Validação em Tempo de Execução (não apenas `tools/list`):** Use servidores ou proxies/guards que bloqueiam verbos mutantes (`apply`, `delete`, `patch`, `exec`, `scale`) na execução da chamada, não apenas ocultando a tool na listagem.
3. **Context Pinning & Secret Redaction:** Fixe o `kubeconfig` em contexto/namespace não-privilegiado e garanta máscara automática para `kubectl get secrets` evitando vazar tokens/senhas no contexto do LLM.
4. **Compactação com `code-mode-builder` & Construção com `mcp-builder`:**
   - Muitos MCPs Kubernetes expõem 20–50+ tools (`kubectl_get`, `kubectl_describe`, `kubectl_logs`, `helm_*`...). Use [`../../code-mode-builder/SKILL.md`](../../code-mode-builder/SKILL.md) para consolidar em `search`/`describe`/`execute` economizando até 90% de tokens.
   - Para construir um servidor MCP corporativo customizado com SAST e whitelist, use [`../../mcp-builder/SKILL.md`](../../mcp-builder/SKILL.md).

---

## 2. Catálogo Curado de Servidores MCP Kubernetes (`mcpservers.org`)

| Categoria | Projetos / Servidores MCP | Diferenciais de Segurança & Uso |
| :--- | :--- | :--- |
| **Core & Read-Only Forte** | `manusa/kubernetes-mcp-server`, `rohitg00/kubectl-mcp-server`, `Flux159/mcp-server-kubernetes` | `--read-only` (`ReadOnlyHint`), `--toolsets` modulares, truncamento de saída e mascaramento de secrets. |
| **Cloud Gerenciado** | `Azure/aks-mcp`, `Azure/mcp-kubernetes`, `microsoft/skills` (`azure-kubernetes`) | `--access-level readonly\|readwrite\|admin` integrado ao Azure RBAC e diagnóstico AKS. |
| **Multi-Cluster & Dashboard** | `weibaohui/k8m`, `weibaohui/kom`, `yanmxa/multicluster-mcp-server`, `mrostamii/rancher-mcp-server` | Controle RBAC por usuário/grupo até nível read-only em múltiplos clusters e integração Rancher. |
| **Guards, Auditoria & Segurança** | `mirusser/kubernetes-mcp-guard`, `andronaft/k8s-guardian`, `rad-security/mcp-server` | Interceptadores JSON-RPC contra mutações indevidas e postura de segurança em runtime. |
| **Observabilidade, FinOps & Dev** | `metoro-io/metoro-mcp-server`, `skyhook-io/radar`, `eelzinaty/cloudability-mcp-server`, `rrmistry/tilt-mcp`, `oijusti/k8s-port-forward-mcp` | Traces/métricas eBPF, custos Cloudability, port-forward controlado e loop local Tilt. |
| **Outros do Ecossistema** | `blankcut/kubernetes-mcp-server`, `feiskyer/mcp-kubernetes-server`, `StacklokLabs/mkp`, `apecloud/mcp-k8s`, `dims/kubectl-mcp`, `kubernetools/mcp-server` | Variedade de implementações Go/Python/TS e gateways MCP. |

Veja modelo pronto em [`../templates/mcp-kubernetes-config.json`](../templates/mcp-kubernetes-config.json).
