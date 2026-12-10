# Tipos de Interação, Campanhas & Payloads Oficiais RBM

## 1. Casos de Uso & Campanhas de Alta Conversão
1. **Autenticação & Segurança (OTP / 2FA):** códigos de verificação com logotipo oficial da marca (aumenta confiança vs SMS anônimo).
2. **Transacional & Financeiro:** segunda via de boleto/Pix com botão **"Copiar código Pix"** ou **"Abrir fatura"**, alertas de fraude com botões **"Fui eu"** / **"Não reconheço"**.
3. **Logística & Rastreamento:** atualizações de pedido com Rich Card, foto do produto e link de rastreio em tempo real.
4. **E-commerce & Varejo (Carousel):** vitrine horizontal de até **10 cards** com imagem, preço e CTA direto para checkout.
5. **Agendamento & Serviços:** confirmação de consulta/entrega com ação nativa de adicionar ao calendário (`createCalendarEventAction`).
6. **Atendimento Conversacional:** triagem interativa via *Suggested Replies* antes de transferir para atendente humano.

## 2. Payloads Oficiais (`contentMessage`)

### A. Texto simples + Chips de Resposta Sugerida (`suggestions`)
```json
{
  "contentMessage": {
    "text": "Olá! Seu pedido #4821 saiu para entrega. Deseja acompanhar?",
    "suggestions": [
      {
        "reply": {
          "text": "Sim, rastrear",
          "postbackData": "TRACK_ORDER_4821"
        }
      },
      {
        "action": {
          "text": "Abrir site",
          "postbackData": "OPEN_PORTAL",
          "openUrlAction": { "url": "https://loja.exemplo.com/pedido/4821" }
        }
      }
    ]
  }
}
```

### B. Rich Card Standalone (`richCard.standaloneCard`)
```json
{
  "contentMessage": {
    "richCard": {
      "standaloneCard": {
        "cardOrientation": "VERTICAL",
        "cardContent": {
          "title": "Fatura fechada — R$ 189,90",
          "description": "Vencimento em 15/12. Pague com Pix ou cartão em 1 clique.",
          "media": {
            "height": "MEDIUM",
            "contentInfo": {
              "fileUrl": "https://cdn.exemplo.com/banner-fatura.png",
              "forceRefresh": false
            }
          },
          "suggestions": [
            {
              "action": {
                "text": "Pagar agora",
                "postbackData": "PAY_INVOICE_12",
                "openUrlAction": { "url": "https://pagar.exemplo.com/12" }
              }
            },
            {
              "reply": {
                "text": "Falar com suporte",
                "postbackData": "SUPPORT_HANDOFF"
              }
            }
          ]
        }
      }
    }
  }
}
```

### C. Carousel (`richCard.carouselCard`)
- Contém entre **2 e 10** `cardContents` com `cardWidth` (`SMALL` ou `MEDIUM`), cada um com `title` (≤ 200 chars), `description` (≤ 2000 chars), `media` e até 4 `suggestions`.

### Limites importantes da especificação RBM
- **Texto de botão (`text`):** máx. 25 caracteres.
- **Mídia:** URL HTTPS pública (JPEG, PNG, GIF, MP4/H.264), tamanho recomendado ≤ 10 MB para carregamento rápido.
- **Chips por mensagem/card:** até 11 chips na barra inferior (`contentMessage.suggestions`) e até 4 botões dentro de cada card.
- **Ações nativas suportadas (`action`):**
  - `openUrlAction`: abre link no navegador ou WebView.
  - `dialAction`: abre discador com número E.164 (`phoneNumber`).
  - `viewLocationAction`: abre mapa com `latLong` (`latitude`, `longitude`) ou `query`.
  - `createCalendarEventAction`: cria evento na agenda (`startTime`, `endTime`, `title`, `description`).
- **Expiração (`ttl` / `expireTime`):** use `ttl: "60s"` (mínimo 6s) ou `expireTime` (UTC RFC 3339) no corpo raiz do `agentMessages` para revogar mensagens não entregues e acionar fallback SMS.
