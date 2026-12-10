# Arquitetura de Painel Administrativo de RCS

Guia completo para construir um painel web de administração, disparos, campanhas e atendimento RCS.

## 1. Módulos Essenciais do Painel
1. **Gestão de Agentes & Credenciais:**
   - Cadastro de `agentId`, região (`global`/`us`/`europe`), modo (`RBM_DIRECT` ou `BSP`), Service Account JSON / API Token **criptografados em repouso** (AES-256-GCM ou Bitwarden Secrets Manager).
   - Cadastro de números de teste (Sandbox) e status de homologação por operadora.
2. **Construtor Visual de Templates (Rich Card & Carousel):**
   - Preview em tempo real (mockup Android Google Mensagens + iOS).
   - Validador automático de limites (25 chars em botões, 2–10 cards no carrossel, URL HTTPS válida de mídia).
   - Definição obrigatória de **texto de fallback SMS** associado ao template.
3. **Motor de Campanhas & Filas (Workers):**
   - Upload de audiência (CSV/API) com higienização DDI+DDD E.164 antes do enfileiramento.
   - Worker em lotes: `capabilityCheck` → se RCS ativo, envia `agentMessages`; se inativo, roteia para fila SMS (`sms-legal` / BSP).
   - Controle de taxa (*rate limiting* / *throttling*) por segundo e janela horária LGPD/ANATEL.
4. **Inbox / Atendimento Conversacional (24h):**
   - Recebe `userMessage` e `suggestionResponse` via Webhook e exibe em chat em tempo real (WebSocket/SSE).
   - Mostra cronômetro da **janela conversacional de 24h** para evitar cobrança extra fora da janela.
5. **Analytics, Custos & Auditoria:**
   - Funil por campanha: *Enviadas → Entregues (`DELIVERED`) → Lidas (`READ`) → Cliques (`postbackData`) → Fallback SMS*.
   - Estimativa de custo em tempo real separando *Non-Conversational*, *Sessões Conversacionais 24h* e *Fallback SMS*.
   - RBAC (Admin, Operador de Campanha, Atendente, Auditor) + trilha de auditoria LGPD (opt-in / opt-out `STOP`).

## 2. Modelagem Mínima de Banco de Dados (SQL)
```sql
CREATE TABLE rcs_agents (
  id UUID PRIMARY KEY,
  name VARCHAR(120) NOT NULL,
  provider VARCHAR(32) NOT NULL, -- 'google_rbm' | 'sinch' | 'infobip' | 'blip'
  agent_id VARCHAR(128) NOT NULL,
  billing_mode VARCHAR(24) NOT NULL, -- 'non_conversational' | 'conversational'
  encrypted_credentials TEXT NOT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE rcs_campaigns (
  id UUID PRIMARY KEY,
  agent_id UUID REFERENCES rcs_agents(id),
  name VARCHAR(150) NOT NULL,
  template_json JSONB NOT NULL,
  sms_fallback_text TEXT,
  status VARCHAR(24) DEFAULT 'draft',
  scheduled_at TIMESTAMP
);

CREATE TABLE rcs_messages (
  id UUID PRIMARY KEY, -- usado como messageId na API RBM
  campaign_id UUID REFERENCES rcs_campaigns(id),
  msisdn VARCHAR(20) NOT NULL, -- E.164 ex: +5551999999999
  channel VARCHAR(10) NOT NULL, -- 'rcs' | 'sms'
  status VARCHAR(24) NOT NULL, -- 'queued' | 'sent' | 'delivered' | 'read' | 'failed'
  postback_data VARCHAR(120),
  delivered_at TIMESTAMP,
  read_at TIMESTAMP
);
```
