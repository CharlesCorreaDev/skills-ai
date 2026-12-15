-- =============================================================================
-- Pagamentos BR Pro - Open Finance Brasil: Consentimentos, Jornada Otimizada,
-- Anti-Replay JTI (24h), Idempotencia por Endpoint (24h), Pagamentos Pix/Auto,
-- JSR (FIDO2), Portabilidade de Credito e Webhook v1.3.0
-- Compativel com MySQL 8.0+ (adaptavel para PostgreSQL 16+)
-- Autor: Charles Correa (pagamentos-br-pro v0.3.0-beta)
-- =============================================================================

-- 1. Anti-Replay de JWS (claim jti unica por client_id durante 86.400s / 24h -> HTTP 403)
CREATE TABLE ofb_jws_jti_antireplay (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    client_id VARCHAR(100) NOT NULL,
    organisation_id VARCHAR(64) NOT NULL,        -- Claim iss (OrganizationId no Diretorio)
    jti VARCHAR(64) NOT NULL,                    -- UUIDv4 RFC 4122
    iat_unix BIGINT NOT NULL,
    expira_em TIMESTAMP NOT NULL,                -- recebido_em + INTERVAL 24 HOUR
    recebido_em TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY uk_ofb_jti_client (client_id, jti),
    KEY idx_ofb_jti_expira (expira_em)
);

-- 2. Idempotencia Open Finance por Endpoint (x-idempotency-key mantida por 24h em 201 e 422)
CREATE TABLE ofb_idempotencia_endpoints (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    organisation_id VARCHAR(64) NOT NULL,
    endpoint_path VARCHAR(180) NOT NULL,         -- Escopo isolado por endpoint (nao global!)
    idempotency_key VARCHAR(64) NOT NULL,        -- Header x-idempotency-key
    data_sha256 CHAR(64) NOT NULL,               -- Hash SHA-256 apenas da claim "data" canonica
    http_status SMALLINT NOT NULL,               -- 201 ou 422
    resposta_jws MEDIUMTEXT NOT NULL,
    expira_em TIMESTAMP NOT NULL,                -- criado_em + INTERVAL 24 HOUR
    criado_em TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY uk_ofb_idemp_endpoint (endpoint_path, idempotency_key),
    KEY idx_ofb_idemp_expira (expira_em)
);

-- 3. Consentimentos Open Finance ([DC] Dados v3.3.0, [SV] Pagamentos v5.0.0, Automaticos v2.2.1, JSR v2.3.0 e Jornada Otimizada v1.0)
CREATE TABLE ofb_consentimentos (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    consent_id VARCHAR(120) NOT NULL,            -- Ex.: urn:bancoexemplo:830ce3c6-e9e7-4800-ae93-3e9b29b470f1
    tipo_consentimento VARCHAR(30) NOT NULL,     -- 'DADOS_DC' | 'PAGAMENTO_SV' | 'PAGAMENTO_AUTOMATICO' | 'VINCULO_JSR'
    organisation_id_receptora VARCHAR(64) NOT NULL,
    organisation_id_detentora VARCHAR(64) NOT NULL,
    cpf_logged_user CHAR(11) NOT NULL,
    cnpj_business_entity VARCHAR(14) NULL,       -- Suporta CNPJ Alfanumerico [A-Z0-9]{12}[0-9]{2}
    status_ofb VARCHAR(40) NOT NULL,             -- 'AWAITING_AUTHORISATION' | 'PARTIALLY_ACCEPTED' | 'AUTHORISED' | 'REJECTED' | 'CONSUMED' | 'REVOKED'
    evento_canonico VARCHAR(50) NOT NULL,        -- Mapeado declarativamente sem switch/case
    is_linked TINYINT(1) NOT NULL DEFAULT 0,     -- Jornada Otimizada v1.0 (primario = Pagamento/JSR, secundario = Dados Saldo/Limites)
    link_id VARCHAR(120) NULL,                   -- consentId vinculado na Jornada Otimizada
    papel_jornada_otimizada VARCHAR(15) NULL,    -- 'PRIMARIO' | 'SECUNDARIO' | NULL
    limite_transacao_centavos BIGINT NULL,       -- Usado em JSR / Pix Automatico (sempre centavos inteiros!)
    limite_diario_centavos BIGINT NULL,          -- Usado em JSR (transactionLimit / dailyLimit)
    periodicidade_recorrencia VARCHAR(20) NULL,  -- 'SEMANAL' | 'MENSAL' | 'TRIMESTRAL' | 'SEMESTRAL' | 'ANUAL' | NULL
    permissoes_json JSON NULL,                   -- Array de permissions (ex.: ACCOUNTS_READ, ACCOUNTS_BALANCES_READ...)
    expira_em TIMESTAMP NULL,                    -- Ate 12 meses para [DC]; opcional em Pix Automatico
    criado_em TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    atualizado_em TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    UNIQUE KEY uk_ofb_consent_id (consent_id),
    KEY idx_ofb_consent_link (link_id),
    KEY idx_ofb_consent_cliente (cpf_logged_user, cnpj_business_entity)
);

-- 4. Iniciacao de Pagamentos Pix ([SV] Pagamentos v5.0.0 & Pagamentos Automaticos v2.2.1)
CREATE TABLE ofb_pagamentos_pix (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    payment_id VARCHAR(100) NOT NULL,
    consent_id VARCHAR(120) NOT NULL,            -- FK logica para ofb_consentimentos.consent_id
    end_to_end_id CHAR(32) NOT NULL,             -- E<ISPB_8><YYYYMMDDHHMM><11_CHARS> (gerado pela ITP no Pix Automatico)
    local_instrument VARCHAR(10) NOT NULL,       -- 'MANU' | 'DICT' | 'INIC' | 'QRES' | 'QRDN' | 'APES' | 'APDN'
    purpose VARCHAR(25) NOT NULL,                -- 'IMMEDIATE' | 'SINGLE_SCHEDULED' | 'RECURRENT_SCHEDULED' | 'WITHDRAW' | 'CHANGE'
    valor_centavos BIGINT NOT NULL,              -- Sempre em centavos inteiros (zero float!)
    moeda CHAR(3) NOT NULL DEFAULT 'BRL',
    status_ofb VARCHAR(15) NOT NULL,             -- 'RCVD' | 'ACCP' | 'ACPDC' | 'PDNG' | 'SCHD' | 'ACSC' | 'RJCT' | 'CANC'
    evento_canonico VARCHAR(50) NOT NULL,        -- Ex.: 'OFB_PIX_LIQUIDADO', 'OFB_PIX_REJEITADO', 'OFB_PIX_AGENDADO'
    motivo_rejeicao_codigo VARCHAR(50) NULL,
    data_pagamento_agendada DATE NULL,
    fido2_assertion_id VARCHAR(128) NULL,        -- Preenchido quando iniciado via JSR (FIDO2 / Biometria / NFC)
    criado_em TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    atualizado_em TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    UNIQUE KEY uk_ofb_payment_id (payment_id),
    UNIQUE KEY uk_ofb_e2eid (end_to_end_id),
    KEY idx_ofb_pay_consent (consent_id, status_ofb)
);

-- 5. Portabilidade de Credito via Open Finance ([PC] v1.0.0 - Pessoal sem Consignacao e Consignado Federal)
CREATE TABLE ofb_portabilidade_credito (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    portability_id VARCHAR(100) NOT NULL,
    contract_id VARCHAR(100) NOT NULL,           -- Regra: apenas 1 pedido em andamento por contract_id (senao HTTP 422 EM_ANDAMENTO)
    organisation_id_proponente VARCHAR(64) NOT NULL,
    organisation_id_credora VARCHAR(64) NOT NULL,
    cpf_cliente CHAR(11) NOT NULL,
    modalidade_produto VARCHAR(40) NOT NULL,     -- 'CREDITO_PESSOAL_SEM_CONSIGNACAO' | 'CONSIGNADO_FEDERAL'
    status_ofb VARCHAR(45) NOT NULL,             -- 'RECEIVED' | 'PENDING' | 'ACCEPTED_SETTLEMENT_IN_PROGRESS' | 'COMPLETED' | 'REJECTED' | 'CANCELLED'
    evento_canonico VARCHAR(50) NOT NULL,
    saldo_devedor_centavos BIGINT NULL,
    liquidado_ted_em TIMESTAMP NULL,             -- SLA regulatorio de ate 2 dias uteis para notificacao POST /payment
    criado_em TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    atualizado_em TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    UNIQUE KEY uk_ofb_portability_id (portability_id),
    KEY idx_ofb_portability_contract (contract_id, status_ofb)
);

-- 6. Recebimento Idempotente de Webhooks Open Finance v1.3.0 (mTLS BRCAC, HTTP 202 Accepted)
CREATE TABLE ofb_webhooks_recebidos (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    webhook_interaction_id CHAR(36) NOT NULL,    -- Header obrigatorio x-webhook-interaction-id (UUID RFC 4122)
    organisation_id_emissora VARCHAR(64) NOT NULL,
    tipo_recurso VARCHAR(30) NOT NULL,           -- 'CONSENT' | 'PIX_PAYMENT' | 'RECURRING_CONSENT' | 'RECURRING_PAYMENT' | 'ENROLLMENT_JSR'
    recurso_id VARCHAR(120) NOT NULL,
    event_type VARCHAR(25) NULL,                 -- 'STATUS_CHANGED' | 'DATA_CHANGED'
    evento_timestamp VARCHAR(40) NOT NULL,       -- data.timestamp enviado pela Detentora
    status_processamento VARCHAR(20) NOT NULL DEFAULT 'ACEITO_202', -- 'ACEITO_202' | 'CONSULTADO_GET' | 'AGUARDANDO_POST_RACE' | 'ERRO'
    recebido_em TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    processado_em TIMESTAMP NULL,
    UNIQUE KEY uk_ofb_webhook_interaction (webhook_interaction_id),
    KEY idx_ofb_webhook_recurso (tipo_recurso, recurso_id)
);
