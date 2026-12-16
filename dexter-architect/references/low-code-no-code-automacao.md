# Low-Code / No-Code / Automação de Fluxos — Plataformas, Governança e Arquitetura Híbrida

> **Objetivo:** Guia para escolha, governança e arquitetura de soluções Low-Code/No-Code e automação de fluxos em contexto enterprise.

---

## 🎯 Quando Usar Low-Code / No-Code vs Código

### Matriz de Decisão

| Cenário | Recomendação | Justificativa |
|---|---|---|
| **Prototipagem / MVP** (< 2 semanas) | **Low-Code** (n8n, Make, Zapier) | Velocidade, validação de hipótese |
| **Integração SaaS → SaaS** (ex: HubSpot → Slack, Salesforce → Sheets) | **No-Code** (Make, n8n, Zapier) | Conectores prontos, manutenção baixa |
| **Lógica de negócio complexa, regras mutáveis** | **Low-Code** (n8n, Power Automate) **OU** Código (TS/Python) | Flexibilidade de regras + versionamento |
| **Alto volume, baixa latência, regras fixas** | **Código** (Go, Rust, Java, C#, TypeScript) | Performance, controle total, testes |
| **Legado sem API (desktop, mainframe, terminal)** | **RPA** (Power Automate Desktop, UiPath, Robot Framework) | Automação de UI onde não há API |
| **Governança, auditoria, compliance, ciclo de vida longo** | **Plataforma Enterprise Low-Code** (Appian, Pega, OutSystems, ServiceNow) | Governança, auditoria, ciclo de vida, escala |
| **Automação de infra/ops (CI/CD, provisioning)** | **IaC + Automação** (Terraform, Ansible, n8n, Temporal) | Idempotência, audit trail, rollback |

### Critérios de Escolha (Scorecard)

| Critério | Peso | Low-Code/No-Code | Código | RPA | Enterprise LCNC |
|---|---|---|---|---|---|
| **Time-to-Market** | Alto | ⭐⭐⭐ | ⭐⭐ | ⭐⭐ | ⭐⭐ |
| **Flexibilidade de Regras** | Alto | ⭐⭐ | ⭐⭐⭐ | ⭐ | ⭐⭐ |
| **Performance/Volume** | Alto | ⭐ | ⭐⭐⭐ | ⭐ | ⭐⭐ |
| **Manutenibilidade** | Alto | ⭐⭐ | ⭐⭐⭐ | ⭐ | ⭐⭐ |
| **Governança/Auditoria** | Alto | ⭐⭐ | ⭐⭐ | ⭐ | ⭐⭐⭐ |
| **Custo Inicial** | Médio | ⭐⭐⭐ | ⭐⭐ | ⭐⭐ | ⭐ |
| **Lock-in** | Médio | ⭐⭐ | ⭐⭐⭐ | ⭐⭐ | ⭐ |
| **Curva de Aprendizado** | Médio | ⭐⭐⭐ | ⭐⭐ | ⭐⭐ | ⭐⭐ |

---

## 🏗️ Arquitetura Híbrida Recomendada

### Princípio: **Orquestrador Central + Workers Especializados**

```
┌─────────────────────────────────────────────────────────────┐
│                    ORQUESTRADOR CENTRAL                      │
│  (n8n / Temporal / Camunda / Custom Orchestrator / Windmill) │
└──────────────┬──────────────────────────┬───────────────────┘
             │                            │
    ┌────────▼────────┐          ┌────────▼────────┐
    │   LOW-CODE      │          │    CÓDIGO       │
    │   LAYER         │          │    LAYER        │
    │  (n8n / Make /  │          │  (TypeScript /  │
    │   Windmill)     │          │  Python / Go)   │
    │                 │          │                 │
    │ - Integrações   │          │ - Regras        │
    │   SaaS (CRM,    │          │   complexas     │
    │   ERP, Mktg)    │          │ - Algoritmos    │
    │ - Webhooks      │          │ - Performance   │
    │ - Transformação │          │ - Crypto/ML     │
    │   dados         │          │ - Custom APIs   │
    │ - Notificações  │          │                 │
    └─────────────────┘          └─────────────────┘
             │                            │
             └──────────────┬─────────────┘
                            ▼
                   ┌─────────────────┐
                   │  DATA LAYER     │
                   │ (PostgreSQL +   │
                   │  Redis + Kafka) │
                   └─────────────────┘
```

### Responsabilidades por Camada

| Camada | Responsabilidades | Tecnologias |
|---|---|---|
| **Orquestrador** | Workflows de longa duração, saga, retry, compensação, visibilidade | n8n, Temporal, Camunda, Windmill |
| **Low-Code** | Integrações SaaS, webhooks, transformação dados, notificações, formulários | n8n, Make, Zapier, Windmill, Budibase |
| **Código** | Regras de negócio complexas, algoritmos, ML, crypto, APIs custom, performance | TypeScript (Node/Deno), Python, Go, Rust |
| **Dados** | Persistência, cache, eventos, busca | PostgreSQL, Redis, Kafka, Elasticsearch |

---

## 🛠️ Plataformas por Categoria

### 1. Orquestradores / Workflow Engines
| Plataforma | Tipo | Licença | Ideal Para |
|---|---|---|---|
| **n8n** | Low-Code/Code | Fair-code (self-host) / Cloud | Automação geral, integrações, AI workflows |
| **Temporal** | Code-first (SDK) | MIT | Microserviços, saga, longa duração, resiliência |
| **Camunda** | BPMN/Low-Code | Apache 2.0 / Enterprise | Processos BPMN, compliance, enterprise |
| **Windmill** | Code + Low-Code | AGPL / Cloud | Scripts, workflows, UIs, schedulers |
| **Prefect** | Python-first | Apache 2.0 | Data pipelines, ML ops |
| **Airflow** | Python DAGs | Apache 2.0 | Batch ETL, scheduling complexo |

### 2. Low-Code / No-Code (Integrações & Automação)
| Plataforma | Foco | Licença | Destaque |
|---|---|---|---|
| **n8n** | Workflow automation | Fair-code | 400+ nodes, self-host, code nodes, AI |
| **Make (ex-Integromat)** | Visual workflows | Proprietário | Visual builder, 1000+ apps |
| **Zapier** | App integrations | Proprietário | 6000+ apps, fácil para não-técnicos |
| **Windmill** | Scripts + Flows + UIs | AGPL/Cloud | Code-first, open source |
| **Activepieces** | Open source Zapier alt | MIT | Self-host, extensível |
| **Huginn** | Agents automation | MIT | Event-based, self-host |
| **Budibase / ToolJet / AppSmith** | Internal tools / Admin panels | Open source | CRUD apps, dashboards, forms |

### 3. Enterprise Low-Code (Governança, Compliance, Escala)
| Plataforma | Forte Em | Licença |
|---|---|---|
| **OutSystems** | Enterprise apps, mobile, CI/CD integrado | Proprietário |
| **Mendix** | Colaboração business-IT, model-driven | Proprietário |
| **Appian** | Process automation, case management | Proprietário |
| **Pega** | Decisioning, case management, AI | Proprietário |
| **ServiceNow** | ITSM, ITOM, HR, Customer Service | Proprietário |
| **Microsoft Power Platform** | Ecossistema MS (Dataverse, Power Apps, Automate) | Proprietário |

### 4. RPA (Robotic Process Automation)
| Plataforma | Tipo | Ideal Para |
|---|---|---|
| **UiPath** | Enterprise | Automação desktop/web complexa, Citrix, mainframe |
| **Power Automate Desktop** | Microsoft ecosystem | Windows apps, legacy, Office automation |
| **Robot Framework** | Open source | Testes + RPA, Python/keywords |
| **Playwright / Puppeteer** | Code-first | Web automation, scraping, testes |
| **AutoIt / SikuliX** | Legacy/Image-based | Apps sem acessibilidade |

---

## ✅ Checklist de Governança Low-Code/No-Code

### Obrigatório para Produção
- [ ] **Versionamento:** Workflows exportados em JSON/YAML versionados em Git
- [ ] **CI/CD:** Pipeline de teste + deploy (n8n CLI, Windmill CLI, etc.)
- [ ] **Testes Automatizados:** Testes de fluxo (n8n test, Playwright, custom)
- [ ] **Secrets Zero:** Zero secrets hardcoded → Vault/Secret Manager (HashiCorp, AWS Secrets, Doppler, 1Password)
- [ ] **Observabilidade:** Logs estruturados (JSON), métricas (Prometheus), traces (OpenTelemetry), alertas
- [ ] **Rollback:** Deploy com rollback automático (blue/green, canary, feature flags)
- [ ] **Documentação:** README + arquitetura + runbook + diagramas
- [ ] **Code Review:** PR obrigatório para mudanças de workflow
- [ ] **Backup/DR:** Backup de workflows + dados, RTO/RPO definidos

### Segurança
- [ ] **Least Privilege:** Credenciais com escopo mínimo por workflow
- [ ] **PII Handling:** Mascaramento, criptografia, retenção definida
- [ ] **Audit Trail:** Log de execuções, alterações, acessos
- [ ] **Compliance:** LGPD/GDPR, SOC2, ISO27001 conforme necessário

---

## 📊 Métricas de Sucesso Low-Code

| Métrica | Target | Frequência |
|---|---|---|
| **Workflow Success Rate** | > 99.5% | Diário |
| **Mean Time to Deploy (Workflow)** | < 30 min | Por deploy |
| **Workflow Change Failure Rate** | < 2% | Semanal |
| **Mean Time to Recovery (Workflow)** | < 15 min | Mensal |
| **Developer Satisfaction (NPS)** | > 8/10 | Trimestral |
| **Business User Autonomy** | % workflows criados por negócio | Mensal |
| **Cost per Workflow Execution** | < $0.01 | Mensal |

---

## 🔗 Integração com Ecossistema Dexter

| Componente | Integração |
|---|---|
| **dexter-architect** | Orquestrador n8n/Temporal para subagentes; Windmill para scripts |
| **operacoes-padrao** | Templates SOP/Playbook para governança Low-Code |
| **master-of-foundryvtt** | n8n para automação de deploy, CI/CD |
| **master-of-gravewright** | Temporal para orquestração ECS/Django + WebGPU |
| **mcp-builder** | n8n para automação de publicação MCP |
| **skill-builder-plus** | n8n para geração de scaffolding |

---

## 📚 Referências

- **n8n Documentation** — docs.n8n.io
- **Temporal.io Docs** — temporal.io/docs
- **Camunda 8 Docs** — camunda.com/docs
- **Windmill** — windmill.dev/docs
- **Forrester Wave: Low-Code Platforms** — forrester.com
- **Gartner Magic Quadrant: Enterprise Low-Code** — gartner.com
- **State of Low-Code/No-Code 2024** — various vendors
- **TiagoPGR skills-ia** — Rotina, Operações, Low-Code, n8n skills