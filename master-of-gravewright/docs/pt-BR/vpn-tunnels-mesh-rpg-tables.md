# 🌐 Guia Completo de Tunnels, VPNs Mesh & LAN Virtual para Gravewright VTT

> **Autor:** GM Charles Corrêa · **Versão:** `0.9.0-beta`  
> **Objetivo:** Expor ou conectar sua mesa de **Gravewright VTT** (Python/Django/Daphne na porta padrão `8000`) sem abrir portas no roteador, avaliando **14 soluções** para RPGistas.

---

## 1. Catálogo das 14 Soluções para Mesas de RPG & Gravewright VTT

| # | Serviço | Como Funciona | Plano Gratuito | Plano Pago | Plataformas | Site Oficial |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **Tailscale** | Rede mesh P2P sobre **WireGuard®**; conexão direta de baixa latência (só autentica no coordenador). | **Personal/Free:** até **100 dispositivos** em 3 usuários, tráfego ilimitado. | Starter/Premium a partir de ~US$ 6/usuário/mês. | Windows, macOS, Linux, Android, iOS | [tailscale.com](https://tailscale.com/) |
| **2** | **ZeroTier** | "Switch virtual global" L2/L3; cada máquina recebe IP na mesma sub-rede (suporta broadcast/multicast). | **Basic:** 1 rede virtual e até **25 dispositivos**. | Professional a partir de ~US$ 10/mês (50+ nós). | Windows, macOS, Linux, Android, iOS, NAS | [zerotier.com](https://www.zerotier.com/) |
| **3** | **Playit.gg** | **Tunnel P2P / Reverse Proxy** para jogos e VTTs; apenas o Mestre roda o agente e gera URL pública. | **Gratuito:** túneis ilimitados, IP compartilhado, **TCP/UDP**. | Premium ~US$ 3/mês (IP dedicado, domínio próprio). | Windows, macOS, Linux, Docker | [playit.gg](https://playit.gg/) |
| **4** | **Cloudflare Tunnels (`cloudflared`)** | Parte do **Cloudflare Zero Trust**; expõe porta local via domínio/subdomínio com HTTPS/WSS automático. | **Free Tier:** até **50 usuários** e túneis ilimitados. | Pay-as-you-go / Enterprise (desnecessário p/ RPG). | Windows, macOS, Linux, Docker | [cloudflare.com](https://www.cloudflare.com/) |
| **5** | **Radmin VPN** | Rede LAN virtual gamer popular com criptografia AES-256. | **100% Gratuito** (sem limite de dispositivos/banda). | Não possui versão paga. | **Exclusivo Windows** | [radmin-vpn.com](https://www.radmin-vpn.com/) |
| **6** | **LogMeIn Hamachi** | VPN P2P clássica com IP virtual (`25.x.x.x`). | **Limitado a 5 dispositivos** por rede. | ~US$ 49/ano (até 32 membros/rede). | Windows, macOS, Linux | [vpn.net](https://www.vpn.net/) |
| **7** | **Lanemu P2P VPN** | Projeto Open Source leve gamer Layer 3 (GUI ou headless). | **100% Gratuito** e Open Source. | Não possui versão paga. | Windows, Linux | [github.com/lanemu](https://github.com/lanemu/lanemu) |
| **8** | **SoftEther VPN** | VPN corporativa Open Source (Univ. de Tsukuba) multi-protocolo com bridge L2. | **100% Gratuito** e Open Source. | Não possui versão paga. | Windows, macOS, Linux, Android, iOS | [softether.org](https://www.softether.org/) |
| **9** | **NeoRouter VPN** | Sub-rede privada com servidor auto-hospedado (*In-a-Box*) ou nuvem. | **Free:** até **25 dispositivos** auto-hospedados. | Pro ~US$ 5/cliente (licença única). | Windows, macOS, Linux, Android, iOS | [neorouter.com](http://www.neorouter.com/) |
| **10** | **Freelan** | VPN P2P modular Open Source (Mesh, Client-Server ou Hybrid). | **100% Gratuito** e Open Source. | Não possui versão paga. | Windows, macOS, Linux | [freelan.org](https://freelan.org/) |
| **11** | **NetOverNet VPN** | VPN pessoal simplificada. | Até **3 dispositivos** e **128 Kbps** (lento para VTT). | A partir de ~US$ 5/mês. | Windows, macOS, Linux, Android, iOS | [netovernet.com](http://www.netovernet.com/) |
| **12** | **Wippien VPN** *(Legado)* | Clássico antigo XMPP + OpenVPN. **Projeto descontinuado.** | 100% Gratuito (histórico). | Não possui. | Windows | [wippien.com](http://www.wippien.com/) *(inativo)* |
| **13** | **ProtonVPN / Planet VPN** | **⚠️ NÃO SERVEM para Gravewright / LAN!** VPNs comerciais de privacidade/saída de internet. | Sim (navegação). | ~€4.99 / ~US$ 3.99/mês. | Multiplataforma | [protonvpn.com](https://protonvpn.com/) · [freeplanetvpn.com](https://freeplanetvpn.com/) |
| **14** | **GameRanger** | **⚠️ NÃO É VPN genérica.** Matchmaking para jogos antigos de PC (não cria túneis VTT). | Salas com anúncios. | ~US$ 19.95/ano. | Windows, macOS | [gameranger.com](https://www.gameranger.com/) |

---

## 2. Tabela Comparativa de Compatibilidade para Gravewright VTT

| Serviço | Funciona no Gravewright? | Windows | macOS | Linux | Android | iOS | Jogadores Instalam Algo? |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Playit.gg** | **Excelente (Recomendado)** | Sim | Sim | Sim | — | — | **Não** (só o Mestre) |
| **Cloudflare Tunnel** | **Excelente (HTTPS/WSS)** | Sim | Sim | Sim | — | — | **Não** (só o Mestre) |
| **Tailscale** | **Excelente (P2P)** | Sim | Sim | Sim | Sim | Sim | Sim (ou Tailscale Funnel) |
| **ZeroTier** | **Excelente (P2P)** | Sim | Sim | Sim | Sim | Sim | Sim |
| **Radmin VPN** | **Bom** | Sim | Não | Não | Não | Não | Sim (todos) |
| **Hamachi** | Limitado (máx. 5 PCs) | Sim | Sim | Sim | Não | Não | Sim |
| **Lanemu P2P** | Bom | Sim | Não | Sim | Não | Não | Sim |
| **SoftEther VPN** | Avançado | Sim | Sim | Sim | Sim | Sim | Sim |
| **NeoRouter** | Bom | Sim | Sim | Sim | Sim | Sim | Sim |
| **Freelan** | Técnico | Sim | Sim | Sim | Não | Não | Sim |
| **NetOverNet** | Lento no grátis (128 Kbps) | Sim | Sim | Sim | Sim | Sim | Sim |
| **Proton / Planet** | **Incompatível** | Sim | Sim | Sim | Sim | Sim | — |
| **GameRanger** | **Incompatível** | Sim | Sim | Não | Não | Não | — |

---

## 3. Como Configurar Cada Cenário no Gravewright VTT (Django + Daphne/ASGI)

### Cenário A — Zero Instalação para os Jogadores (`Cloudflare Tunnel` ou `Playit.gg`)
1. **Cloudflare Tunnels (`cloudflared`):** siga o tutorial passo a passo em [cloudflare-tunnel-subdomain-free.md](cloudflare-tunnel-subdomain-free.md) (configure `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS`, `SECURE_PROXY_SSL_HEADER`, Cache Bypass e `Rocket Loader = OFF`).
2. **Playit.gg:** aponte um túnel TCP/HTTP para `127.0.0.1:8000` e adicione o domínio/URL gerado pelo Playit em `ALLOWED_HOSTS` e `CSRF_TRUSTED_ORIGINS` no Django.

### Cenário B — Rede Mesh P2P (`Tailscale`, `ZeroTier`) ou LAN (`Radmin VPN`)
1. Suba o servidor Daphne/ASGI escutando em `0.0.0.0:8000` (ou apenas no IP virtual da interface Tailscale/ZeroTier/Radmin para maior segurança).
2. No `settings.py` do Gravewright, inclua o IP virtual do Mestre em `ALLOWED_HOSTS` e a origem `http://<IP_VIRTUAL>:8000` em `CSRF_TRUSTED_ORIGINS` (necessário para POSTs/Datastar/login no Django 6.x!).
   - Se usar **HTTP puro** na VPN/LAN, mantenha `SESSION_COOKIE_SECURE = False` e `CSRF_COOKIE_SECURE = False` (ou termine TLS com Caddy/Tailscale HTTPS).
3. Os jogadores abrem `http://<IP_VIRTUAL>:8000` no navegador, com WebSockets (`ws://`) e Canvas WebGPU/PixiJS funcionando em baixa latência.

---

## 4. Tutoriais Passo a Passo & Documentações Oficiais por Serviço

### 1) Tailscale ([Documentação Oficial](https://tailscale.com/docs))
1. Instale o cliente Tailscale no servidor/PC do Mestre e dos jogadores (`tailscale.com/download`) e autentique (`tailscale up`).
2. **Opção A (Mesh privado):** compartilhe o nó do Mestre em **Machines > Share**; adicione o IP `100.x.y.z` em `ALLOWED_HOSTS` e `http://100.x.y.z:8000` em `CSRF_TRUSTED_ORIGINS`.
3. **Opção B (Link HTTPS público sem instalar nada nos jogadores):** rode `tailscale funnel --bg 8000` para expor em `https://<maquina>.<tailnet>.ts.net` (adicione esse domínio em `ALLOWED_HOSTS` e `CSRF_TRUSTED_ORIGINS` com `SECURE_PROXY_SSL_HEADER`).

### 2) ZeroTier ([Documentação Oficial](https://docs.zerotier.com/))
1. Crie uma rede em `my.zerotier.com` e copie o **Network ID** (16 caracteres).
2. No Mestre e nos jogadores, execute `zerotier-cli join <NETWORK_ID>` (ou via interface gráfica).
3. Autorize cada dispositivo (**Auth?**) no painel web e adicione o **Managed IP** do Mestre em `ALLOWED_HOSTS` e `http://<MANAGED_IP>:8000` em `CSRF_TRUSTED_ORIGINS`.

### 3) Playit.gg ([Suporte Oficial](https://playit.gg/support/))
1. Execute o agente `playit` no host do Gravewright (Windows, macOS, Linux ou Docker).
2. Vincule o agente no navegador e crie um túnel (**Add Tunnel**) apontando para `127.0.0.1:8000`.
3. Adicione o domínio/endereço público gerado pelo Playit em `ALLOWED_HOSTS` e `CSRF_TRUSTED_ORIGINS` no Django.

### 4) Radmin VPN ([Ajuda Oficial](https://www.radmin-vpn.com/help/) · [Segurança](https://www.radmin-vpn.com/security/))
1. Instale o **Radmin VPN** (Windows) no Mestre e jogadores; crie a rede (**Rede > Criar Rede**) com AES-256 e compartilhe nome/senha.
2. Suba o Daphne em `0.0.0.0:8000` e adicione o IP `26.x.x.x` do Mestre em `ALLOWED_HOSTS` e `http://26.x.x.x:8000` em `CSRF_TRUSTED_ORIGINS`.

### 5) LogMeIn Hamachi ([Guia Oficial](https://support.goto.com/hamachi/help#__browse-tree-title-get-started--hamachi-fundamentals) · [Sysadmin Tools](https://www.vpn.net/sysadtools))
1. Crie uma rede no Hamachi (máximo **5 dispositivos** no plano Free) e conecte os jogadores.
2. Adicione o IP `25.x.x.x` em `ALLOWED_HOSTS` e `http://25.x.x.x:8000` em `CSRF_TRUSTED_ORIGINS`.

### 6) NeoRouter ([Documentação Oficial](https://www.neorouter.com/?m=documents))
1. Suba o **NeoRouter Server Free** (até 25 clientes) e conecte o Mestre e jogadores com o **NeoRouter Client** no mesmo domínio.
2. Libere o IP virtual no `ALLOWED_HOSTS` e `CSRF_TRUSTED_ORIGINS` (`http://<IP_NEOROUTER>:8000`).

### 7) Freelan ([Guia de Build & Docs](https://github.com/freelan-developers/freelan/blob/master/BUILD.md))
1. Compile/instale o **Freelan** conforme o `BUILD.md` oficial (com interface TAP).
2. Configure `freelan.cfg` (`tap_adapter.ipv4_address_prefix_length`, `fscp.listen_on=0.0.0.0:12000`, `security.passphrase`) nos pares e adicione o IP TAP do Mestre em `ALLOWED_HOSTS` / `CSRF_TRUSTED_ORIGINS` (`http://<IP_TAP>:8000`).
