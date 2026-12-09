# 🌐 Complete Guide to Tunnels, Mesh VPNs & Virtual LANs for Foundry VTT

> **Author:** GM Charles Corrêa · **Version:** `0.27.0-beta`  
> **Goal:** Expose or connect your **Foundry VTT** table (default port `30000`) without router port forwarding across **14 networking solutions** for tabletop RPGs.

---

## 1. Quick Decision Matrix

| Solution | Foundry Compatibility | Free Tier | Players Need to Install? | Best For |
| :--- | :--- | :--- | :--- | :--- |
| **Playit.gg** | **Excellent (Recommended)** | Unlimited tunnels, TCP/UDP | **No** (GM only) | Easiest zero-setup link for players |
| **Cloudflare Tunnels (`cloudflared`)** | **Excellent (HTTPS/WSS)** | Unlimited tunnels, up to 50 Access users | **No** (GM only) | Custom subdomain + native HTTPS/WebRTC |
| **Tailscale** | **Excellent (P2P WireGuard®)** | 100 devices, 3 users, unlimited traffic | Yes (unless using Tailscale Funnel) | Lowest latency cross-platform mesh |
| **ZeroTier** | **Excellent (L2/L3 Switch)** | 1 network, 25 devices | Yes | Cross-platform virtual LAN & NAS |
| **Radmin VPN** | **Good** | 100% free, unlimited | Yes (Windows only) | 1-click Windows-only groups |
| **Hamachi** | Limited (5 devices max) | 5 devices/network | Yes | Legacy small groups |
| **Lanemu P2P / SoftEther / NeoRouter / Freelan** | Good / Advanced | Free / Open Source (NeoRouter 25) | Yes | Self-hosted / technical setups |
| **NetOverNet** | Slow on free (128 Kbps) | 3 devices, 128 Kbps | Yes | Not recommended for VTT assets |
| **Wippien** | Legacy / Discontinued | Open Source | Yes | Historical reference only |
| **ProtonVPN / Planet VPN** | **Incompatible** | Internet egress privacy VPN | — | Does **not** create a LAN or expose VTT |
| **GameRanger** | **Incompatible** | Classic PC game lobby matchmaker | — | Does **not** provide VTT tunnels |

---

## 2. Foundry VTT Connection Tips

- **Reverse Proxy / Tunnels (`Playit.gg`, `Cloudflare Tunnel`):** set `"upnp": false` and `"port": 30000` in `Config/options.json`; for Cloudflare Tunnel also set `"hostname"`, `"proxyPort": 443`, `"proxySSL": true` (see [cloudflare-tunnel-subdomain-free-en.md](cloudflare-tunnel-subdomain-free-en.md)).
- **Mesh / Virtual LAN (`Tailscale`, `ZeroTier`, `Radmin VPN`):** players open `http://<GM_VIRTUAL_IP>:30000` in their browser. Note that plain HTTP blocks built-in browser WebRTC A/V unless using HTTPS (Cloudflare Tunnel / Tailscale HTTPS) or external voice (Discord).

---

## 3. Step-by-Step Setup & Official Documentation Links

| Service | Official Docs | Quick Setup Summary (Port `30000`) |
| :--- | :--- | :--- |
| **Tailscale** | [tailscale.com/docs](https://tailscale.com/docs) | Install & run `tailscale up` -> share node or run `tailscale funnel --bg 30000` -> connect via `100.x.y.z:30000` or `.ts.net`. |
| **ZeroTier** | [docs.zerotier.com](https://docs.zerotier.com/) | Create network on `my.zerotier.com` -> `zerotier-cli join <ID>` -> authorize peers (**Auth?**) -> open `http://<MANAGED_IP>:30000`. |
| **Playit.gg** | [playit.gg/support](https://playit.gg/support/) | Run `playit` agent on GM host -> claim link -> **Add Tunnel** (`127.0.0.1:30000`) -> share public URL. |
| **Radmin VPN** | [Help](https://www.radmin-vpn.com/help/) · [Security](https://www.radmin-vpn.com/security/) | Windows only: **Network > Create Network** -> players join -> open `http://<26.x.x.x>:30000`. |
| **LogMeIn Hamachi** | [Hamachi Docs](https://support.goto.com/hamachi/help#__browse-tree-title-get-started--hamachi-fundamentals) · [Sysadmin Tools](https://www.vpn.net/sysadtools) | Create network (max 5 free devices) -> players join -> open `http://<25.x.x.x>:30000`. |
| **NeoRouter** | [NeoRouter Docs](https://www.neorouter.com/?m=documents) | Deploy NeoRouter Server (up to 25 free clients) -> connect clients to domain -> open `http://<VIRTUAL_IP>:30000`. |
| **Freelan** | [BUILD.md](https://github.com/freelan-developers/freelan/blob/master/BUILD.md) | Build/install with TAP driver -> configure `freelan.cfg` (`tap_adapter`, `fscp.listen_on`, `security.passphrase`) -> open `http://<TAP_IP>:30000`. |
