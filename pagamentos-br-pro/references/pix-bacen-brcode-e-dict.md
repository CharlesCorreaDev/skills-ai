# Pix BACEN (API Pix v2.10/v2.11), BR Code (EMV/CRC16) & API DICT

> *Fontes oficiais auditadas:* [`bacen/pix-api`](https://github.com/bacen/pix-api) (`v2.10.0` estável · `v2.11.0-rc1`) · [Manual de Padrões para Iniciação do Pix](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/Regulamento_Pix/II_ManualdePadroesparaIniciacaodoPix.pdf) · [API DICT](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/API-DICT.html).

---

## 1. API Pix BACEN — Segurança e Endpoints Vigentes

### 1.1 Requisitos Obrigatórios de Segurança
- **mTLS (Mutual TLS):** toda chamada de API Pix em produção/homologação exige certificado cliente ICP-Brasil (ou emitido pelo PSP conforme padrão do banco) além de TLS 1.2+.
- **OAuth 2.0 (`client_credentials`):** obtenção de `access_token` de curta duração usando `client_id` + `client_secret` + certificado mTLS, com escopos granulares (`cob.write`, `cob.read`, `cobv.write`, `cobv.read`, `pix.read`, `webhook.write`, `rec.write`, `cobr.write`).
- **Identificadores críticos:**
  - `txid`: `[a-zA-Z0-9]{26,35}` para cobranças dinâmicas (`/cob`, `/cobv`, `/cobr`); até `25` chars alfanuméricos no BR Code estático (ou `***` quando ausente).
  - `e2eid` (*EndToEndId*): 32 caracteres no formato `E<ISPB_8_DIGITOS><YYYYMMDDHHMM><11_CHARS>` — chave canônica de idempotência para liquidação e devolução.

### 1.2 Mapa Completo de Endpoints (`openapi.yaml` oficial `bacen/pix-api`)

| Grupo | Endpoints Oficiais | Finalidade |
|---|---|---|
| **Cobrança Imediata** | `PUT/PATCH/GET /cob/{txid}`, `POST/GET /cob` | QR Code dinâmico para pagamento à vista/imediato. |
| **Cobrança com Vencimento** | `PUT/PATCH/GET /cobv/{txid}`, `GET /cobv`, `PUT/PATCH/GET /lotecobv/{id}`, `GET /lotecobv` | Cobrança com data de vencimento, juros, multa, desconto e abatimento (base do **Boleto Híbrido**). |
| **Locations (Payload URL)** | `POST/GET /loc`, `GET /loc/{id}`, `DELETE /loc/{id}/txid`, `GET /{pixUrlAccessToken}`, `GET /cobv/{pixUrlAccessToken}` | Gestão de URLs JWS assinadas embutidas no campo `26.25` do BR Code. |
| **Recebimentos & Devoluções** | `GET /pix`, `GET /pix/{e2eid}`, `PUT/GET /pix/{e2eid}/devolucao/{id}` | Consulta de Pix recebidos e solicitação/consulta de devolução (inclusive MED). |
| **Pix Automático (Recorrência)** | `/rec`, `/rec/{idRec}`, `/solicrec`, `/solicrec/{idSolicRec}`, `/locrec`, `/locrec/{id}`, `/locrec/{id}/idRec`, `/cobr`, `/cobr/{txid}`, `/cobr/{txid}/retentativa/{data}`, `/rec/{recUrlAccessToken}` | Autorização de débito recorrente (assinaturas/contas periódicas), cobrança recorrente e agendamento de retentativas. |
| **Webhooks** | `/webhook/{chave}`, `/webhook`, `/webhookrec`, `/webhookcobr`, `/webhookcob`, `/webhookcobv` | Notificações push assíncronas (obrigatório responder HTTP `200`/`204` rápido e processar via fila idempotente). |

### 1.3 Novidades Vigentes (`v2.10.0` → `v2.11.0-rc1`)
- **Boleto Híbrido & Status:** novos status `CONCLUIDA_POR_OUTRO_ARRANJO` (liquidado via código de barras do boleto) e `REMOVIDA_PELO_PSP_BOLETO`.
- **Split Tributário:** introdução dos campos `cob.tributo`, `cobv.tributo`, `cobr.tributo`, `pix.tributo`, `valorLiquido` e `valorLiquidoEstimado`, além dos webhooks `/webhookcob` e `/webhookcobv`.
- **Itens Depreciados (NÃO usar em novos projetos):** `MED_PIX_AUTOMATICO` nas devoluções e modalidade `AGPSS` em `modalidadeAgente`.

---

## 2. BR Code — Padrão EMV QRCPS-MPM & CRC16-CCITT-FALSE

O texto do "Pix Copia e Cola" (e o conteúdo embutido na matriz do QR Code) é uma sequência de campos **TLV (*Tag-Length-Value*)**, onde `Tag` tem 2 dígitos, `Length` tem 2 dígitos (`01..99`) e `Value` é a string UTF-8/ASCII sem acentos:

| Tag | Nome | Regra Vigente |
|---|---|---|
| **`00`** | Payload Format Indicator | Fixo `"01"`. |
| **`01`** | Point of Initiation Method | `"11"` = QR estático reutilizável (ou omitido) · `"12"` = uso único (obrigatório em dinâmico de cobrança única). |
| **`26`** | Merchant Account Information (Pix) | Subtag **`00`** = `"br.gov.bcb.pix"` (obrigatório) · Subtag **`01`** = Chave Pix (em estático) **OU** Subtag **`25`** = URL do payload sem `https://` (em dinâmico) · Subtag **`02`** = info adicional/descrição opcional. |
| **`52`** | Merchant Category Code | `"0000"` (padrão geral) ou MCC de 4 dígitos. |
| **`53`** | Transaction Currency | Fixo `"986"` (Real BRL — ISO 4217). |
| **`54`** | Transaction Amount | Opcional no estático; formato decimal com **ponto** (ex.: `"149.90"`). |
| **`58`** | Country Code | Fixo `"BR"`. |
| **`59`** | Merchant Name | Nome do recebedor (até **25 caracteres**, sem acentos). |
| **`60`** | Merchant City | Cidade do recebedor (até **15 caracteres**, sem acentos, ex.: `"SAO PAULO"`). |
| **`62`** | Additional Data Field Template | Subtag **`05`** = `txid` (ou `"***"` em estático sem identificador). |
| **`63`** | CRC16 | Sempre o **último campo**: `"6304"` + **4 dígitos hexadecimais maiúsculos** calculados sobre toda a string anterior **incluindo `"6304"`**. |

### Parâmetros Exatos do CRC16-CCITT-FALSE
- **Polinômio:** `0x1021` · **Valor inicial:** `0xFFFF` · **RefIn / RefOut:** `false` · **XorOut:** `0x0000`.
- **Vetor oficial de verificação:** `CRC16("123456789") == "29B1"`.

---

## 3. API DICT (Diretório de Identificadores de Contas Transacionais)

- **Tipos de Chave Pix:** `CPF` (11 dígitos), `CNPJ` (14 chars — alfanumérico na norma vigente), `EMAIL` (até 77 chars), `PHONE` (formato E.164 `+55DD9XXXXXXXX`), `EVP` (UUID v4 aleatória gerada pelo BACEN).
- **Regras Operacionais e Anti-Abuso:**
  - Consultas de chave (`GET /entries/{key}`) possuem **controle rígido de *leaky bucket*** por PSP/usuário final para impedir varredura massiva de dados pessoais (LGPD).
  - **Reivindicação de Posse / Portabilidade:** fluxo com janela de confirmação de até 7 dias corridos para transferência de titularidade/vínculo entre PSPs.
  - **Notificação de Infração & MED:** marcação de suspeita de fraude ligada ao `e2eid` para bloqueio cautelar e devolução via Mecanismo Especial de Devolução.
