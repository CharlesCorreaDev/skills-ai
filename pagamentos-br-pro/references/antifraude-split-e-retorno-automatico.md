# Antifraude, 3DS 2.0, Split de Pagamento & Retorno Automático (Webhooks)

> *by Charles Corrêa — Ecossistema Skills AI* • **Operação Segura e Conciliação de Gateways (`pagamentos-br-pro`)**

---

## 1. Antifraude, 3DS 2.0 e Gestão de Chargeback

### 1.1 Análise Síncrona vs. Assíncrona (Fluxo de 2 Etapas)
Para compras com cartão de crédito de risco médio/alto, evite captura cega imediata:
1. **Pré-Autorização (`capture = false`):** reserva o limite no cartão do comprador sem efetivar a liquidação.
2. **Análise Antifraude (Síncrona ou Assíncrona):** o motor (nativo do PSP ou externo como ClearSale / Konduto / Cybersource) avalia score de risco.
3. **Decisão:**
   - **Aprovado:** dispara **Captura (`capture`)** dentro do prazo da bandeira (geralmente até 5–7 dias).
   - **Reprovado / Suspeita de Fraude:** dispara **Cancelamento / Estorno de pré-autorização (`void`)** imediatamente.

### 1.2 Device Fingerprint (Session ID) & Dados Enriquecidos
- Sempre inclua o script de **Device Fingerprint** do antifraude/PSP no checkout frontend e envie o `session_id` / `device_fingerprint` junto ao payload da transação.
- Envie dados completos de faturamento, entrega, IP do cliente, CPF/CNPJ e itens do carrinho — transações sem fingerprint sofrem forte queda de aprovação ou recusa automática.

### 1.3 EMV 3-D Secure 2.0 (`3DS 2.0`)
- Autentica o portador no app do banco emissor (biometria/token) em dois fluxos:
  - ***Frictionless* (sem atrito):** risco baixo aprovado silenciosamente em segundos.
  - ***Challenge* (desafio):** banco solicita confirmação no app do cliente.
- **Benefício crítico (*Liability Shift*):** em fraudes autenticadas com 3DS 2.0 válido, a responsabilidade pelo chargeback tende a ser transferida do lojista para o banco emissor (conforme regras das bandeiras).

### 1.4 Gestão Automatizada de Chargeback
- Ao receber webhook de **Disputa / Chargeback Aberto**:
  1. Bloqueie automaticamente entrega física ou acesso digital/assinatura.
  2. Colete e envie evidências dentro do prazo curto (nota fiscal, comprovante de entrega assinado/rastreio, IP, log de login e aceite de termos).

---

## 2. Split de Pagamento (Marketplace & Comissionamento)

> **Regra de Ouro Financeira:** **NUNCA** calcule divisões de pagamento usando `float`/`double`. Converta o valor bruto para **centavos inteiros** e trabalhe com **basis points (`bps`, onde `10000 = 100,00%`)** ou valores fixos em centavos.

### 2.1 Invariante Obrigatória
```text
soma(valor_centavos_de_cada_recebedor) == valor_bruto_centavos
```
- Se um cálculo percentual (ex.: 33,33% em 3 partes sobre R$ 100,00) gerar resto de divisão (`1` ou `2` centavos), atribua a diferença ao **recebedor principal / marketplace** de forma determinística.
- Defina explicitamente em cada participante do split:
  - `arcar_taxa_processamento` (`charge_processing_fee`): quem absorve o MDR/tarifa do meio de pagamento.
  - `arcar_chargeback` (`liable`): quem sofre o débito em caso de contestação.

### 2.2 Mapa Rápido de Split nos Principais Provedores

| Provedor | Campo / Estrutura na API | Identificador do Recebedor |
|---|---|---|
| **Pagar.me v5** | `payments[].split[]` (`amount`, `type: flat\|percentage`, `options`) | `recipient_id` (`re_...`) |
| **Asaas** | `split[]` (`walletId`, `fixedValue` ou `percentualValue`) | `walletId` (UUID da subconta) |
| **Cielo Split** | `SplitPayments[]` (`SubordinateMerchantId`, `Amount`, `Fares`) | `SubordinateMerchantId` |
| **Mercado Pago** | `marketplace_fee` (comissão da plataforma via OAuth do vendedor) | `collector_id` / OAuth |
| **Iugu** | `splits[]` (`recipient_id`, `cents`, `percent`, `permit_aggregated`) | `recipient_id` (subconta) |
| **Safe2Pay** | `Splits[]` (`Identity`, `CodeReceiverType`, `Amount`, `IsPayTax`) | `Identity` / CNPJ/CPF subconta |
| **PagBank** | `splits` (`method: FIXED\|PERCENTAGE`, `receivers[]`) | `account.id` (`ACCO_...`) |
| **Stripe Connect** | `transfer_data.destination` + `application_fee_amount` (ou Transfers) | `account` (`acct_...`) |

### 2.3 Split Comercial vs. Split Tributário (Reforma Tributária 2026)
- **Split Comercial (Marketplace):** divide a receita bruta entre lojista e plataforma/parceiros.
- **Split Tributário / Split Payment (CBS & IBS):** retenção e recolhimento automático na liquidação financeira da parcela de tributos sobre consumo prevista na Reforma Tributária (suportado no **CNAB 240 v11.0** e **API Pix v2.11** via campos `tributo` / `valorLiquido`).

---

## 3. Retorno Automático (Webhooks) e Conciliação Unificada

### Pipeline Obrigatório de 5 Etapas

1. **Verificação Criptográfica em Tempo Constante:**
   - Valide assinatura **HMAC-SHA256** (`x-signature` no Mercado Pago, `Stripe-Signature` na Stripe, assinatura no header de Pagar.me/Eduzz/Hotmart) usando comparação *constant-time* (`hmac.compare_digest` / `hash_equals` / `crypto.timingSafeEqual`).
   - Alternativamente, valide token secreto de cabeçalho (`asaas-access-token`, `hottok`) ou **mTLS** (Efí Pay / Inter / Pix).
2. **Persistência Rápida & Acknowledge (`200`/`204`):**
   - Salve o evento bruto na fila/tabela em **< 3 segundos** e responda `HTTP 200 OK` imediatamente; execute geração de NF-e, envio de e-mail e baixa financeira em worker assíncrono.
3. **Idempotência Estrita:**
   - Provedores reenviam webhooks em caso de timeout ou falha de rede (*at-least-once delivery*). Utilize chave única `(provedor, event_id)` em `gateway_webhooks_processados` ([`schemas/gateway-webhooks-e-split.sql`](../schemas/gateway-webhooks-e-split.sql)) antes de aplicar qualquer efeito financeiro.
4. **Tradução Declarativa para Catálogo Canônico:**
   - Converta eventos heterogêneos (`payment.updated`, `charge.paid`, `PAYMENT_RECEIVED`, `PURCHASE_APPROVED`, `order_paid`) usando dicionário declarativo para a taxonomia única:
     - `PAGAMENTO_CONFIRMADO`, `PAGAMENTO_PENDENTE`, `PAGAMENTO_EM_ANALISE_ANTIFRAUDE`, `PAGAMENTO_RECUSADO`, `PAGAMENTO_ESTORNADO`, `CHARGEBACK_ABERTO`, `ASSINATURA_RENOVADA`, `ASSINATURA_CANCELADA`, `EVENTO_DESCONHECIDO`.
5. **Reconciliação Ativa (*Polling* de Segurança):**
   - Webhooks podem falhar ou atrasar. Mantenha um job periódico consultando `GET /orders/{id}` ou `GET /payments/{id}` para transações em `PAGAMENTO_PENDENTE` ou `PAGAMENTO_EM_ANALISE_ANTIFRAUDE` além de um limite de tempo.
