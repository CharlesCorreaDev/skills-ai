# Catálogo e Guia de Subdomínios e DDNS Gratuitos para Gravewright VTT

[English](../../docs/en/free-subdomains-ddns.md) · [Documentação Geral](../README.pt-BR.md)

Este documento reúne os 13 principais serviços de **subdomínios gratuitos, DNS dinâmico (DDNS) e redes Mesh** recomendados para hospedar o **Gravewright VTT** em instâncias de nuvem gratuita (Oracle Cloud Always Free, AWS Free Tier, Azure Free e GCP Free Tier) ou em servidores locais.

---

## 🏆 Tabela Comparativa de Serviços

| Serviço | Domínio / Extensões | Limite Grátis | Renovação | API / Automação | Destaque |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **DuckDNS** | `.duckdns.org` | 5 subdomínios | Permanente | `curl` / Token URL | Mais simples e direto com Certbot |
| **Dynu** | `.ddns.free.nf` e dezenas de outras | Múltiplos | Permanente | API REST / Client Linux | Estabilidade, sem expiração manual |
| **FreeDNS (Afraid.org)** | Milhares da comunidade | Até 5 subdomínios | Permanente | Script / Wget / Curl | Variedade enorme de extensões |
| **dynv6** | `.dynv6.net`, `.v6.rocks`, etc. | Ilimitado | Permanente | API REST, TSIG, DNSSEC | Suporte IPv4 + IPv6 moderno |
| **DDNS Grátis** | `.ddnsgratis.com.br`, `.meudvr.space` | Múltiplos | Permanente | Cliente Linux/Windows | Serviço brasileiro, baixa latência |
| **YDNS** | `.ydns.io` | Ilimitado | Permanente | API Aberta, DNSSEC | Minimalista e focado em privacidade |
| **ClouDNS** | `.cloudns.net` e compartilhados | 1 zona / 4 registros | Permanente | API Completa | DNS gerenciado com Anycast |
| **deSEC** | `.dedyn.io` | 2 subdomínios | Permanente | API REST / DNSSEC nativo | Sem fins lucrativos, alta segurança |
| **EU.org** | `.eu.org` | Múltiplos | Permanente | Delegação completa NS | Permite usar Cloudflare como DNS |
| **DNSExit** | `.dnsexit.com` | Vários | Permanente | API / Clientes | Tradicional, redirecionamento de URL |
| **ChangeIP** | Várias extensões | 1 a 7 hosts | Permanente | Scripts de roteador | Tradicional e compatível com roteadores |
| **No-IP** | `.ddns.net`, `.zapto.org`, etc. | 3 subdomínios | Renovar a cada 30 dias | DUC Client / Script | Pioneiro (requer clique mensal) |
| **Tailscale / ZeroTier** | Nomes MagicDNS / Mesh IP | Grátis até 100/25 nós | Permanente | CLI Nativa | Não precisa abrir portas ou IP público |

---

## 1. Detalhamento dos Provedores e Scripts de Atualização

### 1.1. DuckDNS (duckdns.org)
- **Como funciona:** Você faz login com GitHub/Google, escolhe um subdomínio (ex: `minhamesa.duckdns.org`) e obtém seu token secreto.
- **Script Cron de atualização de IP no Linux:**
  ```bash
  echo '*/5 * * * * curl -s "https://www.duckdns.org/update?domains=minhamesa&token=SEU_TOKEN_AQUI&ip=" >/dev/null 2>&1' | crontab -
  ```
- **Ideal para:** Instalação rápida do Gravewright com Certbot Let's Encrypt.

---

### 1.2. Dynu (dynu.com)
- **Vantagens:** Um dos serviços mais estáveis da internet. Não exige confirmação mensal por e-mail no plano gratuito.
- **Suporte:** Registros A, AAAA, CNAME e porta web redirection.
- **Atualização via curl (API):**
  ```bash
  curl -s "https://api.dynu.com/nic/update?hostname=minhamesa.ddns.free.nf&myip=&username=SEU_USUARIO&password=SUA_SENHA_MD5"
  ```

---

### 1.3. FreeDNS - Afraid.org (freedns.afraid.org)
- **Vantagens:** Ativo desde 2001, permite escolher entre mais de 50.000 domínios compartilhados pela comunidade mundial.
- **Atualização via cron:** O painel fornece uma URL direta com chave Hash única:
  ```bash
  curl -s "https://sync.afraid.org/u/SUA_HASH_UNICA/"
  ```

---

### 1.4. dynv6 (dynv6.com)
- **Vantagens:** Criado na Alemanha, suporta subdomínios ilimitados, IPv4, IPv6, prefix delegating e DNSSEC sem custo.
- **Atualização via API:**
  ```bash
  curl -s "https://dynv6.com/api/update?zone=minhamesa.dynv6.net&token=SEU_TOKEN_AQUI&ipv4=auto"
  ```

---

### 1.5. DDNS Grátis (ddnsgratis.com.br)
- **Vantagens:** Provedor nacional voltado para o público do Brasil. Servidores locais com resolução ultra rápida de DNS.
- **Extensões disponíveis:** `.ddnsgratis.com.br`, `.acessoremoto.space`, `.meudvr.space`, `.ipfixo.top`.

---

### 1.6. YDNS (ydns.io)
- **Vantagens:** Minimalista, seguro, open standards, sem rastreadores. Suporte nativo a DNSSEC.
- **Atualização via HTTP Basic Auth:**
  ```bash
  curl --user "seu-email@dominio.com:SUA_SENHA_API" "https://ydns.io/api/v1/update/?host=minhamesa.ydns.io"
  ```

---

### 1.7. ClouDNS (cloudns.net)
- **Vantagens:** Plataforma de nível corporativo que oferece 1 zona DNS gratuita com suporte a Anycast DNS, monitoramento e atualização de DDNS via HTTP request.

---

### 1.8. deSEC (desec.io)
- **Vantagens:** Associação alemã sem fins lucrativos focada em segurança máxima. Suporte a certificados Let's Encrypt com validação via `DNS-01` hook automatizado.
- **Extensão:** `.dedyn.io`.
- **Atualização:**
  ```bash
  curl -s "https://update.dedyn.io/?username=minhamesa.dedyn.io&password=SEU_TOKEN"
  ```

---

### 1.9. EU.org (nic.eu.org)
- **Vantagens:** Oferece subdomínios permanentes `.eu.org` e permite **delegação total de Nameservers (NS)**.
- **Diferencial:** Você pode apontar os Nameservers para a **Cloudflare** e usar toda a proteção contra DDoS, proxy reverso e certificados SSL automáticos da Cloudflare gratuitamente.
- **Atenção:** O processo de aprovação do pedido de domínio é humano e pode demorar de 2 a 14 dias úteis.

---

### 1.10. DNSExit (dnsexit.com) & ChangeIP (changeip.com)
- **Vantagens:** Serviços pioneiros de DNS dinâmico e redirecionamento de IP para roteadores Mikrotik, OpenWrt, DD-WRT e servidores Linux.

---

### 1.11. No-IP (noip.com)
- **Vantagens:** Muito conhecido e amplamente suportado por roteadores domésticos.
- **Ponto de atenção:** O plano gratuito exige revalidação manual a cada 30 dias via e-mail para não expirar o host.

---

### 1.12. Alternativa Sem Abertura de Portas: Tailscale & ZeroTier
Se você não puder ou não quiser abrir portas 80/443 e preferir que apenas seu grupo seleto de jogadores acesse a mesa:
1. Instale o **Tailscale** no servidor e nos computadores dos jogadores (`curl -fsSL https://tailscale.com/install.sh | sh`).
2. O Tailscale atribui um IP seguro (ex: `100.x.y.z`) e um domínio MagicDNS (ex: `gravewright-vtt.tailnet.ts.net`).
3. O VTT fica acessível exclusivamente pelos membros autorizados, com criptografia WireGuard de ponta a ponta sem necessidade de IP público.

---

## 2. Como Usar na Configuração do Gravewright VTT

Após registrar o seu subdomínio gratuito (ex: `vtt-mesa.duckdns.org` ou `minhamesa.dynv6.net`):
1. No arquivo `.env` do servidor:
   ```dotenv
   DJANGO_ALLOWED_HOSTS=vtt-mesa.duckdns.org
   GRAVEWRIGHT_PUBLIC_ORIGIN=https://vtt-mesa.duckdns.org
   ```
2. No Nginx (`/etc/nginx/sites-available/gravewright`):
   ```nginx
   server_name vtt-mesa.duckdns.org;
   ```
3. Emita o certificado Let's Encrypt gratuito:
   ```bash
   sudo certbot --nginx -d vtt-mesa.duckdns.org
   ```
