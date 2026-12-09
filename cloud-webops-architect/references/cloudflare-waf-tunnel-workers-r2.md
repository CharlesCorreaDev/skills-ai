# 🟠 Cloudflare Completo: DNS, WAF, Zero Trust Tunnel, Workers, R2 & Hyperdrive

> **Autor:** Charles Corrêa · **Versão:** `0.0.3-beta.1` · **Docs Oficiais:** [developers.cloudflare.com](https://developers.cloudflare.com/)

A **Cloudflare** atua como camada unificada de **borda, segurança, DNS, rede privada Zero Trust e compute serverless** na frente de qualquer nuvem ou VPS (AWS, GCP, Azure, OCI, Magalu Cloud, Hostinger, Kubernetes).

---

## 1. SSL/TLS, DNS & Hardening de Origem (Regra de Ouro)

| Configuração | Modo Recomendado | Por Que |
| :--- | :--- | :--- |
| **Modo SSL/TLS** | **`Full (strict)`** *(nunca `Flexible`!)* | `Flexible` envia tráfego da Cloudflare para sua origem em HTTP puro e gera loops de redirect; **`Full (strict)`** exige certificado válido na origem (Let's Encrypt ou **Cloudflare Origin CA** gratuito de até 15 anos). |
| **Authenticated Origin Pulls** | Ativo | Garante mTLS entre a Cloudflare e seu Nginx/Apache/LiteSpeed/Caddy para ninguém burlar o WAF acessando o IP real direto. |
| **Firewall da Origem** | Apenas IPs da Cloudflare + VPN | Bloqueie portas `80`/`443` para `0.0.0.0/0` no firewall do servidor, permitindo apenas os ranges oficiais da Cloudflare (ou elimine portas abertas usando **Cloudflare Tunnel**). |
| **DNS & E-mail** | Proxy laranja (`Proxied`) + `DNSSEC` + `CAA` | `CAA` (`0 issue "pki.goog"`, `0 issue "letsencrypt.org"`) restringe emissão de certificados; proteja subdomínios de API/admin e configure `SPF`/`DKIM`/`DMARC`. |

---

## 2. WAF, DDoS, Rate Limiting & Cache Rules

- **WAF Custom Rules:** Crie regras bloqueando ou desafiando padrões de abuso (`/wp-login.php`, `/xmlrpc.php`, user-agents de scanners, países inesperados em rotas `/admin`).
- **Rate Limiting:** Limite `/login`, `/api/auth/*` e endpoints de webhook/checkout por IP/ASN antes que atinjam PHP-FPM, Node ou o banco de dados.
- **Cache Rules & Tiered Cache:**
  - Faça *Bypass* explícito em rotas autenticadas (`/admin/*`, `/api/*`, cookies de sessão);
  - Cacheie assets estáticos e respostas públicas imutáveis (`Cache-Control: public, max-age=31536000, immutable` ou `stale-while-revalidate`);
  - Use **Cloudflare Images / Polish** para otimização automática WebP/AVIF.

---

## 3. Cloudflare Zero Trust & Tunnel (`cloudflared`)

O **`cloudflared`** abre uma conexão criptografada **de saída** da sua VM, Docker/Kiri ou cluster Kubernetes até a borda da Cloudflare — permitindo publicar apps web, painéis internos (Admin, Grafana, PHPMyAdmin, pgAdmin, K8s) e até **SSH/RDP sem abrir nenhuma porta de entrada no roteador/firewall**:

```bash
# Autenticar, criar túnel e validar configuração (modelo em templates/cloudflared-tunnel.yml):
cloudflared tunnel login
cloudflared tunnel create prod-webops
cloudflared tunnel route dns prod-webops app.exemplo.com
cloudflared tunnel --config templates/cloudflared-tunnel.yml run prod-webops
```

- Combine com **Cloudflare Access** (Zero Trust) para exigir login Google/GitHub/Microsoft Entra + MFA na borda antes de sequer encaminhar a requisição para ferramentas internas.

---

## 4. Workers, Pages, R2, D1, KV & Hyperdrive

| Produto | Caso de Uso Principal | CLI / Integração |
| :--- | :--- | :--- |
| **Workers & Pages** | Funções/apps na borda (V8 Isolates, cold start ~0 ms), SSR, gateways de API e roteamento edge. | `npx wrangler deploy` / `wrangler dev` |
| **Cloudflare R2** | Armazenamento de objetos **compatível com API S3** com **egress gratuito (zero taxa de saída)** — ideal para backups de banco (`sql-expert`), mídias, arquivos Parquet (Flow PHP) e assets estáticos. | `wrangler r2 bucket create` / SDK S3 |
| **Hyperdrive** | **Connection Pooling global na borda** para PostgreSQL e MySQL hospedados fora da Cloudflare (AWS/GCP/Magalu/VPS), reduzindo latência de handshake TCP/TLS. | `wrangler hyperdrive create` |
| **D1 / KV / Queues** | D1 (SQLite serverless na borda), KV (leitura global ultra-rápida) e Queues (filas assíncronas). | `wrangler d1` / `wrangler kv` |
| **Terraform Provider** | Gerencie zonas DNS, regras WAF, Tunnels, Access e R2 como código (IaC). | `cloudflare/cloudflare` |
