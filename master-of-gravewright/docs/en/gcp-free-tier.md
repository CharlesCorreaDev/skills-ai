# Free Gravewright VTT Deployment on Google Cloud Platform Free Tier (GCP)

[Português (Brasil)](../../docs/pt-BR/gcp-free-tier.md) · [General Documentation](../README.md)

This practical guide shows how to deploy and host **Gravewright VTT** on **Google Cloud Platform (GCP) Free Tier**, leveraging the **Always Free `e2-micro` VM instance** (perpetual free tier) plus **$300 USD trial credit** for new accounts, with complete support for Daphne ASGI, Redis, Nginx, and secure WebSockets (WSS).

---

## 1. Google Cloud Always Free Overview

- **Compute Engine (Always Free):**
  - **1 non-preemptible `e2-micro` VM instance** per month (2 shared vCPUs, 1 GB RAM).
  - Eligible regions:
    - Oregon: `us-west1`
    - Iowa: `us-central1`
    - South Carolina: `us-east1`
  - **Storage:** 30 GB standard persistent disk per month.
  - **Outbound Data:** 1 GB free outbound traffic to all external destinations per month.
- **Trial Credit:** $300 USD free trial credit for 90 days.

> [!IMPORTANT]
> The `e2-micro` has 1 GB of memory. Configuring **2 GiB to 4 GiB swap memory is mandatory** to prevent memory exhaustion during package installations and server boot.

---

## 2. Launching the GCP Compute Engine VM

1. Go to [Google Cloud Console](https://console.cloud.google.com/).
2. Navigate to **Compute Engine > VM instances**.
3. Click **Create Instance**.
4. **Configuration:**
   - **Name:** `gravewright-vtt`.
   - **Region:** Choose an Always Free eligible region: `us-central1`, `us-east1`, or `us-west1`.
   - **Machine type:** General-purpose > E2 series > **`e2-micro` (2 vCPU, 1 GB memory)**.
5. **Boot disk:**
   - OS: **Ubuntu**, Version: **Ubuntu 24.04 LTS** or **22.04 LTS**.
   - Boot disk type: **Standard persistent disk**.
   - Size: **30 GB** (matches Always Free limit).
6. **Firewall:**
   - Check **Allow HTTP traffic** (port 80).
   - Check **Allow HTTPS traffic** (port 443).
7. Click **Create**.
8. In **VPC Network > External IP addresses**, reserve the external IP as **Static** to keep it fixed.

---

## 3. Server Setup & System Configuration

SSH into the instance using the web SSH console or local SSH terminal:
```bash
ssh -i ~/.ssh/id_rsa username@<EXTERNAL_STATIC_IP>
```

### 3.1. Create Swap Space (Mandatory on e2-micro)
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

## 4. Install and Setup Gravewright VTT

```bash
sudo mkdir -p /srv/gravewright
sudo chown -R $USER:$USER /srv/gravewright
cd /srv/gravewright

# Sync production dependencies with uv
uv sync --locked --no-dev

# Generate secret key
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
Description=Gravewright VTT Server (GCP Compute Engine)
After=network.target redis-server.service

[Service]
Type=simple
User=username
WorkingDirectory=/srv/gravewright
EnvironmentFile=/srv/gravewright/.env
ExecStart=/home/username/.local/bin/uv run --locked --no-dev daphne -b 127.0.0.1 -p 3000 config.asgi:application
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
