# 🧭 DNS: Arquitetura, Resolução, Registros, Alta Disponibilidade & Segurança

> **Autor:** Charles Corrêa · **Versão:** `0.0.4-beta.1`

## 1. Hierarquia & Fluxo de Resolução (Iterativa vs. Recursiva)

1. **Browser / OS Stub Resolver:** Verifica cache local (`/etc/hosts`, cache DNS do SO).
2. **Recursive Resolver (`1.1.1.1`, `8.8.8.8`, ISP ou Unbound local):** Recebe consulta recursiva e executa consultas **iterativas** na árvore caso não esteja em cache:
   - **Root Nameservers (`.` — 13 clusters Anycast):** apontam para o TLD (`.com`, `.br`).
   - **TLD Nameservers (`.br` / Registro.br, `.com` / Verisign):** apontam para os Nameservers Autoritativos do domínio.
   - **Authoritative Nameserver (Cloudflare, Route 53, Cloud DNS, Azure DNS):** devolve a resposta oficial (`A`, `AAAA`, `MX`, etc.) com o **TTL**.
- **Protocolos & Portas:** **UDP 53** (consultas padrão), **TCP 53** (respostas grandes >512B/DNSSEC/transferência de zona `AXFR`), **DoT** (DNS over TLS, porta `853`) e **DoH** (DNS over HTTPS, porta `443`).

---

## 2. Guia Rápido de Registros DNS

| Tipo | Função | Cuidados & Boas Práticas |
| :--- | :--- | :--- |
| **`A` / `AAAA`** | Mapeia hostname para IPv4 (`A`) / IPv6 (`AAAA`). | Múltiplos registros `A` fazem round-robin simples (sem health check nativo). |
| **`CNAME`** | Alias apontando para outro domínio canônico. | **Regra RFC:** Nunca use `CNAME` puro no domínio raiz/apex (`exemplo.com`); use `ALIAS`/`ANAME` ou **CNAME Flattening** (Cloudflare). |
| **`MX`** | Servidores de recebimento de e-mail com prioridade numérica (menor = maior prioridade). | Deve apontar para um hostname (`A`/`AAAA`), nunca para `CNAME` ou IP direto. |
| **`TXT`** | Texto arbitrário para validação de domínio e autenticação de e-mail. | Configure **`SPF`** (`v=spf1 ... -all`), **`DKIM`** e **`DMARC`** (`v=DMARC1; p=quarantine/reject`). |
| **`NS` & `SOA`** | `NS` delega a zona autoritativa; `SOA` define primário, e-mail admin, Serial e timers (`Refresh`, `Retry`, `Expire`, `Minimum TTL` para negative caching `NXDOMAIN`). | Ao trocar provedor de DNS, copie todos os registros antes de alterar `NS` no registrador. |
| **`PTR`** | DNS Reverso (IP → hostname). | Obrigatório em servidores de envio SMTP/e-mail para não cair em spam. |
| **`CAA`** | Restringe quais Autoridades Certificadoras (CAs) podem emitir TLS para seu domínio. | Ex.: `0 issue "letsencrypt.org"` e `0 issue "pki.goog"`. |
| **`SRV`** | Define host + porta de serviços específicos (`_service._proto.domain`). | Muito usado em autodiscover, VoIP/SIP e descoberta interna. |

---

## 3. Migração Zero-Downtime (Estratégia de TTL) & System Design

- **Troca de IP/Servidor sem queda:**
  1. **24–48h antes:** reduza o TTL dos registros alvo para `300` (5 min) ou `60` segundos;
  2. **Na janela de corte:** atualize o registro para o novo IP/Load Balancer;
  3. **Após validar estabilidade:** suba o TTL de volta para `3600`–`14400` segundos reduzindo carga e latência.
- **Padrões Escaláveis:** **Anycast DNS** (roteamento BGP para o PoP mais próximo), **GeoDNS / Latency-based Routing** (Cloudflare/Route 53), **Weighted Routing** (canário 5% → 100%) e **Split-Horizon DNS** (zona privada na VPC respondendo IPs internos vs. zona pública).

---

## 4. Segurança (DNSSEC) & Troubleshooting CLI

- **DNSSEC:** Assina registros criptograficamente (`RRSIG`, `DNSKEY`, `DS` no registrador) prevenindo **DNS Cache Poisoning / Spoofing**.
- **Diagnóstico prático:**
  ```bash
  dig +trace app.exemplo.com          # Rastreia da raiz (.) até o autoritativo
  dig @1.1.1.1 app.exemplo.com A +short
  dig app.exemplo.com TXT +short      # Conferir SPF / DMARC / CAA
  dig -x 203.0.113.10 +short          # Conferir PTR reverso
  ```
