# 🟠 Foundry VTT na Cloudflare com Subdomínio Gratuito (`$0/mês`, Zero Portas Abertas)

> **Autor:** GM Charles Corrêa · **Versão:** `0.26.0-beta` · **Skill Parceira:** [`cloudflare-expert`](../../cloudflare-expert/SKILL.md)

---

## 1. Dá para Subir o Foundry VTT na Cloudflare com Subdomínio Gratuito?

**Sim!** Você pode expor o seu Foundry VTT (rodando no seu PC, servidor local, Docker ou VPS Oracle Always Free) atrás da **Cloudflare Free (`$0/mês`)** usando **`cloudflared` (Cloudflare Tunnel)** — com **HTTPS automático (`wss://` para WebSockets do Foundry)** e **zero portas abertas no roteador/firewall** (porta `30000` fechada para a internet!).

### Sobre o Subdomínio Gratuito (Transparência Técnica)
| Cenário | Custo | Como Funciona |
| :--- | :--- | :--- |
| **A. Você já tem um domínio na Cloudflare (Plano Free)** | **`$0/mês`** | Crie subdomínios gratuitos ilimitados (`foundry.seudominio.com`, `mesa.seudominio.com`) com URL fixa via **Named Tunnel**. |
| **B. Sem domínio próprio — Quick Tunnel (`*.trycloudflare.com`)** | **`$0/mês`** | Comando `cloudflared tunnel --url http://localhost:30000` gera `https://xxxx.trycloudflare.com` na hora (sem conta/cartão). **Porém a URL muda toda vez que você reinicia o túnel** (ideal para sessões pontuais). |
| **C. Sem comprar domínio, querendo URL fixa** | **`$0/mês`** | Só funciona no Named Tunnel se você usar um domínio/subdomínio gratuito cujo servidor **NS (Nameserver)** possa ser delegado para a Cloudflare (ex.: `eu.org` quando aprovado). Domínios DDNS simples (`duckdns.org`, `no-ip`) não permitem delegar NS para a Cloudflare. |

> [!NOTE]
> O Foundry VTT é um servidor **Node.js stateful** com arquivos em `Data/` e LevelDB — ele **não** roda dentro de Cloudflare Pages/Workers, mas roda no seu computador/VPS e usa a Cloudflare como **túnel seguro + proxy HTTPS/WSS + CDN R2**.

---

## 2. Passo a Passo Completo (Named Tunnel com Subdomínio Fixo)

### Passo 1 — Instalar o `cloudflared`
- **Windows (PowerShell):** `winget install --id Cloudflare.cloudflared`
- **Linux (Debian/Ubuntu):**
  ```bash
  curl -fsSL https://pkg.cloudflare.com/cloudflare-main.gpg | sudo tee /usr/share/keyrings/cloudflare-main.gpg >/dev/null
  echo "deb [signed-by=/usr/share/keyrings/cloudflare-main.gpg] https://pkg.cloudflare.com/cloudflared any main" | sudo tee /etc/apt/sources.list.d/cloudflared.list
  sudo apt-get update && sudo apt-get install -y cloudflared
  ```
- **macOS:** `brew install cloudflared`

### Passo 2 — Criar o Túnel e Vincular o Subdomínio no Painel Zero Trust
1. Acesse **Cloudflare Dashboard > Zero Trust > Networks > Tunnels > Create a tunnel > Cloudflared**.
2. Dê um nome (ex.: `foundry-mesa`), copie o comando com o `--token` e rode na máquina onde está o Foundry (ou em container Docker `cloudflare/cloudflared:latest`).
3. Em **Public Hostname > Add a public hostname**:
   - **Subdomain:** `foundry` | **Domain:** `seudominio.com`
   - **Type:** `HTTP` | **URL:** `localhost:30000` (ou `http://foundry:30000` no Docker Compose)

### Passo 3 — Configurar `Config/options.json` do Foundry VTT
Edite o `options.json` na pasta de dados do Foundry (`Data/Config/options.json`):
```json
{
  "port": 30000,
  "upnp": false,
  "hostname": "foundry.seudominio.com",
  "proxyPort": 443,
  "proxySSL": true
}
```
Reinicie o Foundry VTT após salvar.

### Passo 4 — Ajustes Obrigatórios no Painel Cloudflare (Evita Bugs e Quedas)
1. **Desabilite o Rocket Loader:** em **Speed > Optimization > Content Optimization**, deixe **Rocket Loader = OFF** (ele quebra scripts ESM e inicialização do Foundry).
2. **Crie uma Cache Rule de Bypass:** em **Caching > Cache Rules**, crie regra para `http.host eq "foundry.seudominio.com"` com **`Bypass cache`** (evita problemas no login, `/api/` e `socket.io`).
3. **SSL/TLS:** mantenha em **`Full (strict)`** na zona e **Always Use HTTPS = ON**.

---

## 3. Contornando o Limite de 100 MB de Upload & Protegendo a Mesa

- **Limite de 100 MB no Proxy Free:** a Cloudflare limita uploads HTTP individuais a **100 MB** no plano Free (mapas/áudios enormes pelo FilePicker podem dar erro `413`).
  - **Solução 1 (Grátis):** integre o Foundry VTT ao **Cloudflare R2 (`10 GB/mês` grátis, `$0` egress)** usando a integração nativa S3 do Foundry (`aws.json` apontando para o endpoint R2) ou envie arquivos grandes direto para a pasta `Data/` localmente/via SFTP.
- **Proteção extra antes da tela do Foundry (Opcional Grátis):** coloque **Cloudflare Access** em `foundry.seudominio.com` (OTP por e-mail para até **50 jogadores grátis**) para que só seus jogadores alcancem o servidor.

---

## 4. Quick Tunnel Instantâneo (Sem Domínio Próprio)

Para abrir uma mesa rápida sem configurar zona DNS:
```bash
cloudflared tunnel --url http://localhost:30000
```
Copie a URL `https://xxxx.trycloudflare.com` exibida no terminal e envie aos jogadores (lembrando que ela muda ao fechar o comando).
