# 🟠 Gravewright VTT na Cloudflare com Subdomínio Gratuito (`$0/mês`, Zero Portas Abertas)

> **Autor:** GM Charles Corrêa · **Versão:** `0.8.0-beta` · **Skill Parceira:** [`cloudflare-expert`](../../../cloudflare-expert/SKILL.md)

---

## 1. É Possível Usar o Gravewright VTT na Cloudflare Gratuitamente?

**Sim!** O **Gravewright VTT** (Python + Django + Daphne/ASGI + WebSockets `wss://` + Redis + SQLite/PostgreSQL + Canvas WebGPU/PixiJS) pode ser exposto pela **Cloudflare Free (`$0/mês`)** usando **`cloudflared` (Cloudflare Tunnel)** — com **HTTPS automático**, suporte nativo a **WebSockets em tempo real (`wss://`)** e **zero portas abertas no firewall/roteador**.

### Opções de Subdomínio Gratuito
| Cenário | Custo | Comportamento |
| :--- | :--- | :--- |
| **A. Domínio próprio na Cloudflare Free (Recomendado)** | **`$0/mês`** | Subdomínios gratuitos ilimitados (`vtt.seudominio.com`, `gravewright.seudominio.com`) com URL fixa via **Named Tunnel**. |
| **B. Sem domínio próprio — Quick Tunnel (`*.trycloudflare.com`)** | **`$0/mês`** | Rode `cloudflared tunnel --url http://127.0.0.1:8000` para gerar `https://xxxx.trycloudflare.com` na hora (ideal para testes/sessões pontuais; a URL muda ao reiniciar). |

---

## 2. Tutorial Passo a Passo (Gravewright + Cloudflare Tunnel)

### Passo 1 — Subir o Gravewright Isolado Localmente (ASGI / Daphne)
Garanta que o servidor ASGI do Gravewright (ex.: **Daphne** ou **Uvicorn** com Django Channels) esteja escutando apenas localmente em `127.0.0.1:8000` (ou na rede interna Docker), com **Redis** e **SQLite/PostgreSQL** sem exposição pública.

### Passo 2 — Configurar Django / Gravewright para Proxy HTTPS da Cloudflare
No `settings.py` (ou variáveis de ambiente do Gravewright), configure obrigatoriamente para evitar erro **`403 CSRF verification failed`** e garantir WebSockets seguros (`wss://`):
```python
ALLOWED_HOSTS = ["vtt.seudominio.com", "localhost", "127.0.0.1"]
CSRF_TRUSTED_ORIGINS = ["https://vtt.seudominio.com"]

# Reconhecer HTTPS terminado na borda da Cloudflare
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
USE_X_FORWARDED_HOST = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
```
*(Se usar Quick Tunnel `*.trycloudflare.com`, adicione `"https://*.trycloudflare.com"` em `CSRF_TRUSTED_ORIGINS` apenas durante testes.)*

### Passo 3 — Instalar o `cloudflared` e Criar o Túnel
- **Windows:** `winget install --id Cloudflare.cloudflared`
- **Linux (Debian/Ubuntu):**
  ```bash
  curl -fsSL https://pkg.cloudflare.com/cloudflare-main.gpg | sudo tee /usr/share/keyrings/cloudflare-main.gpg >/dev/null
  echo "deb [signed-by=/usr/share/keyrings/cloudflare-main.gpg] https://pkg.cloudflare.com/cloudflared any main" | sudo tee /etc/apt/sources.list.d/cloudflared.list
  sudo apt-get update && sudo apt-get install -y cloudflared
  ```
- **macOS:** `brew install cloudflared`

No painel **Cloudflare Zero Trust > Networks > Tunnels > Create a tunnel > Cloudflared**:
1. Copie o `TUNNEL_TOKEN` e inicie o conector:
   ```bash
   cloudflared tunnel run --token SEU_TUNNEL_TOKEN
   ```
2. Adicione o **Public Hostname**:
   - **Subdomain:** `vtt` | **Domain:** `seudominio.com`
   - **Type:** `HTTP` | **URL:** `127.0.0.1:8000` (ou `http://gravewright:8000` no Docker)

### Passo 4 — Ajustes Obrigatórios no Painel da Cloudflare
1. **Cache Rules (Obrigatório para Django + Sessões + WebSockets):**
   - Crie uma regra em **Caching > Cache Rules** para `http.host eq "vtt.seudominio.com"` com **`Bypass cache`** (ou faça bypass em tudo exceto `/static/`). **Nunca** cacheie HTML autenticado nem rotas de API/Datastar!
2. **Desative o Rocket Loader:** em **Speed > Optimization**, deixe **Rocket Loader = OFF** (evita quebrar ES Modules, Datastar e Canvas WebGPU/PixiJS do Gravewright).
3. **WebSockets:** já vêm **ativados e gratuitos** no plano Free (confira em **Network > WebSockets = ON**).
4. **Assets Pesados (> 100 MB) com R2 Grátis:** o proxy Free limita uploads HTTP a `100 MB/req`. Para mapas 4K/áudios grandes, use **Cloudflare R2 (`10 GB` grátis, `$0` egress)** ou copie direto para `media/` na origem.
5. **Camada Extra de Segurança (Opcional Grátis):** ative **Cloudflare Access** em `vtt.seudominio.com` (OTP por e-mail para até **50 jogadores grátis**) ou **Cloudflare Turnstile** no formulário de login.
