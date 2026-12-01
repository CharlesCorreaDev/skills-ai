# Intermediadores, Credenciais de Integração, Checkout Transparente & WhiteLabel

> *by Charles Corrêa — Ecossistema Skills AI* • **Guia Arquitetural de Meios de Pagamento (`pagamentos-br-pro`)**

---

## 1. Taxonomia do Ecossistema de Pagamentos

| Categoria | Papel na Cadeia | Exemplos |
|---|---|---|
| **Adquirente** | Liquidação direta com bandeiras (Visa, Master, Elo, Amex), captura física/e-commerce | **Cielo**, **Rede**, **Getnet**, **Stone** |
| **Intermediador / Subadquirente / PSP** | Abstrai adquirentes + Pix + Boleto, gestão de risco, Split e subcontas WhiteLabel | **Mercado Pago**, **PagBank**, **Pagar.me**, **Asaas**, **Iugu**, **Safe2Pay**, **Efí Pay**, **InfinitePay**, **Barte**, **PagBrasil**, **Vindi**, **Cobre Fácil** |
| **Gateway Técnico** | Roteamento puro multi-adquirente (exige afiliação/EC próprio na adquirente) | **Braspag / Cielo Gateway**, **Authorize.Net** |
| **Carteira Digital (Wallet)** | Pagamento com credenciais/cartões salvos ou app nativo | **Google Pay**, **NuPay**, **PicPay**, **PayPal**, **Neteller** |
| **Plataforma de Infoprodutos** | Checkout otimizado + afiliados + área de membros + webhooks de entrega | **Hotmart**, **Kiwify**, **Eduzz**, **Monetizze**, **Cakto**, **Kirvano**, **PerfectPay**, **HeroSpark**, **Payhip** |
| **Cross-Border / LATAM / Câmbio** | Processamento internacional, câmbio, payout global e métodos locais | **Stripe**, **EBANX**, **dLocal**, **Wise Business**, **Payoneer** |

---

## 2. Como Obter e Gerenciar Credenciais de Integração

### 2.1 Onde Conseguir Chaves e Tokens
Em todos os intermediadores e adquirentes, o fluxo padrão no portal/dashboard da conta PJ é:
1. Acessar **Configurações / Integrações / Desenvolvedores / Chaves de API**.
2. Habilitar acesso à API (alguns PSPs como **Asaas**, **Efí Pay**, **Inter** e **PagBank** exigem aprovação cadastral/KYC prévia e envio de certificado ou liberação de IP para produção).
3. Separar rigorosamente dois tipos de credencial:
   - **Chave Pública (`Public Key` / `pk_live_...` / `Encryption Key`):** pode ir no frontend (browser/app) **exclusivamente** para tokenizar dados do cartão ou inicializar SDK de checkout.
   - **Chave Secreta (`Secret Key` / `Access Token` / `sk_live_...` / `MerchantKey`):** **exclusiva do backend** (variável de ambiente/cofragem). Nunca expor em JS, repositório Git ou app mobile.

### 2.2 Padrões Comuns de Autenticação

| Padrão | Como Funciona | Provedores Típicos |
|---|---|---|
| **API Key em Header** | Header customizado (`access_token`, `x-api-key`, `Authorization: Bearer`) | Asaas, Safe2Pay, Cobre Fácil, PicPay, Kiwify |
| **Basic Auth (`sk:`)** | Secret Key como usuário HTTP Basic e senha vazia | Pagar.me v5, Stripe, Iugu |
| **MerchantId + MerchantKey** | Par fixo enviado nos headers `MerchantId` e `MerchantKey` | Cielo E-Commerce 3.0 / Braspag |
| **OAuth 2.0 `client_credentials`** | Troca `client_id` + `client_secret` por `access_token` temporário | Mercado Pago, PayPal, Hotmart, Getnet, Rede |
| **mTLS + OAuth 2.0** | TLS mútuo com certificado `.pem`/`.p12` além do token OAuth | **Efí Pay** (API Pix/Cobranças), **Banco Inter**, **BACEN Pix** |

### 2.3 Sandbox vs. Produção
- Sempre mantenha pares distintos de URL base, chaves (`sandbox` vs `prod`) e segredos de webhook.
- Em **Sandbox**, utilize os cartões de teste e simuladores de pagamento/estorno do próprio provedor; nunca teste com cartões reais ou valores reais em homologação.
- Implemente **rotação de chaves** via suporte a duas chaves ativas ou troca rápida por variáveis de ambiente sem downtime.

---

## 3. Modelos de Checkout e Fluxos de Cobrança

### 3.1 Checkout Hospedado & Link de Pagamento
- **Como funciona:** o sistema cria uma sessão/preferência de pagamento via API e redireciona o cliente (ou envia um link por WhatsApp/e-mail) para uma página segura mantida pelo provedor.
- **Vantagem:** escopo mínimo de **PCI-DSS** e implementação em poucas horas (Mercado Pago Checkout Pro, InfinitePay Checkout, Cielo Link, PicPay Payment Link, Stripe Checkout).

### 3.2 Checkout Transparente (PCI-DSS SAQ-A — Regra Obrigatória!)
O cliente finaliza a compra dentro do seu próprio site/app sem perceber redirecionamento:
```text
[Browser / App] ──(PAN, CVV, Validade direto via SDK JS do PSP)──▶ [Cofre do Provedor]
      │                                                                      │
      ◀───────────────── retorna `card_token` (uso único) ─────────────────┘
      │
      └──(POST /pagar com `card_token` + pedido)──▶ [Seu Backend] ──(Secret Key)──▶ [API do Provedor]
```
- **Regra inegociável:** o número completo do cartão (PAN) e o CVV **nunca podem trafegar ou tocar o seu servidor backend**; caso contrário, sua empresa cai em auditoria completa **PCI-DSS SAQ-D**. Use sempre a **tokenização client-side** (SDK JS do PSP).

### 3.3 WhiteLabel, Subcontas & Marketplaces
Permite que sua plataforma (ERP/SaaS/Marketplace) embarque cobranças sem expor a marca do intermediador ao cliente final:
- **Subcontas via API (KYC/KYB):** criação programática de contas filhas (Asaas Subcontas, Iugu Subcontas, Safe2Pay Subcontas, Pagar.me Recipients, Stripe Connect Express/Custom), exigindo validação cadastral (CNPJ/CPF, sócios, documentos e conta bancária de repasse).
- **Credenciamento OAuth (Marketplace):** lojistas conectam contas próprias autorizando sua plataforma via OAuth (Mercado Pago OAuth, Stripe Connect Standard).

### 3.4 Carrinho de Compras, Frete por API, Faturas & Recorrência
- **Carrinho & Pedidos (`Order`/`Cart`):** agregue `items[]` (SKU, quantidade, valor unitário em centavos), desconto, frete calculado via API logística/gateway (ex.: **Yampi** + APIs de frete) e pagamento único cobrindo o carrinho inteiro.
- **Envio de Faturas (Invoicing) & Régua de Cobrança:** emissão de faturas com múltiplos meios liberados (Pix + Boleto + Cartão), envio automático via e-mail/SMS/WhatsApp e lembretes antes/após o vencimento (Asaas, Iugu, Vindi, Safe2Pay, Stripe Invoicing).
- **Recorrência & Assinaturas:** cobrança periódica por cartão tokenizado (com atualizador de bandeira *Account Updater*), boleto ou **Pix Automático** (Vindi, Pagar.me, Asaas, Iugu, Getnet Assinaturas, Stripe Billing, PagBrasil).

### 3.5 Omnichannel, Tap-to-Pay & Carteiras Digitais
- **Tap-to-Pay / POS:** **InfiniteTap** (NFC no smartphone via SDK/app InfinitePay), **Getnet Hardware/POS**, **SumUp** e **PagBank**.
- **Google Pay Web API:** configure `tokenizationSpecification` no modo `PAYMENT_GATEWAY` apontando para o adquirente/PSP participante no Brasil (Cielo, Rede, Getnet, Pagar.me, Mercado Pago, Stripe, Adyen, etc.) e valide todos os itens do *Integration Checklist* oficial antes de solicitar aprovação de produção.
- **NuPay & PicPay:** fluxo *app-to-app* / QR Code com aprovação rápida direto no aplicativo bancário do pagador.
