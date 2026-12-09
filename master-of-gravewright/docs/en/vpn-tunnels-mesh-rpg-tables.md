# 🌐 Complete Guide to Tunnels, Mesh VPNs & Virtual LANs for Gravewright VTT

> **Author:** GM Charles Corrêa · **Version:** `0.9.0-beta`  
> **Goal:** Expose or connect your **Gravewright VTT** table (Python/Django/Daphne on port `8000`) without router port forwarding across **14 networking solutions**.

---

## 1. Compatibility Matrix

| Solution | Gravewright Support | Free Tier | Players Install Client? | Best Use Case |
| :--- | :--- | :--- | :--- | :--- |
| **Playit.gg** | **Excellent (Recommended)** | Unlimited tunnels, TCP/UDP | **No** (GM only) | Zero-setup public link for players |
| **Cloudflare Tunnels (`cloudflared`)** | **Excellent (HTTPS/WSS)** | Unlimited tunnels, 50 Access users | **No** (GM only) | Custom subdomain + native `wss://` |
| **Tailscale** | **Excellent (P2P WireGuard®)** | 100 devices, 3 users, unlimited traffic | Yes (or Tailscale Funnel) | Lowest-latency cross-platform mesh |
| **ZeroTier** | **Excellent (L2/L3)** | 1 network, 25 nodes | Yes | Cross-platform virtual LAN & NAS |
| **Radmin VPN** | **Good** | 100% free, unlimited | Yes (Windows only) | 1-click Windows-only groups |
| **Hamachi** | Limited (5 devices) | 5 devices/network | Yes | Legacy small groups |
| **Lanemu P2P / SoftEther / NeoRouter / Freelan** | Good / Advanced | Free / Open Source (NeoRouter 25) | Yes | Self-hosted / technical setups |
| **NetOverNet** | Slow on free (128 Kbps) | 3 devices, 128 Kbps | Yes | Not suitable for heavy VTT assets |
| **Wippien** | Legacy / Discontinued | Open Source | Yes | Historical reference only |
| **ProtonVPN / Planet VPN** | **Incompatible** | Commercial privacy egress VPN | — | Does **not** host or bridge VTTs |
| **GameRanger** | **Incompatible** | Classic PC game matchmaking | — | Does **not** provide VTT tunnels |

---

## 2. Gravewright VTT (Django / Daphne ASGI) Configuration

- **Behind `Cloudflare Tunnel` / `Playit.gg`:** add the public hostname to `ALLOWED_HOSTS` and `https://<domain>` to `CSRF_TRUSTED_ORIGINS` (plus `SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")` for HTTPS termination; see [cloudflare-tunnel-subdomain-free.md](cloudflare-tunnel-subdomain-free.md)).
- **Over `Tailscale` / `ZeroTier` / `Radmin VPN`:** bind Daphne to `0.0.0.0:8000` (or the virtual interface IP), add `<GM_VIRTUAL_IP>` to `ALLOWED_HOSTS` and `http://<GM_VIRTUAL_IP>:8000` to `CSRF_TRUSTED_ORIGINS`, and keep `SESSION_COOKIE_SECURE = False` unless wrapping with HTTPS.

---

## 3. Step-by-Step Setup & Official Documentation Links

| Service | Official Docs | Quick Setup Summary (Port `8000`) |
| :--- | :--- | :--- |
| **Tailscale** | [tailscale.com/docs](https://tailscale.com/docs) | Install & `tailscale up` -> share node or run `tailscale funnel --bg 8000` -> add `100.x.y.z` / `.ts.net` to `ALLOWED_HOSTS` & `CSRF_TRUSTED_ORIGINS`. |
| **ZeroTier** | [docs.zerotier.com](https://docs.zerotier.com/) | Create network on `my.zerotier.com` -> `zerotier-cli join <ID>` -> authorize (**Auth?**) -> add Managed IP to Django `ALLOWED_HOSTS` & `CSRF_TRUSTED_ORIGINS`. |
| **Playit.gg** | [playit.gg/support](https://playit.gg/support/) | Run `playit` agent -> claim link -> **Add Tunnel** (`127.0.0.1:8000`) -> add generated domain to `ALLOWED_HOSTS` & `CSRF_TRUSTED_ORIGINS`. |
| **Radmin VPN** | [Help](https://www.radmin-vpn.com/help/) · [Security](https://www.radmin-vpn.com/security/) | Windows only: create/join network -> add `26.x.x.x` to `ALLOWED_HOSTS` & `http://26.x.x.x:8000` to `CSRF_TRUSTED_ORIGINS`. |
| **LogMeIn Hamachi** | [Hamachi Docs](https://support.goto.com/hamachi/help#__browse-tree-title-get-started--hamachi-fundamentals) · [Sysadmin Tools](https://www.vpn.net/sysadtools) | Create network (max 5 free devices) -> add `25.x.x.x` to `ALLOWED_HOSTS` & `CSRF_TRUSTED_ORIGINS`. |
| **NeoRouter** | [NeoRouter Docs](https://www.neorouter.com/?m=documents) | Host NeoRouter Server Free (up to 25 clients) -> connect peers -> add virtual IP to `ALLOWED_HOSTS` & `CSRF_TRUSTED_ORIGINS`. |
| **Freelan** | [BUILD.md](https://github.com/freelan-developers/freelan/blob/master/BUILD.md) | Build/install with TAP driver -> configure `freelan.cfg` -> add TAP IP to `ALLOWED_HOSTS` & `CSRF_TRUSTED_ORIGINS`. |
