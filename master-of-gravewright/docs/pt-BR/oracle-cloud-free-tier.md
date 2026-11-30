# Implantação Gratuita do Gravewright VTT na Oracle Cloud Free Tier (OCI)

[English](../../docs/en/oracle-cloud-free-tier.md) · [Documentação Geral](../README.pt-BR.md)

Este guia prático ensina como hospedar o **Gravewright VTT** 100% gratuitamente na **Oracle Cloud Infrastructure (OCI) Always Free Tier**, aproveitando instâncias Ampere ARM64 com até 4 OCPUs, 24 GB de RAM e 200 GB de armazenamento em bloco, com terminação TLS/SSL automática e suporte contínuo a WebSockets (WSS).

---

## 1. Vantagens da Oracle Cloud Always Free

A OCI disponibiliza recursos gratuitos vitalícios ideais para servidores de RPG e VTT:
- **VM.Standard.A1.Flex (ARM64 / Ampere):** Até 4 OCPUs e 24 GB de memória RAM (podendo criar 1 VM parruda ou dividir entre instâncias).
- **Armazenamento:** 200 GB de Block Volume inclusos no Free Tier.
- **Rede:** 1 IP Público reservado (IPv4 estático) e 10 TB de tráfego de saída gratuito por mês.
- **SO Recomendado:** Ubuntu 22.04 LTS ou Ubuntu 24.04 LTS (AArch64/ARM64).

---

## 2. Passo a Passo de Criação da Instância na OCI

1. Acesse o console da [Oracle Cloud](https://cloud.oracle.com/).
2. No menu de navegação, vá em **Compute > Instances** e clique em **Create Instance**.
3. **Image and Shape:**
   - **Imagem:** Ubuntu 22.04 ou 24.04 Canonical (ARM / AArch64).
   - **Shape:** `Ampere` (VM.Standard.A1.Flex) — Aloque por exemplo **2 a 4 OCPUs** e **8 a 16 GB de RAM** (dentro do limite gratuito de 4 OCPUs e 24 GB).
4. **Networking:**
   - Crie ou selecione uma VCN (Virtual Cloud Network) e sub-rede pública.
   - Certifique-se de marcar: **Assign a public IPv4 address**.
5. **Add SSH Keys:**
   - Baixe as chaves privadas e públicas geradas ou envie sua chave pública SSH (`~/.ssh/id_rsa.pub`).
6. Clique em **Create** e aguarde a VM ficar no estado *Running*. Anote o **IP Público**.

---

## 3. Configuração de Rede e Firewall (Portas 80 e 443)

A Oracle Cloud possui duas camadas de firewall: as **Listas de Segurança da VCN (Security Lists)** e o firewall local da máquina virtual (`iptables` / `ufw`).

### 3.1. Liberar Portas na VCN (Oracle Security List)
1. No painel da VM, clique no link da sua **Subnet**.
2. Clique na **Default Security List** da sub-rede.
3. Em **Ingress Rules**, clique em **Add Ingress Rules**:
   - **Source CIDR:** `0.0.0.0/0`
   - **IP Protocol:** `TCP`
   - **Destination Port Range:** `80,443`
   - **Description:** `HTTP e HTTPS / WebSockets para Gravewright VTT`
4. Clique em **Add Ingress Rules**.

### 3.2. Liberar Firewall Interno do Ubuntu (SSH)
Acesse a instância via SSH:
```bash
ssh -i /caminho/da/sua-chave.key ubuntu@<SEU_IP_PUBLICO>
```

No Ubuntu na Oracle Cloud, o `iptables` vem com regras restritivas por padrão. Execute:
```bash
# Permite tráfego nas portas 80 e 443
sudo iptables -I INPUT 6 -m state --state NEW -p tcp --dport 80 -j ACCEPT
sudo iptables -I INPUT 6 -m state --state NEW -p tcp --dport 443 -j ACCEPT
sudo netfilter-persistent save
```
*(Se estiver usando `ufw`: `sudo ufw allow 80/tcp && sudo ufw allow 443/tcp && sudo ufw reload`)*.

---

## 4. Instalação de Pré-requisitos no Servidor

Atualize o sistema e instale as ferramentas necessárias (Python 3.14+, uv, Redis, Nginx, Certbot):

```bash
sudo apt update && sudo apt upgrade -y
sudo apt install -y curl git build-essential redis-server nginx certbot python3-certbot-nginx

# Certifique-se que o Redis está ativo e em loopback
sudo systemctl enable --now redis-server
redis-cli ping # Deve responder PONG

# Instalação do gerenciador 'uv' (Astral)
curl -LsSf https://astral.sh/uv/install.sh | sh
source $HOME/.local/bin/env
```

---

## 5. Instalação e Preparação do Gravewright VTT

Crie o diretório de produção e clone ou descompacte o Gravewright:

```bash
sudo mkdir -p /srv/gravewright
sudo chown ubuntu:ubuntu /srv/gravewright
cd /srv/gravewright

# Exemplo clonando o repositório ou descompactando o release:
# git clone <URL_DO_REPOSITORIO> .
# ou descompacte Gravewright-x.x.x-django.zip

# Sincronizar dependências com uv (produção ARM64)
uv sync --locked --no-dev
```

### 5.1. Configuração do `.env` Protegido
Gere a chave secreta:
```bash
SECRET_KEY=$(uv run --locked python -c 'import secrets; print(secrets.token_urlsafe(64))')
```

Crie o arquivo `/srv/gravewright/.env`:
```dotenv
DJANGO_DEBUG=false
DJANGO_SECRET_KEY=sua_chave_gerada_acima
DJANGO_ALLOWED_HOSTS=vtt.seudominio.com
GRAVEWRIGHT_PUBLIC_ORIGIN=https://vtt.seudominio.com
TRUSTED_PROXIES=127.0.0.1/32
GRAVEWRIGHT_REDIS_URL=redis://127.0.0.1:6379/0
GRAVEWRIGHT_HOST=127.0.0.1
GRAVEWRIGHT_PORT=3000
GRAVEWRIGHT_DATABASE=data/gravewright.sqlite3
GRAVEWRIGHT_MEDIA_ROOT=data/media
```

Execute as migrações e coleta de estáticos:
```bash
mkdir -p /srv/gravewright/data/media /srv/gravewright/staticfiles
uv run --locked --no-dev python manage.py migrate --noinput
uv run --locked --no-dev python manage.py collectstatic --noinput
uv run --locked --no-dev python manage.py check --deploy
```

---

## 6. Criação do Serviço Systemd (Daphne ASGI)

Crie o serviço `/etc/systemd/system/gravewright.service`:

```bash
sudo tee /etc/systemd/system/gravewright.service << 'EOF'
[Unit]
Description=Gravewright VTT Server (Daphne ASGI)
After=network.target redis-server.service

[Service]
Type=simple
User=ubuntu
WorkingDirectory=/srv/gravewright
EnvironmentFile=/srv/gravewright/.env
ExecStart=/home/ubuntu/.local/bin/uv run --locked --no-dev daphne -b 127.0.0.1 -p 3000 config.asgi:application
Restart=always
RestartSec=5
LimitNOFILE=65535

[Install]
WantedBy=multi-user.target
EOF
```

Ative o serviço:
```bash
sudo systemctl daemon-reload
sudo systemctl enable --now gravewright
sudo systemctl status gravewright
```

---

## 7. Configuração do Proxy Reverso Nginx e Certificado SSL Let's Encrypt

### 7.1. Bloco de Configuração Nginx
Crie `/etc/nginx/sites-available/gravewright`:

```nginx
map $http_upgrade $gravewright_connection_upgrade {
    default upgrade;
    ''      close;
}

server {
    listen 80;
    server_name vtt.seudominio.com;

    # O Certbot usará este bloco para autenticar e redirecionará para HTTPS
    location / {
        return 308 https://$host$request_uri;
    }
}

server {
    listen 443 ssl;
    server_name vtt.seudominio.com;

    # Certificados providos pelo Certbot
    ssl_certificate /etc/letsencrypt/live/vtt.seudominio.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/vtt.seudominio.com/privkey.pem;
    ssl_protocols TLSv1.2 TLSv1.3;

    client_max_body_size 100m;

    location /static/ {
        alias /srv/gravewright/staticfiles/;
        expires 30d;
        add_header Cache-Control "public, max-age=2592000, immutable";
    }

    location /media/ {
        alias /srv/gravewright/data/media/;
    }

    location / {
        proxy_pass http://127.0.0.1:3000;
        proxy_http_version 1.1;
        proxy_set_header Host $http_host;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection $gravewright_connection_upgrade;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_set_header X-Forwarded-For $remote_addr;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header Forwarded "";
        proxy_set_header X-Forwarded-Host "";
        proxy_set_header X-Forwarded-Port "";
        proxy_buffering off;
        proxy_read_timeout 300s;
        proxy_send_timeout 300s;
    }
}
```

Ative o site no Nginx e emita o certificado com o Certbot:
```bash
sudo ln -s /etc/nginx/sites-available/gravewright /etc/nginx/sites-enabled/
# Obtenha o certificado Let's Encrypt
sudo certbot --nginx -d vtt.seudominio.com
sudo nginx -t && sudo systemctl reload nginx
```

---

## 8. Domínio Gratuito (DuckDNS / No-IP / Cloudflare)

Caso você não possua um domínio personalizado pago:
1. Registre um domínio gratuito em [DuckDNS](https://www.duckdns.org/) (ex: `minhamesa-rpg.duckdns.org`).
2. Aponte o subdomínio para o **IP Público da sua instância OCI**.
3. No `.env`, defina:
   - `DJANGO_ALLOWED_HOSTS=minhamesa-rpg.duckdns.org`
   - `GRAVEWRIGHT_PUBLIC_ORIGIN=https://minhamesa-rpg.duckdns.org`
4. Emita o certificado com:
   ```bash
   sudo certbot --nginx -d minhamesa-rpg.duckdns.org
   ```

---

## 9. Manutenção, Atualizações e Backups Sem Custos

- **Backup Automático:** Utilize crontab ou script para fazer backup do SQLite (`/srv/gravewright/data/gravewright.sqlite3`) e da pasta `/srv/gravewright/data/media/` para o Oracle Cloud Object Storage (que oferece 10 GB gratuitos) ou Google Drive via `rclone`.
- **Prevenção de Inatividade OCI:** Como instâncias Always Free inativas (baixo uso de CPU e memória) podem ser marcadas para reciclagem, manter seu servidor de VTT com Redis e Daphne ativos é ideal para sinalizar utilização contínua.
