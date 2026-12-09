# 🌐 Guia Completo de Tunnels, VPNs Mesh & LAN Virtual para Foundry VTT

> **Autor:** GM Charles Corrêa · **Versão:** `0.27.0-beta`  
> **Objetivo:** Expor ou conectar sua mesa de **Foundry VTT** (porta padrão `30000`) sem abrir portas no roteador (*Port Forwarding*), comparando **14 soluções** para RPGistas.

---

## 1. Catálogo das 14 Soluções para Mesas de RPG & Foundry VTT

| # | Serviço | Como Funciona | Plano Gratuito | Plano Pago | Plataformas | Site Oficial |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **Tailscale** | Rede mesh P2P sobre **WireGuard®**; conexão direta de baixa latência (só autentica no coordenador). | **Personal/Free:** até **100 dispositivos** em 3 usuários, tráfego ilimitado. | Starter/Premium a partir de ~US$ 6/usuário/mês. | Windows, macOS, Linux, Android, iOS | [tailscale.com](https://tailscale.com/) |
| **2** | **ZeroTier** | "Switch virtual global" L2/L3; cada máquina ganha IP na mesma sub-rede (suporta broadcast/multicast). | **Basic:** 1 rede virtual e até **25 dispositivos**. | Professional a partir de ~US$ 10/mês (50+ nós). | Windows, macOS, Linux, Android, iOS, NAS | [zerotier.com](https://www.zerotier.com/) |
| **3** | **Playit.gg** | **Tunnel P2P / Reverse Proxy** feito para jogos e VTTs; só o Mestre instala o agente e gera link público. | **Gratuito:** túneis ilimitados, IP compartilhado, **TCP/UDP**. | Premium ~US$ 3/mês (IP dedicado, domínio próprio). | Windows, macOS, Linux, Docker | [playit.gg](https://playit.gg/) |
| **4** | **Cloudflare Tunnels (`cloudflared`)** | Parte do **Cloudflare Zero Trust**; expõe porta local via domínio/subdomínio com HTTPS/WSS automático. | **Free Tier:** até **50 usuários** e túneis ilimitados. | Pay-as-you-go / Enterprise (desnecessário p/ RPG). | Windows, macOS, Linux, Docker | [cloudflare.com](https://www.cloudflare.com/) |
| **5** | **Radmin VPN** | Rede LAN virtual gamer popular com criptografia AES-256 em infraestrutura hospedada. | **100% Gratuito** (sem limite de dispositivos/banda). | Não possui versão paga. | **Exclusivo Windows** | [radmin-vpn.com](https://www.radmin-vpn.com/) |
| **6** | **LogMeIn Hamachi** | VPN P2P clássica que atribui IP virtual (`25.x.x.x`) em rede gerenciada. | **Limitado a 5 dispositivos** por rede. | ~US$ 49/ano (até 32 membros/rede). | Windows, macOS, Linux | [vpn.net](https://www.vpn.net/) |
| **7** | **Lanemu P2P VPN** | Projeto Open Source leve gamer com emulação Layer 3 (broadcast/multicast), GUI ou headless. | **100% Gratuito** e Open Source. | Não possui versão paga. | Windows, Linux | [github.com/lanemu](https://github.com/lanemu/lanemu) |
| **8** | **SoftEther VPN** | VPN corporativa Open Source (Univ. de Tsukuba) multi-protocolo (OpenVPN/IPsec/L2TP/EtherIP) com bridge L2. | **100% Gratuito** e Open Source. | Não possui versão paga. | Windows, macOS, Linux, Android, iOS | [softether.org](https://www.softether.org/) |
| **9** | **NeoRouter VPN** | Sub-rede privada com opção de servidor auto-hospedado (*In-a-Box*) ou nuvem. | **Free:** até **25 dispositivos** auto-hospedados. | Pro ~US$ 5/cliente (pagamento único). | Windows, macOS, Linux, Android, iOS | [neorouter.com](http://www.neorouter.com/) |
| **10** | **Freelan** | VPN P2P modular Open Source (topologias Mesh, Client-Server ou Hybrid). | **100% Gratuito** e Open Source. | Não possui versão paga. | Windows, macOS, Linux | [freelan.org](https://freelan.org/) |
| **11** | **NetOverNet VPN** | VPN pessoal simplificada para acesso remoto e conexões locais. | Até **3 dispositivos** e **128 Kbps** (lento para VTT). | A partir de ~US$ 5/mês. | Windows, macOS, Linux, Android, iOS | [netovernet.com](http://www.netovernet.com/) |
| **12** | **Wippien VPN** *(Legado)* | Clássico antigo baseado em XMPP + OpenVPN. **Projeto descontinuado.** | 100% Gratuito (histórico). | Não possui. | Windows | [wippien.com](http://www.wippien.com/) *(inativo)* |
| **13** | **ProtonVPN / Planet VPN** | **⚠️ NÃO SERVEM para VTT auto-hospedado / LAN!** São VPNs comerciais de privacidade/saída de internet. | Sim (navegação). | ~€4.99 / ~US$ 3.99/mês. | Multiplataforma | [protonvpn.com](https://protonvpn.com/) · [freeplanetvpn.com](https://freeplanetvpn.com/) |
| **14** | **GameRanger** | **⚠️ NÃO É VPN genérica.** Plataforma de matchmaking para jogos clássicos de PC (sem túneis VTT). | Salas com anúncios. | ~US$ 19.95/ano. | Windows, macOS | [gameranger.com](https://www.gameranger.com/) |

---

## 2. Tabela Comparativa de Compatibilidade para Foundry VTT

| Serviço | Funciona no Foundry? | Windows | macOS | Linux | Android | iOS | Jogadores Instalam Algo? |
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

## 3. Qual Escolher e Como Configurar no Foundry VTT

### Cenário A — Zero Instalação para os Jogadores (Link Direto no Navegador)
- **Use `Playit.gg` ou `Cloudflare Tunnels (`cloudflared`)`.**
- **Configuração `Playit.gg`:** crie um túnel TCP/HTTP apontando para `127.0.0.1:30000`. No `Config/options.json` do Foundry, mantenha `"upnp": false` e `"port": 30000`.
- **Configuração `Cloudflare Tunnel`:** siga o guia dedicado [cloudflare-tunnel-subdomain-free.md](cloudflare-tunnel-subdomain-free.md) (`proxySSL: true`, `proxyPort: 443`, `Rocket Loader = OFF`, Cache Bypass).
  - *Bônus:* HTTPS (`wss://`) nativo habilita microfone/câmera WebRTC direto no navegador sem erro de origem insegura!

### Cenário B — Melhor Performance P2P Multiplataforma (Windows/macOS/Linux)
- **Use `Tailscale` ou `ZeroTier`.**
- Instale nos dispositivos do Mestre e jogadores, conectem à mesma rede/tailnet e os jogadores acessam `http://<IP_VIRTUAL_DO_MESTRE>:30000` (ex.: `http://100.x.y.z:30000` no Tailscale).
- *Dica no Tailscale:* com **Tailscale Serve/Funnel** (`tailscale funnel 30000`), você também consegue gerar um link HTTPS público temporário/fixo sem os jogadores instalarem nada!

### Cenário C — Grupo 100% Windows em 1 Clique
- **Use `Radmin VPN`:** crie uma sala, passe nome/senha aos jogadores e compartilhe `http://<IP_RADMIN_DO_MESTRE>:30000`.
- *Atenção:* conexões HTTP puras (sem HTTPS) podem bloquear WebRTC/áudio embutido do Foundry no Chrome/Edge a menos que você use HTTPS reverso local ou Discord/voz externa.

---

## 4. Tutoriais Passo a Passo & Documentações Oficiais por Serviço

### 1) Tailscale ([Documentação Oficial](https://tailscale.com/docs))
1. Instale o cliente Tailscale no PC do Mestre e dos jogadores (`tailscale.com/download`) e autentique (`tailscale up`).
2. **Opção A (Rede privada / Mesh):** no painel **Machines > Share**, compartilhe o nó do Mestre com os e-mails dos jogadores (ou convide até 3 usuários no plano Free). Os jogadores acessam `http://<IP_100_DO_MESTRE>:30000`.
3. **Opção B (Link HTTPS público sem instalar nada nos jogadores):** habilite HTTPS/Funnel na tailnet e rode `tailscale funnel --bg 30000` para expor em `https://<maquina>.<tailnet>.ts.net` (e ajuste `hostname`, `proxyPort: 443`, `proxySSL: true` no `options.json`).

### 2) ZeroTier ([Documentação Oficial](https://docs.zerotier.com/))
1. Crie uma conta em `my.zerotier.com` e clique em **Create A Network** para gerar o **Network ID** (16 caracteres).
2. Instale o ZeroTier One no Mestre e nos jogadores e entre na rede:
   - GUI: **Join New Network** -> cole o Network ID | CLI: `zerotier-cli join <NETWORK_ID>`.
3. No painel web do ZeroTier (**Members**), marque a caixa **Auth?** de cada jogador e anote o **Managed IP** do Mestre.
4. Jogadores abrem `http://<MANAGED_IP_MESTRE>:30000`.

### 3) Playit.gg ([Suporte Oficial](https://playit.gg/support/))
1. Baixe e execute o agente `playit` na máquina do Mestre (Windows, macOS, Linux ou Docker `ghcr.io/playit-cloud/playit-agent`).
2. Abra o link exibido no terminal para vincular (*claim*) o agente à sua conta gratuita Playit.gg.
3. Clique em **Add Tunnel**: selecione região próxima, protocolo **TCP** (ou HTTP/Custom) e aponte o **Local Address** para `127.0.0.1` e **Local Port** para `30000`.
4. No `options.json` do Foundry, mantenha `"upnp": false`. Envie o endereço público gerado pelo Playit aos jogadores.

### 4) Radmin VPN ([Ajuda Oficial](https://www.radmin-vpn.com/help/) · [Segurança](https://www.radmin-vpn.com/security/))
1. Instale o **Radmin VPN** (Windows) no Mestre e nos jogadores e clique no botão de energia para conectar.
2. O Mestre vai em **Rede > Criar Rede**, define Nome e Senha (criptografia AES-256).
3. Os jogadores vão em **Rede > Entrar em Rede Existente** com o mesmo Nome e Senha.
4. Jogadores acessam `http://<IP_26_DO_MESTRE>:30000`.

### 5) LogMeIn Hamachi ([Guia Oficial](https://support.goto.com/hamachi/help#__browse-tree-title-get-started--hamachi-fundamentals) · [Sysadmin Tools](https://www.vpn.net/sysadtools))
1. Crie uma conta LogMeIn e instale o Hamachi (máximo **5 dispositivos** na rede gratuita).
2. O Mestre cria a rede em **Rede > Criar uma nova rede** (ID + senha) e os jogadores clicam em **Entrar em rede existente**.
3. Jogadores acessam `http://<IP_25_DO_MESTRE>:30000`. *(Se exceder 5 pessoas, migre para Tailscale, ZeroTier, Playit.gg ou Cloudflare Tunnel.)*

### 6) NeoRouter ([Documentação Oficial](https://www.neorouter.com/?m=documents))
1. Escolha entre **NeoRouter Server Free** (auto-hospedado em Linux/Windows/Router, até 25 clientes) ou nuvem.
2. Crie o domínio e os usuários no **Configuration Explorer**, instale o **NeoRouter Client** no Mestre e jogadores e faça login no mesmo domínio.
3. Os jogadores conectam pelo IP virtual exibido no Network Explorer (`http://<IP_NEOROUTER>:30000`).

### 7) Freelan ([Guia de Build & Docs](https://github.com/freelan-developers/freelan/blob/master/BUILD.md))
1. Instale ou compile o **Freelan** seguindo o `BUILD.md` oficial (requer driver TAP no Windows/Linux/macOS).
2. Edite o `freelan.cfg` definindo o IP virtual (`tap_adapter.ipv4_address_prefix_length=10.10.0.1/24` no Mestre, `.2/24` nos jogadores), porta FSCP (`fscp.listen_on=0.0.0.0:12000`) e chave/certificados compartilhados (`security.passphrase`).
3. Inicie o serviço Freelan nos nós e acesse `http://10.10.0.1:30000`.
