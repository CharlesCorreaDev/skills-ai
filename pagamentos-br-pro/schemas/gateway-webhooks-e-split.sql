-- =============================================================================
-- Pagamentos BR Pro - Gateways, Intermediadores, Webhooks (Idempotencia) e Split
-- Compativel com MySQL 8.0+ (adaptavel para PostgreSQL 16+)
-- Autor: Charles Correa (pagamentos-br-pro v0.2.0-beta)
-- =============================================================================

CREATE TABLE gateway_eventos_mapa (
    id INT AUTO_INCREMENT PRIMARY KEY,
    provedor VARCHAR(30) NOT NULL,               -- 'mercadopago', 'pagarme', 'asaas', 'stripe', 'hotmart', 'kiwify', 'cielo', 'pagbank'
    evento_provedor VARCHAR(80) NOT NULL,        -- Ex.: 'charge.paid', 'PAYMENT_RECEIVED', 'PURCHASE_APPROVED'
    evento_canonico VARCHAR(40) NOT NULL,        -- Ex.: 'PAGAMENTO_CONFIRMADO', 'CHARGEBACK_ABERTO', 'EVENTO_DESCONHECIDO'
    impacto_status_pedido VARCHAR(30) NULL,      -- 'PAGO', 'PENDENTE', 'EM_ANALISE', 'RECUSADO', 'ESTORNADO', 'CONTESTADO', NULL
    gera_movimento_financeiro TINYINT(1) NOT NULL DEFAULT 0,
    descricao_oficial VARCHAR(150) NOT NULL,
    atualizado_em TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    UNIQUE KEY uk_gateway_evento (provedor, evento_provedoVamos adicionar a skill conhecimento de integração, remessa e retorno automático de intermediadores de pagamento do brasil, como conseguir os dados de integração (chave, token e entre outros), criar checkout, checkout transparente, WhiteLabel, carrinho de compras, envio de faturas, antifraude, envio de cobranças e entre outros meios para pagamento, Split de pagamento, 


https://vitaminaweb.digital/blog/o-que-e-um-sistema-intermediador-de-pagamentos
https://blog.cielo.com.br/dicas-e-historias-de-sucesso/intermediadores-de-pagamento/


Segue abaixo documentações oficiais

https://www.mercadopago.com.br/developers/pt/reference

https://developer.pagbank.com.br/docs/o-pagbank

https://vindi.com.br/servicos-financeiros/api-de-pagamento/
https://vindi.github.io/api-docs/dist/

https://docs.pagar.me/page/guias-pagarme
https://docs.pagar.me/
https://docs.pagar.me/reference/introdu%C3%A7%C3%A3o-1
https://docs.pagar.me/docs/overview-principal

https://docs.asaas.com/
https://www.asaas.com/api-de-pagamento
https://docs.asaas.com/docs/chaves-de-ap
https://docs.asaas.com/docs/visao-geral

https://www.iugu.com/welcome-api
https://www.iugu.com/api
https://dev.iugu.com/docs/introdu%C3%A7%C3%A3o
https://www.iugu.com/blog/api-em-portugues

https://docs.stripe.com/get-started
https://stripe.com/br/resources/more/payment-apis-10
https://docs.stripe.com/api


https://www.infinitepay.io/desenvolvedore
https://www.infinitepay.io/desenvolvedores#infinite-tap
https://www.infinitepay.io/desenvolvedores#integracao-checkout
https://www.infinitepay.io/checkout-tap
https://www.infinitepay.io/checkout
https://www.infinitepay.io/blog/integracao-infinitepay
https://ajuda.infinitepay.io/pt-BR/articles/10766888-como-usar-o-checkout-integrado-da-infinitepay

https://developer.paypal.com/api/rest
https://github.com/paypal
https://developer.paypal.com/community/blog/


https://dev.efipay.com.br/
https://sejaefi.com.br/blog/category/tech/apis-e-integracoes
https://sejaefi.com.br/blog/category/tech/apis-e-integracoes/page/2
http://dev.efipay.com.br/docs/api-pix/credenciais/
https://github.com/efipay


https://www.pagbrasil.com/pt-br/integracao/
https://www.pagbrasil.com/pt-br/integracao/api/
https://www.pagbrasil.com/pt-br/blog/pix/api-pix-automatico-da-pagbrasil-guia-de-integracao-para-desenvolvedores/
https://www.pagbrasil.com/pt-br/blog/pagamento-online/integracao-de-pagamentos-solucoes-para-o-seu-e-commerce/
https://www.pagbrasil.com/pt-br/servicos/gateway/


https://developers.safe2pay.com.br/
https://developers.safe2pay.com.br/docs/comece-aqui
https://developers.safe2pay.com.br/recipes
https://developers.safe2pay.com.br/reference/arquitetura-da-api#/
https://developers.safe2pay.com.br/changelog
https://status.safe2pay.dev/


https://developers.cobrefacil.com.br/


https://developers.google.com/pay/api/web/overview?hl=pt-br
https://developers.google.com/pay/api?hl=pt-br#participating-processors
https://developers.google.com/pay/api/web/guides/test-and-deploy/integration-checklist?hl=pt-br
https://developers.google.com/pay/api/web/guides/tutorial?hl=pt-br
https://developers.google.com/pay/api/web/guides/resources/customize?hl=pt-br

https://docs.nupaybusiness.com.br/checkout/docs/openapi/index.html
https://nubank.com.br/nu-enterprises/nupay

https://inter.co/empresas/api-banking/
https://developers.inter.co/docs/introducao/sobre-este-portal

https://online.stone.com.br/reference/overview-da-api
https://online.stone.com.br/reference/aviso
https://github.com/stone-co/stone-api-docs
https://github.com/stone-payments/docsy


https://developers-business.picpay.com/wallet/checkout/resources/api-reference
https://developers-business.picpay.com/checkout/docs/introduction
https://developers-business.picpay.com/payment-link/docs/introduction
https://developers-business.picpay.com/pix/docs/introduction
https://developers-business.picpay.com/wallet
https://ajudaempresas.picpay.com/hc/pt-br/articles/34353227215259-Como-integrar-o-PicPay-E-commerce-pela-API-p%C3%BAblica


https://developers.hotmart.com/docs/pt-BR/
https://hotmart.com/pt-br/integracoes


https://docs.kiwify.com.br/api-reference/general
https://ajuda.kiwify.com.br/pt-br/article/como-funciona-a-api-da-kiwify-1iosjhu/
https://ajuda.kiwify.com.br/pt-br/category/integracoes-1633r3w/
https://atendimento.enotas.com.br/hc/pt-br/articles/35773471206797--Kiwify-Como-habilitar-a-integra%C3%A7%C3%A3o

https://developers.eduzz.com/docs/api
https://developers.eduzz.com/docs/integrations
https://github.com/eduzz/webhook

https://api.monetizze.com.br/
https://help.monetizze.com.br/integracoes/api-monetizze
https://ajuda.themembers.com.br/pt-br/article/como-fazer-a-integracao-com-a-monetizze-zhbm87/
https://apidoc.monetizze.com.br/webhook/index.html



https://herospark.com/integracoes


https://app.perfectpay.com.br/docs/api
https://help.perfectpay.com.br/article/598-conhecendo-a-api


https://www.cakto.com.br/api
https://docs.cakto.com.br/introduction
https://ajuda.cakto.com.br/pt-br/articles/103-como-utilizar-a-api-da-cakto-para-integracoes-personalizadas
https://www.cakto.com.br/developers

https://help.kirvano.com/hc/central-de-ajuda/pt_BR/categories/integracoes
https://help.kirvano.com/hc/central-de-ajuda/articles/1765385505-configurando-integracao-via-webhook
https://kirvano.com/
https://help.kirvano.com/hc/central-de-ajuda/articles/1765385505-configurando-integracao-via-webhook


https://payhip.com/api-reference
https://help.payhip.com/article/347-public-api
https://github.com/api-evangelist/payhip/blob/main/README.md
https://payhip.com/sell-api

https://wise.com/pt/help/articles/2958106/o-que-e-a-api-da-wise
https://wise.com/pt/business/api
https://wise.com/pt/help/articles/2958107/comecando-a-usar-a-api

https://www.payoneer.com/resources/business/payoneer-integration-api-marketplace-solutions/
https://www.payoneer.com/developers-docs/
https://developer.payoneer.com/docs/mass-payouts-and-services.html
https://www.payoneer.com/integrations/
https://www.payoneer.com/resources/payment-gateway/
https://github.com/payoneer/chargeaccount-integration-example
https://apis.io/apis/payoneer/payoneer-checkout-api/


https://www.cielo.com.br/api/
https://docs.cielo.com.br/
https://docs.cielo.com.br/link/reference/gerar-credenciais
https://docs.cielo.com.br/link
https://docs.cielo.com.br/gateway/reference/sobre-a-api
https://docs.cielo.com.br/gateway
https://docs.cielo.com.br/split/reference
https://docs.cielo.com.br/split
https://docs.cielo.com.br/ecommerce-cielo/reference/sobre-a-api
https://docs.cielo.com.br/ecommerce-cielo
https://docs.cielo.com.br/conectores
https://docs.cielo.com.br/ecommerce-cielo/page/sandbox-api-ecommerce
https://docs.cielo.com.br/gateway/page/sandbox-gateway
https://www.cielo.com.br/inteligencia-de-dados/


https://developer.userede.com.br/e-rede
https://developer.userede.com.br/ponto-partida
https://developer.userede.com.br/e-rede#sobre-glossario

https://dev.elo.com.br/portal-dev/apis?business=facilitadores
https://dev.elo.com.br/portal-dev/apis

https://docs.globalgetnet.com/pt
https://getstore.getnet.com.br/docs/index.html
https://getstore.getnet.com.br/docs/integracao-pagamento/visao-geral/
https://getstore.getnet.com.br/docs/integracao-hardware/visao-geral/
https://getstore.getnet.com.br/docs/portal-desenvolvedor/plano-assinatura/


https://developer.americanexpress.com/


https://developer-psd2.neteller.com/api-reference/

https://developer-psd2.neteller.com/

https://docs.barte.com/api-reference
https://docs.barte.com/
https://www.barte.com/blog-posts/api-de-pagamentos-como-integrar-pagamentos-online-em-seu-negocio
https://docs.barte.com/sdks



https://developer.authorize.net/api/reference/index.html
https://support.authorize.net/knowledgebase/Knowledgearticle/?code=000001462
https://www.authorize.net/sign-up/become-a-partner/technology-partner.html



https://docs.yampi.com.br/introduction
https://docs.yampi.com.br/api-reference/api-collection
https://help.yampi.com.br/pt-BR/articles/6067727-como-configurar-o-frete-por-api


https://developer.sumup.com/api/
https://developer.sumup.com/
https://developer.sumup.com/online-payments/apm/integration-guide/


https://docs.ebanx.com/docs/pay-in/solution/integration-methods/direct-api
https://docs.ebanx.com/api-reference
https://www.ebanx.com/pt-br/integracoes/

https://docs.dlocal.com/docs/full-api
https://docs.dlocal.com/reference/api
https://www.dlocal.com/pt/


r)
);

-- Tabela de idempotencia para entrega "at-least-once" de webhooks
CREATE TABLE gateway_webhooks_processados (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    provedor VARCHAR(30) NOT NULL,
    event_id VARCHAR(120) NOT NULL,              -- ID unico do evento enviado pelo provedor
    evento_bruto VARCHAR(80) NOT NULL,
    evento_canonico VARCHAR(40) NOT NULL,
    assinatura_valida TINYINT(1) NOT NULL DEFAULT 0,
    payload_bruto JSON NOT NULL,
    status_processamento VARCHAR(20) NOT NULL DEFAULT 'RECEBIDO', -- 'RECEBIDO' | 'PROCESSADO' | 'ERRO'
    recebido_em TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    processado_em TIMESTAMP NULL,
    UNIQUE KEY uk_webhook_idempotencia (provedor, event_id)
);

-- Regras de Split em centavos inteiros e basis points (bps 0..10000; 10000 = 100,00%)
CREATE TABLE pagamentos_split_regras (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    regra_id VARCHAR(64) NOT NULL,
    provedor VARCHAR(30) NOT NULL,
    recipient_id VARCHAR(100) NOT NULL,          -- walletId, recipient_id, SubordinateMerchantId, acct_...
    tipo_split VARCHAR(20) NOT NULL,             -- 'FIXO' | 'PERCENTUAL_BPS'
    valor_centavos BIGINT NULL,                  -- Obrigatorio se FIXO
    percentual_bps INT NULL,                     -- 0..10000 (ex.: 1500 = 15.00%) se PERCENTUAL_BPS
    arcar_taxa_processamento TINYINT(1) NOT NULL DEFAULT 0,
    arcar_chargeback TINYINT(1) NOT NULL DEFAULT 0,
    eh_recebedor_principal TINYINT(1) NOT NULL DEFAULT 0, -- Recebe eventual residuo de 1 centavo
    ativo TINYINT(1) NOT NULL DEFAULT 1,
    criado_em TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    KEY idx_split_regra (regra_id, provedor)
);
