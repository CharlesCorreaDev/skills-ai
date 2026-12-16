# Playbook-XXX: [Nome do Playbook]

## Trigger
- [Condição que dispara este playbook: alerta, schedule, evento, request manual]

## Objetivo
[O que este playbook resolve? Qual o outcome esperado?]

## Escopo
- **Sistemas afetados:** [Lista de sistemas/serviços]
- **Equipes envolvidas:** [On-call, SRE, Dev, QA, etc.]
- **Fora de escopo:** [O que NÃO é coberto]

---

## Fluxo de Execução

### Fase 1: Detecção & Triagem (0-X min)
- [ ] Trigger recebido → Acknowledged
- [ ] Verificar dashboards/alertas relevantes
- [ ] Classificar severidade: **P0** (total down) / **P1** (degradado crítico) / **P2** (parcial) / **P3** (menor)
- [ ] Notificar stakeholders (canal #incidents, on-call, gerência)

### Fase 2: Diagnóstico (X-Y min)
- [ ] Executar script de triagem: `bash scripts/incident_triage.sh`
- [ ] Coletar: logs recentes, métricas, traces, diffs recentes, deployments
- [ ] Listar top 3 hipóteses (usar `debugger-sistematico.md`: 5 Whys + Fishbone)
- [ ] Priorizar hipóteses por ICE Score

### Fase 3: Mitigação (Y-Z min)
- [ ] Aplicar workaround mais seguro (feature flag off, rollback, scale up, circuit breaker)
- [ ] Documentar cada ação em `incident-YYYYMMDD-HHMM.md`
- [ ] Comunicar status a cada 15 min no canal #incidents
- [ ] Escalar se não houver progresso em 30 min

### Fase 4: Resolução
- [ ] Identificar root cause (5 Whys até causa sistêmica)
- [ ] Implementar fix definitivo + deploy
- [ ] Validar: métricas normalizadas, testes passam, alertas resolvidos
- [ ] Comunicar resolução

### Fase 5: Pós-Incidente (48h)
- [ ] Blameless post-mortem escrito
- [ ] 5 Whys documentado
- [ ] Action items → tickets GitHub com owner + prazo
- [ ] Atualizar runbooks/SOPs se necessário
- [ ] Compartilhar learnings com time

---

## Checklist Rápido (para colar no incidente)

```
[ ] Acknowledged
[ ] Severidade: P0/P1/P2/P3
[ ] Stakeholders notificados
[ ] Triagem executada
[ ] Hipóteses listadas (top 3)
[ ] Mitigação aplicada
[ ] Status comunicado a cada 15 min
[ ] Root cause identificado (5 Whys)
[ ] Fix definitivo deployado
[ ] Validado: métricas OK
[ ] Post-mortem agendado (48h)
[ ] Action items criados
```

---

## Métricas do Playbook
| Métrica | Target | Medição |
|---|---|---|
| Time to Acknowledge | < 5 min | Timestamp alert → ack |
| Time to Mitigate | < 30 min (P0) / < 2h (P1) | Timestamp alert → workaround |
| Time to Resolve | < 1h (P0) / < 4h (P1) | Timestamp alert → fix deployed |
| Post-mortem em 48h | 100% | Ticket criado ≤ 48h |

---

## Referências
- `debugger-sistematico.md` — 5 Whys + Fishbone para root cause
- `framework-decisao.md` — ICE Score para priorizar hipóteses
- SOPs relacionados: [links]

---

## Changelog
| Versão | Data | Autor | Mudança |
|---|---|---|---|
| 1.0.0 | YYYY-MM-DD | @user | Criação inicial |