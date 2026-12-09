# Turnstile, Email Routing, Cloudflare Images & Stream

> **Autor:** Charles Corrêa | **Skill:** `cloudflare-expert` (`v0.0.1-beta.1`)

Guia prático para **Turnstile (Anti-Bot gratuito)**, **Email Routing (gratuito)** e serviços de mídia (**Images / Stream — pagos**, com alternativas gratuitas usando R2).

---

## 1. Cloudflare Turnstile (Substituto Gratuito do reCAPTCHA)

- **Custo:** Gratuito (até 1 milhão de chamadas/mês no Free; widgets ilimitados).
- **Vantagem:** Sem quebra-cabeças irritantes na maioria dos casos (modo *Managed*, *Non-Interactive* ou *Invisible*) e compatível com LGPD/GDPR sem rastreamento publicitário.

### Frontend (Widget HTML/JS)
```html
<script src="https://challenges.cloudflare.com/turnstile/v0/api.js" async defer></script>
<form method="POST" action="/api/contato">
  <!-- Seus campos -->
  <div class="cf-turnstile" data-sitekey="SEU_SITE_KEY"></div>
  <button type="submit">Enviar</button>
</form>
```

### Validação Obrigatória no Backend (`siteverify`)
> [!CAUTION]
> **Nunca** confie apenas no widget no frontend! O backend **deve** validar o token `cf-turnstile-response` junto à API da Cloudflare usando `SECRET_KEY`.

```php
// Exemplo PHP (cURL)
$ch = curl_init('https://challenges.cloudflare.com/turnstile/v0/siteverify');
curl_setopt_array($ch, [
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_POST => true,
    CURLOPT_POSTFIELDS => http_build_query([
        'secret'   => getenv('TURNSTILE_SECRET_KEY'),
        'response' => $_POST['cf-turnstile-response'] ?? '',
        'remoteip' => $_SERVER['REMOTE_ADDR'] ?? '',
    ]),
]);
$result = json_decode(curl_exec($ch), true);
if (empty($result['success'])) {
    http_response_code(403);
    exit('Verificação anti-bot falhou.');
}
```
- **Chaves de teste oficiais:**
  - Sitekey sempre passa: `1x00000000000000000000AA` | Secret sempre passa: `1x0000000000000000000000000000000AA`
  - Sitekey sempre falha: `2x00000000000000000000AB` | Secret sempre falha: `2x0000000000000000000000000000000AA`

---

## 2. Cloudflare Email Routing (Gratuito)

Permite criar endereços personalizados (`contato@seudominio.com`, `suporte@seudominio.com`) e encaminhar para caixas existentes (Gmail, Outlook, Proton) ou processar e-mails recebidos com **Email Workers**.

### O que o Email Routing FAZ vs. NÃO FAZ
- **Faz (Grátis):**
  - Receber e encaminhar e-mails (Catch-all ou endereços específicos).
  - Processar e-mails entrantes via **Email Workers** (parsear anexos, abrir ticket no CRM, notificar Slack/Discord).
  - Configura automaticamente `MX` e `SPF` da Cloudflare.
- **NÃO faz:**
  - **Não é servidor SMTP de envio transacional/marketing** (para enviar e-mails como `no-reply@seudominio.com` pela sua aplicação, integre Resend, Amazon SES, Postmark, Mailgun ou Brevo e adicione os registros `SPF`/`DKIM` deles no DNS).

---

## 3. Cloudflare Images & Cloudflare Stream (Pagos + Alternativa Free)

| Serviço | Modelo de Preço | Alternativa `$0/mês` no Free Tier |
| :--- | :--- | :--- |
| **Cloudflare Images** | `$5/mês` por 100k imagens armazenadas + `$1/100k` entregas (ou Image Transformations em Pro/Images) | Otimizar em build/upload para **WebP/AVIF** e servir via **R2 (10 GB Free, `$0` egress)** + domínio customizado com Cache Rule |
| **Cloudflare Stream** | `$5/mês` por 1.000 minutos armazenados + `$1/1.000 min` entregues (HLS/DASH adaptativo + player) | Para vídeos curtos/estáticos de baixa escala, servir MP4/HLS pré-codificado via **R2** (respeitando 10 GB / 10M Class B reads gratuitos) |

> [!TIP]
> Se o projeto exigir redimensionamento dinâmico on-the-fly (`?width=800&format=webp`) sem contratar Cloudflare Images, avalie pré-gerar 2–3 breakpoints no upload (thumb, medium, full) e gravar no **R2** — custo zero até 10 GB!
