# Plano Gratuito Máximo & Arquitetura Cloudflare (`$0/mês`)

> **Autor:** Charles Corrêa | **Skill:** `cloudflare-expert` (`v0.0.1-beta.1`)  
> **Fonte oficial:** [Cloudflare Developers](https://developers.cloudflare.com/) • [Cloudflare Plans](https://www.cloudflare.com/plans/)

O plano **Free** da Cloudflare é uma das ofertas mais generosas da infraestrutura moderna quando configurado corretamente. Este guia detalha exatamente o que é **100% gratuito**, onde existem **quotas/limites reais** e o que é **pago** (para evitar surpresas de faturamento).

---

## 1. Matriz Completa do Plano Gratuito vs. Pago

| Produto / Serviço | Incluído no Free (`$0`) | Limite / Quota Gratuita Real | O que exige Plano Pago / Pay-as-you-go |
| :--- | :--- | :--- | :--- |
| **DNS Autoritativo** | Sim | Zonas e registros ilimitados, Anycast global, DNSSEC | Secondary DNS avançado (Enterprise) |
| **Proteção DDoS** | Sim | **Ilimitada (unmetered)** em L3/L4/L7 | SLA customizado / Magic Transit |
| **SSL/TLS Edge & Origin CA** | Sim | Universal SSL gratuito + Origin CA (até 15 anos) | ACM (`$10/mês`) para subdomínios multi-nível (`*.*.dominio.com`) |
| **WAF Custom Rules** | Sim | **5 regras customizadas** por zona + 10.000 eventos/dia em Logs | 20+ regras, Managed Rulesets (Pro `$20/mês`+) |
| **Rate Limiting** | Sim | **1 regra** (10s window por IP, resposta 429) | Regras por header/ASN/path complexo (Pro+) |
| **Bot Fight Mode** | Sim | Proteção básica contra bots conhecidos | Super Bot Fight Mode (Pro+), Bot Management (Enterprise) |
| **Cache & CDN** | Sim | Cache estático padrão, Cache Rules (10 regras) | Polish, Mirage, Tiered Cache avançado/Argo (`$5/mês` + tráfego) |
| **Redirect Rules / Page Rules** | Sim | 10 Redirect Rules (Bulk/Single), 3 Page Rules (legado) | Mais regras em planos Pro/Business |
| **Cloudflare Pages** | Sim | **Sites ilimitados, banda ilimitada**, 500 builds/mês | Concorrência de builds maior (Pro+) |
| **Cloudflare Workers** | Sim | **100.000 req/dia**, 10 ms CPU/req, 100 scripts | Paid (`$5/mês`): 10M req + 30s/5min CPU, Cron Triggers avançados |
| **Cloudflare R2 (Storage)** | Sim | **10 GB/mês**, 1M Class A ops, 10M Class B ops, **Egress `$0`** | Acima da quota gratuita: `$0.015/GB-mês` (Egress continua `$0`) |
| **Cloudflare D1 (SQLite Edge)** | Sim | **5 GB** total, 5M leituras/dia, 100k escritas/dia | Acima da quota (Workers Paid `$5/mês`) |
| **Workers KV** | Sim | **1 GB** storage, 100k leituras/dia, 1k escritas/dia | Acima da quota (Workers Paid) |
| **Queues / Hyperdrive / Durable Objects** | Parcial | Hyperdrive no Free com Workers Free? **Exige Workers Paid (`$5/mês`)** para Queues/DO/Hyperdrive em produção | Requer Workers Paid (`$5/mês`) |
| **Zero Trust (Tunnel + Access)** | Sim | **Túneis `cloudflared` ilimitados**, **até 50 usuários** no Access/WARP | > 50 usuários (Access Standard/Enterprise) |
| **Cloudflare Turnstile** | Sim | Widgets ilimitados (1M chamadas/mês no Free) | Enterprise SLA / analytics estendido |
| **Email Routing** | Sim | Regras de encaminhamento e Workers de entrada gratuitos | Envio SMTP transacional em massa (usar Resend/SES/Postmark) |
| **Cloudflare Stream & Images** | Não (Pago) | Sem tier free permanente de produção (Stream `$5/1000 min`, Images `$5/100k`) |Alternativa Free: armazenar imagens/vídeos estáticos no **R2** (até 10 GB) + Pages/Workers |

> [!IMPORTANT]
> **Regra de ouro contra cobranças acidentais:** R2, D1, KV, Workers Paid e Stream/Images exigem cartão de crédito cadastrado ao ativar planos pay-as-you-go. Antes de habilitar qualquer recurso com cobrança por uso, confirme se a conta está em `Workers Free` e configure alertas de faturamento.

---

## 2. Arquitetura de Referência `$0/mês` (Zero Portas Abertas)

```text
[ Usuário / Browser ]
        │  HTTPS (TLS 1.3 + Universal SSL + Turnstile)
        ▼
[ Cloudflare Edge (Free Tier) ]
  ├── DNS + DNSSEC (Anycast)
  ├── DDoS Unmetered + 5 WAF Custom Rules + 1 Rate Limit Rule
  ├── Cache Rules (Static Assets + HTML seletivo)
  ├── Pages (Frontend SPA/SSG, banda ilimitada)
  ├── Workers + D1 + R2 + KV (APIs serverless + arquivos públicos `$0` egress)
  └── Zero Trust (Access até 50 usuários para /admin)
        │  Saída criptografada outbound-only (QUIC/HTTP2)
        ▼
[ cloudflared Tunnel na VPS / Docker / K8s ]
        │  localhost / rede interna Docker (sem portas 80/443 no firewall!)
        ▼
[ Nginx / Apache / LiteSpeed / App PHP / Python / Node ]
```

### Checklist de Ouro para Maximizar o Free Tier
1. **Substitua Page Rules legadas** por **Cache Rules**, **Redirect Rules** e **Configuration Rules** modernas (muito mais expressivas e separadas por função).
2. **Use `cloudflared` + Origin CA** em vez de expor o IP real da VPS na internet (elimina ataques diretos que contornam o WAF).
3. **Sirva assets pesados pelo R2** com domínio customizado (`cdn.seudominio.com`) + Cache Rule com Edge TTL longo: zero custo de egress até 10 GB/mês e cache na borda.
4. **Proteja `/wp-admin`, `/admin`, Staging e painéis internos com Cloudflare Access** (OTP por e-mail ou Google/GitHub SSO até 50 usuários).
5. **Adicione Turnstile** em formulários públicos (`/login`, `/cadastro`, `/contato`, `/api/auth/*`) para cortar bots sem usar reCAPTCHA.

---

## 3. Anti-Patterns que Quebram o Free Tier

- **Deixar registros `A`/`AAAA` em `DNS Only` (nuvem cinza) para HTTP:** expõe o IP de origem, anula WAF/DDoS/SSL da Cloudflare e invalida a arquitetura Zero Trust.
- **Usar SSL Mode `Flexible`:** a conexão entre Cloudflare e sua origem trafega em HTTP puro (porta 80), gerando risco de interceptação e loops infinitos de redirecionamento. Use sempre **`Full (Strict)`**.
- **Fazer `Cache Everything` em rotas com cookies de sessão (`PHPSESSID`, `laravel_session`, `wordpress_logged_in_`):** pode vazar HTML autenticado de um usuário para outro! Sempre faça bypass de cache quando houver cookie de sessão ou `Authorization`.
- **Proxying de SSH/RDP/FTP em nuvem laranja:** proxy padrão da Cloudflare (Free) só aceita HTTP/HTTPS nas portas padrão; para SSH/RDP/Postgres use **Cloudflare Tunnel (`cloudflared`)** ou `DNS Only` com firewall restrito.
