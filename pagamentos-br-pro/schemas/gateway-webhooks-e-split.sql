-- =============================================================================
-- Pagamentos BR Pro - Gateways, Intermediadores, Webhooks (Idempotencia) e Split
-- Compativel com MySQL 8.0+ (adaptavel para PostgreSQL 16+)
-- Autor: Charles Correa (pagamentos-br-pro v0.3.0-beta)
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
    UNIQUE KEY uk_gateway_evento (provedor, evento_provedor)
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
