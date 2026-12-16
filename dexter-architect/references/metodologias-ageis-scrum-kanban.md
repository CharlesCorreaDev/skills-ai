# Metodologias Ágeis — Scrum, Kanban e Métricas de Fluxo

> **Objetivo:** Guia prático para aplicação de Scrum, Kanban e métricas de fluxo no contexto de melhoria contínua de processos e desenvolvimento de software.

---

## 🏃 Scrum — Framework para Entrega Iterativa

### Papéis (Accountabilities)
| Papel | Responsabilidade Principal |
|---|---|
| **Product Owner** | Maximizar valor do produto; gerenciar Product Backlog; decisões de "o quê" e "por quê" |
| **Scrum Master** | Facilitar Scrum, remover impedimentos, coaching do time, garantir eventos eficazes |
| **Developers** | Criar Incremento utilizável a cada Sprint; auto-gerenciamento técnico |

### Eventos (Time-boxed)
| Evento | Duração (Sprint 2 sem) | Propósito |
|---|---|---|
| **Sprint Planning** | 4h | Definir Sprint Goal, selecionar PBIs, criar Sprint Backlog |
| **Daily Scrum** | 15min/dia | Inspecionar progresso, adaptar plano, identificar impedimentos |
| **Sprint Review** | 2h | Inspecionar Incremento, adaptar Product Backlog, stakeholder feedback |
| **Sprint Retrospective** | 1.5h | Inspecionar processo, pessoas, ferramentas; criar plano de melhoria |

### Artefatos
| Artefato | Descrição | Commitment |
|---|---|---|
| **Product Backlog** | Lista ordenada de tudo necessário no produto | **Product Goal** |
| **Sprint Backlog** | PBIs selecionados + plano para Sprint | **Sprint Goal** |
| **Increment** | Soma de PBIs Done + incrementos anteriores | **Definition of Done** |

### Definition of Done (Exemplo Mínimo)
- [ ] Código implementado e revisado (PR approved)
- [ ] Testes unitários + integração passando (cobertura > 80%)
- [ ] Testes E2E críticos passando
- [ ] Documentação atualizada (README, CHANGELOG, ADRs)
- [ ] Deploy em staging validado
- [ ] Métricas de qualidade passando (lint, security scan, performance)
- [ ] Documentação de API atualizada (OpenAPI)

---

## 📋 Kanban — Gestão de Fluxo Contínuo

### Princípios Fundamentais
1. **Visualizar o trabalho** — Quadro Kanban transparente
2. **Limitar WIP (Work in Progress)** — Evitar sobrecarga, melhorar fluxo
3. **Gerenciar o fluxo** — Otimizar throughput, reduzir lead time
4. **Tornar políticas explícitas** — Regras claras de transição
5. **Implementar loops de feedback** — Cadências de revisão
6. **Melhorar colaborativamente** — Kaizen contínuo

### Quadro Kanban Padrão (Melhoria de Processos)
| Coluna | WIP Limit | Políticas de Entrada | Políticas de Saída |
|---|---|---|---|
| **Backlog de Gaps** | — | Priorizado por ICE/RICE; pronto para descoberta | Priorizado (ICE ≥ threshold) |
| **Descoberta (AS-IS)** | 2 | Entrevistas agendadas; dados acessados | Mapa AS-IS + métricas validadas |
| **Design (TO-BE)** | 2 | BPMN válido; métricas target definidas | BPMN TO-BE + targets aprovados |
| **Implementação** | 3 | Spec aprovada; ambiente pronto | Código + testes + docs + deploy staging |
| **Validação** | 2 | Deploy em staging; testes passando | Métricas TO-BE atingidas em staging |
| **Done** | — | Em produção; métricas monitoradas 30 dias | — |

### Políticas de WIP
- **WIP Limit = Nº pessoas × 1.5** (arredondar para cima)
- **Exceção:** Bloqueadores não contam no WIP (mover para "Blocked")
- **Pull system:** Só puxar quando houver capacidade (espaço na coluna)

---

## 📊 Métricas de Fluxo (Flow Metrics)

| Métrica | Definição | Fórmula | Target Saudável |
|---|---|---|---|
| **Lead Time** | Tempo da ideia até produção | `Data Done - Data Criação` | < 2 semanas |
| **Cycle Time** | Início trabalho ativo → Done | `Data Done - Data Início Implementação` | < 1 semana |
| **Throughput** | Itens concluídos por período | `Count(Done) / Sprint` | Estável, previsível |
| **WIP Age** | Tempo item em cada coluna | `Hoje - Data Entrada Coluna` | < WIP Limit × 2 dias |
| **Flow Efficiency** | Tempo ativo / Lead Time | `Tempo Ativo / Lead Time` | > 40% |
| **WIP** | Itens em progresso simultâneo | `Count(Em Progresso)` | ≤ WIP Limit |
| **Aging WIP** | Itens velhos em progresso | `Count(WIP Age > WIP Limit × 2)` | 0 |

### Gráficos de Acompanhamento
| Gráfico | Uso | Frequência |
|---|---|---|
| **Cumulative Flow Diagram (CFD)** | Visualizar WIP, lead time, bottlenecks | Diário |
| **Cycle Time Scatterplot** | Variabilidade, outliers | Semanal |
| **Throughput Histogram** | Previsibilidade, capacidade | Sprint |
| **Aging WIP Chart** | Itens envelhecendo | Diário (Daily) |
| **Flow Efficiency Trend** | Eficiência ao longo do tempo | Sprint |

---

## 🔄 Scrum + Kanban (Scrumban) — Híbrido Recomendado

| Elemento | Scrum | Kanban | Scrumban (Recomendado) |
|---|---|---|---|
| **Planejamento** | Sprint Planning fixo | Contínuo (on-demand) | Planning on-demand + cadência de review |
| **Cadência** | Sprint fixa (2 sem) | Contínua | Review/Retro fixos; planning on-demand |
| **WIP Limit** | Implícito (Sprint Backlog) | Explícito por coluna | Explícito por coluna |
| **Métricas** | Velocity, Burndown | Lead Time, Throughput, CFD | Flow Metrics + Sprint Goal |
| **Papéis** | PO, SM, Devs | Não prescritos | PO + Team (SM opcional) |

### Quando Usar Cada Um
| Contexto | Recomendação |
|---|---|
| **Produto novo, incerteza alta** | Scrum (Sprint Goal dá foco) |
| **Manutenção, suporte, melhorias contínuas** | Kanban (fluxo contínuo) |
| **Time maduro, produto em produção** | Scrumban (melhor dos dois) |
| **Melhoria de processos (AS-IS/TO-BE)** | Kanban/Scrumban (fluxo de gaps) |

---

## 📐 Métricas de Saúde do Time

| Dimensão | Métrica | Target | Frequência |
|---|---|---|---|
| **Entrega** | Sprint Goal Achieved | > 80% | Sprint |
| **Qualidade** | Defect Escape Rate | < 5% | Sprint |
| **Previsibilidade** | Say/Do Ratio (Planned vs Done) | > 85% | Sprint |
| **Sustentabilidade** | Overtime Hours | 0 | Sprint |
| **Aprendizado** | Action Items Retro → Done | 100% | Sprint |
| **Colaboração** | PR Review Time (p50) | < 4h | Contínuo |
| **Compartilhamento** | Bus Factor | ≥ 2 por área crítica | Trimestral |

---

## 🎯 Aplicação no Contexto AS-IS/TO-BE

### Backlog de Gaps (Product Backlog para Melhorias)
| Item | Descrição | ICE Score | Status |
|---|---|---|---|
| GAP-001 | Automatizar validação pedido | 576 | Backlog |
| GAP-002 | Cache estoque Redis | 504 | Descoberta |
| GAP-003 | Paralelismo validações | 336 | Design |
| GAP-004 | Dashboard observabilidade | 432 | Implementação |

### Sprint Goal Exemplo (Melhoria de Processos)
> "Reduzir Lead Time do pedido de 5 dias para 4 horas automatizando validação e cache de estoque, mantendo taxa de erro < 0.1%"

---

## 📚 Referências

- **Scrum Guide 2020** — scrumguides.org
- **Kanban Guide** — kanbanguides.org
- **Actionable Agile Metrics** — Daniel Vacanti
- **Kanban: Successful Evolutionary Change** — David Anderson
- **Essential Scrum** — Kenneth Rubin
- **TiagoPGR skills-ia** — Rotina, Operações, Liderança & Equipes