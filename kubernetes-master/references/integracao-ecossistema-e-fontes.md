# 🔗 Integração no Ecossistema de Skills & Fontes Oficiais

> **Autor:** Charles Corrêa · **Versão:** `0.0.1-beta.1`

## 1. Integração com as 13 Skills do Ecossistema

| Skill | Como Trabalha com `kubernetes-master` |
| :--- | :--- |
| [`docker-master`](../../docker-master/SKILL.md) | Otimização de imagens multi-stage (`Kiri Forge`/`BuildKit`/`Dive`), runtimes locais (Kiri/Podman/WSL2) e ponte para Kind/K3s. |
| [`sql-expert`](../../sql-expert/SKILL.md) | Modelagem SQL/OLAP, CloudNativePG / MySQL Operator, Magalu DBaaS, Connection Pooling (`PgBouncer`/`ProxySQL`) e backups PITR em K8s. |
| [`mcp-builder`](../../mcp-builder/SKILL.md) | Criação de servidores MCP corporativos para clusters K8s com SAST e contenção contra injeção. |
| [`code-mode-builder`](../../code-mode-builder/SKILL.md) | Compactação de catálogos extensos de tools `kubectl` MCP em primitivas `search`/`describe`/`execute`. |
| [`git-master`](../../git-master/SKILL.md) | Versionamento SemVer, hooks pré-commit e governança GitOps de repositórios de manifestos (`Config Sync` / Argo CD / Flux). |
| [`skill-builder-plus`](../../skill-builder-plus/SKILL.md) | Padrão estrutural, validação `--strict` e evolução modular desta skill. |
| [`web-navigator-pro`](../../web-navigator-pro/SKILL.md) | Captura e inspeção resiliente de portais cloud e consoles web autenticados. |
| [`website-for-skill`](../../website-for-skill/SKILL.md) & [`website-for-markdown`](../../website-for-markdown/SKILL.md) | Conversão de documentações cloud (GKE/AKS/EKS/OKE) em Markdown ou skills dedicadas. |
| [`docs-for-markdown`](../../docs-for-markdown/SKILL.md) & [`docs-for-skill`](../../docs-for-skill/SKILL.md) | Ingestão de PDFs oficiais (ex.: OpenShift 4.20 Overview, guias internos) para base estruturada. |
| [`humanizer-plus`](../../humanizer-plus/SKILL.md) | Revisão limpa de runbooks, post-mortems e documentação operacional de SRE. |
| [`reverse-engineering-pro`](../../reverse-engineering-pro/SKILL.md) | Engenharia reversa arquitetural de repositórios Helm/Terraform/Operators existentes. |

---

## 2. Fontes Oficiais & Referências Consultadas

- **Kubernetes Core:** <https://kubernetes.io/docs/home/>
- **Google Kubernetes Engine (GKE):** <https://docs.cloud.google.com/kubernetes-engine/docs/about?hl=pt-br> · [Best Practices](https://docs.cloud.google.com/kubernetes-engine/docs/best-practices?hl=pt-br) · [Dataplane V2](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/about-dpv2-observability?hl=pt-br) · [Fleet Management](https://docs.cloud.google.com/kubernetes-engine/fleet-management/docs?hl=pt-br) · [Config Sync](https://docs.cloud.google.com/kubernetes-engine/enterprise/config-sync/docs/overview?hl=pt-br) · [Policy Controller](https://docs.cloud.google.com/kubernetes-engine/enterprise/policy-controller/docs/overview?hl=pt-br) · [Multi-Cloud AWS](https://docs.cloud.google.com/kubernetes-engine/multi-cloud/docs/aws?hl=pt-br)
- **Microsoft Azure AKS:** <https://learn.microsoft.com/en-us/azure/aks/> · [Skill `azure-kubernetes`](https://github.com/microsoft/skills/tree/HEAD/.github/plugins/azure-skills/skills/azure-kubernetes)
- **AWS EKS & EKS Distro:** <https://docs.aws.amazon.com/pt_br/eks/> · <https://aws.amazon.com/documentation-overview/eks-distro/>
- **Oracle OKE:** <https://docs.oracle.com/pt-br/iaas/Content/ContEng/Concepts/contengoverview.htm> · [Self-Managed](https://www.oracle.com/br/cloud/cloud-native/self-managed-kubernetes/)
- **Red Hat OpenShift Kubernetes Engine (4.20):** <https://www.redhat.com/en/technologies/cloud-computing/openshift/kubernetes-engine> · [OCP 4.20 PDF](https://docs.redhat.com/documentation/openshift_container_platform/4.20/pdf/overview/index)
- **DigitalOcean DOKS:** <https://docs.digitalocean.com/products/kubernetes/> · [Starter Kit](https://github.com/digitalocean/Kubernetes-Starter-Kit-Developers/blob/main/01-setup-DOKS/README.md)
- **Akamai / Linode LKE:** <https://techdocs.akamai.com/cloud-computing/docs/linode-kubernetes-engine> · [Edge LKE Gateway](https://github.com/akamai-developers/edge-lke-gateway)
- **Magalu Cloud MKS:** <https://docs.magalu.cloud/docs/containers-manager/kubernetes/overview>
- **Hostinger K3s/Tutorials:** <https://www.hostinger.com/br/tutoriais/kubernetes-tutorial/> · <https://docs.hostinger.com/>
- **MCP Servers Kubernetes:** <https://mcpservers.org/pt-BR/servers/manusa/kubernetes-mcp-server>, <https://mcpservers.org/pt-BR/servers/Flux159/mcp-server-kubernetes>, <https://mcpservers.org/pt-BR/servers/Azure/aks-mcp>, <https://mcpservers.org/pt-BR/servers/rohitg00/kubectl-mcp-server>, <https://mcpservers.org/pt-BR/servers/weibaohui/k8m>, <https://mcpservers.org/pt-BR/servers/mirusser/kubernetes-mcp-guard>
