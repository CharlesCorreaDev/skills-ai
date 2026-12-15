# Open Finance Brasil: Ecossistema, Governança, Dados (DA/DC), Portabilidade & Monitoramento

> *by Charles Corrêa — Ecossistema Skills AI (`pagamentos-br-pro`)*  
> *Fontes oficiais auditadas:* [Portal Open Finance Brasil](https://openfinancebrasil.org.br/) · [Regulamentação e Governança](https://openfinancebrasil.org.br/regulamentacao-e-governanca/) · [Como Participar](https://openfinancebrasil.org.br/como-participar/) · [Monitoramento](https://openfinancebrasil.org.br/monitoramento/) · [Área do Desenvolvedor (Confluence OFB)](https://openfinancebrasil.atlassian.net/wiki/spaces/OF/pages/17367659/Especifica+es+de+APIs).

---

## 1. Visão Geral do Ecossistema e Dimensão Operacional

O **Open Finance Brasil** é o maior Sistema Financeiro Aberto do mundo, instituído e supervisionado pelo **Banco Central do Brasil (BACEN)** desde 2020. Evoluiu do escopo inicial de *Open Banking* (contas e operações bancárias tradicionais) para abranger todo o sistema financeiro regulado: bancos comerciais, instituições de pagamento (IPs), fintechs (SCD/SEP), cooperativas de crédito, corretoras, câmbio, investimentos, seguros, previdência, credenciamento (adquirência) e portabilidade de crédito.

### Indicadores Oficiais Auditados (Posição reportada no portal OFB — 2026)
- **Contas conectadas:** mais de **100 milhões**, alcançando **99% dos clientes** de instituições autorizadas pelo BACEN.
- **Volume de APIs:** mais de **60 bilhões** de chamadas de APIs acumuladas.
- **Consentimentos:** **288 milhões** de consentimentos ativos e **164 milhões** de consentimentos únicos reportados.
- **Participantes:** **743** instituições e cooperativas cadastradas no Diretório, **158** conglomerados prudenciais/financeiros e **240** instituições associadas à Associação Open Finance.

---

## 2. Arcabouço Regulatório e Governança Definitiva

### 2.1 Atos Normativos Estruturantes (BACEN / CMN)

| Norma | Escopo Regulatório e Impacto Técnico |
|---|---|
| **Resolução Conjunta nº 1/2020** (CMN/BCB — versão compilada vigente) | Norma-mãe do Open Finance: define escopo de dados e serviços, regras de consentimento (finalidade específica, prazo máx. de **12 meses**, revogação gratuita a qualquer momento), autenticação (Art. 17) e critérios de participação obrigatória/voluntária (Art. 6º). |
| **Circular BCB nº 4.015/2020** & **IN BCB nº 32/2020** | Especifica o escopo de Dados Abertos (Fase 1) e a fórmula estatística obrigatória de divulgação mensal de tarifas e taxas de juros em **4 faixas de igual tamanho (10 valores)**. |
| **Resolução BCB nº 86/2021** | Define a **tempestividade dos dados** na Fase 2: defasagem máxima de **até 5 minutos** para saldo e transações em conta de depósitos/pagamento, e **até 1 hora** para os demais dados em relação aos canais eletrônicos da instituição. |
| **Resolução Conjunta nº 4/2022** | Determina o monitoramento contínuo das instituições participantes pela Estrutura de Governança e o processo de **Gestão de Consequências** para não conformidades técnicas e de UX. |
| **Resolução BCB nº 400/2024** | Institui a **Estrutura de Governança Definitiva** do Open Finance Brasil, operada pela **Associação Open Finance**. |
| **IN BCB nº 485/2024** & **Regulamento de Custeio (27/01/2025)** | Regula o custeio da Estrutura de Governança Definitiva pelas instituições participantes. |
| **IN BCB nº 512, nº 513 e nº 581 (30/12/2024)** | Procedimentos operacionais, limites do Pix e regras do **Pix Automático** (incluindo possibilidade de *opt-out* junto ao BCB para instituições que atendem exclusivamente PJ ou não desejem ofertar ao público PJ). |
| **IN BCB nº 588** | Manual de Serviços Prestados pela Estrutura de Governança (SLAs do Service Desk, ex.: **10 dias úteis** para resposta/correção em tickets de não conformidade de Jornada UX). |
| **IN BCB nº 615** | Manual de APIs do Open Finance (disponibilidade, limites de tráfego, limites operacionais, desempenho e contabilização integral de indisponibilidades no SLA). |
| **IN BCB nº 706 (29/01/2026)** | Divulga a **versão 3.0 do Manual de Monitoramento do Open Finance** (seleção de marcas, ciclos trimestrais e avaliação em produção). |

### 2.2 Associação Open Finance Brasil (Estrutura de Governança)
Entidade civil sem fins lucrativos sediada em São Paulo (SP) responsável pelos padrões técnicos, gestão operacional, Diretório Central e supervisão do ecossistema. Estrutura em 5 instâncias integradas:
1. **Assembleia Geral** e **Conselho Fiscal**;
2. **Conselho de Administração** (entidades de classe representativas do mercado) + Comitês de Auditoria e Pessoas;
3. **Diretoria Executiva (CEO)** com 4 Diretorias (**Tecnologia**, **Monitoramento**, **Eficiência Operacional**, **Administrativo-Financeira**) e Superintendência Jurídica/Compliance;
4. **Grupos Técnicos (GTs):**
   - *Produtos:* Portabilidade, Dados do Cliente, Engajamento PJ, Serviços, JSR e Arquitetura;
   - *Assessoramento:* Segurança, Prevenção a Fraudes e PRC;
   - *Monitoramento* e *Transversais:* UX e Sandbox.

---

## 3. Como Participar e Papéis Regulatórios no Diretório

Apenas instituições **autorizadas a funcionar pelo Banco Central** (Art. 6º da Res. Conjunta nº 1/2020) podem ingressar no Open Finance, cumprindo 4 etapas obrigatórias (tanto para participantes obrigatórios quanto voluntários):

1. **Comprovação de Autorização BCB:** envio de comprovação regulatória para `cadastro@openfinancebrasil.org.br` antes do acesso aos ambientes de Sandbox e Produção.
2. **Registro no Diretório Central (`web.directory.openbankingbrasil.org.br`):** cadastro da Organização (`OrganizationId`), Marcas, *Software Statements* (aplicações clientes), certificados ICP-Brasil (`BRCAC`/`BRSeal`), JWKS e endpoints (`.well-known` e recursos).
   - **Regra Crítica de Cadastro de Endpoints:** instituições **NÃO devem** cadastrar no Diretório endpoints de produtos ou serviços que não ofertem; chamadas a endpoints não ofertados devem retornar HTTP `404 Not Found`.
3. **Controles de Segurança Cibernética e UX:** aderência ao Perfil de Segurança FAPI-BR e aos 4 pilares do **Guia de Experiência do Usuário** (*segurança e privacidade*, *agilidade*, *transparência*, *convivência e controle*).
4. **Certificação de Conformidade Dupla:**
   - **Motor de Conformidade de Segurança (OpenID Foundation — OIDF):** certificação FAPI-BR, DCR e CIBA;
   - **Motor de Conformidade Funcional (OFB):** bateria automatizada para cada especificação e versão de API antes da publicação no Diretório.

### Mapa de Papéis Regulatórios (`software_statement_roles`) e Escopos OAuth 2.0

| Papel (`Role`) | Equivalente Internacional | Função no Ecossistema | Escopos OAuth 2.0 Autorizados |
|---|---|---|---|
| **`DADOS`** | AISP (*Account Information Service Provider*) | Instituição Transmissora ou Receptora de Dados (Fases 2 e 4 + Portabilidade) | `openid`, `consents`, `resources`, `customers`, `accounts`, `credit-cards-accounts`, `loans`, `financings`, `unarranged-accounts-overdraft`, `invoice-financings`, `bank-fixed-incomes`, `credit-fixed-incomes`, `variable-incomes`, `treasure-titles`, `funds`, `exchanges`, `credit-portability` |
| **`PAGTO`** | PISP (*Payment Initiation Service Provider*) | **ITP** — Iniciadora de Transação de Pagamento (sem deter os fundos transferidos) | `openid`, `payments`, `recurring-payments`, `nrp-consents` |
| **`CONTA`** | ASPSP (*Account Servicing PSP*) | Instituição Detentora de Conta (corrente, poupança ou pagamento pré-paga) | `openid`, `payments`, `recurring-payments`, `nrp-consents` |
| **`CCORR`** | Credit Correspondent | Correspondente bancário / encaminhamento de proposta de crédito | `openid` (+ escopos específicos da Fase 3 de propostas) |

> **Regra do `.well-known` para `DADOS`:** o Authorization Server de organizações com role `DADOS` deve declarar obrigatoriamente no documento de Discovery os 10 escopos `invoice-financings`, `financings`, `loans`, `unarranged-accounts-overdraft`, `bank-fixed-incomes`, `credit-fixed-incomes`, `variable-incomes`, `treasure-titles`, `funds` e `exchanges`, independentemente de comercializar ou não tais produtos.

---

## 4. Casos de Uso para Consumidores (PF) e Empresas (PJ / MEI)

Os portais **Consumidor / Pra Você**, **Pra Sua Empresa**, **Lab do Potencial Financeiro** e **Guia de Termos** consolidam as jornadas práticas habilitadas pelas APIs:
- **Gestão Financeira Consolidada (PF & PJ):** visão unificada de saldos, extratos, recebíveis, faturas de cartão e boletos emitidos contra o CPF/CNPJ (assistente de vencimentos e prevenção de juros de cheque especial/rotativo).
- **Iniciação de Pagamentos Pix & Transferências Inteligentes:** pagamento via Pix com saldo de qualquer conta conectada e automação programada de transferências entre contas de mesma titularidade.
- **Pix Automático, Pix por Aproximação (NFC) e Pix por Biometria:** cobrança recorrente para escolas, academias, *utilities*, assinaturas e seguros sem emissão de boleto, além de pagamento presencial/online via carteira digital sem abrir o app do banco (habilitado pela JSR/FIDO2).
- **Competição por Crédito (CET) e Investimentos:** compartilhamento de histórico para destravar capital de giro PJ, ofertas personalizadas com menor Custo Efetivo Total (CET), produtos de melhor rentabilidade e **Portabilidade de Salário / Crédito**.

---

## 5. Catálogo de APIs: Dados Abertos (`[DA]`) e Dados do Cliente (`[DC]`)

### 5.1 APIs de Dados Abertos — `[DA]` (Públicas, Sem Autenticação / Sem Consentimento)
Compartilham informações institucionais, canais e características/preços de produtos:
- **Famílias (`v1.0.1` / `v2.0.1`):** Canais de Atendimento (`channels`), Contas, Cartão de Crédito, Empréstimos, Financiamentos, Adiantamento a Depositantes, Direitos Creditórios Descontados, Credenciamento (maquininhas/taxas), Câmbio, Investimentos, Seguros, Previdência e Títulos de Capitalização.
- **Algoritmo Regulatório das 4 Faixas (10 Valores — IN BCB nº 32/2020):**
  - Apuração mensal sobre a base fechada do mês anterior (`M-1`), publicada até o **10º dia útil** de cada mês, segregada por **PF (`PN`) e PJ** (e por modalidade + indexador Documento 3040 BCB para crédito/investimentos).
  - Para tarifas avulsas (incluindo tarifas de valor zero/isentas fora de pacote) e taxas de crédito: se um cliente teve múltiplos eventos no mês para o mesmo produto/serviço, consolida-se **1 único valor por cliente via média aritmética** (em investimentos, consideram-se todas as operações individualmente).
  - Ordenam-se os valores em ordem crescente (`MenorVL` a `MaiorVL`), divide-se a amplitude em **4 faixas iguais** de largura `(MaiorVL - MenorVL) / 4` (se `MenorVL == MaiorVL`, usa-se `(MaiorVL - 0) / 4`) e publicam-se **10 números**: `mínimo`, `máximo`, **mediana de cada uma das 4 faixas** e **percentual de clientes em cada faixa** (soma = `100%`).

### 5.2 APIs de Dados Cadastrais e Transacionais — `[DC]` (Protegidas por Consentimento FAPI)

| API `[DC]` | Versão Estável / Beta Auditada | Regras de Negócio Essenciais |
|---|---|---|
| **Consentimento (`/consents`)** | `v3.3.0` | Máquina de estados (`AWAITING_AUTHORISATION` → `AUTHORISED` → `REJECTED`). Validade máxima de **12 meses**; revogável a qualquer momento sem custo ou barreira na Transmissora ou Receptora. |
| **Recursos (`/resources`)** | `v3.1.0` | Lista os IDs e status (`AVAILABLE`, `UNAVAILABLE`, `TEMPORARILY_UNAVAILABLE`, `PENDING_AUTHORISATION`) dos recursos efetivamente compartilhados no consentimento. |
| **Dados Cadastrais (`/customers`)** | `v2.2.1` (`v2.3.0-beta.1`) | Identificação, qualificação financeira e relacionamentos PF/PJ. |
| **Contas (`/accounts`)** | `v2.4.2` (`v2.5.0-beta.2`) | Contas, saldos (`<= 5 min`), limites de cheque especial e transações (`<= 5 min`). |
| **Cartão de Crédito (`/credit-cards-accounts`)** | `v2.3.1` (`v2.4.0-beta.2`) | Contas de cartão pós-pago, limites, faturas fechadas e transações. |
| **Operações de Crédito** | `v2.4.0` / `v2.5.0` (`v2.6.0-beta.1`) | Empréstimos (`loans`), Financiamentos (`financings`), Adiantamento a Depositantes (`unarranged-accounts-overdraft`) e Direitos Creditórios Descontados (`invoice-financings`). |
| **Investimentos & Câmbio** | `v1.0.2`–`v1.2.1` (`v1.1.0`/`v1.3.0-beta.1`) | Renda Fixa Bancária, Renda Fixa Crédito, Renda Variável, Tesouro Direto, Fundos e Operações de Câmbio (`exchanges`). |

---

## 6. Portabilidade de Crédito via Open Finance — `[PC]` (`v1.0.0`)

Opera em trilho digital padronizado via APIs, independente do fluxo legado via registradoras. Abrange **Crédito Pessoal sem Consignação (`v1.0.0`)** e **Crédito Consignado Federal (`v1.0.0-beta.1`)**.

### 6.1 Atores e Obrigatoriedade
- **Papéis:** *Cliente*, **IF Proponente** (instituição receptora do contrato — atuação voluntária) e **IF Credora Original** (detentora atual da dívida).
- **Obrigatoriedade:** obrigatória como Credora Original para instituições **S1, S2** e aquelas com **mais de 5 milhões de clientes** que participam do compartilhamento de dados (estendendo-se a todo o conglomerado). Para **S3 a S5**, vigora a **reciprocidade**: se atuar como Proponente, é obrigada a atuar também como Credora Original. Chamadas de API de portabilidade são **isentas de tarifa/custo** entre participantes.

### 6.2 Endpoints Oficiais e Regras Operacionais (`[PC] v1.0.0`)

| Endpoint | Finalidade e Regra Crítica |
|---|---|
| `GET /credit-operations/{contractId}/portability-eligibility` | Verifica se o contrato está elegível (só pode existir **1 pedido ativo por contrato**). |
| `POST /portabilities` | Cria o pedido de portabilidade junto à IF Credora Original. Se já houver pedido ativo para o contrato, a Credora deve rejeitar sincronamente com **HTTP `422`** e código **`EM_ANDAMENTO`**. |
| `GET /portabilities/{portabilityId}` | Consulta evolução da máquina de estados. Recomendação oficial de polling: **a cada 2 horas, entre 8h e 18h em dias úteis** (sem restrição quando acionado diretamente pelo usuário). |
| `PATCH /portabilities/{portabilityId}/cancel` | Cancela o pedido antes da sinalização de não retenção ou da liquidação → atualiza status para **`CANCELLED`** (não usar `REJECTED`). |
| `GET /account-data` | Recupera os dados bancários da IF Credora Original (por produto/localidade) para liquidação via **TED** quando o status atinge **`ACCEPTED_SETTLEMENT_IN_PROGRESS`** (após janela de 3 dias sem aceite de contraproposta/retenção formal assinada). |
| `POST /portabilities/{portabilityId}/payment` | A IF Proponente notifica a liquidação do saldo devedor à IF Credora Original (SLA regulatório de até **2 dias úteis**; falta de liquidação permite cancelamento por decurso de prazo). |

---

## 7. Monitoramento, Jornada UX e Especificação de Painéis

### 7.1 Régua Oficial de Monitoramento (0 a 10) e Escopo
A Diretoria de Monitoramento avalia os participantes segundo a Política de Monitoramento e Gestão de Consequências (IN BCB nº 706/2026 — Manual v3.0):
- **Nota >= 7,0:** Aprovação regulatória.
- **Nota < 7,0:** Reprovação nas exigências regulatórias de desempenho.
- **Nota < 5,0:** **Descumprimento crítico**.
- **Três dimensões avaliadas:** (1) **Resiliência de APIs** (disponibilidade, latência e integridade de reportes), (2) **Governança de APIs** (SLAs de tickets no Service Desk e prazos de cadastro/retirada no Diretório) e (3) **Monitoramento por Produtos** (notas granulares por instituição para Dados, Pagamentos, JSR, etc.). Os indicadores públicos ficam abertos em [`dashboard.openfinancebrasil.org.br`](https://dashboard.openfinancebrasil.org.br/) (volume/sucesso de chamadas, consentimentos ativos/únicos, conversão de jornadas e ranking).

### 7.2 Ciclo de Monitoramento da Jornada do Cliente (UX)
Executado em ambiente **produtivo** em ciclos de **60 dias** (6 etapas):
1. *Definição de escopo* (jornadas PF/PJ, alçada simples/múltipla, App/Web, iOS/Android, versão do Guia de UX);
2. *Planejamento e Checklist* (Conforme vs. Não Conforme por requisito do Guia de UX);
3. *Notificação prévia às Marcas* via ticket informativo no Service Desk (encerramento em 5 dias úteis);
4. *Captura em produção* com gravação integral em vídeo ponta a ponta;
5. *Consolidação de relatórios e dossiês de evidências*;
6. *Abertura de Tickets de Não Conformidade* no Service Desk com **SLA obrigatório de 10 dias úteis (IN BCB nº 588)** para correção e anexação de evidências antes do escalonamento para Gestão de Consequências.

### 7.3 Padrão Oficial de Especificação de Painéis Analíticos (OFB)
Na construção de dashboards de telemetria, conversão e SLA do Open Finance (ex.: Apache Superset, Metabase, Power BI), o modelo oficial do OFB exige documentar: **(1)** Metadados e propósito de negócio/frequência de atualização; **(2)** Fontes de dados, owners e credenciais; **(3)** Modelo relacional, colunas e filtros; **(4)** Fórmulas explícitas das métricas calculadas (ex.: taxa de conversão de consentimento, disponibilidade efetiva `100% - downtime/86400`, sucesso HTTP `2XX`); e **(5)** Critérios de homologação e governança de acesso.
