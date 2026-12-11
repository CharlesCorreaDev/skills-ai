# Legislação Brasileira: Consumidor (CDC), Garantias, E-commerce, Pagamentos e Câmbio/Importados

> **Fonte Aberta de Legislação:** Para consulta integral, atualizada e estruturada em Markdown das leis federais, códigos e decretos citados neste guia, utilize o repositório colaborativo [`ctresb/leis`](https://github.com/ctresb/leis) (além dos portais oficiais [Planalto](https://www.planalto.gov.br/ccivil_03/leis/) e [Banco Central do Brasil](https://www.bcb.gov.br/)).

Este documento fornece o **embasamento jurídico-operacional** para desenvolvedores, arquitetos e operadores de meios de pagamento no Brasil, conectando regras de código (checkout, estorno, split, câmbio e logs) às obrigações legais vigentes.

---

## 1. Código de Defesa do Consumidor — CDC (Lei nº 8.078/1990)

| Tema | Base Legal | Regra Prática para Sistemas de Pagamento & E-commerce |
|---|---|---|
| **Direito de Arrependimento** | **Art. 49** | Compras feitas fora do estabelecimento comercial (internet, app, telefone) podem ser canceladas em até **7 dias corridos** a partir do recebimento do produto ou assinatura do serviço, **sem justificativa**. |
| **Devolução Integral** | **Art. 49, Parágrafo Único** | Os valores pagos (produto + **frete** + taxas acessórias) devem ser devolvidos **de imediato** e integralmente. Em gateways, dispare `refund` total sem reter taxa de intermediação do consumidor. |
| **Garantia Legal** | **Art. 26** | **30 dias** para bens/serviços não duráveis; **90 dias** para bens/serviços duráveis. É obrigatória por lei, independe de termo escrito e não pode ser reduzida por contrato. |
| **Vício Oculto** | **Art. 26, § 3º** | Para defeitos não aparentes de imediato, o prazo de 30 ou 90 dias começa a contar **da data em que o vício ficar evidenciado**. |
| **Garantia Contratual** | **Art. 50** | Complementar à garantia legal (ex.: "1 ano de fábrica"). Deve ser formalizada em termo escrito/digital claro. |
| **Prazo para Sanar Vício** | **Art. 18 e Art. 20** | O fornecedor tem até **30 dias** para sanar o vício. Se não resolver, o consumidor escolhe: substituição, **restituição imediata da quantia paga** ou abatimento proporcional. |
| **Transparência de Preço e Juros** | **Art. 6º, III e Art. 52** | Exibir claramente preço à vista, total a prazo, número de parcelas, taxa de juros mensal/anual e eventuais acréscimos antes da confirmação do pagamento. |

---

## 2. Lei do E-commerce (Decreto nº 7.962/2013)

Regulamenta a Lei nº 8.078/1990 (CDC) para contratações no comércio eletrônico:

1. **Identificação Clara do Fornecedor (Art. 2º):** razão social/nome empresarial, CNPJ ou CPF, endereço físico e endereço eletrônico (e-mail/suporte) visíveis no site/app.
2. **Transparência Pré-Contratual (Art. 2º e 3º):** discriminar despesas adicionais (frete, seguro, IOF, taxas) e restrições da oferta antes do botão de pagamento.
3. **Sumário e Confirmação (Art. 4º):** apresentar resumo do contrato antes da finalização, confirmar imediatamente o recebimento do pedido e responder ao atendimento eletrônico em até **5 dias**.
4. **Canal de Arrependimento na Mesma Ferramenta (Art. 5º):** o consumidor deve conseguir solicitar o cancelamento/arrependimento pela **mesma ferramenta usada na compra** (ex.: botão de cancelar pedido no painel), com comunicação imediata à administradora do cartão ou instituição financeira para estorno ou bloqueio do lançamento na fatura.

---

## 3. Arranjos de Pagamento, Pix (MED) e LGPD

| Norma | Escopo | Impacto Técnico Direto |
|---|---|---|
| **Lei nº 12.865/2013** (Art. 6º–15) | Arranjos e Instituições de Pagamento | Submete PSPs, subadquirentes e carteiras digitais à regulação do BACEN/CMN, exigindo segregação patrimonial e gestão de risco. |
| **Resolução BCB nº 1/2020** (e atualizações) | Regulamento do Pix e **MED** | Define o **Mecanismo Especial de Devolução (MED)** para fraudes e falhas operacionais no Pix. Em webhooks, trate eventos de bloqueio cautelar e devolução (`devolucao`) de forma idempotente. |
| **Lei nº 13.709/2018 (LGPD)** | Proteção de Dados Pessoais | Dados de pagamento e antifraude exigem minimização, base legal (execução de contrato / prevenção à fraude — Art. 7º e 11) e **mascaramento de PII** (CPF, cartão, chave Pix) em logs e bancos de dados. |

---

## 4. Cotação de Moedas, Câmbio e Compra/Venda de Importados (*Cross-Border*)

Para e-commerces internacionais, marketplaces *cross-border* e gateways globais (Stripe, EBANX, dLocal, PayPal, Wise, Payoneer):

### 4.1. Marco Legal do Câmbio (Lei nº 14.286/2021)
- Consolidou e modernizou as regras do mercado de câmbio e capitais internacionais no Brasil (vigência a partir de dez/2022).
- **Porte de Espécie em Viagens:** limite de **US$ 10.000,00** (ou equivalente em outra moeda) para entrada/saída sem necessidade de declaração nos moldes antigos.
- **Operações Digitais e Cross-Border:** permite maior flexibilidade para remessas internacionais e liquidação por instituições autorizadas pelo BACEN, facilitando checkouts em moeda local (BRL) com liquidação no exterior.

### 4.2. PTAX, Câmbio Comercial/Turismo, Spread e IOF
- **PTAX (BACEN):** taxa de referência calculada diariamente pelo Banco Central com base na média das cotações do mercado interbancário. Serve como **referência**, não sendo taxa obrigatória de balcão.
- **Cotação Aplicada & Spread:** emissores de cartão e intermediadores aplicam **spread cambial** sobre a PTAX ou sobre a cotação comercial no momento da autorização/liquidação. **Boa prática (CDC + Decreto 7.962):** informar ao consumidor a cotação estimada/travada e o valor final em **BRL** antes da conclusão da compra.
- **IOF (Decreto nº 6.306/2007):** incide sobre operações de câmbio e compras internacionais. Exiba o IOF de forma discriminada no resumo do checkout.

### 4.3. Importados e Programa Remessa Conforme
- **Tributação Transparente:** compras internacionais destinadas ao Brasil devem discriminar **Imposto de Importação (II)** e **ICMS** estadual no checkout quando operadas dentro do programa Remessa Conforme, evitando cobranças surpresa na entrega.
- **Aplicação do CDC:** plataformas e vendedores estrangeiros que ofertam produtos diretamente ao mercado brasileiro (site em português, preço em BRL, entrega no Brasil) sujeitam-se ao **CDC** e ao **Decreto nº 7.962/2013** (inclusive direito de arrependimento de 7 dias e garantia legal).

---

## 5. Pagamentos, Compra e Venda com Bitcoin e Criptomoedas (Ativos Virtuais)

O uso de **Bitcoin (BTC)**, **stablecoins** (USDC, USDT) e outros criptoativos como meio de pagamento no comércio eletrônico brasileiro é lícito por acordo entre as partes, mas sujeita-se a um arcabouço regulatório e fiscal específico:

| Norma | Escopo | Regras e Impacto Técnico |
|---|---|---|
| **Lei nº 14.478/2022** (Marco Legal dos Criptoativos) | Diretrizes gerais de ativos virtuais | Reconhece o ativo virtual como representação digital de valor utilizável para **realização de pagamentos** ou investimento. Exige autorização prévia para Prestadoras de Serviços de Ativos Virtuais (PSAVs), impõe controles de PLD/FT e tipifica a fraude com ativos virtuais no Código Penal. |
| **Decreto nº 11.563/2023** | Competência regulatória | Designa o **Banco Central do Brasil (BACEN)** para regular, autorizar e supervisionar as PSAVs (exchanges e intermediadores), preservando a CVM (valores mobiliários) e a RFB (tributação). |
| **IN RFB nº 1.888/2019** | Obrigações fiscais e reporte | Obriga exchanges domiciliadas no Brasil — e contribuintes que operam via exchanges estrangeiras ou P2P acima do limite legal — a reportar mensalmente as operações à Receita Federal. |
| **CDC (Lei nº 8.078/1990)** | Direitos do consumidor | Aplica-se integralmente a compras pagas com cripto (garantia legal de 30/90 dias e arrependimento de 7 dias). |

### Boas Práticas de Implementação em Checkout Cripto
1. **Quote Lock (Trava de Cotação):** trave a taxa de conversão (ex.: BTC/BRL ou USDC/BRL) por uma janela curta (10 a 15 minutos) e exiba o valor exato em cripto + taxa de rede antes da confirmação.
2. **Liquidação & Webhooks:** utilize PSAVs/gateways autorizados (ou nós Lightning/on-chain com confirmações mínimas configuradas) e processe o retorno de pagamento via webhook idempotente.
3. **Política de Reembolso (CDC Art. 49):** deixe explícito no sumário do pedido se o estorno por arrependimento ou cancelamento será feito em **BRL** (valor integral pago na compra) ou na **mesma criptomoeda**, garantindo que o consumidor não sofra prejuízo na devolução.

---

## 6. Checklist de Implementação (Checkout, Webhooks & Split)

- [ ] **Checkout Transparente:** exibir CNPJ/CPF, razão social, endereço, preço à vista, total parcelado com juros, frete, IOF/tributos (se importado) e cotação aplicada antes do pagamento.
- [ ] **Botão de Arrependimento (7 dias):** permitir solicitação de cancelamento no próprio app/site, disparando `refund` total (produto + frete) via API do gateway.
- [ ] **Split de Pagamento & Estorno:** modelar estornos proporcionais ou retenção de saldo em subcontas (`split`) para cobrir `refund` (CDC Art. 49) e `chargeback`/MED sem deixar saldo negativo descoberto.
- [ ] **Logs & LGPD:** nunca gravar PAN/CVV, token completo ou PII sem mascaramento em logs de webhook.
