# Portal Oficial RBM: Partner Console, Design Toolkit, Segurança & Releases

Consolidação das referências oficiais do Google RBM (`developers.google.com/business-communications/rcs-business-messaging`):

## 1. Portais, Console & Registro de Parceiro
- **Developer Console (Agentes, Webhooks, Testers & Service Account):** `https://business-communications.cloud.google.com/?hl=pt-br`
- **Partner Console:** `https://business-communications.cloud.google.com/console/partner-console?hl=pt-br`
- **Carrier Agents (aprovação por operadora):** `https://business-communications.cloud.google.com/console/partner-console/carrier-agents?hl=pt-br`
- **Registro de Parceiro Oficial:** `https://developers.google.com/business-communications/rcs-business-messaging/guides/get-started/register-partner?hl=pt-br#submit-partner-registration-interest-form`
- **Formulário de Interesse de Registro de Parceiro:** `https://docs.google.com/forms/d/e/1FAIpQLSeoMdteaulNq7pQDNJCK5lmnrCEnVKLxoRTPDOg4RiurgDWOw/viewform?hl=pt-br`
- **Visão Geral & Suporte:** `how-it-works`, `support/overview`, `feature-gallery`, `samples`, `reference/rest`, `carriers` e `whats-new/latest-releases`.

## 2. Partner Design Toolkit (Identidade Visual do Agente)
| Ativo | Especificação Oficial | Regras de UI |
|---|---|---|
| **Logo** | **224 × 224 px** | Exibido como quadrado arredondado; centralize o ícone com margem uniforme; evite transparência que quebre no modo escuro. |
| **Banner / Hero Image** | **1440 × 448 px** (proporção **45:14**) | Exibido na tela *Info & opções*; o logo sobrepõe parcialmente o banner — mantenha área segura. |
| **Cor da Marca (Hex)** | Contraste mínimo **4.5:1** contra branco (WCAG 2.0) | Valide antes de submeter para aprovação das operadoras. |

## 3. Segurança de Dados, Termos & Compliance
- **Certificações da Infraestrutura:** **ISO 27001, SOC 2 e SOC 3**, com criptografia **TLS** em trânsito e filtragem automática anti-spam.
- **Políticas (AUP & ToS):** proíbe spam, falsidade ideológica e exige marca/nome/logo legítimos.
- **GDPR / LGPD:** o Google atua como processador (DPA), mas **a empresa remetente é responsável pelo opt-in/consentimento e opt-out**.
- **PSD2 (SCA):** OTPs via RBM vinculados ao número/SIM verificado atendem ao elemento de posse (*possession element*) da diretiva PSD2.

## 4. Limites Técnicos & Atualizações Recentes (Dez/2026)
- **Teto de Payload (`agentMessages` / Rich Cards):** **250 KiB (256.000 bytes)** calculados em bytes UTF-8 serializados.
- **Arquivos (`files.create`):** limite de **100 MiB** pós-processamento; transcodificação no servidor aplica-se **apenas a imagens** (não vídeos/áudio/PDF); thumbnails não são gerados automaticamente se `thumbnailUrl` estiver vazio.
- **Contatos de Parceiro (`Partner.emails`):** suporta tipos `REPORTS` e `ABUSE_NOTIFICATIONS` (ao menos um endereço `REPORTS` é obrigatório).
- **Calendar Action (`CreateCalendarEventAction`):** exige `startTime`, `endTime` e `title`.
- **Tokens de Verificação:** exigência progressiva de tokens de verificação válidos ao solicitar lançamento de agentes em operadoras selecionadas.

## 5. Business Communications Management API (Provisionamento Programático)
Para painéis administrativos e BSPs automatizarem criação de marcas e agentes sem depender apenas do Console web (`https://developers.google.com/business-communications/rcs-business-messaging/guides/management-api/overview?hl=pt-br`):
- **Endpoint Base:** `https://businesscommunications.googleapis.com/v1/`
- **Escopo OAuth 2.0 (Service Account):** `https://www.googleapis.com/auth/businesscommunications`
- **Recursos principais:**
  - `brands`: `POST /v1/brands`, `GET /v1/brands`, `PATCH /v1/brands/{brandId}`, `DELETE /v1/brands/{brandId}`
  - `brands.agents`: `POST /v1/brands/{brandId}/agents`, `GET/PATCH /v1/brands/{brandId}/agents/{agentId}`
  - **Verificação & Lançamento:** `:requestVerification`, `getVerification`, `:requestLaunch`, `getLaunch`
