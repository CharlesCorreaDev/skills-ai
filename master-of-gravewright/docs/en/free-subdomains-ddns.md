# Free Subdomains and DDNS Catalog for Gravewright VTT

[Português (Brasil)](../../docs/pt-BR/free-subdomains-ddns.md) · [General Documentation](../README.md)

This reference documents the top 13 **free subdomain, dynamic DNS (DDNS), and mesh VPN services** recommended for hosting **Gravewright VTT** on free cloud instances (Oracle Cloud Always Free, AWS Free Tier, Azure Free, GCP Free) or on-premise local servers.

---

## 🏆 Comparison Matrix

| Service | Domains / Suffixes | Free Limit | Renewal Policy | API / Automation | Highlights |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **DuckDNS** | `.duckdns.org` | 5 subdomains | Permanent | `curl` / Token URL | Simplest setup with Certbot Let's Encrypt |
| **Dynu** | `.ddns.free.nf` + dozens | Multiple | Permanent | REST API / Linux Client | Rock-solid stability, no monthly click needed |
| **FreeDNS (Afraid.org)** | 50,000+ community domains | Up to 5 subdomains | Permanent | Script / Wget / Curl | Huge domain variety |
| **dynv6** | `.dynv6.net`, `.v6.rocks`, etc. | Unlimited | Permanent | REST API, TSIG, DNSSEC | Full IPv4 + IPv6 support |
| **DDNS Grátis** | `.ddnsgratis.com.br`, etc. | Multiple | Permanent | Linux / Windows Client | Brazilian servers, ultra-low latency |
| **YDNS** | `.ydns.io` | Unlimited | Permanent | Clean REST API, DNSSEC | Privacy-first, open standards |
| **ClouDNS** | `.cloudns.net` + shared | 1 zone / 4 records | Permanent | Full REST API | Managed Anycast DNS |
| **deSEC** | `.dedyn.io` | 2 subdomains | Permanent | REST API / DNSSEC | Non-profit German provider, high security |
| **EU.org** | `.eu.org` | Multiple | Permanent | Full NS Delegation | Can be delegated directly to Cloudflare |
| **DNSExit** | `.dnsexit.com` | Several | Permanent | API / Clients | Legacy stability and URL redirection |
| **ChangeIP** | Multiple extensions | 1-7 hosts | Permanent | Router DDNS scripts | Broad router compatibility |
| **No-IP** | `.ddns.net`, `.zapto.org`, etc. | 3 subdomains | Manual 30-day renewal | DUC Client / Scripts | Famous pioneer (requires monthly email click) |
| **Tailscale / ZeroTier** | MagicDNS / Mesh IP | Free up to 100/25 nodes| Permanent | Native CLI | No open ports or public IP required |

---

## 1. Quick Integration with Gravewright VTT

Once your subdomain is configured and pointing to your VM's public IP:

1. In `/srv/gravewright/.env`:
   ```dotenv
   DJANGO_ALLOWED_HOSTS=my-table.duckdns.org
   GRAVEWRIGHT_PUBLIC_ORIGIN=https://my-table.duckdns.org
   ```

2. In `/etc/nginx/sites-available/gravewright`:
   ```nginx
   server_name my-table.duckdns.org;
   ```

3. Obtain free SSL certificate:
   ```bash
   sudo certbot --nginx -d my-table.duckdns.org
   ```
