# 🐧 Servidores Linux, Manutenção Preventiva & Tuning

> **Autor:** Charles Corrêa · **Versão:** `0.0.1-beta.1`

## 1. Diagnóstico Rápido em Servidor Linux

```bash
uptime && free -h && df -hT && lsblk
ss -tulpn                         # Portas em escuta
systemctl --failed                # Serviços com falha
journalctl -p err -n 50 --no-pager
```

## 2. Tuning de Kernel, Rede & Memória (`sysctl`)

- Use [`../templates/sysctl-web-tuning.conf`](../templates/sysctl-web-tuning.conf) em `/etc/sysctl.d/99-cloud-webops.conf`:
  - **`tcp_congestion_control = bbr` + `fq`:** melhora throughput e reduz latência sob perda de pacotes em links WAN/nuvem.
  - **`somaxconn = 4096`:** evita descarte de conexões sob picos de tráfego no Nginx/Caddy/HAProxy.
  - **`vm.swappiness = 10`:** mantém aplicações ativas em RAM; em servidores pequenos, considere **zram** comprimido.
  - **`fs.inotify.max_user_watches = 524288`:** evita erro `ENOSPC` em Node/watchers/containers.

## 3. Tuning de Serviços Web & Manutenção Preventiva

- **Nginx / Caddy:** Ative HTTP/2 (ou HTTP/3), `keepalive` para upstreams, `server_tokens off`, gzip/brotli e `limit_req` ([`../templates/nginx-hardened-proxy.conf`](../templates/nginx-hardened-proxy.conf)).
- **PHP-FPM:** Calcule `pm.max_children = (RAM_disponivel_para_PHP / memoria_media_por_worker)` para nunca causar OOMKill.
- **Rotina Semanal/Mensal:**
  - `unattended-upgrades` para patches críticos de segurança;
  - `logrotate` configurado para Nginx/apps;
  - Limpeza de `journalctl --vacuum-time=14d` e `docker/kiri system prune` controlado;
  - Teste mensal de **restore de backup** em VM/container isolado.
