# Catálogo Oficial de Intermediadores, Adquirentes, Gateways, Carteiras & Infoprodutos

> *by Charles Corrêa — Ecossistema Skills AI* • **Referência Consolidada de Provedores (`pagamentos-br-pro`)**

---

## 1. Fundamentos de Intermediadores
- VitaminaWeb — O que é um sistema intermediador de pagamentos: https://vitaminaweb.digital/blog/o-que-e-um-sistema-intermediador-de-pagamentos
- Blog Cielo — Intermediadores de pagamento: https://blog.cielo.com.br/dicas-e-historias-de-sucesso/intermediadores-de-pagamento/

---

## 2. PSPs, Gateways & Intermediadores Nacionais (14)

| Provedor | Autenticação / Credenciais | Recursos-Chave | Documentação Oficial |
|---|---|---|---|
| **Mercado Pago** | OAuth 2.0 / `Access Token` + `Public Key` + `x-signature` HMAC | Checkout Pro, Checkout Transparente, Pix, Boleto, Assinaturas, Marketplace Split | https://www.mercadopago.com.br/developers/pt/reference |
| **PagBank (PagSeguro)** | `Bearer Token` + chave pública p/ criptografia de cartão | Checkout, API Pedidos/Pagamentos, Pix, Boleto, Split, POS/Moderninha | https://developer.pagbank.com.br/docs/o-pagbank |
| **Pagar.me (StoneCo v5)** | HTTP Basic (`sk_...:`) + `pk_...` frontend | API v5 (Orders/Charges), Checkout Transparente, Antifraude, **Recipients & Split**, Bolepix | https://docs.pagar.me/ · https://docs.pagar.me/page/guias-pagarme · https://docs.pagar.me/reference/introdu%C3%A7%C3%A3o-1 · https://docs.pagar.me/docs/overview-principal |
| **Asaas** | Header `access_token` + `asaas-access-token` webhook | Cobrança completa (Pix/Boleto/Cartão), Faturas, Régua WhatsApp/SMS, **Subcontas WhiteLabel**, Split | https://docs.asaas.com/ · https://www.asaas.com/api-de-pagamento · https://docs.asaas.com/docs/chaves-de-api · https://docs.asaas.com/docs/visao-geral |
| **Iugu** | HTTP Basic (`api_token:`) + conta/subconta ID | Faturas, Assinaturas, Subcontas WhiteLabel, Split, Pix e Boletos | https://www.iugu.com/welcome-api · https://www.iugu.com/api · https://dev.iugu.com/docs/introdu%C3%A7%C3%A3o · https://www.iugu.com/blog/api-em-portugues |
| **Vindi** | HTTP Basic (`API_KEY:`) + Gateway | Motor especialista em **Pagamentos Recorrentes / Assinaturas**, Faturas e retentativas | https://vindi.com.br/servicos-financeiros/api-de-pagamento/ · https://vindi.github.io/api-docs/dist/ |
| **Efí Pay (antiga Gerencianet)** | **OAuth 2.0 + Certificado mTLS** (`.p12`/`.pem`) | API Pix nativa, Bolepix, Carnês, Assinaturas, Split e Open Finance | https://dev.efipay.com.br/ · https://dev.efipay.com.br/docs/api-pix/credenciais/ · https://sejaefi.com.br/blog/category/tech/apis-e-integracoes · https://sejaefi.com.br/blog/category/tech/apis-e-integracoes/page/2 · https://github.com/efipay |
| **Safe2Pay** | Header `X-API-KEY` + Secret Key | Cartão, Boleto, Pix, Criptomoeda, **Subcontas WhiteLabel**, Split e Status page | https://developers.safe2pay.com.br/ · https://developers.safe2pay.com.br/docs/comece-aqui · https://developers.safe2pay.com.br/recipes · https://developers.safe2pay.com.br/reference/arquitetura-da-api#/ · https://developers.safe2pay.com.br/changelog · https://status.safe2pay.dev/ |
| **Cobre Fácil** | API Key / Secret (Bearer Token) | Cobranças avulsas/recorrentes, Pix, Boleto, Cartão e notificações | https://developers.cobrefacil.com.br/ |
| **InfinitePay** | Credenciais de Parceiro / App | **Checkout Integrado**, Links de Pagamento e **InfiniteTap** (Tap-to-Pay NFC no celular) | https://www.infinitepay.io/desenvolvedores · https://www.infinitepay.io/desenvolvedores#infinite-tap · https://www.infinitepay.io/desenvolvedores#integracao-checkout · https://www.infinitepay.io/checkout-tap · https://www.infinitepay.io/checkout · https://www.infinitepay.io/blog/integracao-infinitepay · https://ajuda.infinitepay.io/pt-BR/articles/10766888-como-usar-o-checkout-integrado-da-infinitepay |
| **Barte** | API Key / Bearer Token | Infraestrutura B2B, Checkout, Pix, Boleto, Parcelamento e SDKs | https://docs.barte.com/ · https://docs.barte.com/api-reference · https://docs.barte.com/sdks · https://www.barte.com/blog-posts/api-de-pagamentos-como-integrar-pagamentos-online-em-seu-negocio |
| **PagBrasil** | Credenciais de Loja / API Token | Gateway e-commerce, **Pix Automático**, Boleto Flash, PagStream (recorrência) e checkout local | https://www.pagbrasil.com/pt-br/integracao/ · https://www.pagbrasil.com/pt-br/integracao/api/ · https://www.pagbrasil.com/pt-br/blog/pix/api-pix-automatico-da-pagbrasil-guia-de-integracao-para-desenvolvedores/ · https://www.pagbrasil.com/pt-br/blog/pagamento-online/integracao-de-pagamentos-solucoes-para-o-seu-e-commerce/ · https://www.pagbrasil.com/pt-br/servicos/gateway/ |
| **Banco Inter Empresas** | **OAuth 2.0 + mTLS** | API Banking, Pix, Pix Automático, Cobrança Boleto v3 (Bolepix) e Webhooks | https://inter.co/empresas/api-banking/ · https://developers.inter.co/docs/introducao/sobre-este-portal |
| **Yampi** | `User-Token` + `User-Secret-Key` (Header) | Checkout Transparente e-commerce, Carrinho, Pedidos e **Cálculo de Frete por API** | https://docs.yampi.com.br/introduction · https://docs.yampi.com.br/api-reference/api-collection · https://help.yampi.com.br/pt-BR/articles/6067727-como-configurar-o-frete-por-api |

---

## 3. Adquirentes, Bandeiras & Subadquirência Direta (8)

| Provedor | Autenticação / Observações | Documentação Oficial |
|---|---|---|
| **Cielo** | `MerchantId` + `MerchantKey` (E-Commerce 3.0 / Braspag Gateway) ou OAuth 2.0 (Link/Split) | https://www.cielo.com.br/api/ · https://docs.cielo.com.br/ · https://docs.cielo.com.br/ecommerce-cielo · https://docs.cielo.com.br/ecommerce-cielo/reference/sobre-a-api · https://docs.cielo.com.br/ecommerce-cielo/page/sandbox-api-ecommerce · https://docs.cielo.com.br/gateway · https://docs.cielo.com.br/gateway/reference/sobre-a-api · https://docs.cielo.com.br/gateway/page/sandbox-gateway · https://docs.cielo.com.br/link · https://docs.cielo.com.br/link/reference/gerar-credenciais · https://docs.cielo.com.br/split · https://docs.cielo.com.br/split/reference · https://docs.cielo.com.br/conectores · https://www.cielo.com.br/inteligencia-de-dados/ |
| **Rede (e-Rede)** | `PV` (Ponto de Venda) + `Token` (HTTP Basic) | https://developer.userede.com.br/e-rede · https://developer.userede.com.br/ponto-partida · https://developer.userede.com.br/e-rede#sobre-glossario |
| **Getnet** | OAuth 2.0 (`client_id` + `client_secret`) · Pagamentos, Hardware/POS e Assinaturas | https://docs.globalgetnet.com/pt · https://getstore.getnet.com.br/docs/index.html · https://getstore.getnet.com.br/docs/integracao-pagamento/visao-geral/ · https://getstore.getnet.com.br/docs/integracao-hardware/visao-geral/ · https://getstore.getnet.com.br/docs/portal-desenvolvedor/plano-assinatura/ |
| **Stone Online** | ⚠️ **Aviso de Migração:** para novas integrações e-commerce/online, a Stone consolidou no **Pagar.me API v5** (`stone-payments/docsy` está `ARCHIVED`) | https://online.stone.com.br/reference/overview-da-api · https://online.stone.com.br/reference/aviso · https://github.com/stone-co/stone-api-docs · https://github.com/stone-payments/docsy *(arquivado)* |
| **Elo (Bandeira)** | APIs para Facilitadores, Tokenização de Bandeira e Credenciamento | https://dev.elo.com.br/portal-dev/apis · https://dev.elo.com.br/portal-dev/apis?business=facilitadores |
| **American Express** | Portal de Desenvolvedores Amex (APIs globais de aceitação e benefícios) | https://developer.americanexpress.com/ |
| **SumUp** | OAuth 2.0 + API Online Payments / APMs (Pix/Boleto) / Leitores POS | https://developer.sumup.com/ · https://developer.sumup.com/api/ · https://developer.sumup.com/online-payments/apm/integration-guide/ |
| **Authorize.Net** | `API Login ID` + `Transaction Key` (Gateway internacional / parceiros) | https://developer.authorize.net/api/reference/index.html · https://support.authorize.net/knowledgebase/Knowledgearticle/?code=000001462 · https://www.authorize.net/sign-up/become-a-partner/technology-partner.html |

---

## 4. Carteiras Digitais & Wallets (5)

| Provedor | Recursos-Chave | Documentação Oficial |
|---|---|---|
| **Google Pay (Web)** | SDK Web, `PAYMENT_GATEWAY` com processadores participantes no Brasil, checklist de produção | https://developers.google.com/pay/api/web/overview?hl=pt-br · https://developers.google.com/pay/api?hl=pt-br#participating-processors · https://developers.google.com/pay/api/web/guides/test-and-deploy/integration-checklist?hl=pt-br · https://developers.google.com/pay/api/web/guides/tutorial?hl=pt-br · https://developers.google.com/pay/api/web/guides/resources/customize?hl=pt-br |
| **NuPay for Business** | Checkout NuPay direto no app Nubank + OpenAPI oficial | https://docs.nupaybusiness.com.br/checkout/docs/openapi/index.html · https://nubank.com.br/nu-enterprises/nupay |
| **PicPay Empresas** | E-commerce, Wallet Checkout, Payment Link e Pix (`x-picpay-token` / OAuth) | https://developers-business.picpay.com/wallet · https://developers-business.picpay.com/wallet/checkout/resources/api-reference · https://developers-business.picpay.com/checkout/docs/introduction · https://developers-business.picpay.com/payment-link/docs/introduction · https://developers-business.picpay.com/pix/docs/introduction · https://ajudaempresas.picpay.com/hc/pt-br/articles/34353227215259-Como-integrar-o-PicPay-E-commerce-pela-API-p%C3%BAblica |
| **PayPal** | REST APIs (Orders v2, Subscriptions, Payouts) via OAuth 2.0 | https://developer.paypal.com/api/rest · https://github.com/paypal · https://developer.paypal.com/community/blog/ |
| **Neteller (PSD2)** | APIs reguladas PSD2 / Wallet | https://developer-psd2.neteller.com/ · https://developer-psd2.neteller.com/api-reference/ |

---

## 5. Plataformas de Infoprodutos & Checkout com Webhooks (9)

| Plataforma | Credenciais & Webhooks | Documentação Oficial |
|---|---|---|
| **Hotmart** | OAuth 2.0 (`client_id`/`secret`) + `hottok` no webhook | https://developers.hotmart.com/docs/pt-BR/ · https://hotmart.com/pt-br/integracoes |
| **Kiwify** | OAuth `client_id` / `client_secret` / `account_id` + Webhook HMAC | https://docs.kiwify.com.br/api-reference/general · https://ajuda.kiwify.com.br/pt-br/article/como-funciona-a-api-da-kiwify-1iosjhu/ · https://ajuda.kiwify.com.br/pt-br/category/integracoes-1633r3w/ · https://atendimento.enotas.com.br/hc/pt-br/articles/35773471206797--Kiwify-Como-habilitar-a-integra%C3%A7%C3%A3o |
| **Eduzz** | OAuth / Bearer Token + Webhook oficial (`github.com/eduzz/webhook`) | https://developers.eduzz.com/docs/api · https://developers.eduzz.com/docs/integrations · https://github.com/eduzz/webhook |
| **Monetizze** | `X_CONSUMER_KEY` → token + Postback/Webhook | https://api.monetizze.com.br/ · https://help.monetizze.com.br/integracoes/api-monetizze · https://apidoc.monetizze.com.br/webhook/index.html · https://ajuda.themembers.com.br/pt-br/article/como-fazer-a-integracao-com-a-monetizze-zhbm87/ |
| **HeroSpark** | Integrações nativas & Webhooks | https://herospark.com/integracoes |
| **PerfectPay** | Token Bearer + Webhooks de venda/assinatura | https://app.perfectpay.com.br/docs/api · https://help.perfectpay.com.br/article/598-conhecendo-a-api |
| **Cakto** | `client_id` / `client_secret` + Webhooks personalizados | https://www.cakto.com.br/api · https://docs.cakto.com.br/introduction · https://ajuda.cakto.com.br/pt-br/articles/103-como-utilizar-a-api-da-cakto-para-integracoes-personalizadas · https://www.cakto.com.br/developers |
| **Kirvano** | Integração por Webhook de eventos | https://kirvano.com/ · https://help.kirvano.com/hc/central-de-ajuda/pt_BR/categories/integracoes · https://help.kirvano.com/hc/central-de-ajuda/articles/1765385505-configurando-integracao-via-webhook |
| **Payhip** | API Key / Product & License API + Webhooks | https://payhip.com/api-reference · https://help.payhip.com/article/347-public-api · https://github.com/api-evangelist/payhip/blob/main/README.md · https://payhip.com/sell-api |

---

## 6. Cross-Border, LATAM & Payouts Globais (5)

| Provedor | Recursos-Chave | Documentação Oficial |
|---|---|---|
| **Stripe** | PaymentIntents, Checkout, Billing, Connect (Split/Marketplace), Pix & Boleto no Brasil, `Stripe-Signature` | https://docs.stripe.com/get-started · https://docs.stripe.com/api · https://stripe.com/br/resources/more/payment-apis-101 |
| **EBANX** | Direct API (Pix, Boleto, Cartão local com câmbio cross-border para empresas globais no Brasil/LATAM) | https://docs.ebanx.com/docs/pay-in/solution/integration-methods/direct-api · https://docs.ebanx.com/api-reference · https://www.ebanx.com/pt-br/integracoes/ |
| **dLocal** | Full API Pay-in & Payout em mercados emergentes (Brasil/LATAM/África/Ásia) | https://docs.dlocal.com/docs/full-api · https://docs.dlocal.com/reference/api · https://www.dlocal.com/pt/ |
| **Wise Business** | API de Câmbio, Contas Multi-moeda, Cotações e Transferências internacionais | https://wise.com/pt/business/api · https://wise.com/pt/help/articles/2958106/o-que-e-a-api-da-wise · https://wise.com/pt/help/articles/2958107/comecando-a-usar-a-api |
| **Payoneer** | Mass Payouts, Checkout API e Integração para Marketplaces | https://www.payoneer.com/developers-docs/ · https://developer.payoneer.com/docs/mass-payouts-and-services.html · https://www.payoneer.com/resources/business/payoneer-integration-api-marketplace-solutions/ · https://www.payoneer.com/integrations/ · https://www.payoneer.com/resources/payment-gateway/ · https://github.com/payoneer/chargeaccount-integration-example · https://apis.io/apis/payoneer/payoneer-checkout-api/ |
