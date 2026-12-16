# Debugger Sistemático — Causa Raiz (5 Whys + Fishbone + Hypothesis-Driven)

> Baseado em: `tiagopgr/skills-ia/Código/Debugger Sistemático (Causa Raiz).md` e `tiagopgr/skills-ia/Operações/Diagnóstico de Causa Raiz.md`

---

## 🎯 Princípio Fundamental

> **"Não corrija o sintoma. Encontre a causa raiz e elimine-a para que o problema nunca mais ocorra."**

O debugging sistemático evita o ciclo vicioso: *tentativa → falha → nova tentativa aleatória → falha*.

---

## 🔬 Metodologia em 3 Fases

### Fase 1 — Coleta de Evidências (Observação Passiva)
**Não mude nada ainda.** Apenas colete dados.

| Fonte | O que buscar | Ferramentas |
|---|---|---|
| Logs | Stack traces, timestamps, códigos de erro, frequency | `grep`, `journalctl`, CloudWatch, Datadog |
| Métricas | CPU, RAM, disco, rede, latency, error rate | Prometheus, Grafana, `htop`, `iostat` |
| Código | Commits recentes, diffs, dependências atualizadas | `git log --oneline -20`, `git diff HEAD~5` |
| Ambiente | Versões de runtime, OS, containers, configs | `docker --version`, `node --version`, `env` |
| Reprodução | Steps mínimos, inputs exatos, frequência | Script de reprodução, curl/Postman collection |

**Checklist de evidências:**
- [ ] Error message exato (copiado integralmente)
- [ ] Stack trace completo
- [ ] Timestamp do primeiro ocorrido
- [ ] Frequência (sempre? intermitente? sob carga?)
- [ ] Último deploy/change antes do problema
- [ ] Ambientes afetados (dev/staging/prod)
- [ ] Impacto real (usuários, receita, SLA)

---

### Fase 2 — Geração de Hipóteses (Análise Ativa)

#### 2.1 — 5 Whys (Cinco Porquês)
Repita "por quê?" até chegar à causa raiz sistêmica (não humana).

```
Problema: API retorna 500 em /users
1. Por quê? → NullPointerException em UserService.getUser()
2. Por quê? → userRepository.findById() retorna null
3. Por quê? → Query SQL não encontra registro (ID inválido)
4. Por quê? → Frontend envia ID como string "undefined"
5. Por quê? → Validação de formulário não impede submit com campo vazio
   → CAUSA RAIZ: Falta validação client-side + server-side para campos obrigatórios
```

**Regra:** Pare quando a resposta for um **gap de processo/arquitetura**, não "erro humano".

#### 2.2 — Diagrama de Ishikawa (Fishbone)
Categorize causas potenciais:

```
                    PROBLEMA
                         │
        ┌────────────────┼────────────────┐
        ▼                ▼                ▼
     CÓDIGO           INFRA           PROCESSO
        │                │                │
  • Null check      • CPU limit      • Code review
  • Race condition  • Memory leak    • Test coverage
  • Bad merge       • Network lag    • Deploy manual
        │                │                │
        └────────────────┼────────────────┘
                         ▼
                  CAUSA RAIZ
```

#### 2.3 — Hipóteses Priorizadas (ICE Score)
| Hipótese | Impact (1-10) | Confidence (1-10) | Ease (1-10) | ICE | Ação |
|---|---|---|---|---|---|
| Validação ausente no frontend | 9 | 9 | 10 | 270 | ✅ Testar primeiro |
| Query SQL otimizada | 5 | 6 | 5 | 150 | ⏸️ Depois |
| Cache Redis expirando | 7 | 4 | 6 | 168 | 🔍 Investigar |

---

### Fase 3 — Validação e Correção (Experimentação Controlada)

#### 3.1 — Teste de Hipótese (Mínimo Viável)
```bash
# Exemplo: testar se validação frontend resolve
1. Criar branch test/fix-validation
2. Adicionar required + pattern no input
3. Deploy em staging
4. Tentar reproduzir erro original
5. Se não reproduz → hipótese validada
```

#### 3.2 — Correção Definitiva (Sistêmica)
Não corrija apenas o caso. Adicione **defesa em profundidade**:

```python
# Antes (frágil)
def get_user(user_id):
    return db.query(User).filter_by(id=user_id).first()

# Depois (robusto)
def get_user(user_id: str) -> User:
    if not user_id or user_id.strip() == "":
        raise ValidationError("user_id é obrigatório")
    try:
        user_id_int = int(user_id)
    except ValueError:
        raise ValidationError("user_id deve ser numérico")
    
    user = db.query(User).filter_by(id=user_id_int).first()
    if not user:
        raise NotFoundError(f"User {user_id} não encontrado")
    return user
```

#### 3.3 — Prevenção de Regressão
- [ ] Test unitário cobrindo o caso
- [ ] Test de integração (API contract)
- [ ] Test E2E (fluxo crítico)
- [ ] Documentação no runbook/ADR
- [ ] Alerta/monitoring para detectar recorrência

---

## 📋 Checklist de Debugging Sistemático

### Antes de Começar
- [ ] Problema reproduzível em ambiente controlado
- [ ] Evidências coletadas (logs, métricas, diffs)
- [ ] Impacto e urgência classificados (P0/P1/P2)

### Durante
- [ ] 5 Whys executado até causa sistêmica
- [ ] Fishbone preenchido (código, infra, processo, pessoas, ferramentas, ambiente)
- [ ] Hipóteses listadas e priorizadas por ICE
- [ ] Uma hipótese testada por vez (isolamento)

### Após Correção
- [ ] Causa raiz documentada (não "bug fixado")
- [ ] Testes adicionados (unit + integração + E2E)
- [ ] Monitoring/alerta configurado
- [ ] Runbook/ADR atualizado
- [ ] Post-mortem se P0/P1 (blameless)

---

## 🛠️ Ferramentas Recomendadas

| Categoria | Ferramentas |
|---|---|
| Logs | `grep`, `jq`, `stern`, `loki`, `datadog` |
| Métricas | `prometheus`, `grafana`, `datadog`, `htop`, `iostat` |
| Tracing | `jaeger`, `zipkin`, `otel`, `dd-trace` |
| Debug | `delve` (Go), `py-spy` (Python), `node --inspect`, `rr` (record/replay) |
| DB | `EXPLAIN ANALYZE`, `pg_stat_statements`, `mysqldumpslow` |
| Reprodução | `curl`, `httpie`, `postman`, `k6`, `locust` |

---

## ⚠️ Armadilhas Comuns

| Armadilha | Sintoma | Antídoto |
|---|---|---|
| **Corrigir sintoma** | "Adicionei try/catch" | Pergunte "por que falhou?" até causa raiz |
| **Chutar hipótese única** | "Deve ser o cache" | Liste 5+ hipóteses, priorize por ICE |
| **Não reproduzir** | "Funciona na minha máquina" | Script de reprodução obrigatório |
| **Corrigir sem teste** | "Corrigi, deploy direto" | TDD: teste falha → correção → teste passa |
| **Ignorar regressão** | "Já corrigi isso antes" | Test automatizado + alerta obrigatório |

---

## 📚 Referências

- `tiagopgr/skills-ia/Código/Debugger Sistemático (Causa Raiz).md`
- `tiagopgr/skills-ia/Operações/Diagnóstico de Causa Raiz.md`
- `tiagopgr/skills-ia/Operações/Análise de Causa Raiz de Falha Operacional.md`
- Toyota Production System — 5 Whys
- Ishikawa, K. — "Guide to Quality Control"
- "Debugging" — David Agans (9 regras)