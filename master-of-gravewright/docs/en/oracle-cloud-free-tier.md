# Free Gravewright VTT Deployment on Oracle Cloud Free Tier (OCI)

[Português (Brasil)](../../docs/pt-BR/oracle-cloud-free-tier.md) · [General Documentation](../README.md)

This practical guide shows how to deploy and run **Gravewright VTT** 100% free of charge on **Oracle Cloud Infrastructure (OCI) Always Free Tier**, leveraging Ampere ARM64 instances with up to 4 OCPUs, 24 GB RAM, and 200 GB block storage, complete with automated TLS/SSL termination and continuous WebSocket (WSS) support.

---

## 1. Oracle Cloud Always Free Benefits

OCI provides generous perpetual free tier resources perfectly suited for RPG and VTT hosting:
- **VM.Standard.A1.Flex (ARM64 / Ampere):** Up to 4 OCPUs and 24 GB RAM.
- **Storage:** 200 GB of Block Volume included for free.
- **Networking:** 1 reserved public IPv4 and 10 TB of monthly outbound data transfer.
- **Recommended OS:** Ubuntu 22.04 LTS or Ubuntu 24.04 LTS (AArch64/ARM64).

---

## 2. Creating the OCI Compute Instance

1. Log into the [Oracle Cloud Console](https://cloud.oracle.com/).
2. Under **Compute > Instances**, click **Create Instance**.
3. **Image and Shape:**
   - **Image:** Canonical Ubuntu 22.04 or 24.04 (ARM / AArch64).
   - **Shape:** `Ampere` (VM.Standard.A1.Flex) — e.g., allocate **2 to 4 OCPUs** and **8 to 16 GB RAM**.
4. **Networking:**
   - Choose or create a Virtual Cloud Network (VCN) with a public subnet.
   - Ensure **Assign a public IPv4 address** is checked.
5. **Add SSH Keys:**
   - Download or upload your SSH public key (`~/.ssh/id_rsa.pub`).
6. Click **Create** and wait until state is *Running*. Note your **Public IP**.

---

## 3. Firewall & Security Rules (Ports 80 & 443)

### 3.1. VCN Security List (Oracle Cloud Console)
1. In the instance details, open the **Subnet** link.
2. Select the **Default Security List**.
3. Under **Ingress Rules**, click **Add Ingress Rules**:
   - **Source CIDR:** `0.0.0.0/0`
   - **IP Protocol:** `TCP`
   - **Destination Port Range:** `80,443`
   - **Description:** `HTTP, HTTPS and WebSockets for Gravewright VTT`
4. Confirm by clicking **Add Ingress Rules**.

### 3.2. Host Firewall (Ubuntu)
SSH into the VM:
```bash
ssh -i /path/to/key.key ubuntu@<YOUR_PUBLIC_IP>
```

Open inbound ports in iptables:
```bash
sudo iptables -I INPUT 6 -m state --state NEW -p tcp --dport 80 -j ACCEPT
sudo iptables -I INPUT 6 -m state --state NEW -p tcp --dport 443 -j ACCEPT
sudo netfilter-persistent save
```

---

## 4. Server Prerequisites Installation

Install Python, uv, Redis, Nginx, and Certbot:

```bash
sudo apt update && sudo apt upgrade -y
sudo apt install -y curl git build-essential redis-server nginx certbot python3-certbot-nginx

sudo systemctl enable --now redis-server
redis-cli ping # Should reply PONG

# Install uv package manager
curl -LsSf https://astral.sh/uv/install.sh | sh
source $HOME/.local/bin/env
```

---

## 5. Setting Up Gravewright VTT

```bash
sudo mkdir -p /srv/gravewright
sudo chown ubuntu:ubuntu /srv/gravewright
cd /srv/gravewright

# Extract release archive or clone repository
# git clone <REPO_URL> .

# Sync dependencies for production ARM64
uv sync --locked --no-dev
```

### 5.1. Generate Secret Key & `.env`
```bash
SECRET_KEY=$(uv run --locked python -c 'import secrets; print(secrets.token_urlsafe(64))')
```

Create `/srv/gravewright/.env`:
```dotenv
DJANGO_DEBUG=false
DJANGO_SECRET_KEY=your_generated_secret_key_here
DJANGO_ALLOWED_HOSTS=vtt.yourdomain.com
GRAVEWRIGHT_PUBLIC_ORIGIN=https://vtt.yourdomain.com
TRUSTED_PROXIES=127.0.0.1/32
GRAVEWRIGHT_REDIS_URL=redis://127.0.0.1:6379/0
GRAVEWRIGHT_HOST=127.0.0.1
GRAVEWRIGHT_PORT=3000
GRAVEWRIGHT_DATABASE=data/gravewright.sqlite3
GRAVEWRIGHT_MEDIA_ROOT=data/media
```

Run database migrations and collect static files:
```bash
mkdir -p /srv/gravewright/data/media /srv/gravewright/staticfiles
uv run --locked --no-dev python manage.py migrate --noinput
uv run --locked --no-dev python manage.py collectstatic --noinput
uv run --locked --no-dev python manage.py check --deploy
```

---

## 6. Systemd Service Setup

Create `/etc/systemd/system/gravewright.service`:
```ini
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
```

Enable and start:
```bash
sudo systemctl daemon-reload
sudo systemctl enable --now gravewright
```

---

## 7. Nginx & Let's Encrypt SSL Configuration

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
        proxy_set_header Forwarded "";
        proxy_set_header X-Forwarded-Host "";
        proxy_set_header X-Forwarded-Port "";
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

---

## 8. Free Dynamic DNS (DuckDNS / No-IP)

If you don't own a custom domain, register a free domain using [DuckDNS](https://www.duckdns.org/) (e.g. `my-rpg.duckdns.org`), point it to your OCI instance Public IP, configure it in `.env` and obtain your Let's Encrypt certificate.
