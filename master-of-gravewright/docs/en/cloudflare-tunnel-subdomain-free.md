# 🟠 Gravewright VTT on Cloudflare with a Free Subdomain (`$0/month`, Zero Open Ports)

> **Author:** GM Charles Corrêa · **Version:** `0.8.0-beta` · **Partner Skill:** [`cloudflare-expert`](../../../cloudflare-expert/SKILL.md)

---

## 1. Can You Run Gravewright VTT Behind Cloudflare for Free?

**Yes!** **Gravewright VTT** (Python + Django + Daphne/ASGI + WebSockets `wss://` + Redis + SQLite/PostgreSQL + WebGPU/PixiJS Canvas) runs on your host/VPS/Docker and can be exposed via **Cloudflare Free (`$0/month`)** using **`cloudflared` (Cloudflare Tunnel)** with **automatic HTTPS**, **free WebSockets (`wss://`)**, and **zero open firewall ports**.

### Free Subdomain Options
- **Named Tunnel (Fixed URL, `$0/mo`):** Unlimited free subdomains (`vtt.yourdomain.com`) on any domain using Cloudflare Free DNS.
- **Quick Tunnel (`*.trycloudflare.com`, `$0/mo`):** `cloudflared tunnel --url http://127.0.0.1:8000` generates an instant temporary HTTPS/WSS URL without needing a domain (changes on restart).

---

## 2. Step-by-Step Setup

1. **Bind Gravewright Locally:** Run Daphne/Uvicorn ASGI on `127.0.0.1:8000` (with Redis & DB isolated locally/in Docker).
2. **Configure Django Proxy & CSRF Settings:**
   ```python
   ALLOWED_HOSTS = ["vtt.yourdomain.com", "localhost", "127.0.0.1"]
   CSRF_TRUSTED_ORIGINS = ["https://vtt.yourdomain.com"]
   SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
   USE_X_FORWARDED_HOST = True
   SESSION_COOKIE_SECURE = True
   CSRF_COOKIE_SECURE = True
   ```
3. **Create & Run `cloudflared` Tunnel:**
   - In **Zero Trust > Networks > Tunnels**, create a tunnel and run `cloudflared tunnel run --token <TOKEN>`.
   - Map Public Hostname `vtt.yourdomain.com` -> `HTTP` `127.0.0.1:8000`.
4. **Mandatory Cloudflare Settings:**
   - **Cache Rules:** Set **`Bypass cache`** for `vtt.yourdomain.com` (never cache Django sessions, HTML, APIs, or Datastar streams).
   - **Rocket Loader = OFF** (protects ES Modules, Datastar, and WebGPU/PixiJS Canvas).
   - **WebSockets = ON** (included free).
   - **Large Maps/Audio (> 100 MB):** Free proxy caps single uploads at `100 MB`; use **Cloudflare R2 (`10 GB` free, `$0` egress)** or local `media/` copy.
   - **Optional Free Gate:** Add **Cloudflare Access** (up to **50 free players** via email OTP).
