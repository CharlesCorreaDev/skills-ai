# DNS, SSL/TLS, WAF, DDoS & Cache Rules (Free Tier)

> **Autor:** Charles Corrêa | **Skill:** `cloudflare-expert` (`v0.0.1-beta.1`)

Guia operacional para blindar e acelerar domínios no **plano Free** da Cloudflare seguindo as melhores práticas de rede, criptografia e segurança de borda.

---

## 1. DNS Autoritativo & DNSSEC

### Regras de Proxy (`Proxied` vs `DNS Only`)
| Tipo de Registro | Nuvem Laranja (`Proxied`) | Nuvem Cinza (`DNS Only`) | Motivo |
| :--- | :--- | :--- | :--- |
| `A` / `AAAA` / `CNAME` (Web HTTP/S) | **Sim (Recomendado)** | Apenas se usar CDN externa | Ativa WAF, DDoS, SSL Edge e Cache |
| `MX` | Não aplicável | **Sempre DNS Only** | Tráfego SMTP não passa pelo proxy HTTP |
| `TXT` (SPF, DKIM, DMARC, ACME) | Não aplicável | **Sempre DNS Only** | Registros de verificação e e-mail |
| `CNAME` apontando para Tunnel (`*.cfargotunnel.com`) | **Sim (obrigatório)** | Não | O túnel exige proxy ativo |
| Subdomínios de FTP/SSH/Banco direto | Não (porta bloqueada) | Sim ou **use `cloudflared`** | Proxy Free só encaminha portas HTTP/HTTPS |

### Portas HTTP/HTTPS Aceitas pelo Proxy Free
- **HTTP:** `80`, `8080`, `8880`, `2052`, `2082`, `2086`, `2095`
- **HTTPS:** `443`, `2053`, `2083`, `2087`, `2096`, `8443`

### DNSSEC & Email Auth (`SPF` + `DKIM` + `DMARC`)
- Ative **DNSSEC** em **DNS > Settings** e copie o registro `DS` para o registrador (Registro.br, Namecheap, Porkbun, GoDaddy).
- Publique sempre `TXT` de **SPF** (`v=spf1 ... -all`), **DKIM** e **DMARC** (`_dmarc.seudominio.com` com `v=DMARC1; p=quarantine;` ou `p=reject;`) mesmo se o domínio **não enviar e-mails** (`v=spf1 -all`).

---

## 2. SSL/TLS: Nunca use `Flexible`

| Modo SSL/TLS | Segurança | Quando usar |
| :--- | :--- | :--- |
| `Off` | Nenhuma | Nunca |
| `Flexible` | **Inseguro** | **Nunca em produção** (tráfego origem em HTTP + loops 301) |
| `Full` | Média | Apenas temporariamente se origem tiver cert auto-assinado |
| **`Full (Strict)`** | **Máxima (Padrão)** | **Sempre.** Origem com certificado **Origin CA** (15 anos) ou **Let's Encrypt** válido |

### Origin CA Gratuito (15 anos)
1. No painel Cloudflare: **SSL/TLS > Origin Server > Create Certificate**.
2. Gere chave RSA/ECDSA para `seudominio.com` e `*.seudominio.com` com validade de **15 anos**.
3. Instale o `.pem` e `.key` no Nginx/Apache/LiteSpeed/Caddy (ou use `cloudflared` apontando para HTTP local quando dentro da mesma máquina).
4. Habilite:
   - **Always Use HTTPS:** `On`
   - **Minimum TLS Version:** `TLS 1.2`
   - **TLS 1.3:** `On`
   - **Automatic HTTPS Rewrites:** `On`
   - **Authenticated Origin Pulls (mTLS):** opcional para garantir que só a Cloudflare conecte na porta `443` da origem.

---

## 3. WAF Free: Otimizando as 5 Regras Customizadas

No plano Free você tem **5 Custom Rules**. Combine condições com `or` dentro de uma mesma regra para economizar slots!

### Sugestão de 5 Regras de Alto Impacto

1. **Regra 1 — Bloquear Países/ASNs abusivos ou acesso direto indesejado (exceto bots bons)**
   ```text
   (not cf.client.bot and ip.geoip.country in {"XX" "YY"})
   ```
   Ação: `Managed Challenge` (preferível a `Block` para evitar falsos positivos).

2. **Regra 2 — Proteger Painéis Admin e Login (`/wp-login.php`, `/admin`, `/xmlrpc.php`)**
   ```text
   (http.request.uri.path contains "/wp-login.php" or http.request.uri.path eq "/xmlrpc.php")
   ```
   Ação: `Block` para `xmlrpc.php` ou `Managed Challenge` para `/wp-login.php` (melhor ainda: proteja `/admin` com **Cloudflare Access**).

3. **Regra 3 — Bloquear Path Traversal, Arquivos Sensíveis e Scanners**
   ```text
   (http.request.uri.path contains "/.env" or http.request.uri.path contains "/.git" or http.request.uri.path contains "/wp-config.php" or http.request.uri.path contains "/phpmyadmin")
   ```
   Ação: `Block`.

4. **Regra 4 — Exigir User-Agent válido em APIs/Rotas críticas**
   ```text
   (http.request.uri.path starts_with "/api/" and len(http.user_agent) eq 0)
   ```
   Ação: `Block`.

5. **Regra 5 — Permitir Webhooks oficiais (Allowlist / Skip)**
   ```text
   (http.request.uri.path starts_with "/webhooks/mercadopago" or http.request.uri.path starts_with "/webhooks/stripe")
   ```
   Ação: `Skip` (Super Bot Fight / Security Level / Rate Limiting conforme necessário).

### Rate Limiting Rule (1 Regra Gratuita)
Proteja login/checkout contra brute-force:
- **Expressão:** `(http.request.uri.path eq "/login" or http.request.uri.path eq "/api/auth/login") and http.request.method eq "POST"`
- **Threshold:** `10 requests` em `10 seconds` por IP
- **Ação:** `Block` por `10 seconds` (HTTP `429`)

---

## 4. Cache Rules & Performance (Free)

- **Regra 1 — Bypass em Área Logada / Admin / API dinâmica:**
  - Expressão: `(http.cookie contains "wordpress_logged_in_" or http.cookie contains "PHPSESSID" or http.cookie contains "laravel_session" or http.request.uri.path starts_with "/api/" or http.request.uri.path starts_with "/admin")`
  - Cache eligibility: **`Bypass cache`**
- **Regra 2 — Cache Agressivo para Assets Versionados:**
  - Expressão: `(http.request.uri.path.extension in {"css" "js" "png" "jpg" "jpeg" "webp" "avif" "woff2" "svg" "ico"})`
  - Edge TTL: `1 month` (respeitando ou sobrescrevendo `Cache-Control` conforme versionamento por hash).
- **Compression:** Brotli + Gzip ativos automaticamente na borda.
- **HTTP/3 (QUIC) + 0-RTT:** Habilite em **Speed > Optimization > Protocol Optimization** (cuidado com 0-RTT em endpoints não idempotentes; normalmente seguro para GET/estáticos).

> [!TIP]
> Verifique `cf-cache-status` nos headers de resposta: `HIT` (servido da borda), `MISS` (buscado na origem e cacheado), `DYNAMIC` (não cacheável por padrão), `BYPASS` (regra explícita de bypass).
