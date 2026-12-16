# Gestão Financeira — Contabilidade, Controladoria, Tesouraria e Compliance

> **Objetivo:** Guia prático para gestão financeira enterprise: contabilidade, controladoria, tesouraria, compliance fiscal, relatórios gerenciais e automação financeira.

---

## 🎯 Pilares da Gestão Financeira

| Pilar | Foco | Entregáveis-Chave |
|---|---|---|
| **Contabilidade** | Registros, demonstrações, compliance | Balanço, DRE, DFC, DMPL, notas explicativas |
| **Controladoria** | Custos, orçamento, performance | Centro de custo, ABC, budget vs actual, KPIs |
| **Tesouraria** | Caixa, investimentos, risco, funding | Fluxo de caixa, cash forecasting, hedge, banking |
| **Fiscal/Tributário** | Compliance, planejamento, obrigações | SPED, EFD, DCTF, DCTFWeb, eSocial, DIRF |
| **FP&A** | Planejamento, análise, forecast | Budget, rolling forecast, cenários, M&A support |

---

## 📊 Contabilidade & Demonstrações Financeiras

### Plano de Contas (Estrutura Padrão BR)
```
1. ATIVO
  1.1 Circulante
    1.1.1 Disponibilidades
    1.1.2 Contas a Receber
    1.1.3 Estoques
    1.1.4 Tributos a Recuperar
  1.2 Não Circulante
    1.2.1 Realizável a Longo Prazo
    1.2.2 Investimentos
    1.2.3 Imobilizado
    1.2.4 Intangível
2. PASSIVO
  2.1 Circulante
    2.1.1 Fornecedores
    2.1.2 Empréstimos/Financiamentos (CP)
    2.1.3 Obrigações Trabalhistas/Tributárias
  2.2 Não Circulante
    2.2.1 Empréstimos/Financiamentos (LP)
    2.2.2 Provisões
3. PATRIMÔNIO LÍQUIDO
  3.1 Capital Social
  3.2 Reservas
  3.3 Lucros/Prejuízos Acumulados
```

### Demonstrações Obrigatórias (CPC/IFRS)
| Demonstração | Frequência | Finalidade |
|---|---|---|
| **Balanço Patrimonial (BP)** | Mensal/Trimestral | Posição patrimonial |
| **DRE** | Mensal/Trimestral | Resultado do exercício |
| **DFC** (Método Direto/Indireto) | Trimestral | Geração/consumo de caixa |
| **DMPL** | Trimestral | Mutações no PL |
| **DVA** (opcional) | Anual | Valor adicionado/distribuído |

### Notas Explicativas Obrigatórias
- Políticas contábeis
- Estimativas e julgamentos
- Segmentos de negócio
- Partes relacionadas
- Instrumentos financeiros
- Provisões e contingências
- Eventos subsequentes

---

## 💰 Controladoria & Custos

### Métodos de Custeio
| Método | Aplicação | Complexidade |
|---|---|---|
| **Custeio por Absorção** | Obrigatório (CPC 16/IFRS) | Média |
| **Custeio Variável (Direct Costing)** | Decisão interna, ponto de equilíbrio | Baixa |
| **ABC (Activity Based Costing)** | Custos indiretos complexos, muitos drivers | Alta |
| **Standard Costing** | Manufatura seriada, variance analysis | Média |
| **Target Costing** | Desenvolvimento de produto | Média |
| **Kaizen Costing** | Melhoria contínua | Média |

### Centros de Custo & Rateio
```
Custos Diretos → Produto/Serviço (rastreável)
Custos Indiretos → Centros de Custo → Rateio → Produto
  ├── Centro de Produção (mão de obra, depreciação)
  ├── Centro de Apoio (manutenção, qualidade, logística)
  └── Centro Administrativo (RH, TI, Financeiro)
```

### Métodos de Rateio
| Método | Critério | Exemplo |
|---|---|---|
| **Direto** | Mensuração direta | Horas máquina por produto |
| **Por Unidade** | Unidades produzidas | Custo fixo / qtd unidades |
| **Por Valor** | Valor de venda/custo | % sobre faturamento |
| **Por Esforço** | Horas homem, horas máquina | Rateio de manutenção |
| **ABC** | Drivers de custo (transações, setups, movimentos) | Custo de setup por lote |

### Orçamento (Budget) & Forecast
| Tipo | Horizonte | Frequência | Uso |
|---|---|---|---|
| **Budget Anual** | 12 meses | Anual (revisão trimestral) | Meta, aprovação CAPEX/OPEX |
| **Rolling Forecast** | 12-18 meses | Mensal | Gestão ágil, ajustes |
| **Budget Base Zero (ZBB)** | 12 meses | Anual/Bienal | Corte de custos, reestruturação |
| **Top-Down + Bottom-Up** | 12 meses | Anual | Alinhamento estratégico + realidade operacional |

### Análise de Variações (Variance Analysis)
| Variação | Fórmula | Ação |
|---|---|---|
| **Preço** | (Preço Real - Padrão) × Qtd Real | Negociação, mix |
| **Quantidade/Eficiência** | (Qtd Real - Padrão) × Preço Padrão | Eficiência, desperdício |
| **Volume** | (Qtd Real - Orçada) × Margem Unitária | Demanda, market share |
| **Mix** | (Mix Real - Mix Orçado) × Margem | Mudança de portfólio |

---

## 🏦 Tesouraria & Cash Management

### Ciclo de Caixa (Cash Conversion Cycle)
```
CCC = PMRE + PME - PMPF
Onde:
  PMRE = Prazo Médio de Recebimento (Dias)
  PME = Prazo Médio de Estocagem (Dias)
  PMPF = Prazo Médio de Pagamento a Fornecedores (Dias)
```

### Cash Forecasting (Previsão de Caixa)
| Horizonte | Frequência | Detalhamento | Uso |
|---|---|---|---|
| **Curto Prazo** | Diário/Semanal | Diário, por conta/banco | Operacional, pagamentos |
| **Médio Prazo** | Mensal | Semanal, por categoria | Planejamento, funding |
| **Longo Prazo** | Trimestral | Mensal, consolidado | Planejamento estratégico, funding |

### Estrutura de Cash Flow Forecast
```
SALDO INICIAL
+ ENTRADAS
  ├── Recebimentos de Clientes (curva de recebimento)
  ├── Vendas à Vista
  ├── Financiamentos/Captações
  ├── Venda de Ativos
  └── Outras Receitas
- SAÍDAS
  ├── Fornecedores (curva de pagamento)
  ├── Folha de Pagamento + Encargos
  ├── Impostos (Federal, Estadual, Municipal)
  ├── Empréstimos/Financiamentos (Principal + Juros)
  ├── Capex
  └── Outras Despesas
= SALDO FINAL
```

### Gestão de Banking & Relacionamento
| Atividade | Frequência | KPI |
|---|---|---|
| **Conciliação Bancária** | Diária | 100% conciliado D+1 |
| **Negociação de Tarifas** | Semestral | Redução % YoY |
| **Limites de Crédito** | Trimestral | % utilizado vs limite |
| **Rating Bancário** | Anual | Rating mantido/melhorado |
| **Hedge Cambial** | Conforme exposição | % hedge vs exposição |

### Gestão de Riscos Financeiros
| Risco | Instrumento | Hedge Ratio |
|---|---|---|
| **Cambial** | NDF, Forward, Opções, Swap | 50-100% exposição líquida |
| **Juros** | Swap, Cap, Floor, Collar | 50-80% dívida flutuante |
| **Commodities** | Futures, Opções, Swap | Conforme exposição |
| **Contraparte** | Limites por banco/rating | Concentração < 20% por banco |

---

## 📋 Fiscal & Tributário (Brasil)

### Obrigações Principais (Cronograma)
| Obrigação | Periodicidade | Vencimento | Penalidade |
|---|---|---|---|
| **EFD-ICMS/IPI (SPED Fiscal)** | Mensal | Até dia 10 subsequente | Multa 0,5%/dia (máx 20%) |
| **EFD-Contribuições (PIS/COFINS)** | Mensal | Até dia 10 subsequente | Idem |
| **ECD (Escrituração Contábil Digital)** | Anual | Maio seguinte | 0,5%/dia (máx 20%) |
| **ECF (Escrituração Fiscal)** | Anual | Julho seguinte | 0,5%/dia (máx 20%) |
| **DCTF/DCTFWeb** | Mensal | 15º dia útil subsequente | 2%/mês (mín R$ 200) |
| **eSocial** | Mensal/Eventual | Conforme evento | Variável |
| **DIRF** | Anual | Fevereiro seguinte | 2%/mês (mín R$ 165,74) |
| **DEFIS (Simples)** | Anual | Março seguinte | 2%/mês (mín R$ 200) |
| **PGDAS-D (Simples)** | Mensal | 20º dia subsequente | 2%/mês |

### Principais Tributos
| Tributo | Base | Alíquota Típica | Regime |
|---|---|---|---|
| **IRPJ** | Lucro Real/Presumido/Arbitrado | 15% + 10% excedente | Real/Presumido |
| **CSLL** | Lucro Real/Presumido | 9% (20% bancos/seguros) | Real/Presumido |
| **PIS/COFINS** | Faturamento | 1,65%/7,6% (Não-cumulativo) / 0,65%/3% (Cumulativo) | Não-cum/Cumulativo |
| **ICMS** | Valor da operação | 4-25% (interestadual 4/7/12%) | Estadual |
| **IPI** | Valor industrializado | 0-300% (tipificado) | Federal |
| **ISS** | Preço do serviço | 2-5% | Municipal |
| **IOF** | Operações financeiras | Variável | Federal |

### Planejamento Tributário (Lícito)
| Estratégia | Aplicação | Cuidado |
|---|---|---|
| **Escolha de Regime** | Simples, Presumido, Real | Simulação anual |
| **Incentivos Fiscais** | Lei do Bem, Sudam/Sudene, ZFM | Compliance documental |
| **Créditos Tributários** | PIS/COFINS não-cumulativo, ICMS, IPI | Escrituração correta |
| **Estruturação Societária** | Holdings, filiais, joint ventures | Propósito negocial |
| **Preços de Transferência** | Importação/exportação partes relacionadas | Documentação TP (MP 2.158/2001) |

### SPED & Arquivos Digitais
| Arquivo | Layout | Validação |
|---|---|---|
| **EFD-ICMS/IPI** | 0000-9999 | PVA/Validador SPED |
| **EFD-Contribuições** | 0000-9999 | PVA/Validador SPED |
| **ECD** | 0000-9999 | PVA ECD |
| **ECF** | 0000-9999 | PVA ECF |
| **eSocial** | Eventos S-1000 a S-9999 | Validador eSocial |
| **NF-e/NFC-e** | XML 4.00 | Validador SEFAZ |

---

## 📈 FP&A (Financial Planning & Analysis)

### KPIs Financeiros Essenciais
| Categoria | KPI | Fórmula | Target Típico |
|---|---|---|---|
| **Liquidez** | Current Ratio | Ativo Circulante / Passivo Circulante | > 1,5x |
| | Quick Ratio | (AC - Estoques) / PC | > 1,0x |
| | Cash Ratio | Disponibilidades / PC | > 0,5x |
| **Endividamento** | Dívida Líquida / EBITDA | (Dívida - Caixa) / EBITDA | < 3,0x |
| | Dívida / PL | Dívida Total / Patrimônio Líquido | < 1,5x |
| | Cobertura de Juros | EBITDA / Juros | > 3,0x |
| **Rentabilidade** | ROE | Lucro Líquido / PL Médio | > 15% |
| | ROIC | NOPAT / Capital Investido | > WACC + 2% |
| | Margem EBITDA | EBITDA / Receita Líquida | > 15% |
| | Margem Líquida | LL / Receita Líquida | > 10% |
| **Eficiência** | Giro Ativo | Receita / Ativo Total | > 1,0x |
| | Giro Estoque | CMV / Estoque Médio | Setorial |
| | Giro Recebíveis | Receita / AR Médio | < 45 dias |
| | Giro Fornecedores | Compras / Forn Médio | > 30 dias |
| **Cash Flow** | FCF / Receita | (CFO - Capex) / Receita | > 5% |
| | Cash Conversion Cycle | PMRE + PME - PMPF | < 45 dias |

### Rolling Forecast Process
```
1. DATA COLLECTION (D-10 a D-5)
   ├── Atualizar actuals (ERP → FP&A)
   ├── Coletar drivers operacionais (Vendas, Ops, RH)
   └── Atualizar premissas macro (câmbio, juros, inflação)

2. MODELING (D-5 a D-2)
   ├── Atualizar drivers de receita (volume, preço, mix)
   ├── Atualizar custos variáveis (drivers de volume)
   ├── Atualizar custos fixos (contratos, headcount)
   ├── Capex pipeline (aprovações, cronograma)
   └── Financing (dívida, equity, dividendos)

3. REVIEW & ALIGNMENT (D-1 a D)
   ├── Business Review (Finance + Business Leaders)
   ├── Scenario Analysis (Base, Otimista, Pessimista)
   └── Approval & Lock

4. DISTRIBUTION (D+1)
   ├── Publicar no sistema (Anaplan, Pigment, Excel, Power BI)
   ├── Comunicar targets para owners
   └── Atualizar dashboards
```

### Cenários (Scenario Planning)
| Cenário | Premissas Chave | Uso |
|---|---|---|
| **Base** | Premissas mais prováveis | Plano oficial, budget |
| **Otimista** | Receita +10-20%, custos -5% | Upside, capacitação |
| **Pessimista** | Receita -15-20%, custos +5%, atraso AR | Contingência, covenants |
| **Estresse Severo** | Receita -30%, inadimplência alta | Liquidez, survival plan |

---

## 🤖 Automação Financeira & Tools Stack

### Stack Recomendado por Categoria
| Categoria | Ferramentas | Integração |
|---|---|---|
| **ERP** | SAP, Oracle NetSuite, Totvs, Sankhya, Mega | Core financeiro |
| **FP&A** | Anaplan, Pigment, Board, Vena, Workday Adaptive, Excel/Power BI | Planning, forecasting |
| **Tesouraria** | Kyriba, FIS, TreasuryXpress, Tesouraria.com | Cash management |
| **Fiscal/SPED** | Thomson Reuters (ONESOURCE), Sovos, Mastersaf, MasterSAF | Compliance |
| **Contas a Pagar/Receber** | Bill.com, Melio, Routable, ContaAzul, Asaas | AP/AR automation |
| **Expense Management** | Expensify, Rydoo, Flash, Conta Simples | T&E, cartões corporativos |
| **Bancos/Conciliação** | Bankly, Celcoin, Pluggy, Belvo, Plaid | Open Banking, conciliação |
| **FP&A Light** | Causal, Runway, Finmark, Baremetrics | Startups, scale-ups |
| **Data/BI** | Power BI, Tableau, Looker, Metabase, Apache Superset | Dashboards, self-service |

### Automação de Rotinas (RPA + API)
| Processo | Automação | ROI |
|---|---|---|
| **Conciliação Bancária** | API Open Banking + regras de match | 90% redução tempo |
| **Lançamento de NF-e** | API SEFAZ + OCR + validação regras | 80% redução tempo |
| **Fecho Contábil** | Journal entries automáticos, reconciliação | 50% redução dias |
| **Relatórios Gerenciais** | Agendamento + distribuição automática | 90% redução esforço |
| **Fluxo de Caixa** | API bancária + categorização ML | Tempo real |
| **Fecho Fiscal** | SPED autovalidação, geração arquivos | 70% redução tempo |

---

## 📋 Compliance & Governança

### Estrutura de Controles (SOX-like)
| Controle | Frequência | Responsável | Evidência |
|---|---|---|---|
| **Aprovação de Pagamentos** | Por transação | Aprovador + Financeiro | Workflow assinado |
| **Conciliação Bancária** | Diária | Tesouraria | Relatório assinado |
| **Fechamento Contábil** | Mensal | Controladoria | Checklist assinado |
| **Revisão de Variações** | Mensal | Controladoria + Business | Relatório assinado |
| **Revisão de Acessos** | Trimestral | TI + Segurança | Log de acessos |
| **Backup & Restore Test** | Trimestral | TI | Log de restore |
| **Revisão de Políticas** | Anual | Compliance + Jurídico | Versão aprovada |

### LGPD & Dados Financeiros
| Requisito | Implementação |
|---|---|
| **Minimização** | Coletar apenas necessário (LGPD Art. 6) |
| **Retenção** | Política de retenção (ex: 5 anos fiscal, 10 anos contábil) |
| **Acesso** | Princípio menor privilégio, logs de acesso |
| **Anonimização** | Dados de teste anonimizados |
| **DPIA** | Para processos de alto risco (ex: folha, crédito) |

---

## 📚 Referências

- **CPC/IFRS** — cpc.org.br / ifrs.org
- **CFC** — cfc.org.br (NBCs)
- **Receita Federal** — gov.br/receitafederal
- **BACEN** — bcb.gov.br (tributação, câmbio)
- **CVM** — cvm.gov.br (companhias abertas)
- **IBGC** — ibgc.org.br (governança corporativa)
- **ABRASCA** — abrasca.org.br (controladoria)
- **ANEFAC** — anefac.com.br (controladoria, finanças)
- **TiagoPGR skills-ia** — Financeiro, Pagamentos BR skills