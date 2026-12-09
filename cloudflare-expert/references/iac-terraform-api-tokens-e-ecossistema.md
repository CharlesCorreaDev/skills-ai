# IaC (Terraform), API Tokens, CLI & Ecossistema Integrado

> **Autor:** Charles Corrêa | **Skill:** `cloudflare-expert` (`v0.0.1-beta.1`)  
> **Documentação Oficial:** [Cloudflare Developers](https://developers.cloudflare.com/) • [API v4 Docs](https://developers.cloudflare.com/api/) • [Terraform Provider](https://developers.cloudflare.com/terraform/)

---

## 1. Segurança de API Tokens (Scoped Tokens vs. Global API Key)

- **Nunca use a Global API Key** em scripts, CI/CD, Terraform ou agentes de IA.
- Crie **API Tokens com Privilégio Mínimo (Scoped Tokens)** em **My Profile > API Tokens**:
  - **DNS/SSL para Certbot ou IaC:** `Zone:DNS:Edit`, `Zone:Zone:Read` restrito apenas à zona alvo.
  - **Deploy Workers/Pages (CI/CD):** `Account:Cloudflare Workers Scripts:Edit`, `Account:Cloudflare Pages:Edit`, `Account:D1:Edit`, `Account:Workers R2 Storage:Edit`.
  - **Restrição por IP e TTL:** sempre que possível, restrinja o token aos IPs do runner/servidor e defina data de expiração.

---

## 2. Terraform (`cloudflare/cloudflare`)

```hcl
terraform {
  required_providers {
    cloudflare = {
      source  = "cloudflare/cloudflare"
      version = "~> 5.0"
    }
  }
}

provider "cloudflare" {
  # Leia CLOUDFLARE_API_TOKEN do ambiente; nunca hardcoded!
}
```
- **Importar zona existente:** use `cf-terraforming` (`cf-terraforming generate --zone $ZONE_ID --resource-type cloudflare_dns_record`) para evitar drift ao adotar IaC em domínios já configurados.

---

## 3. Diagnóstico Rápido com `cf_doctor.py`

A skill inclui o utilitário multiplataforma [scripts/cf_doctor.py](../scripts/cf_doctor.py) (somente leitura, sem credenciais obrigatórias):
```bash
# Verificar DNS, headers Cloudflare (cf-ray / cf-cache-status), TLS e HTTP/3
python cloudflare-expert/scripts/cf_doctor.py --domain exemplo.com.br

# Saída estruturada em JSON para automação e CI
python cloudflare-expert/scripts/cf_doctor.py --domain exemplo.com.br --json
```

---

## 4. Integração com o Ecossistema de Skills

| Skill Integrada | Quando Acionar em Conjunto | Link |
| :--- | :--- | :--- |
| **`cloud-webops-architect`** | Provisionar VPS/Cloud, tuning de Nginx/Apache/LiteSpeed, firewall UFW/nftables + DNS | [SKILL.md](../../cloud-webops-architect/SKILL.md) |
| **`docker-master`** | Rodar `cloudflared` em Docker/Compose sem expor portas no host | [SKILL.md](../../docker-master/SKILL.md) |
| **`kubernetes-master`** | Ingress, Gateway API, `cloudflared` Deployment/DaemonSet e ExternalDNS no K8s | [SKILL.md](../../kubernetes-master/SKILL.md) |
| **`sql-expert`** | Modelagem D1 (SQLite), otimização de queries no Hyperdrive e LGPD | [SKILL.md](../../sql-expert/SKILL.md) |
| **`mcp-builder`** | Construir MCP Servers hospedados em Cloudflare Workers (SSE/Streamable HTTP) | [SKILL.md](../../mcp-builder/SKILL.md) |
| **`code-mode-builder`** | Executar Code Mode / tool calling compacto em Workers ou sandboxes | [SKILL.md](../../code-mode-builder/SKILL.md) |
| **`git-master`** | Pipelines GitHub Actions de deploy Pages/Workers com `wrangler` + SemVer | [SKILL.md](../../git-master/SKILL.md) |
| **`web-navigator-pro`** | Testar fluxos reais com Turnstile, Access e headers de cache no navegador | [SKILL.md](../../web-navigator-pro/SKILL.md) |

---

## 5. Catálogo Oficial Cloudflare (`developers.cloudflare.com`)

- **Visão Geral & Planos:** https://developers.cloudflare.com/
- **DNS & DNSSEC:** https://developers.cloudflare.com/dns/
- **SSL/TLS & Origin CA:** https://developers.cloudflare.com/ssl/
- **WAF, DDoS & Rate Limiting:** https://developers.cloudflare.com/waf/
- **Cache Rules & CDN:** https://developers.cloudflare.com/cache/
- **Cloudflare Tunnel (`cloudflared`):** https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/
- **Cloudflare Access (Zero Trust):** https://developers.cloudflare.com/cloudflare-one/applications/
- **Workers & Pages:** https://developers.cloudflare.com/workers/ • https://developers.cloudflare.com/pages/
- **R2, D1, KV, Queues, Hyperdrive:** https://developers.cloudflare.com/r2/ • https://developers.cloudflare.com/d1/ • https://developers.cloudflare.com/kv/
- **Turnstile & Email Routing:** https://developers.cloudflare.com/turnstile/ • https://developers.cloudflare.com/email-routing/
- **Terraform & API v4:** https://developers.cloudflare.com/terraform/ • https://developers.cloudflare.com/api/
