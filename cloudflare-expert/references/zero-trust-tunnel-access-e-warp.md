# Zero Trust, Cloudflare Tunnel (`cloudflared`), Access & WARP

> **Autor:** Charles Corrêa | **Skill:** `cloudflare-expert` (`v0.0.1-beta.1`)  
> **Limite Free Tier:** Túneis `cloudflared` **ilimitados** + **até 50 usuários únicos/mês** no Cloudflare Access & Gateway.

---

## 1. Por que usar Cloudflare Tunnel (`cloudflared`)?

O `cloudflared` cria conexões de saída criptografadas da sua máquina/container até a borda da Cloudflare:
- **Zero portas de entrada abertas no firewall** (`80`, `443`, `22` fechadas para a internet!).
- **Funciona atrás de CGNAT**, IP dinâmico, rede doméstica, Docker Compose ou Kubernetes.
- **Impede bypass do WAF**, pois o IP público da origem nem precisa aceitar conexões HTTP externas.

### Instalação Rápida
- **Linux (Debian/Ubuntu):**
  ```bash
  curl -fsSL https://pkg.cloudflare.com/cloudflare-main.gpg | sudo tee /usr/share/keyrings/cloudflare-main.gpg >/dev/null
  echo "deb [signed-by=/usr/share/keyrings/cloudflare-main.gpg] https://pkg.cloudflare.com/cloudflared any main" | sudo tee /etc/apt/sources.list.d/cloudflared.list
  sudo apt-get update && sudo apt-get install -y cloudflared
  ```
- **macOS:** `brew install cloudflared`
- **Windows:** `winget install --id Cloudflare.cloudflared`
- **Docker:** `cloudflare/cloudflared:latest` com comando `tunnel --no-autoupdate run --token <TUNNEL_TOKEN>`

### Opção A — Remotely-Managed Tunnel (via Dashboard / Token — Recomendado para Docker/Prod)
1. Acesse **Zero Trust > Networks > Tunnels > Create a tunnel > Cloudflared**.
2. Copie o `TUNNEL_TOKEN` (guarde em `.env` ou Secret — **nunca commite no Git**).
3. Configure os **Public Hostnames** no painel:
   - `app.seudominio.com` -> `http://nginx:80` (ou `https://localhost:443` com `noTLSVerify: true` se usar cert local)
   - `ssh.seudominio.com` -> `ssh://localhost:22` (protegido pelo Cloudflare Access!)
4. Rode o container/serviço com `cloudflared tunnel run --token $TUNNEL_TOKEN`.

### Opção B — Locally-Managed Tunnel (via `config.yml`)
Use o template [templates/cloudflared-config.yml](../templates/cloudflared-config.yml):
```bash
cloudflared tunnel login
cloudflared tunnel create meu-tunel
cloudflared tunnel route dns meu-tunel app.seudominio.com
cloudflared tunnel run meu-tunel
```

---

## 2. Cloudflare Access (Autenticação na Borda — até 50 usuários Free)

Coloque **Cloudflare Access** na frente de `/admin`, Portainer, Grafana, phpMyAdmin, ambientes `staging.*` ou SSH:

1. Em **Zero Trust > Settings > Authentication**, configure um **Login Method**:
   - **One-time PIN (OTP por e-mail):** zero configuração externa, gratuito!
   - **Google / GitHub / Microsoft Entra ID:** SSO corporativo.
2. Em **Access > Applications > Add an application > Self-hosted**:
   - Application domain: `admin.seudominio.com` (ou `seudominio.com/admin`)
   - Policy: `Allow` -> `Emails` (`voce@empresa.com`) ou `Emails ending in` (`@empresa.com`).
3. **Validação obrigatória na aplicação (Defense in Depth):**
   A Cloudflare envia o header `Cf-Access-Jwt-Assertion`. Valide a assinatura JWT usando as chaves públicas de `https://<seu-team>.cloudflareaccess.com/cdn-cgi/access/certs` se a rota tiver lógica própria de usuário.

---

## 3. Private Networks & WARP Client

- Você pode expor uma sub-rede inteira privada (ex.: `10.0.0.0/24` ou `172.20.0.0/16`) através do `cloudflared tunnel` marcando **Private Network**.
- Usuários com o cliente **Cloudflare WARP** logados no mesmo Zero Trust Team acessam serviços internos por IP privado sem abrir VPN tradicional (OpenVPN/WireGuard manual).
- **Split Tunnels:** configure em **Settings > WARP Client > Profile** para rotear apenas os CIDRs privados da empresa ou todo o tráfego via Gateway DNS/HTTP.

---

## 4. Acesso SSH pelo Navegador ou Terminal sem Porta 22

1. Crie um Public Hostname `ssh.seudominio.com` -> `ssh://127.0.0.1:22`.
2. Crie uma Application no Access para `ssh.seudominio.com`.
3. Opcionalmente ative **Browser Rendering = SSH** no Access para abrir terminal direto no navegador, ou conecte via terminal local com:
   ```text
   Host ssh.seudominio.com
     ProxyCommand cloudflared access ssh --hostname %h
   ```

> [!WARNING]
> **Nunca** confie apenas em ocultar o subdomínio do painel administrativo sem Cloudflare Access ou VPN/mTLS: scanners de Certificate Transparency (CT logs) descobrem qualquer subdomínio novo em segundos após a emissão do certificado SSL.
