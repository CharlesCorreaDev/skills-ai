# Mapeamento de Processos AS-IS / TO-BE — BPMN, Notação e Análise de Gaps

> **Objetivo:** Padronizar a descoberta, documentação e transformação de processos de negócio/tech usando notação BPMN 2.0, análise AS-IS (estado atual) → TO-BE (estado futuro) e priorização de melhorias.

---

## 🎯 Conceitos Fundamentais

| Estado | Definição | Foco |
|---|---|---|
| **AS-IS** | Como o processo funciona **hoje** (com dores, retrabalho, gargalos) | Descoberta, medição, evidências |
| **TO-BE** | Como o processo **deveria funcionar** (otimizado, automatizado, escalável) | Design, validação, roadmap |

> **Regra de Ouro:** Nunca pule o AS-IS. Sem entender a realidade atual, o TO-BE vira "wishful thinking".

---

## 📐 Notação BPMN 2.0 — Elementos Essenciais

### Objetos de Fluxo (Flow Objects)
| Elemento | Símbolo | Uso |
|---|---|---|
| **Evento Início** | ⭕ Círculo fino | Gatilho do processo (ex: "Pedido recebido") |
| **Evento Fim** | ⭕ Círculo grosso | Resultado final (ex: "Pedido faturado") |
| **Evento Intermediário** | ⭕ Círculo tracejado | Marcos, timers, mensagens, erros |
| **Atividade (Task)** | ▭ Retângulo arredondado | Unidade de trabalho atômica |
| **Subprocesso** | ▭ Com sinal + | Agrupamento lógico (pode ser expandido) |
| **Gateway Exclusivo (XOR)** | ◇ Losango com X | Decisão "OU" (um caminho) |
| **Gateway Paralelo (AND)** | ◇ Losango com + | Divisão/sincronismo paralela |
| **Gateway Inclusivo (OR)** | ◇ Losango com O | Múltiplos caminhos possíveis |

### Objetos de Conexão (Connecting Objects)
| Tipo | Uso |
|---|---|
| **Fluxo de Sequência** | Seta sólida — ordem das atividades |
| **Fluxo de Mensagem** | Seta tracejada — comunicação entre pools |
| **Associação** | Linha pontilhada — artefatos/documents ligados a atividades |

### Raia (Swimlanes)
| Tipo | Uso |
|---|---|
| **Pool** | Participante principal (ex: "Cliente", "Sistema ERP") |
| **Raia (Lane)** | Responsável dentro do pool (ex: "Atendente", "Aprovador") |

---

## 🔍 Metodologia AS-IS (Descoberta)

### 1. Preparação
```markdown
# Checklist AS-IS
- [ ] Patrocinador e dono do processo identificados
- [ ] Entrevistas agendadas com executores (não só gestores)
- [ ] Acesso a sistemas/logs/dados reais concedido
- [ ] Critério de "pronto" definido com stakeholder
```

### 2. Coleta de Dados (Técnicas)
| Técnica | Quando Usar | Output |
|---|---|---|
| **Observação direta (Gemba Walk)** | Processos manuais, chão de fábrica | Fotos, anotações, tempos |
| **Entrevista estruturada** | Conhecimento tácito, exceções | Gravação + transcrição |
| **Workshop colaborativo** | Alinhamento entre áreas | Mapa preliminar validado |
| **Análise de dados/logs** | Processos digitais, alto volume | Métricas, frequência, erros |
| **Shadowing** | Processos complexos, decisão humana | Diário de campo |

### 3. Modelagem AS-IS (BPMN)
```mermaid
flowchart LR
    A[Evento Início: Pedido Recebido] --> B[Task: Validar Dados]
    B --> C{XOR: Dados Válidos?}
    C -- Não --> D[Task: Solicitar Correção]
    D --> B
    C -- Sim --> E[Task: Verificar Estoque]
    E --> F{XOR: Tem Estoque?}
    F -- Não --> G[Task: Backorder]
    F -- Sim --> H[Task: Reservar Itens]
    H --> I[Evento Fim: Pedido Confirmado]
```

### 4. Coleta de Métricas AS-IS (Obrigatório)
| Métrica | Como Medir | Target AS-IS |
|---|---|---|
| **Lead Time** | Início → Fim (dias úteis) | Ex: 5 dias |
| **Cycle Time** | Início execução → Fim (dias) | Ex: 2 dias |
| **Taxa Retrabalho** | % instâncias que voltam | Ex: 15% |
| **Taxa Erro** | % instâncias com erro | Ex: 3% |
| **Custo por Instância** | (Mão de obra + Sistemas) / Qtd | Ex: R$ 45 |
| **Utilização Recursos** | % tempo ocioso vs ocupado | Ex: 60% ocioso |

---

## 🎯 Metodologia TO-BE (Design)

### 1. Análise de Gaps (AS-IS → TO-BE)
| Categoria | Pergunta | Ação TO-BE |
|---|---|---|
| **Eliminação** | Esta atividade agrega valor ao cliente? | Remover se não |
| **Automação** | É repetitiva, baseada em regras, alto volume? | Bot/RPA/API |
| **Simplificação** | Pode ser combinada ou simplificada? | Reduzir passos |
| **Paralelização** | Atividades independentes sequenciais? | Executar em paralelo |
| **Padronização** | Variações desnecessárias? | Template/Checklist |
| **Deslocamento** | Atividade no lugar/ator errado? | Mover para owner correto |

### 2. Princípios de Design TO-BE
| Princípio | Aplicação |
|---|---|
| **Valor ao Cliente** | Cada atividade deve ter outcome mensurável para o cliente |
| **Single Source of Truth** | Dados mestres em um só lugar, APIs para consumo |
| **Fail Fast** | Validações cedo, erros claros, rollback fácil |
| **Observabilidade** | Logs, métricas, traces em cada passo crítico |
| **Idempotência** | Re-executar não causa efeitos colaterais |
| **Resiliência** | Retry, circuit breaker, fallback, timeout |

### 3. Modelagem TO-BE (Exemplo)
```mermaid
flowchart LR
    A[Evento Início: API Pedido] --> B[Task: Validar Schema JSON]
    B --> C{Validador: Schema OK?}
    C -- Não --> D[Evento Fim: Erro 400 + Detalhes]
    C -- Sim --> E[Subprocesso: Processamento Paralelo]
    E --> F[Task: Verificar Estoque\n(Async + Cache)]
    E --> G[Task: Calcular Preço\n(Async + Regras)]
    E --> H[Task: Validar Cliente\n(Async + Cache)]
    F & G & H --> I{Todos OK?}
    I -- Não --> J[Evento Fim: Erro 422 + Motivo]
    I -- Sim --> K[Task: Reservar + Faturar\n(Transação ACID)]
    K --> L[Evento Fim: Pedido Criado + Evento Domain]
```

### 4. Métricas TO-BE (Targets)
| Métrica | AS-IS | TO-BE Target | Melhoria |
|---|---|---|---|
| Lead Time | 5 dias | 4 horas | 96% ↓ |
| Cycle Time | 2 dias | 30 min | 99% ↓ |
| Taxa Retrabalho | 15% | < 1% | 93% ↓ |
| Taxa Erro | 3% | < 0.1% | 96% ↓ |
| Custo/Instância | R$ 45 | R$ 8 | 82% ↓ |

---

## 📊 Priorização de Melhorias (ICE/RICE)

| Melhoria | Impacto | Confiança | Facilidade | ICE | Esforço (semanas) | RICE |
|---|---|---|---|---|---|---|
| API validação automática | 9 | 9 | 8 | 576 | 2 | 3240 |
| Cache estoque Redis | 8 | 9 | 7 | 504 | 1 | 4536 |
| Paralelismo validações | 7 | 8 | 6 | 336 | 3 | 1120 |
| Dashboard observabilidade | 6 | 8 | 9 | 432 | 2 | 1944 |

---

## 🛠️ Ferramentas Recomendadas

| Categoria | Ferramentas | Quando Usar |
|---|---|---|
| **Modelagem BPMN** | Camunda Modeler (gratuito), Signavio, Bizagi, Miro, Lucidchart | Modelagem padrão BPMN 2.0, colaboração visual |
| **UML / Diagramas Estruturais** | PlantUML, Mermaid.js, Draw.io, Lucidchart, Visual Paradigm | Diagramas de classe, sequência, componentes, deploy |
| **Ferramentas Visuais Colaborativas** | Miro, Mural, FigJam, Figma, Lucidspark | Workshops AS-IS/TO-BE, discovery, alinhamento remoto |
| **Low-Code / No-Code / Automação** | n8n, Zapier, Make (Integromat), Power Automate, Zapier, Zapier | Protótipos rápidos, integrações, automação sem código |
| **Plataformas Low-Code Enterprise** | OutSystems, Mendix, Appian, Pega, ServiceNow | Apps enterprise, workflows complexos, governança |
| **BPM / Workflow Engines** | Camunda, Zeebe, Temporal, n8n, Airflow, Prefect | Orquestração de processos, longa duração, resiliente |
| **RPA** | UiPath, Power Automate Desktop, Robot Framework, AutoIt | Automação legado, desktop, sistemas sem API |
| **API Gateway / Management** | Kong, Apigee, AWS API Gateway, Kong, Gravitee, Tyk | Gestão de APIs, rate limiting, analytics, monetização |
| **Observabilidade** | Grafana, Datadog, Jaeger, Prometheus, Loki, Tempo | Logs, métricas, traces, alertas |
| **Versionamento Diagramas** | Git + BPMN XML (Camunda), Mermaid.js no README, PlantUML | Versionamento, diff, review de diagramas |

### Critérios de Escolha de Ferramenta
| Critério | Peso | Pergunta Guia |
|---|---|---|
| **Curva de Aprendizado** | Alto | O time consegue usar em < 1 semana? |
| **Integração Existente** | Alto | Conecta com stack atual (Git, CI/CD, Cloud)? |
| **Lock-in** | Médio | Exporta padrão aberto (BPMN XML, OpenAPI, JSON)? |
| **Custo Total** | Médio | Licença + infra + manutenção por ano |
| **Comunidade/Suporte** | Médio | Documentação, issues ativos, Slack/Discord ativo? |
| **Escalabilidade** | Baixo/Médio | Suporta volume atual + 10x? |

---

## 📋 Checklist de Validação TO-BE

### Antes de Aprovar
- [ ] AS-IS documentado com métricas reais
- [ ] Gaps categorizados (eliminação, automação, simplificação, etc.)
- [ ] TO-BE modelado em BPMN 2.0 válido
- [ ] Métricas TO-BE com targets mensuráveis
- [ ] Priorização ICE/RICE documentada
- [ ] Riscos identificados com mitigações
- [ ] Plano de migração (fases, rollback, testes)
- [ ] Stakeholders alinhados e assinaram

### Pós-Implementação (30/60/90 dias)
- [ ] Métricas TO-BE atingidas?
- [ ] Novos gargalos identificados?
- [ ] Feedback usuários coletado?
- [ ] Próximo ciclo de melhoria planejado?

---

## 🔗 Referências Complementares no Ecossistema

| Tema | Referência no Repositório |
|---|---|
| **APIs REST/SOAP** | `references/desenvolvimento-apis-rest-soap.md` |
| **Banco de Dados** | `references/modelagem-banco-dados-queries.md` |
| **Qualidade e Boas Práticas** | `references/qualidade-testes-documentacao-versionamento.md` |
| **Metodologias Ágeis** | `references/metodologias-ageis-scrum-kanban.md` |
| **Low-Code/No-Code** | `references/low-code-no-code-automacao.md` |
| **Debugger Sistemático** | `references/debugger-sistematico.md` |
| **Framework de Decisão** | `references/framework-decisao.md` |
| **SOPs & Playbooks** | `references/sops-e-playbooks-operacionais.md` |

---

## 📚 Referências

- **BPMN 2.0 Specification** — OMG (omg.org/spec/BPMN/2.0)
- **Camunda BPMN Reference** — camunda.com/bpmn/reference
- **Business Process Management** — van der Aalst, La Rosa, et al.
- **Value Stream Mapping** — Rother & Shook (Lean)
- **Scrum Guide** — scrumguides.org
- **Kanban Guide** — kanbanguides.org
- **Low-Code/No-Code** — Forrester Wave, Gartner Magic Quadrant
- **TiagoPGR skills-ia** — Operações/Mapeamento de Processos, Rotina, Operações, Low-Code