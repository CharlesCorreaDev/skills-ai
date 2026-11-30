# Free Gravewright VTT Deployment on Microsoft Azure Free Services

[Português (Brasil)](../../docs/pt-BR/azure-free-tier.md) · [General Documentation](../README.md)

This practical guide shows how to deploy and run **Gravewright VTT** on **Microsoft Azure Free Services**, utilizing **750 monthly hours** of a Linux **Standard_B1s VM (1 vCPU, 1 GB RAM)** for the first 12 months, complete with Daphne ASGI, Redis, Nginx reverse proxy, and secure WebSockets (WSS).

---

## 1. Azure Free Tier Overview

- **12 Months Free:**
  - **Azure Virtual Machines:** 750 hours/month of Linux `Standard_B1s` (1 vCPU, 1 GiB RAM). Enough to keep 1 VM online 24/7.
  - **Managed Disks:** Two 64 GB SSD (P6) disks included free during the first 12 months.
  - **Outbound Data Transfer:** 15 GB free egress bandwidth per month.
- **Trial Credits:** Often includes $200 USD in cloud credits for the first 30 days.

> [!IMPORTANT]
> The `B1s` VM has 1 GiB RAM. Creating a **2 GiB to 4 GiB swapfile is mandatory** to prevent Out-Of-Memory (OOM) errors during Python package installation, static collection, and server startup.

---

## 2. Creating the Azure Virtual Machine

1. Log into the [Azure Portal](https://portal.azure.com/).
2. Search for **Virtual Machines** and click **Create > Azure virtual machine**.
3. **Basics:**
   - **Resource Group:** Create new (e.g., `rg-gravewright-vtt`).
   - **VM Name:** `vm-gravewright-vtt`.
   - **Region:** Pick a nearby region (e.g., `East US`).
   - **Image:** Canonical Ubuntu Server 24.04 LTS or 22.04 LTS (x64 Gen2).
   - **Size:** `Standard_B1s` (1 vCPU, 1 GiB RAM - Free Tier eligible).
4. **Administrator Account:**
   - Authentication type: **SSH public key**.
   - Username: `azureuser`.
   - Generate and download the private key (`.pem`).
5. **Inbound Port Rules (Networking):**
   - Check **SSH (22)**, **HTTP (80)**, and **HTTPS (443)**.
6. **Disks:** Standard SSD (30 to 64 GB).
7. Review and click **Create**. Under VM Networking, assign a **Static Public IP**.

---

## 3. Server Configuration & Setup

Connect via SSH:
```bash
ssh -i /path/to/key.pem azureuser@<AZURE_PUBLIC_IP>
```

### 3.1. Configure 3GB Swap Memory
```bash
sudo fallocate -l 3G /swapfile
sudo chmod 600 /swapfile
sudo mkswap /swapfile
sudo swapon /swapfile
echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab
```

### 3.2. Install Prerequisites
```bash
sudo apt update && sudo apt upgrade -y
sudo apt install -y curl git build-essential redis-server nginx certbot python3-certbot-nginx

sudo systemctl enable --now redis-server
curl -LsSf https://astral.sh/uv/install.sh | sh
source $HOME/.local/bin/env
```

---

## 4. Install Gravewright VTT

```bash
sudo mkdir -p /srv/gravewright
sudo chown azureuser:azureuser /srv/gravewright
cd /srv/gravewright

# Sync production dependencies with uv
uv sync --locked --no-dev
```

### 4.1. Setup `.env`
```bash
SECRET_KEY=$(uv run --locked python -c 'import secrets; print(secrets.token_urlsafe(64))')
```

Create `/srv/gravewright/.env`:
```dotenv
DJANGO_DEBUG=false
DJANGO_SECRET_KEY=your_generated_secret_key
DJANGO_ALLOWED_HOSTS=vtt.yourdomain.com
GRAVEWRIGHT_PUBLIC_ORIGIN=https://vtt.yourdomain.com
TRUSTED_PROXIES=127.0.0.1/32
GRAVEWRIGHT_REDIS_URL=redis://127.0.0.1:6379/0
GRAVEWRIGHT_HOST=127.0.0.1
GRAVEWRIGHT_PORT=3000
GRAVEWRIGHT_DATABASE=data/gravewright.sqlite3
GRAVEWRIGHT_MEDIA_ROOT=data/media
```

Migrate and collect static assets:
```bash
mkdir -p /srv/gravewright/data/media /srv/gravewright/staticfiles
uv run --locked --no-dev python manage.py migrate --noinput
uv run --locked --no-dev python manage.py collectstatic --noinput
uv run --locked --no-dev python manage.py check --deploy
```

---

## 5. Systemd Service Setup

Create `/etc/systemd/system/gravewright.service`:
```ini
[Unit]
Description=Gravewright VTT Server (Azure VM)
After=network.target redis-server.service

[Service]
Type=simple
User=azureuser
WorkingDirectory=/srv/gravewright
EnvironmentFile=/srv/gravewright/.env
ExecStart=/home/azureuser/.local/bin/uv run --locked --no-dev daphne -b 127.0.0.1 -p 3000 config.asgi:application
Restart=always
RestartSec=5
LimitNOFILE=65535

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo systemctl daemon-reload
sudo systemctl enable --now gravewright
```

---

## 6. Nginx & Free Let's Encrypt SSL

Configure `/etc/nginx/sites-available/gravewright`:
```nginx
map $http_upgrade $gravewright_connection_upgrade {
    default upgrade;
    ''      close;
}

server {
    listen 80;
    server_name vtt.yourdomain.com;
    return 308 https://$host$request_uri;
}

server {
    listen 443 ssl;
    server_name vtt.yourdomain.com;

    ssl_certificate /etc/letsencrypt/live/vtt.yourdomain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/vtt.yourdomain.com/privkey.pem;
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

Enable site and request SSL certificate:
```bash
sudo ln -s /etc/nginx/sites-available/gravewright /etc/nginx/sites-enabled/
sudo certbot --nginx -d vtt.yourdomain.com
sudo nginx -t && sudo systemctl reload nginx
```
