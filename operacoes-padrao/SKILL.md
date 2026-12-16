---
name: operacoes-padrao
description: Suíte transversal de padronização operacional que consolida SOPs, diagnóstico de causa raiz (5 Whys + Fishbone), frameworks de decisão (ICE, RICE, Eisenhower, DECIDE) e playbooks de incident/release management. Fornece templates padronizados (SOP, Playbook, ADR), métricas KPI e integração com debugger-sistematico e framework-decisao do dexter-architect. Use para padronizar processos, diagnosticar falhas, priorizar trabalho e gerenciar releases em qualquer projeto.
---
# Operações Padrão 📋⚙️
> *by Charles Corrêa* · **v0.1.0-beta** · Suite Transversal de Padronização Operacional

---

## 🎯 Propósito

Esta skill **não é um agente do dexter-architect**. É uma **biblioteca transversal** de padrões operacionais que qualquer skill, agente ou projeto pode importar e usar. Consolida:

1. **SOPs Padronizados** — Templates e exemplos prontos para processos recorrentes
2. **Diagnóstico Sistemático** — 5 Whys + Fishbone + Hypothesis-Driven (via `debugger-sistematico.md`)
3. **Frameworks de Decisão** — ICE, RICE, Eisenhower, DECIDE (via `framework-decisao.md`)
4. **Playbooks Operacionais** — Incident Response, Release Management
3. **Métricas KPI** — Deploy Success Rate, MTTR, Change Failure Rate, Lead Time
4. **Templates Reutilizáveis** — SOP, Playbook, ADR

---

## 📦 Estrutura

```
operacoes-padrao/
├── SKIL.md                    # Este arquivo
├── VERSION                    # SemVer 2.0.0
├── CHANGELOG.md               # Histórico
├── references/
│   ├── sops-e-playbooks-operacionais.md  # SOPs, Playbooks, Templates, Métricas
│   ├── debugger-sistematico.md           # 5 Whys + Fishbone + Hypothesis-Driven
│   └── framework-decisao.md              # ICE, RICE, Eisenhower, DECIDE
├── scripts/
│   ├── check_sop_compliance.py    # Valida conformidade de SOPs
│   ├── incident_triage.sh         # Coleta evidências para incidentes
│   └── release_checklist.py       # Checklist pré-release
└── templates/
    ├── SOP-template.md
    ├── Playbook-template.md
    └── ADR-template.md
```

---

## 🚀 Como Usar

### Importar Referências

```markdown
# Em qualquer skill/projeto:
- [SOPs & Playbooks](operacoes-padrao/references/sops-e-playbooks-operacionais.md)
- [Debugger Sistemático](operacoes-padrao/references/debugger-sistematico.md)
- [Framework de Decisão](operacoes-padrao/references/framework-decisao.md)
```

### Usar Templates

```bash
# Copiar template para seu projeto
cp operacoes-padrao/templates/SOP-template.md docs/SOPs/SOP-MEU-001.md
cp operacoes-padrao/templates/Playbook-template.md docs/Playbooks/Playbook-MEU-001.md
cp operacoes-padrao/templates/ADR-template.md docs/ADRs/ADR-001.md
```

### Usar Scripts

```bash
# Verificar conformidade de SOPs
python operacoes-padrao/scripts/check_sop_compliance.py --path docs/SOPs/

# Triagem de incidente
bash operacoes-padrao/scripts/incident_triage.sh

# Checklist pré-release
python operacoes-padrao/scripts/release_checklist.py --env production
```

---

## 📋 Índice de Conteúdo

### 1. SOPs & Playbooks (`references/sops-e-playbooks-operacionais.md`)
- **SOPs Foundry VTT**: Criação módulo, Release, Deploy Cloud, Atualização Core
- **SOPs Gravewright**: Deploy ECS/Django, Frontend WebGPU, Bridge Cross-VTT
- **Playbooks**: Incident Response (P0/P1), Release Management
- **Templates**: SOP, Playbook, ADR
- **Métricas KPI**: Deploy Success Rate, MTTR, Change Failure Rate, Lead Time

### 2. Debugger Sistemático (`references/debugger-sistematico.md`)
- **Fase 1**: Coleta de evidências (logs, métricas, código, ambiente)
- **Fase 2**: Geração de hipóteses (5 Whys, Fishbone, ICE scoring)
- **Fase 3**: Validação e correção (teste de hipótese, correção sistêmica, prevenção)
- **Checklist completo** + Ferramentas recomendadas + Armadilhas comuns

### 3. Framework de Decisão (`references/framework-decisao.md`)
- **Eisenhower Matrix**: Urgente vs Importante
- **ICE Score**: Impact × Confidence × Ease
- **RICE Score**: Reach × Impact × Confidence ÷ Effort
- **Weighted Decision Matrix**: Critérios ponderados
- **DECIDE Framework**: Definir → Explorar → Critérios → Investigar → Decidir → Executar
- **Fluxo no dexter-architect**: Type 1 (irreversível) vs Type 2 (reversível)
- **Templates**: ADR, Decisão Rápida (ICE)

---

## 🔗 Integração com Ecossistema

| Skill | Integração |
|---|---|
| **dexter-architect** | Referências `debugger-sistematico.md` e `framework-decisao.md` usadas por todos subagentes |
| **master-of-foundryvtt** | SOPs de deploy/release, playbooks de incident/release |
| **master-of-gravewright** | SOPs deploy ECS/WebGPU, bridge Cross-VTT, playbooks |
| **skill-builder-plus** | Templates ADR, priorização ICE/RICE para features |
| **mcp-builder** | Frameworks de decisão para escolhas arquiteturais |
| **qualquer skill/projeto** | Templates SOP/Playbook/ADR, scripts de validação |

---

## ⚙️ Scripts Disponíveis

| Script | Função |
|---|---|
| `check_sop_compliance.py` | Valida se SOPs seguem template padrão, têm owner, frequência, rollback |
| `incident_triage.sh` | Coleta logs, métricas, traces, diffs recentes para triagem rápida |
| `release_checklist.py` | Checklist interativo pré-release (staging, testes, RC, produção) |

---

## 📊 Métricas KPI Padrão

| KPI | Target | Frequência | Responsável |
|---|---|---|---|
| **Deploy Success Rate** | > 99% | Semanal | Owner do Deploy |
| **Mean Time to Recovery (MTTR)** | < 30 min | Mensal | On-call / SRE |
| **Change Failure Rate** | < 5% | Mensal | QA / Release Manager |
| **Lead Time for Changes** | < 1 dia | Semanal | Tech Lead |
| **SOP Compliance** | 100% | Por execução | Owner do SOP |
| **Rollback Rate** | < 2% | Mensal | Release Manager |

---

## 📦 Instalação

```bash
# Como biblioteca local em qualquer projeto
cp -r operacoes-padrao /caminho/do/projeto/.operacoes-padrao

# Ou referenciar diretamente do repositório
git submodule add https://github.com/CharlesCorreaDev/skills-ai.git skills-ai
ln -s skills-ai/operacoes-padrao .operacoes-padrao
```

---

## 📚 Referências Externas

- `dexter-architect/references/debugger-sistematico.md` — 5 Whys + Fishbone
- `dexter-architect/references/framework-decisao.md` — ICE, RICE, Eisenhower, DECIDE
- `tiagopgr/skills-ia/Operações/` — SOPs, Playbooks, Diagnósticos originais
- `tiagopgr/skills-ia/Código/Debugger Sistemático (Causa Raiz).md`
- Toyota Production System — 5 Whys
- Ishikawa, K. — "Guide to Quality Control"
- Itamar Gilad — "Confident Product Decisions" (ICE/RICE)
- Jeff Bezos — "Type 1 vs Type 2 Decisions"
- Annie Duke — "Thinking in Bets" (DECIDE)

---

## ⚙️ Limite de Recursos (Máx. 35% CPU & RAM)

- **Abrangência Global:** Válido para **toda e qualquer tarefa, neste ou em qualquer outro projeto**.
- **Detecção Dinâmica Obrigatória:** Antes de rodar scripts paralelos, calcule `max_workers = max(1, floor(logical_cpus * 0.35))` e `max_ram_mb = floor(total_ram_mb * 0.35)`.
- **Execução Segura:** Proibido abrir múltiplas janelas/processos irrestritos; processe sequencialmente ou em lotes `<= max_workers`.
- **Zero Janelas Novas:** Execute tudo headless/inline; Windows: `CREATE_NO_WINDOW`; Linux/macOS: sem `gnome-terminal`, `open -a Terminal`, etc.

---

## 📄 Licença

MIT — *by Charles Corrêa*