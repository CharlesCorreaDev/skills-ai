# 🟠 Foundry VTT on Cloudflare with a Free Subdomain (`$0/month`, Zero Open Ports)

> **Author:** GM Charles Corrêa · **Version:** `0.26.0-beta` · **Partner Skill:** [`cloudflare-expert`](../../cloudflare-expert/SKILL.md)

---

## 1. Can You Host Foundry VTT on Cloudflare with a Free Subdomain?

**Yes!** You can expose Foundry VTT (running on your PC, home server, Docker, or Oracle Always Free VPS) through **Cloudflare Free (`$0/month`)** using **`cloudflared` (Cloudflare Tunnel)** — getting **automatic HTTPS (`wss://` for Foundry WebSockets)** with **zero open router/firewall ports** (port `30000` stays closed to the public internet).

### Free Subdomain Options (Technical Reality)
| Scenario | Cost | How It Works |
| :--- | :--- | :--- |
| **A. Domain already on Cloudflare Free** | **`$0/mo`** | Create unlimited free subdomains (`foundry.yourdomain.com`) with a fixed URL via **Named Tunnel**. |
| **B. No domain — Quick Tunnel (`*.trycloudflare.com`)** | **`$0/mo`** | Run `cloudflared tunnel --url http://localhost:30000` to get an instant `https://xxxx.trycloudflare.com` URL (no account required). **URL changes on every restart.** |
| **C. Fixed URL without buying a domain** | **`$0/mo`** | Named Tunnels require a domain/subdomain whose **NS records** can be delegated to Cloudflare (e.g. `eu.org` once approved); standard DDNS hosts (`duckdns.org`) cannot be added as a Cloudflare DNS zone. |

> [!NOTE]
> Foundry VTT is a **stateful Node.js server** (`Data/` + LevelDB) and does not run inside stateless Cloudflare Workers/Pages; it runs on your host/VPS and uses Cloudflare as a **zero-port tunnel + HTTPS/WSS proxy + R2 S3 asset storage**.

---

## 2. Step-by-Step Setup (Fixed Subdomain via Named Tunnel)

1. **Install `cloudflared`:**
   - Windows: `winget install --id Cloudflare.cloudflared`
   - macOS: `brew install cloudflared`
   - Linux: install `cloudflared` from `https://pkg.cloudflare.com/` or run `cloudflare/cloudflared:latest` in Docker.
2. **Create Tunnel & Public Hostname:**
   - In **Zero Trust > Networks > Tunnels > Create a tunnel > Cloudflared**, run the connector with `--token`.
   - Add **Public Hostname**: `foundry.yourdomain.com` -> `HTTP` -> `localhost:30000`.
3. **Update Foundry `Config/options.json`:**
   ```json
   {
     "port": 30000,
     "upnp": false,
     "hostname": "foundry.yourdomain.com",
     "proxyPort": 443,
     "proxySSL": true
   }
   ```
4. **Mandatory Cloudflare Zone Settings:**
   - Turn **Rocket Loader = OFF** (prevents breaking Foundry ESM modules).
   - Add a **Cache Rule** for `http.host eq "foundry.yourdomain.com"` -> **`Bypass cache`**.
   - Keep **SSL/TLS = `Full (strict)`** and **Always Use HTTPS = ON**.
5. **Bypassing the 100 MB Free Upload Limit:**
   - Cloudflare Free caps single HTTP uploads at `100 MB`. Use **Cloudflare R2 (`10 GB` free, `$0` egress)** via Foundry's built-in S3 integration (`aws.json`), or place large assets directly into `Data/` via SFTP/local disk.
   - Optionally protect the login screen with **Cloudflare Access** (up to **50 free players** via email OTP).
