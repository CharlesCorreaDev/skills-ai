# Protocolo RCS, Aparelhos Compatíveis & Custos

> Fontes: `developers.google.com/business-communications/rcs-business-messaging`, `rcsforbusiness.google/intl/pt_br/`, `support.google.com/messages/answer/7189714`, `android.com/get-the-message/`, `sinch.com`, `tecnoblog.net`.

## 1. O que é RCS e como funciona
- **RCS (Rich Communication Services)** é o padrão sucessor do SMS/MMS definido pela **GSMA (Universal Profile)** e operado via nuvem **Google Jibe** / operadoras.
- Ao contrário do SMS (160 caracteres, sem mídia rica nem confirmação de leitura), o RCS trafega sobre dados móveis/Wi-Fi e oferece:
  - **Marca verificada:** logotipo, nome da empresa, selo de verificação e cores da marca no cabeçalho.
  - **Mídia rica:** imagens em alta resolução, vídeos, PDFs, áudio e cartões interativos.
  - **Interatividade:** botões de resposta rápida (*Suggested Replies*) e ações (*Open URL*, *Dial*, *View Location*, *Share Location*, *Create Calendar Event*).
  - **Telemetria:** recibos de entrega (`DELIVERED`) e leitura (`READ`), além de indicador de digitação.
- **Segurança:** Mensagens P2P no Google Mensagens usam criptografia ponta a ponta; mensagens **RBM (A2P/empresas)** usam criptografia em trânsito (TLS) entre seu servidor, Google Jibe/operadora e o aparelho, com identidade verificada do agente.

## 2. Quais aparelhos funcionam com RCS?
| Plataforma | Requisitos | Como ativar / Observações |
|---|---|---|
| **Android** | Android 8.0+ com app **Google Mensagens** (padrão na maioria dos fabricantes) | *Google Mensagens → Foto do perfil → Configurações do app → Chats RCS → Ativar*. Funciona via operadora ou diretamente via nuvem Google Jibe. |
| **iPhone (iOS)** | **iOS 18+** (iPhone XS, XR e superiores) | *Ajustes → Apps → Mensagens → Mensagens RCS*. **Depende de habilitação da operadora.** |
| **Operadoras no Brasil** | **Vivo, TIM e Claro** | Todas as três grandes operadoras brasileiras já oferecem suporte nativo tanto para Android quanto para iOS 18+, cobrindo >140 milhões de dispositivos no país. |
| **Aparelhos sem RCS** | Feature phones, iOS < 18, Android sem Google Mensagens ou usuário sem dados/RCS desligado | O fluxo deve checar `capabilities` antes e aplicar **fallback automático para SMS** (integrável com `sms-legal`). |

## 3. Custos e Modelos de Cobrança (RBM Billing)
O Google RBM consolida a cobrança em duas categorias principais (e o preço unitário final depende do **rate card** da operadora local via parceiro/BSP homologado):

1. **Non-Conversational (antigos *Basic* e *Single Message*):**
   - **Uso:** disparos unidirecionais (OTP/2FA, alertas transacionais, boletos/Pix, avisos promocionais sem expectativa de diálogo).
   - **Cobrança:** **por mensagem entregue** (`per delivered message`). Mesmo usando Rich Card ou imagem, o agente classificado como *Non-conversational* paga por evento entregue.
2. **Conversational (Janela de 24 horas):**
   - **Uso:** atendimento ao cliente, chatbots, vendas assistidas, suporte com ida e volta.
   - **Cobrança:** **taxa fixa por sessão de 24h** aberta quando há resposta entre agente e usuário. Dentro da janela de 24h, múltiplas mensagens trocadas não geram cobrança individual extra. Se o usuário **não responder** em 24h, a mensagem inicial é cobrada como entrega individual.
3. **Custos operacionais adicionais a considerar:**
   - **Taxa de homologação/mensalidade do BSP (Agregador):** Sinch, Infobip, Blip, Zenvia, Twilio ou Dígitro podem cobrar plataforma + margem por mensagem/sessão em BRL ou USD.
   - **Fallback SMS:** se o usuário não tiver RCS ativo, o disparo cai para SMS tradicional (custo de SMS padrão).
   - **Mídia hospedada:** imagens/vídeos de Rich Cards precisam estar em CDN HTTPS pública com baixa latência.
