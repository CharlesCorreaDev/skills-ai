# Guia Prático `$0/mês`: O Que Usar para Subir Site, Sistema ou Jogo na Cloudflare

> **Autor:** Charles Corrêa | **Skill:** `cloudflare-expert` (`v0.0.2-beta.1`)  
> **Princípio:** Usar **100% o Plano Gratuito** sempre que possível, apontando com transparência os limites técnicos reais (tamanho de arquivo, CPU, WebSockets/UDP) e como contorná-los sem gastar nada.

---

## 1. Matriz Rápida de Decisão (`$0/mês`)

| Projeto | Serviços Cloudflare Gratuitos Recomendados | Onde Fica o Backend / Heavy Work | Atenção / Limite Crítico Free |
| :--- | :--- | :--- | :--- |
| **Site Estático / Landing / Blog / SPA** | **Pages** + **DNS** + **Universal SSL** + **Turnstile** + **Email Routing** | Não precisa (100% Edge) | Máx. **25 MiB por arquivo** e **20.000 arquivos** no Pages; **500 builds/mês** |
| **Sistema Web Serverless (SaaS leve / API)** | **Pages** (ou Workers Assets) + **Workers** + **D1** + **R2** + **KV** + **Turnstile** + **Access** | **Workers** (100k req/dia, 10 ms CPU/req) | 10 ms CPU/req; sem Durable Objects/Queues em produção no Free |
| **Sistema Web Tradicional (PHP/Python/Node/Docker)** | **DNS** + **WAF (5 regras)** + **Cache Rules** + **`cloudflared` Tunnel** + **R2** + **Access** | Sua **VPS / Oracle Always Free / Servidor local** via `cloudflared` | Zero portas abertas; **nunca** cacheie HTML com cookie de sessão |
| **Jogo HTML5 / WebGL / Godot / Unity (Single-Player)** | **Pages** (HTML/JS) + **R2** (assets `> 25 MiB` com CORS) + **Workers + D1** (ranking/saves) | Cliente roda no navegador; ranking leve no **Workers + D1** | Godot 4 / Unity Threads exigem headers `COOP` + `COEP` no `_headers` |
| **Jogo Multiplayer por Turnos** | **Pages** + **Workers** + **D1** + **Turnstile** | Estado/turnos via HTTP REST no **Workers + D1** | Polling curto ou SSE leve respeitando **100k req/dia** |
| **Jogo Tempo Real WebSocket (`wss://`)** | **DNS Proxied** ou **`cloudflared` Tunnel** (`ws://` -> `wss://`) + **Pages** (cliente) | Servidor WebSocket (Colyseus/Node/Go/Rust) em **VPS / Free Cloud** | **Durable Objects** (WebSocket nativo na borda) exige **Workers Paid (`$5/mês`)** |
| **Jogo Dedicado TCP/UDP (Minecraft, FPS, etc.)** | **DNS Only (nuvem cinza)** para porta do jogo + **Pages/WAF/Tunnel** para site/loja/painel | Servidor dedicado em **VPS / Host próprio** | Proxy HTTP Free **não** encaminha UDP/TCP genérico (`Spectrum` é pago); alternativo privado: `cloudflared access tcp` |

---

## 2. Como Subir um Site (`$0/mês` — 100% na Cloudflare)

Ideal para sites institucionais, portfólios, docs, lojas estáticas, React/Vite/Next static export, Astro, Hugo ou HTML/CSS/JS puro.

### Stack Gratuita
1. **Hospedagem e CDN:** **Cloudflare Pages** (sites e **banda ilimitados**, SSL automático, preview por branch/PR).
2. **Formulário de Contato sem Backend:**
   - **Cloudflare Turnstile** no HTML (anti-bot gratuito) + um **Worker** simples validando o `siteverify` e encaminhando para webhook/API de e-mail (ex.: Resend free tier).
3. **E-mail Profissional de Entrada:** **Cloudflare Email Routing** (`contato@seudominio.com` -> seu Gmail/Proton gratuito).
4. **Arquivos grandes (> 25 MiB, ex.: PDFs/vídeos):** suba no **Cloudflare R2** (`cdn.seudominio.com`) — até **10 GB/mês** grátis e **`$0` de egress**.

### Publicação em 3 passos
```bash
# 1. Build do projeto estático (ex.: ./dist ou ./build)
npm run build

# 2. Deploy direto sem precisar esperar Git (ou conecte o GitHub no painel do Pages)
npx wrangler pages deploy ./dist --project-name=meu-site
```

---

## 3. Como Subir um Sistema Web / API / SaaS (`$0/mês`)

### Opção A — Arquitetura 100% Serverless na Borda (Sem VPS)
Use quando o backend for uma API rápida (REST/JSON, Hono, itty-router) com banco relacional moderado:
- **Frontend:** Cloudflare Pages (ou `Workers with Static Assets`).
- **API:** **Cloudflare Workers** (`100.000 req/dia`, `10 ms` CPU por request).
- **Banco SQL:** **Cloudflare D1** (SQLite distribuído: `5 GB`, `5M leituras/dia`, `100k escritas/dia`).
- **Cache / Feature Flags:** **Workers KV** (`1 GB`, `100k leituras/dia`).
- **Uploads de Usuários (PDF, XML, imagens):** **Cloudflare R2** (`10 GB`, `$0` egress) via **Presigned URLs** direto do navegador.
- **Proteção do `/admin`:** **Cloudflare Access** (OTP por e-mail ou Google/GitHub até **50 usuários grátis**).

> [!WARNING]
> **Quando NÃO usar Workers Free como backend principal:** geração pesada de PDF/Excel, processamento de vídeo/OCR, queries sem índice que varrem milhões de linhas, ou aplicações que precisem de conexões longas/WebSockets nativos em produção (Workers Paid `$5/mês` libera `30s` CPU e Durable Objects).

### Opção B — Sistema Completo (PHP/Laravel, Python/Django/FastAPI, Node, Postgres/MySQL, Docker)
Use quando você já tem (ou quer) uma VPS/servidor próprio (ex.: Oracle Cloud Always Free, VPS barata ou servidor local) e quer **segurança, CDN e zero portas abertas**:
1. **Rode o sistema em Docker/Nginx/Apache/FrankenPHP** escutando apenas em `127.0.0.1` ou rede interna Docker.
2. **Conecte com `cloudflared` Tunnel (grátis, ilimitado):**
   - `app.seudominio.com` -> `http://nginx:80`
   - `admin.seudominio.com` -> `http://portainer:9000` (protegido pelo **Cloudflare Access**)
3. **Descarregue mídia/backups para o R2** (`10 GB` grátis, zero egress).
4. **Configure 1 Regra de Bypass de Cache** para cookies de sessão (`PHPSESSID`, `laravel_session`, `sessionid`) + **5 WAF Custom Rules** + **1 Rate Limit Rule** no `/login`.

---

## 4. Sistemas Privados com Domínio Personalizado e Banco de Dados (Admin, Financeiro, Gestão)

**Sim, é totalmente possível e gratuito (`$0/mês`)** usar seu próprio domínio personalizado (ex.: `admin.suaempresa.com.br`, `financeiro.suaempresa.com.br` ou `erp.suaempresa.com.br`) com a Cloudflare protegendo um sistema privado conectado a banco de dados — sem expor o servidor nem o banco na internet pública.

### Duas Formas Gratuitas de Montar

| Arquitetura | Quando Usar | Limite Free Tier |
| :--- | :--- | :--- |
| **A. `cloudflared` Tunnel + Cloudflare Access + Banco Local/VPS** *(Recomendado)* | Painel PHP/Laravel, Python/Django/FastAPI, Node, ERP, financeiro com **PostgreSQL, MySQL, MariaDB, Firebird ou SQL Server** | Túneis ilimitados + **até 50 usuários** no Access; banco nunca sai da rede interna |
| **B. Pages/Workers + D1 + Cloudflare Access** *(100% Serverless)* | Sistema administrativo/financeiro leve feito do zero em **Workers/Pages** com **D1 (SQLite)** e **R2** | `100k req/dia` Workers, `5 GB` D1, `10 GB` R2, **até 50 usuários** no Access + Custom Domain grátis |

### Passo a Passo — Domínio Personalizado em Sistema Privado (`financeiro.suaempresa.com.br`)

1. **Conecte seu Domínio na Cloudflare (Grátis)**
   - Adicione o domínio raiz (`suaempresa.com.br`) na conta Cloudflare (plano Free) e aponte os **Nameservers** no registrador (ex.: Registro.br, Porkbun, Namecheap).
   - Em **SSL/TLS > Overview**, selecione **`Full (strict)`** e ative **Always Use HTTPS** + **DNSSEC**.

2. **Isole a Aplicação e o Banco de Dados na Origem**
   - Suba a aplicação web (ex.: Nginx/Apache/FrankenPHP/Docker) escutando apenas internamente (`127.0.0.1:8080` ou rede privada Docker).
   - Mantenha o banco de dados (`PostgreSQL 5432`, `MySQL 3306`, `Firebird 3050`, etc.) **sem porta publicada para a internet** (`ports:` fechado no `docker-compose.yml`, escutando só em `127.0.0.1` ou rede interna).
   - **Nunca** crie registro DNS (`A`/`CNAME`) apontando para a porta do banco de dados.

3. **Crie o Túnel (`cloudflared`) e Vincule o Domínio Personalizado**
   - No painel **Zero Trust > Networks > Tunnels > Create a tunnel > Cloudflared**, crie o túnel e copie o `TUNNEL_TOKEN`.
   - Rode o conector `cloudflared` na mesma máquina/rede Docker da aplicação (`cloudflared tunnel run --token $TUNNEL_TOKEN`).
   - Na aba **Public Hostname** do túnel, adicione:
     - **Subdomain:** `financeiro` | **Domain:** `suaempresa.com.br`
     - **Service:** `http://localhost:8080` (ou `http://nginx:80` na rede Docker)
   - A Cloudflare cria automaticamente o registro **`CNAME` Proxied (nuvem laranja)** para `financeiro.suaempresa.com.br` com **HTTPS/TLS 1.3 automático** no seu domínio personalizado.

4. **Tranque o Acesso na Borda com Cloudflare Access (Até 50 Usuários Grátis)**
   - Em **Zero Trust > Settings > Authentication**, habilite **One-time PIN (OTP por e-mail)** e/ou **Google / Microsoft Entra ID / GitHub**.
   - Em **Zero Trust > Access > Applications > Add an application > Self-hosted**:
     - **Application domain:** `financeiro.suaempresa.com.br`
     - **Policy (`Allow`):** liste apenas os e-mails autorizados (ex.: `diretoria@suaempresa.com.br`, `financeiro@suaempresa.com.br`) ou o grupo/domínio corporativo.
   - A partir daí, **nenhum tráfego anônimo ou scanner chega sequer na tela de login do seu PHP/Python/Node** — a Cloudflare barra na borda antes de entrar no túnel.

5. **Blindagem Obrigatória para Dados Financeiros / Usuários**
   - **Cache Bypass obrigatório:** em **Caching > Cache Rules**, crie regra para `financeiro.suaempresa.com.br` com **`Bypass cache`** (evita que qualquer página HTML ou relatório financeiro fique em cache na borda).
   - **Defense in Depth no Backend:** valide o header JWT `Cf-Access-Jwt-Assertion` enviado pela Cloudflare **e** mantenha o login/RBAC + trilha de auditoria do próprio sistema (LGPD).
   - **Acesso remoto ao Banco (DBeaver/pgAdmin) sem abrir porta:** se um DBA precisar conectar direto no PostgreSQL/MySQL, exponha via TCP no `cloudflared` protegido pelo Access e conecte localmente com:
     ```bash
     cloudflared access tcp --hostname db-interno.suaempresa.com.br --url localhost:5432
     ```

> [!TIP]
> Se o sistema for **100% serverless** (Pages/Workers + D1), basta vincular o domínio personalizado em **Workers & Pages > seu-projeto > Custom Domains** (`financeiro.suaempresa.com.br`) e adicionar a mesma **Application no Cloudflare Access** protegendo esse domínio.

---

## 5. Como Subir um Jogo (`$0/mês`)

### Caso 1 — Jogo Web (HTML5, Canvas, Phaser, PixiJS, Godot Web, Unity WebGL)
1. **Hospede o jogo no Cloudflare Pages** (banda ilimitada — essencial para jogos com muitos jogadores baixando assets!).
2. **Contornando o limite de 25 MiB por arquivo (Unity/Godot):**
   - Arquivos `.wasm`, `.data` ou `.pck` maiores que `25 MiB` falham no upload do Pages.
   - **Solução grátis:** coloque o `index.html` + scripts no **Pages** e hospede os bundles grandes no **Cloudflare R2** (até `10 GB` grátis, `$0` egress) com política **CORS** liberada para o domínio do Pages.
3. **Suporte a Threads / `SharedArrayBuffer` (Godot 4 / Unity Wasm):**
   Crie o arquivo `_headers` na pasta publicada do Pages:
   ```text
   /*
     Cross-Origin-Opener-Policy: same-origin
     Cross-Origin-Embedder-Policy: require-corp
   ```
   *(Se carregar assets do R2 com `COEP: require-corp`, adicione também `Cross-Origin-Resource-Policy: cross-origin` via Transform Rule / Worker ou use o mesmo domínio em rota `/assets/*` via Worker/R2.)*
4. **Ranking, Conquistas e Save em Nuvem grátis:**
   - **Worker** (validação de score + **Turnstile** contra bots) + **D1** (SQLite até 5 GB).

### Caso 2 — Jogo Multiplayer em Tempo Real (WebSocket `wss://`)
- O **proxy da Cloudflare Free aceita WebSockets** sem custo adicional apontando para o seu servidor de jogo (`Node/Colyseus`, `Go`, `Rust`, `Python`) via **DNS Proxied** ou **`cloudflared` Tunnel** (`wss://ws.seujogo.com` -> `http://localhost:2567`).
- Se quiser rodar **100% serverless na borda sem VPS** usando **Durable Objects (WebSockets hibernados)**, será necessário assinar o **Workers Paid (`$5/mês`)**.

### Caso 3 — Servidor Dedicado TCP/UDP (Minecraft, Terraria, Valheim, FPS)
- **Limitação real do Free Tier:** o proxy HTTP padrão da Cloudflare **não** roteia UDP nem portas TCP genéricas (como `25565` do Minecraft ou `7777` do Terraria). O produto **Cloudflare Spectrum** é pago.
- **Como publicar gratuitamente combinando Cloudflare:**
  - **Grupo privado de amigos (até 50 pessoas):** exponha o TCP do servidor via **`cloudflared` Tunnel** sem abrir porta no roteador; cada amigo conecta rodando `cloudflared access tcp --hostname play.seujogo.com --url localhost:25565` e aponta o jogo para `localhost:25565`.
  - **Servidor público aberto (TCP/UDP direto):** mantenha o registro `play.seujogo.com` como **`DNS Only` (nuvem cinza)** apontando para o IP do servidor dedicado (ou use `SRV` quando suportado, ex.: Minecraft `_minecraft._tcp.play`), e deixe o **site, loja, wiki, launcher e APIs** em **`Proxied` (nuvem laranja)** protegidos por WAF/DDoS/Pages/R2.
