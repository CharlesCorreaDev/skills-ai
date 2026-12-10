# Como Ter um Servidor de Envio e Gerenciamento RCS (RBM API v1 vs BSP)

## 1. Duas formas de operar um servidor RCS

### Opção A — Conectar-se diretamente à Google RBM API v1 (como Parceiro / Agente Homologado)
O Google não permite que qualquer servidor envie RCS direto aos aparelhos sem registro; o tráfego passa pelo **RBM Hub (Google Jibe)** e pelas operadoras:
1. Crie um projeto no **Google Cloud** e ative a **RCS Business Messaging API**.
2. Registre sua empresa no **RCS Business Communications Developer Console** (`business-communications.console.google.com`) e crie seu **Agente RBM** (nome, logo, cor, banner, termos, política de privacidade e caso de uso: OTP, Transacional ou Promocional).
3. Baixe a chave JSON da **Service Account** (`https://www.googleapis.com/auth/rcsbusinessmessaging`).
4. **Lançamento em produção:** o agente começa em modo **Sandbox/Test** (envia apenas para números de teste autorizados). Para ir a produção, exige aprovação das operadoras (Vivo/TIM/Claro no Brasil), normalmente intermediada por um **Parceiro Oficial RBM (BSP)**.

### Opção B — Subir seu Servidor Backend conectado a um BSP / CPaaS (Mais rápido para produção)
Você constrói seu próprio **Servidor de Envio, Fila, Webhooks e Painel Admin**, e ele se comunica via REST com um BSP homologado (**Sinch, Infobip, Blip, Zenvia, Twilio, Dígitro**):
- **Vantagens:** aprovação de marca acelerada junto às operadoras brasileiras, faturamento em BRL, fallback automático para SMS/WhatsApp e SLA comercial.
- **Diretório Oficial de Parceiros Google RBM:** consulte e filtre parceiros homologados por região/país (ex.: Brasil) e tipo de solução em [https://rcsforbusiness.google/find-a-partner/](https://rcsforbusiness.google/find-a-partner/).

## 2. Endpoints Oficiais da Google RBM API v1
- **Base URL Global:** `https://rcsbusinessmessaging.googleapis.com`
  - Regionais: `us-rcsbusinessmessaging.googleapis.com`, `europe-rcsbusinessmessaging.googleapis.com`, `asia-rcsbusinessmessaging.googleapis.com`.
- **Autenticação:** OAuth 2.0 Bearer Token (gerado via JWT assinado com a Service Account JSON, escopo `https://www.googleapis.com/auth/rcsbusinessmessaging`).

### Fluxo completo de um disparo seguro
1. **Testers (Sandbox):** antes da aprovação das operadoras, agentes não lançados só podem consultar capacidade e enviar para **Testers** cadastrados (caso contrário a API retorna `403 PERMISSION_DENIED`).
2. **Upload / Pré-cache de Mídia (`v1.files`):**
   - Por URL: `POST /v1/files` com `{ "fileUrl": "...", "thumbnailUrl": "...", "agentId": "..." }`.
   - Binário: `POST /upload/v1/files?agentId=...` com `Content-Type` (`image/jpeg`, `video/mp4`).
3. **Capability Check (antes de enviar):**
   - `GET /v1/phones/{E164}/capabilities?requestId={UUID}&agentId={AGENT_ID}`
   - Se `rbmEnabled: true`, verifique `features` (`RICHCARD_STANDALONE`, `RICHCARD_CAROUSEL`, `ACTION_OPEN_URL`).
   - Se `rbmEnabled: false` ou erro `404`, acione **fallback para SMS** (ex.: via `sms-legal`).
4. **Envio da Mensagem (`agentMessages`) + Expiração (`ttl` / `expireTime`):**
   - `POST /v1/phones/{E164}/agentMessages?messageId={UUID}&agentId={AGENT_ID}`
   - `messageId` garante idempotência (nunca reutilize UUID).
   - `ttl` (ex.: `"60s"`) ou `expireTime` (RFC 3339 UTC) são mutuamente exclusivos e possuem **mínimo de 6 segundos** — úteis para revogar automaticamente e disparar fallback SMS se o usuário estiver offline.
5. **Eventos do Agente (`agentEvents`: `READ` & `IS_TYPING`):**
   - `POST /v1/phones/{E164}/agentEvents?eventId={UUID}&agentId={AGENT_ID}`
   - Payloads: `{ "eventType": "IS_TYPING" }` ou `{ "eventType": "READ", "messageId": "<ID>" }`.
6. **Revogação (se ainda não entregue):**
   - `DELETE /v1/phones/{E164}/agentMessages/{messageId}?agentId={AGENT_ID}`

## 3. Servidor de Webhooks (Recebimento e Assinatura `X-Goog-Signature`)
Configure uma rota `POST /webhooks/rbm` em **HTTPS** válido:
- **Regras obrigatórias:**
  - Responda **`200 OK` imediatamente** (idealmente em < 500ms) e jogue o processamento pesado para uma fila (Redis/BullMQ, RabbitMQ, SQS).
  - **Validação criptográfica (`X-Goog-Signature`):** decodifique em Base64 o campo `message.body` do JSON recebido, calcule o hash **HMAC-SHA512** usando seu `clientToken` como chave secreta, codifique o digest em Base64 e compare em tempo constante com o header `X-Goog-Signature`.
- **Eventos recebidos:**
  - `DELIVERED`: mensagem entregue no aparelho.
  - `READ`: usuário abriu a mensagem.
  - `userMessage.text` ou `suggestionResponse.postbackData`: resposta ou clique em botão do usuário (abre janela conversacional de 24h).
