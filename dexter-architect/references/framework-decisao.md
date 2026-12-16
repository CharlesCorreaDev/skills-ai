# Framework de Decisão Estratégica — ICE, RICE, Eisenhower, DECIDE

> Baseado em: `tiagopgr/skills-ia/Operações/Framework de Tomada de Decisão.md`, `Framework de Tomada de Decisão Estratégica.md`, `Framework de Priorização e Tomada de Decisão.md`, `tiagopgr/skills-ia/Rotina/Priorização (Matriz Eisenhower).md`, `Priorização Estratégica de Projetos.md`

---

## 🎯 Princípio

> **Decisões boas vêm de processos estruturados, não de intuição isolada.**

Todo dilema arquitetural, técnico ou de priorização passa por um framework explícito.

---

## 📊 Matrizes de Priorização

### 1. Eisenhower Matrix (Urgente vs Importante)

| | **Urgente** | **Não Urgente** |
|---|---|---|
| **Importante** | **FAZER AGORA**<br>Crises, deadlines, bugs P0, incidentes | **PLANEJAR**<br>Arquitetura, refactoring, docs, tech debt, capacitação |
| **Não Importante** | **DELEGAR**<br>Interrupções, reuniões desnecessárias, emails | **ELIMINAR**<br>Distrações, busywork, perfectionism |

**Aplicação no dexter-architect:**
- P0/P1 bugs → **Fazer agora** (subagente 02-secops-auditor)
- Refatoração de módulo → **Planejar** (sprint dedicado)
- Code style nitpicks → **Delegar** (linter/formatador automático)
- Rewrite "porque seria legal" → **Eliminar**

---

### 2. ICE Score (Impact × Confidence × Ease)

| Critério | Escala (1-10) | Pergunta Guia |
|---|---|---|
| **Impact** | 1-10 | Quão melhor fica se der certo? (usuários, receita, risco) |
| **Confidence** | 1-10 | Quão certo estou da estimativa? (dados, precedentes) |
| **Ease** | 1-10 | Quão fácil/rápido/barato é implementar? |

**Fórmula:** `ICE = Impact × Confidence × Ease` (máx 1000)

**Exemplo — Escolher entre refatorar Auth vs Adicionar Cache:**
| Opção | Impact | Confidence | Ease | ICE | Decisão |
|---|---|---|---|---|---|
| Refatorar Auth (OAuth2) | 9 | 7 | 3 | 189 | ⏸️ Planejar trimestre |
| Adicionar Redis Cache | 8 | 9 | 8 | 576 | ✅ Fazer agora |
| Migrar para GraphQL | 7 | 5 | 2 | 70 | ❌ Eliminar/Adiar |

---

### 3. RICE Score (Reach × Impact × Confidence ÷ Effort)

Mais preciso quando há métricas de alcance:

| Componente | Definição |
|---|---|
| **Reach** | Quantos usuários/sistemas afetados por período (ex: 5000 users/mês) |
| **Impact** | Magnitude da mudança por usuário (0.25=baixo, 0.5=médio, 1=alto, 2=massivo) |
| **Confidence** | % de certeza (baseado em dados, não "achismo") |
| **Effort** | Pessoas-semanas (engineering time) |

**Fórmula:** `RICE = (Reach × Impact × Confidence) / Effort`

---

### 4. Matriz de Decisão Ponderada (Weighted Decision Matrix)

Para escolhas arquiteturais complexas (ex: escolher banco, framework, cloud):

| Critério | Peso (1-5) | Opção A (PostgreSQL) | Opção B (MongoDB) | Opção C (DynamoDB) |
|---|---|---|---|---|
| Consistência ACID | 5 | 5 | 2 | 3 |
| Escalabilidade horizontal | 4 | 2 | 5 | 5 |
| Complexidade operacional | 4 | 3 | 3 | 4 |
| Custo estimado | 3 | 4 | 4 | 2 |
| Expertise do time | 4 | 5 | 2 | 2 |
| **TOTAL PONDERADO** | | **4.2** | **2.9** | **3.1** |

**Fórmula:** `Score = Σ(Nota × Peso) / Σ(Peso)`

---

## 🧠 Framework DECIDE (Decisões Complexas)

Para decisões irreversíveis / alto impacto (ex: migração de stack, mudança de arquitetura):

| Etapa | Ação | Perguntas-Chave |
|---|---|---|
| **D** — **D**efinir | Defina o problema real (não o sintoma) | "O que estamos realmente decidindo?" "Qual o custo de não decidir?" |
| **E** — **E**xplorar | Liste TODAS as opções viáveis (mínimo 3) | "Quais alternativas existem?" "O que mais poderíamos fazer?" |
| **C** — **C**riterios | Defina critérios de sucesso ANTES de avaliar | "Como saberemos se foi a escolha certa?" (métricas, prazos, riscos) |
| **I** — **I**nvestigar | Colete dados para cada opção vs critérios | POCs, benchmarks, custos, riscos, precedentes |
| **D** — **D**ecidir | Escolha baseada em evidências, não ego | "Se eu estivesse errado, como saberia rápido?" |
| **E** — **E**xecutar | Planeje implementação + rollback + métricas | Plano A, Plano B (rollback), métricas de sucesso, checkpoints |

---

## ⚡ Fluxo de Decisão no dexter-architect

```
NOVO DILEMA TÉCNICO/ARQUITETURAL
         │
         ▼
┌─────────────────────────────┐
│ REVERSÍVEL? (pode reverter  │
│ em < 1 hora sem perda?)     │
└──────────────┬──────────────┘
      │                │
     SIM              NÃO
      │                │
      ▼                ▼
┌─────────┐    ┌─────────────────┐
│ ICE/    │    │ DECIDE Framework│
│ RICE    │    │ + ADR obrigatório│
│ Rápido  │    │ + POC se > 1 sem│
└─────────┘    └─────────────────┘
```

### Regras de Ouro
1. **Decisões reversíveis (Type 2)** → Decida rápido, ICE/RICE, implemente, meça, itere
2. **Decisões irreversíveis (Type 1)** → DECIDE framework, ADR, POC, revisão por pares
3. **Sem dados → não decida** → "Preciso de X para decidir" é resposta válida
4. **Decisão sem owner → não existe** → Toda decisão tem um DRI (Directly Responsible Individual)

---

## 📋 Templates Prontos

### Template ADR (Architecture Decision Record)
```markdown
# ADR-XXX: [Título da Decisão]

## Status
Proposto / Aceito / Rejeitado / Obsoleto

## Contexto
[O que está acontecendo? Qual o problema?]

## Decisão
[O que decidimos fazer?]

## Consequências
### Positivas
- [Benefício 1]
- [Benefício 2]

### Negativas
- [Custo/Risco 1]
- [Trade-off 1]

## Alternativas Consideradas
1. [Opção A] — Rejeitada porque [razão]
2. [Opção B] — Rejeitada porque [razão]

## Métricas de Sucesso
- [Métrica 1: target, prazo]
- [Métrica 2: target, prazo]

## Rollback Plan
[Como reverter se der errado?]

## Owner / DRI
@username — Data: YYYY-MM-DD
```

### Template Decisão Rápida (ICE)
```markdown
# Decisão: [Título]

## Opções
| Opção | Impact (1-10) | Confidence (1-10) | Ease (1-10) | ICE |
|---|---|---|---|---|
| A | | | | |
| B | | | | |

## Decisão
[Opção escolhida + 1 frase justificativa]

## Próximos Passos
- [ ] Ação 1
- [ ] Ação 2

## Owner
@username
```

---

## 🔗 Integração com dexter-architect

### Subagente 01 (Arquiteto) — Usa DECIDE + ADR
- Decisões arquiteturais Type 1 → ADR obrigatório
- Escolha de stack, banco, cloud, padrões

### Subagente 02 (SecOps) — Usa ICE/RICE
- Priorização de vulnerabilidades, hardening, auditorias
- Decisões de ferramentas de segurança

### Subagente 04 (Engenharia) — Usa Eisenhower + ICE
- Priorização de tech debt vs features
- Decisões de refatoração vs nova feature

### Subagente 05 (Infra) — Usa RICE + DECIDE
- Capacidade, scaling, custos, migrações
- Decisões de capacidade, k8s vs serverless, etc.

### dexter_sync.py / skill_maintenance.py
- Priorização de updates → ICE
- Escolha de novas skills → RICE + DECIDE

---

## 📚 Referências

- `tiagopgr/skills-ia/Operações/Framework de Tomada de Decisão.md`
- `tiagopgr/skills-ia/Operações/Framework de Tomada de Decisão Estratégica.md`
- `tiagopgr/skills-ia/Operações/Framework de Priorização e Tomada de Decisão.md`
- `tiagopgr/skills-ia/Rotina/Priorização (Matriz Eisenhower).md`
- `tiagopgr/skills-ia/Operações/Priorização Estratégica de Projetos.md`
- Itamar Gilad — "Confident Product Decisions" (ICE/RICE)
- Jeff Bezos — "Type 1 vs Type 2 Decisions"
- Annie Duke — "Thinking in Bets" (DECIDE framework)