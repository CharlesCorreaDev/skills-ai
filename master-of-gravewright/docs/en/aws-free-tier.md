# Free Gravewright VTT Deployment on AWS Free Tier (Amazon Web Services)

[Português (Brasil)](../../docs/pt-BR/aws-free-tier.md) · [General Documentation](../README.md)

This practical guide shows how to deploy and host **Gravewright VTT** using **Amazon Web Services (AWS Free Tier)**, taking advantage of 750 free monthly hours of **EC2 `t4g.small` (ARM Graviton)** or `t2.micro`/`t3.micro` instances during the first 12 months, complete with Daphne ASGI, Redis, Nginx, and secure WebSockets (WSS).

---

## 1. AWS Free Tier Benefits and Limits

AWS offers three tiers of free services:
- **12 Months Free:**
  - **Amazon EC2:** 750 hours/month of `t2.micro` or `t3.micro` (Intel x86) or `t4g.small` free trial (ARM Graviton2). Enough to run 1 VM continuously 24/7.
  - **EBS Storage:** 30 GB of general purpose SSD (gp2/gp3).
  - **Outbound Data Transfer:** 100 GB free per month to the public internet.

---

## 2. Launching the EC2 Instance

1. Open the [AWS Console](https://aws.amazon.com/console/) and navigate to **EC2**.
2. Click **Launch Instance**.
3. Name: `Gravewright-VTT-Server`.
4. **AMI:** Ubuntu Server 24.04 LTS or 22.04 LTS (Free Tier eligible).
5. **Instance Type:** `t4g.small` (ARM) or `t3.micro` / `t2.micro` (x86).
6. **Key Pair:** Create or select an existing SSH key pair (`.pem`).
7. **Security Group:** Allow SSH (port 22), HTTP (port 80), and HTTPS (port 443).
8. **Storage:** Set root EBS volume up to 30 GiB gp3.
9. Launch the instance and allocate an **Elastic IP** in EC2 console to ensure a permanent static public IP.

---

## 3. Server Setup & System Configuration

SSH into your server:
```bash
ssh -i /path/to/key.pem ubuntu@<ELASTIC_PUBLIC_IP>
```

### 3.1. Configure 2GB Swap Memory
```bash
sudo fallocate -l 2G /swapfile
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

## 4. Install and Configure Gravewright VTT

```bash
sudo mkdir -p /srv/gravewright
sudo chown ubuntu:ubuntu /srv/gravewright
cd /srv/gravewright

# Sync dependencies using uv
uv sync --locked --no-dev

# Generate private secret key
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

Migrate and prepare assets:
```bash
mkdir -p /srv/gravewright/data/media /srv/gravewright/staticfiles
uv run --locked --no-dev python manage.py migrate --noinput
uv run --locked --no-dev python manage.py collectstatic --noinput
uv run --locked --no-dev python manage.py check --deploy
```

---

## 5. Systemd Daphne Service

Create `/etc/systemd/system/gravewright.service`:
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

Enable service:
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

Activate and issue SSL:
```bash
sudo ln -s /etc/nginx/sites-available/gravewright /etc/nginx/sites-enabled/
sudo certbot --nginx -d vtt.yourdomain.com
sudo nginx -t && sudo systemctl reload nginx
```
