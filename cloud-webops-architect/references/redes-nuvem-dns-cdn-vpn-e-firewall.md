# 🌍 Redes na Nuvem, VPC, Cloudflare WAF/Tunnel, VPN & TLS

> **Autor:** Charles Corrêa · **Versão:** `0.0.1-beta.1`

## 1. Topologia de Rede Zero-Trust na Nuvem

- **Subnets Públicas:** Apenas Load Balancers, NAT Gateways ou Reverse Proxies.
- **Subnets Privadas:** Servidores de aplicação, workers e clusters Kubernetes.
- **Subnets Isoladas:** Bancos de dados (RDS, Cloud SQL, Magalu DBaaS, Firebird/PostgreSQL) sem IP público e sem rota direta para `0.0.0.0/0`.

## 2. Acesso Administrativo Sem Expor SSH Público

1. **Cloudflare Tunnel (`cloudflared`) / Access:** Expõe aplicações web e SSH interno com autenticação MFA/IdP sem abrir nenhuma porta de entrada no firewall.
2. **Tailscale / WireGuard Mesh VPN:** Rede criptografada ponto-a-ponto entre desenvolvedores, servidores multi-cloud e réplicas.
3. **Cloud Native Bastion-less:** AWS SSM Session Manager, GCP IAP (`gcloud compute ssh --tunnel-through-iap`), Azure Bastion.

## 3. Firewall, DNS, CDN & TLS

- **Host Firewall (`ufw` / `nftables`):** Política padrão `deny incoming`; libere apenas `80/443` (ou apenas IPs da Cloudflare se estiver atrás de proxy Cloudflare!) e porta administrativa via VPN.
- **DNS & E-mail Hygiene:** Configure `CAA` (restringe quem pode emitir TLS), `SPF`, `DKIM`, `DMARC` e DNSSEC quando suportado.
- **TLS 1.2/1.3 & Monitoramento:** Automatize renovação via Certbot/ACME ou Cloudflare Origin CA e monitore expiração com `python scripts/net_tls_probe.py --host <dominio> --json`.
