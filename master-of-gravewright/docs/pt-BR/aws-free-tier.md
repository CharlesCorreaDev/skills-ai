# Implantação Gratuita do Gravewright VTT na AWS Free Tier (Amazon Web Services)

[English](../../docs/en/aws-free-tier.md) · [Documentação Geral](../README.pt-BR.md)

Este guia prático ensina como hospedar o **Gravewright VTT** aproveitando as camadas gratuitas da **Amazon Web Services (AWS Free Tier)**, incluindo 750 horas mensais de instâncias **EC2 `t4g.small` (ARM Graviton)** ou `t2.micro`/`t3.micro` nos primeiros 12 meses, com suporte completo a Daphne ASGI, Redis, Nginx e WebSockets seguros (WSS).

---

## 1. Vantagens e Limites da AWS Free Tier

A AWS oferece três tipos de nível gratuito:
- **12 Meses Grátis (Free Tier):**
  - **Amazon EC2:** 750 horas por mês de instâncias `t2.micro` (Intel x86) ou `t3.micro` (onde disponível) ou teste gratuito de instâncias **`t4g.small` (Processadores Graviton2 ARM64)**. 750 horas cobrem 1 instância ligada 24/7 o mês inteiro.
  - **Armazenamento Amazon EBS:** 30 GB de armazenamento SSD de uso geral (gp2 ou gp3).
  - **Transferência de Dados:** 100 GB de saída gratuita por mês para a internet.
- **Always Free:** Serviços como DynamoDB, Lambda e SNS.

> [!TIP]
> Para o Gravewright VTT, a instância **`t4g.small` (2 vCPUs, 2 GB RAM)** ou **`t3.micro` (2 vCPUs, 1 GB RAM com swap)** atende com folga campanhas simultâneas de RPG.

---

## 2. Passo a Passo de Criação da Instância EC2

1. Acesse o console da [AWS](https://aws.amazon.com/console/).
2. Abra o serviço **EC2** e clique em **Launch Instance** (Executar Instância).
3. **Nome:** `Gravewright-VTT-Server`.
4. **AMI (Amazon Machine Image):**
   - Selecione **Ubuntu Server 24.04 LTS** ou **22.04 LTS** (elegível para o nível gratuito).
   - Se escolher arquitetura `t4g`, marque **64-bit (Arm)**; se escolher `t2/t3`, mantenha **64-bit (x86)**.
5. **Instance Type:**
   - Selecione `t4g.small` (Free Trial para novas contas) ou `t2.micro` / `t3.micro` (Free Tier 12 meses).
6. **Key Pair (Par de Chaves):**
   - Crie um novo par de chaves `.pem` e salve em local seguro no seu computador.
7. **Network Settings (Security Group):**
   - Marque:
     - Allow SSH traffic from anywhere (`0.0.0.0/0` ou seu IP).
     - Allow HTTP traffic from the internet (porta 80).
     - Allow HTTPS traffic from the internet (porta 443).
8. **Configure Storage:**
   - Configure até **30 GiB** de volume gp3 (dentro do limite gratuito de 30 GB).
9. Clique em **Launch Instance**.
10. Em **EC2 > Elastic IPs**, aloque um IP Elástico e associe-o à sua instância para que o IP público não mude após reinicializações.

---

## 3. Preparação do Servidor via SSH

Conecte-se à instância:
```bash
ssh -i /caminho/do/seu-par-de-chaves.pem ubuntu@<IP_PUBLICO_ELASTICO>
```

### 3.1. Configurar Memória Swap (Essencial para instâncias de 1 a 2 GB RAM)
Para evitar falta de memória (*OOM*) durante compilações ou sincronização de pacotes:
```bash
sudo fallocate -l 2G /swapfile
sudo chmod 600 /swapfile
sudo mkswap /swapfile
sudo swapon /swapfile
echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab
```

### 3.2. Instalação dos Pacotes Básicos
```bash
sudo apt update && sudo apt upgrade -y
sudo apt install -y curl git build-essential redis-server nginx certbot python3-certbot-nginx

# Habilitar Redis em loopback
sudo systemctl enable --now redis-server
redis-cli ping # Retorna PONG

# Instalar o gerenciador uv
curl -LsSf https://astral.sh/uv/install.sh | sh
source $HOME/.local/bin/env
```

---

## 4. Configuração e Instalação do Gravewright VTT

```bash
sudo mkdir -p /srv/gravewright
sudo chown ubuntu:ubuntu /srv/gravewright
cd /srv/gravewright

# Baixar ou clonar o projeto
# git clone <URL_DO_REPOSITORIO> .

# Sincronizar dependências com uv
uv sync --locked --no-dev
```

### 4.1. Configuração do `.env`
Gere a chave secreta:
```bash
SECRET_KEY=$(uv run --locked python -c 'import secrets; print(secrets.token_urlsafe(64))')
```

Crie `/srv/gravewright/.env`:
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

Migrações e arquivos estáticos:
```bash
mkdir -p /srv/gravewright/data/media /srv/gravewright/staticfiles
uv run --locked --no-dev python manage.py migrate --noinput
uv run --locked --no-dev python manage.py collectstatic --noinput
uv run --locked --no-dev python manage.py check --deploy
```

---

## 5. Serviço Systemd (Daphne ASGI)

Crie `/etc/systemd/system/gravewright.service`:
```ini
[Unit]
Description=Gravewright VTT Server (AWS EC2)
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
```

Ative e inicie:
```bash
sudo systemctl daemon-reload
sudo systemctl enable --now gravewright
```

---

## 6. Nginx com SSL Let's Encrypt & WebSockets

Crie `/etc/nginx/sites-available/gravewright`:
```nginx
map $http_upgrade $gravewright_connection_upgrade {
    default upgrade;
    ''      close;
}

server {
    listen 80;
    server_name vtt.seudominio.com;
    return 308 https://$host$request_uri;
}

server {
    listen 443 ssl;
    server_name vtt.seudominio.com;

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
        proxy_buffering off;
        proxy_read_timeout 300s;
        proxy_send_timeout 300s;
    }
}
```

Ative o site e gere o certificado SSL gratuito:
```bash
sudo ln -s /etc/nginx/sites-available/gravewright /etc/nginx/sites-enabled/
sudo certbot --nginx -d vtt.seudominio.com
sudo nginx -t && sudo systemctl reload nginx
```
