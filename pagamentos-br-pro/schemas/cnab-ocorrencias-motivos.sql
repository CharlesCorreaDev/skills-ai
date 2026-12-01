-- =============================================================================
-- Pagamentos BR Pro - Camada Declarativa de Ocorrencias, Motivos e Idempotencia
-- Compativel com MySQL 8.0+ (DDL principal) e facilmente adaptavel ao PostgreSQL 16+
-- Autor: Charles Correa (pagamentos-br-pro v0.1.0-beta)
--
-- Boas praticas obrigatorias:
-- 1. Preservar codigos como VARCHAR (nunca INT): mantem zeros a esquerda ('02', '08')
--    e codigos alfanumericos de bancos ('A1', 'B8', 'C4').
-- 2. Amarrar motivos a ocorrencia pai (codigo_ocorrencia_banco): um mesmo subcodigo
--    (ex.: '08') muda de significado entre '03' (Rejeicao) e '28' (Tarifa).
-- 3. Permitir impacto_status_titulo NULL para tarifas/avisos/instrucoes rejeitadas
--    que nao devem alterar o status principal de um titulo ja REGISTRADO.
-- =============================================================================

CREATE TABLE cnab_ocorrencias_mapa (
    id INT AUTO_INCREMENT PRIMARY KEY,
    codigo_banco CHAR(3) NOT NULL,               -- Ex.: '001', '033', '104', '237', '341', '748', '756'
    produto VARCHAR(20) NOT NULL,                -- 'COBRANCA' | 'PAGAMENTO' | 'EXTRATO'
    layout VARCHAR(10) NOT NULL,                 -- 'CNAB240' | 'CNAB400'
    codigo_ocorrencia_banco VARCHAR(4) NOT NULL, -- Preservar zeros a esquerda e letras (ex.: '02', '06', 'A1')
    evento_canonico VARCHAR(40) NOT NULL,        -- Ex.: 'TITULO_REGISTRADO', 'TITULO_LIQUIDADO', 'OCORRENCIA_DESCONHECIDA'
    impacto_status_titulo VARCHAR(30) NULL,      -- 'REGISTRADO', 'LIQUIDADO', 'BAIXADO', 'REJEITADO', ou NULL (nao altera)
    gera_movimento_financeiro TINYINT(1) NOT NULL DEFAULT 0,
    exige_motivos TINYINT(1) NOT NULL DEFAULT 0, -- 1 quando ha subcodigos detalhados (ex.: posicoes 214..223 Seg T)
    descricao_oficial VARCHAR(150) NOT NULL,
    atualizado_em TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    UNIQUE KEY uk_ocorrencia_banco (codigo_banco, produto, layout, codigo_ocorrencia_banco)
);

CREATE TABLE cnab_motivos_mapa (
    id INT AUTO_INCREMENT PRIMARY KEY,
    codigo_banco CHAR(3) NOT NULL,
    produto VARCHAR(20) NOT NULL,
    layout VARCHAR(10) NOT NULL,
    codigo_ocorrencia_banco VARCHAR(4) NOT NULL, -- Ocorrencia pai obrigatoria (ex.: '03', '09', '26', '28')
    codigo_motivo_banco VARCHAR(4) NOT NULL,     -- Bloco de 2 chars (ou 2+ chars conforme banco), VARCHAR sempre
    categoria_motivo VARCHAR(30) NOT NULL,       -- 'DADOS_PAGADOR', 'NOSSO_NUMERO', 'VENCIMENTO', 'CARTEIRA', 'TARIFA', 'OUTROS'
    acao_sugerida VARCHAR(30) NOT NULL,          -- 'CORRIGIR_CADASTRO', 'REGERAR_REMESSA', 'REVISAO_MANUAL', 'IGNORAR'
    descricao_oficial VARCHAR(200) NOT NULL,     -- Texto oficial do manual do banco (para homologacao/suporte)
    mensagem_amigavel VARCHAR(200) NOT NULL,     -- Texto acionavel para o operador financeiro
    atualizado_em TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    UNIQUE KEY uk_motivo_banco (codigo_banco, produto, layout, codigo_ocorrencia_banco, codigo_motivo_banco)
);

-- Tabela de idempotencia para impedir processamento duplicado do mesmo arquivo ou linha
CREATE TABLE cnab_retornos_processados (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    codigo_banco CHAR(3) NOT NULL,
    layout VARCHAR(10) NOT NULL,
    nome_arquivo VARCHAR(255) NOT NULL,
    sha256_arquivo CHAR(64) NOT NULL,
    numero_linha INT NOT NULL,
    nosso_numero VARCHAR(30) NULL,
    codigo_ocorrencia_banco VARCHAR(4) NOT NULL,
    evento_canonico VARCHAR(40) NOT NULL,
    payload_normalizado JSON NOT NULL,
    processado_em TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY uk_retorno_idempotencia (sha256_arquivo, numero_linha)
);
