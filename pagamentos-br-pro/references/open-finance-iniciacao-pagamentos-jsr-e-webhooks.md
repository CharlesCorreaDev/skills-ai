# Open Finance Brasil: Iniciação de Pagamentos (`v5.0.0`), Pix Automático (`v2.2.1`), JSR/FIDO2 (`v2.3.0`), Jornada Otimizada & Webhooks (`v1.3.0`)

> *by Charles Corrêa — Ecossistema Skills AI (`pagamentos-br-pro`)*  
> *Fontes oficiais auditadas (Confluence OFB):* [`[SV] Pagamentos v5.0.0`](https://openfinancebrasil.atlassian.net/wiki/spaces/OF/pages/1767146118) · [`[SV] Pagamentos Automáticos v2.2.1`](https://openfinancebrasil.atlassian.net/wiki/spaces/OF/pages/2114125830) · [`[SV] Vínculo de Dispositivo (JSR) v2.3.0`](https://openfinancebrasil.atlassian.net/wiki/spaces/OF/pages/2147418115) · [`[JO] Jornada Otimizada v1.0`](https://openfinancebrasil.atlassian.net/wiki/spaces/OF/pages/1128890377) · [`Webhook v1.3.0`](https://openfinancebrasil.atlassian.net/wiki/spaces/OF/pages/1436549121).

---

## 1. Iniciação de Transação de Pagamento — `[SV] Pagamentos v5.0.0`

Permite que uma **ITP (*Iniciadora de Transação de Pagamento*, role `PAGTO`)** comande pagamentos Pix (imediatos, agendados únicos, agendados recorrentes e transferências inteligentes de mesma titularidade) debitando a conta do pagador PF ou PJ mantida em uma **Instituição Detentora de Conta (role `CONTA`)**, sem jamais deter os fundos no meio do caminho. Todos os payloads `POST`/`PATCH` e respostas trafegam assinados em **`application/jwt` (`PS256`)**.

### 1.1 Mapa de Endpoints (`v5.0.0`)

| Método e Endpoint | Escopo OAuth 2.0 | Finalidade |
|---|---|---|
| `POST /payments/v5/consents` | `payments` (`client_credentials`) | Cria o consentimento de pagamento (com `x-idempotency-key` e JWS `PS256`). |
| `GET /payments/v5/consents/{consentId}` | `payments` (`client_credentials`) | Consulta o estado do consentimento (`AWAITING_AUTHORISATION`, `PARTIALLY_ACCEPTED`, `AUTHORISED`, `REJECTED`, `CONSUMED`). |
| `POST /payments/v5/pix/payments` | `payments` + `consent:<consentId>` (`authorization_code` ou JSR) | Inicia a liquidação ou agendamento do(s) pagamento(s) Pix vinculados ao consentimento autorizado. |
| `GET /payments/v5/pix/payments/{paymentId}` | `payments` (`client_credentials`) | Consulta o status individual do pagamento Pix. |
| `PATCH /payments/v5/pix/payments/{paymentId}` | `payments` (`client_credentials`) | Cancela um pagamento agendado específico. |
| `GET /payments/v5/consents/{consentId}/pix/payments` | `payments` (`client_credentials`) | Lista todos os pagamentos vinculados a um mesmo consentimento. |
| `PATCH /payments/v5/consents/{consentId}/pix/payments` | `payments` (`client_credentials`) | Cancela em lote todos os pagamentos agendados referentes ao mesmo consentimento. |

### 1.2 Matriz Oficial de `localInstrument` e `purpose` (Incluindo QR Codes e NFC)

| `localInstrument` | Método de Captura / Iniciação | `purpose` Permitidos | Regras Críticas de Preenchimento |
|---|---|---|---|
| **`MANU`** | Dados bancários digitados manualmente (ISPB/agência/conta) | `IMMEDIATE`, `SINGLE_SCHEDULED`, `RECURRENT_SCHEDULED` | Sem chave DICT e sem `qrCode`. |
| **`DICT`** | Chave Pix (CPF, CNPJ, E-mail, Telefone, EVP) | `IMMEDIATE`, `SINGLE_SCHEDULED`, `RECURRENT_SCHEDULED` | Exige validação da chave (`proxy`) pela ITP/Detentora. |
| **`INIC`** | Iniciação pelo Recebedor (serviço exclusivo ao beneficiário) | `IMMEDIATE` | Beneficiário obrigatoriamente é o próprio recebedor cliente da ITP. |
| **`QRES`** / **`APES`** | QR Code Estático (`QRES` câmera/copia-e-cola · **`APES` via NFC**) | `IMMEDIATE`, `SINGLE_SCHEDULED`, `RECURRENT_SCHEDULED`, `WITHDRAW` (Pix Saque) | `qrCode` obrigatório; extrair `proxy` (EMV `26`), `amount` (EMV `54` se presente, senão informado pelo pagador) e `transactionIdentification` (EMV `62-05` até 25 chars). |
| **`QRDN`** / **`APDN`** | QR Code Dinâmico `COB`/`COBV`/Saque/Troco (`QRDN` câmera · **`APDN` via NFC**) | `IMMEDIATE`, `SINGLE_SCHEDULED` (apenas `COBV`), `WITHDRAW`, `CHANGE` (Pix Troco) | Exige resolução da URL EMV, validação do `payloadJWS` e envio do `qrCode` completo. **Proibido** usar `QRDN`/`APDN` em agendamentos recorrentes (`daily`/`weekly`/`monthly`/`custom`). |

### 1.3 Máquina de Estados do Pagamento Pix no Open Finance
- **Estados transitórios:** `RCVD` (recebido), `CANC` (em cancelamento/cancelado), `ACCP` (aceito para processamento), `ACPDC` (aguardando confirmação), `PDNG` (pendente de validação/risco), `SCHD` (agendado).
- **Estados terminais:** **`ACSC`** (liquidação concluída com sucesso no SPI/internamente), **`RJCT`** (rejeitado — com `rejectionReason` tipado) e **`CANC`** (cancelado pelo pagador/detentora/iniciadora).

---

## 2. Pagamentos Automáticos e Pix Automático — `[SV] v2.2.1`

Habilita cobranças recorrentes automatizadas para recebedores **PJ** (assinaturas, *utilities*, escolas, academias, seguros, aluguéis e parcelas de crédito) após consentimento de longa duração (*FAPI long-lived tokens*) do pagador PF ou PJ.

### 2.1 Endpoints Oficiais (`/automatic-payments/v2`)
- `POST /automatic-payments/v2/recurring-consents` — Cria consentimento recorrente (com ou sem pagamento inicial avulso imediato/agendado).
- `GET /automatic-payments/v2/recurring-consents/{recurringConsentId}` — Consulta consentimento recorrente.
- `PATCH /automatic-payments/v2/recurring-consents/{recurringConsentId}` — Edita parâmetros técnicos permitidos, rejeita ou revoga o consentimento.
- `POST /automatic-payments/v2/pix/recurring-payments` — Envia instrução de cobrança do ciclo (**2 a 10 dias corridos antes da data de vencimento**).
- `POST /automatic-payments/v2/pix/recurring-payments/{originalRecurringPaymentId}/retry` — Agenda nova tentativa de liquidação do Pix Automático.
- `GET /automatic-payments/v2/pix/recurring-payments` e `GET .../pix/recurring-payments/{recurringPaymentId}` — Lista/consulta cobranças por consentimento ou ID.
- `PATCH /automatic-payments/v2/pix/recurring-payments/{recurringPaymentId}` — Cancela instrução agendada.

### 2.2 Regras Críticas do Pix Automático via Open Finance
1. **Periodicidades e Valores:** ciclos `SEMANAL`, `MENSAL`, `TRIMESTRAL`, `SEMESTRAL` ou `ANUAL`, com valor **fixo ou variável** (limitado a **1 transação liquidada com sucesso por período de recorrência**).
2. **Piso vs. Teto por Transação:** o recebedor pode definir valor mínimo; o pagador pode configurar valor máximo por transação (nunca inferior ao mínimo definido pelo recebedor). Não há limite global acumulado no consentimento do Pix Automático.
3. **Geração do `endToEndId` (`E2EID`):** responsabilidade da **ITP (Iniciadora)** com a data programada da liquidação; a execução do débito na data agendada é responsabilidade da **Detentora**.
4. **Diferença Crítica em Relação à Jornada 3 do Arranjo Pix:** no Open Finance, **falha de liquidação por saldo insuficiente** (seja no pagamento inicial avulso ou nos ciclos seguintes) **NÃO cancela nem altera o status do consentimento recorrente**!
5. **Múltiplas Alçadas e Revogação:** suporta aprovação PJ com múltiplas alçadas e revogação a qualquer momento tanto na ITP quanto na Detentora (ou por fraude/solicitação do recebedor).

---

## 3. Pagamentos sem Redirecionamento (Vínculo de Dispositivo / JSR) — `[SV] v2.3.0`

Base tecnológica do **Pix por Biometria** e do **Pix por Aproximação (NFC)** em carteiras digitais e e-commerces: permite que o pagador conclua pagamentos inteiramente dentro do app/ambiente da ITP sem ser redirecionado a cada compra para o app do banco detentor.

### Arquitetura Obrigatória em 2 Etapas com FIDO2 / WebAuthn
1. **Etapa 1 — Vínculo de Conta (`/enrollments`):**
   - O cliente autentica-se uma única vez na Detentora (fluxo FAPI com redirecionamento) para autorizar o vínculo da conta à ITP e registra uma credencial criptográfica assimétrica **FIDO2** (biometria facial/digital ou chave de segurança do dispositivo; a chave privada e a biometria **nunca saem do dispositivo** do usuário).
   - A Detentora permanece responsável regulatoriamente pela autenticação, delegando parcialmente a captura FIDO2 à ITP mediante **contrato baseline** de segurança cibernética.
   - Parâmetros editáveis exclusivamente no app da Detentora (disparando Webhook `DATA_CHANGED` para a ITP): `expirationDateTime`, `transactionLimit` e `dailyLimit`.
2. **Etapa 2 — Iniciação de Pagamento sem Redirecionamento:**
   - A cada compra, a ITP desafia a credencial **FIDO2** localmente no dispositivo do cliente e aciona os **mesmos endpoints da versão vigente da API `[SV] Pagamentos` (`v5.0.0`)** usando o escopo `enrollment:<enrollmentId>` e `nrp-consents`, liquidando o Pix em segundos sem trocar de aplicativo.

---

## 4. Jornada Otimizada — `[JO] v1.0`

Unifica em **uma única experiência de aprovação** (um único redirecionamento PAR) o serviço de pagamento (**Transferências Inteligentes** ou **JSR**) com o compartilhamento de **Saldo e Limites** da conta selecionada, reduzindo falhas de pagamento por saldo insuficiente:

1. **Ordem Estrita de Criação (2 Consentimentos Segregados):**
   - **1º — Consentimento Secundário (Dados `[DC]`):** criado com `isLinked: true` e permissões **estritamente restritas** a `ACCOUNTS_READ`, `ACCOUNTS_BALANCES_READ`, `ACCOUNTS_OVERDRAFT_LIMITS_READ` e `RESOURCES_READ` (qualquer outra permissão deve ser recusada pela Transmissora com **HTTP `422`** e `code = "COMBINACAO_PERMISSOES_INCORRETA"`).
   - **2º — Consentimento Primário (Pagamento TI ou Vínculo JSR `/enrollments`):** criado com `journey: { "isLinked": true, "linkId": "<consentId_de_dados>" }`. Na aprovação/rejeição, a Detentora preenche o `linkId` também no consentimento de dados e aplica **a mesma conta e a mesma `expirationDateTime`** a ambos.
2. **PAR e Token Único:** a chamada ao endpoint PAR envia os escopos combinados (`openid consent:<consentId> consents resources accounts enrollment:<enrollmentId> payments nrp-consents`), gerando um `access_token` e `refresh_token` únicos (renovados enquanto **ao menos um** dos dois consentimentos estiver válido).
3. **Cascata Unidirecional de Governança:**
   - Revogar o **consentimento secundário (Dados)** mantém o consentimento primário (Pagamento/JSR) ativo; tentar estender `expirationDateTime` direto no secundário retorna **HTTP `422` (`ALTERACAO_NAO_PERMITIDA`)**;
   - Revogar/rejeitar o **consentimento primário (Pagamento/JSR)** **revoga automaticamente** o consentimento secundário de dados; estender o prazo do primário estende automaticamente o secundário.

---

## 5. Idempotência (`x-idempotency-key`) e Webhook Open Finance (`v1.3.0`)

### 5.1 Regras Exatas de Idempotência em `POST` e `PATCH`
- **Escopo por Endpoint:** a validação de `x-idempotency-key` (GUID/UUID) é isolada por endpoint (não global) e mantida por **24 horas** para respostas `201 Created` (Consentimentos e Pagamentos) e `422 Unprocessable Entity` (Pagamentos).
- **Assinatura JWS vs. Idempotência:** toda retentativa HTTP **exige regerar o envelope JWS** com **novos `jti` e `iat`**, mantendo idêntica apenas a claim `data`!
  - Mesmo `x-idempotency-key` + mesma claim `data` + mesmo `iss` → retorna o recurso original sem duplicar efeito colateral;
  - Mesmo `x-idempotency-key` + claim `data` alterada → **HTTP `422` (`ERRO_IDEMPOTENCIA`)**;
  - Mesmo `x-idempotency-key` + `iss` não pertencente à organização do `clientId` → **HTTP `403`**.

### 5.2 Webhook Open Finance (`v1.3.0`) — Substituição de Polling Excessivo
- **Obrigatoriedade:** **Obrigatório para Detentoras/Transmissoras** e **Opcional para Iniciadoras/Receptoras**.
- **Ativação via DCR/DCM:** a ITP/Receptora cadastra sua URI base em *API Webhook* no Diretório e envia `webhook_uris` igual no DCR/DCM; a Detentora deve iniciar o envio de notificações em **até 10 minutos** após o DCR/DCM.
- **Padrão de URI Recebedora na ITP:**
  - `<host>/open-banking/webhook/v1/payments/v5/consents/{consentId}`
  - `<host>/open-banking/webhook/v1/payments/v5/pix/payments/{paymentId}`
  - Equivalentes para `/automatic-payments/v2/...` e `/enrollments/v2/...`.
- **Segurança e Payload Mínimo:** autenticado **exclusivamente via mTLS (`BRCAC`)**, sem OAuth token e **sem assinatura JWS** (pois o payload não carrega PII/dados sensíveis — contém apenas `data.timestamp` e, na JSR/Automáticos, `eventType`: `STATUS_CHANGED` ou `DATA_CHANGED`). Após receber o Webhook, a ITP faz `GET` no recurso para ler os detalhes.
- **Cabeçalho e Resposta Rápida:** a Detentora envia `x-webhook-interaction-id` (UUID RFC 4122) e a ITP **deve espelhá-lo no header de resposta com HTTP `202 Accepted` imediato**, sem processamento síncrono e **sem redirecionamento HTTP `3XX`** (`3XX` é tratado como falha!).
- **Política Estrita de Retentativas da Detentora (Máx. 3 tentativas):**
  1. **1ª tentativa:** em até **1,5 segundo** após a mudança de estado (`REJECTED`/`CONSUMED`/`AUTHORISED pós-PARTIALLY_ACCEPTED` em consentimento; `ACSC`/`RJCT`/`CANC`/`PDNG`/`SCHD` em Pix; `REJECTED`/`REVOKED`/`DATA_CHANGED` em JSR);
  2. **2ª tentativa (se falhar):** **10 segundos** após a falha da 1ª;
  3. **3ª tentativa (se falhar):** **60 segundos** após a falha da 2ª (após a 3ª falha, a ITP recorre ao polling `GET`).
- **Condições de Corrida Previstas na Norma:** o Webhook pode chegar **antes** da resposta HTTP síncrona do `POST /payments` (a ITP deve fazer buffer curto de alguns segundos ou descartar e usar polling) e não há garantia de ordem entre máquinas de estados distintas (ex.: `CONSUMED` do consentimento pode chegar após `PDNG` do pagamento).
