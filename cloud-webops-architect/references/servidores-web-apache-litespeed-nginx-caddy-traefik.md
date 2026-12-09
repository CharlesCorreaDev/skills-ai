# 🌍 Servidores Web: Apache, LiteSpeed/OLS, Nginx, Caddy, Traefik & HAProxy

> **Autor:** Charles Corrêa · **Versão:** `0.0.2-beta.1`

## 1. Matriz de Seleção de Servidor Web & Proxy

| Servidor Web / Proxy | Arquitetura | Ponto Forte Principal | Quando Escolher |
| :--- | :--- | :--- | :--- |
| **Nginx** | Event-driven assíncrono (`epoll`) | Baixo consumo de RAM sob alta concorrência, `fastcgi_cache`, reverse proxy universal. | APIs, apps PHP-FPM/Node/Python, static assets e reverse proxy padrão em VMs/Docker. |
| **Apache (`httpd` / `apache2`)** | Modular (**MPM `event`** + `mod_proxy_fcgi`) | Ecossistema maduro de módulos e `.htaccess` (quando exigido por CMS legado). | Aplicações legadas dependentes de `.htaccess` ou políticas corporativas Apache. |
| **LiteSpeed (`LSWS`) / OpenLiteSpeed (`OLS`)** | Event-driven compatível com Apache | **LSCache** embutido, **HTTP/3 QUIC** nativo, **`lsphp` (LSAPI)** e compatibilidade `.htaccess`. | WordPress/WooCommerce/Laravel/e-commerce em alta escala (inclusive VPS/Hostinger). |
| **Caddy** | Go, single-binary | **HTTPS automático (Let's Encrypt/ZeroSSL)** e HTTP/3 sem boilerplate. | Deploys rápidos, APIs internas e reverse proxies com zero manutenção TLS. |
| **Traefik** | Cloud-native dinâmico | Service discovery nativo para **Docker/Kiri** e **Kubernetes**. | Ambientes em contêineres com múltiplas rotas dinâmicas via labels/CRDs. |
| **HAProxy** | Event-driven L4/L7 | Balanceamento L4/L7 extremo, health checks avançados e altíssima estabilidade. | Load balancer dedicado à frente de clusters web, bancos TCP ou Ingress. |
| **FrankenPHP** | Baseado em Caddy + Go/PHP | Worker mode sem FPM separado (`php-dev-expert`). | Aplicações PHP modernas (Laravel/Symfony/Flight) buscando latência mínima. |

---

## 2. Apache HTTP Server (`httpd` / `apache2`) — Tuning Moderno

- **Regra de Ouro:** **Nunca use `MPM prefork` + `mod_php` em produção** (bloqueia HTTP/2 e explode RAM). Use **`MPM event` + `mod_proxy_fcgi` + `PHP-FPM`**.
- **Performance em `.htaccess`:** Se você controla o `VirtualHost`, defina `AllowOverride None` para evitar `stat()` em todo diretório a cada requisição (mova as regras `RewriteRule` direto para o `VirtualHost`).
- **Hardening básico:** `ServerTokens Prod`, `ServerSignature Off`, `TraceEnable Off`, `Protocols h2 http/1.1` e teste sempre antes com `apache2ctl -t` (ou `httpd -t`). Veja [`../templates/apache-event-phpfpm.conf`](../templates/apache-event-phpfpm.conf).

---

## 3. LiteSpeed Enterprise (`LSWS`) & OpenLiteSpeed (`OLS`)

- **Diferença chave:** `LSWS` recarrega `.htaccess` automaticamente (compatível drop-in com Apache/cPanel/Plesk); `OpenLiteSpeed` lê regras de rewrite no vHost/restart (ótimo para stacks limpas Laravel/WordPress em VPS).
- **LSCache:** Cache de página em nível de servidor web com invalidação por tags (`X-LiteSpeed-Purge`), reduzindo chamadas ao PHP/banco em ordens de magnitude.
- **Portas & CLI:** WebAdmin padrão na porta **`7080`** (restrinja sempre via firewall/VPN/SSH tunnel, nunca aberta em `0.0.0.0/0`!). Controle via `/usr/local/lsws/bin/lswsctrl status|restart`.

---

## 4. Nginx, Caddy, Traefik & HAProxy

- **Nginx:** Configure `worker_processes auto;`, `worker_connections 4096;`, `keepalive 32;` nos `upstream`s, `server_tokens off;` e `limit_req_zone` contra flood ([`../templates/nginx-hardened-proxy.conf`](../templates/nginx-hardened-proxy.conf)). Valide sempre com `nginx -t && systemctl reload nginx`.
- **Caddy:** `caddy validate --config /etc/caddy/Caddyfile && systemctl reload caddy` — TLS 1.3 + HTTP/3 + renovação ACME automáticos.
- **Traefik:** Monte `/var/run/docker.sock` **read-only (`:ro`)** ou via socket proxy seguro; nunca exponha o dashboard `--api.insecure=true` publicamente.
- **HAProxy:** Valide antes com `haproxy -c -f /etc/haproxy/haproxy.cfg`; excelente para `option httpchk` e balanceamento TCP/L4.
