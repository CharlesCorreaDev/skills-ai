# SSH via Cloudflare Tunnel (`cloudflared`) & Zero Trust Access

> Fontes: `developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/use-cases/ssh/` e `coolify.io/docs/integrations/networking/cloudflare/tunnels/server-ssh`.

## 1. Por que usar Cloudflare Tunnel para SSH?
- **Zero portas abertas (sem porta 22 na internet):** o `cloudflared` no servidor abre apenas conexões de saída para a rede da Cloudflare; scanners e ataques de força bruta não alcançam seu servidor.
- **Zero Trust Access:** exige login via SSO/OTP/Google/GitHub antes de o túnel TCP chegar ao `sshd` local.

## 2. Configuração no Servidor (Target)
1. Instale o `cloudflared` no servidor Linux e autentique/crie o túnel (via dashboard Zero Trust ou CLI).
2. No **Cloudflare Zero Trust Dashboard → Networks → Tunnels → Public Hostname**, adicione:
   - **Subdomain/Domain:** `ssh.seudominio.com`
   - **Type:** `SSH`
   - **URL:** `localhost:22`
3. Crie uma aplicação **Cloudflare Access (Self-Hosted)** para `ssh.seudominio.com` restringindo quem pode autenticar (ex.: e-mails autorizados).
4. **Dica Coolify:** ao gerenciar servidores via Coolify através de Cloudflare Tunnel, configure o túnel apontando para `localhost:22` e use o mesmo hostname SSH ou `cloudflared` no nó controlador.

## 3. Configuração no Cliente (`~/.ssh/config`)
Instale `cloudflared` na sua máquina local e adicione ao `~/.ssh/config`:

```sshconfig
# Linux / macOS
Host ssh.seudominio.com
  User ubuntu
  ProxyCommand /usr/local/bin/cloudflared access ssh --hostname %h

# Windows (PowerShell / OpenSSH)
Host ssh.seudominio.com
  User ubuntu
  ProxyCommand "C:\Program Files\cloudflare\cloudflared\cloudflared.exe" access ssh --hostname %h
```

Conecte normalmente com:
```bash
ssh ssh.seudominio.com
```
O navegador abrirá automaticamente na primeira conexão para autenticar sua identidade no Cloudflare Access e em seguida o terminal abrirá a sessão SSH.
