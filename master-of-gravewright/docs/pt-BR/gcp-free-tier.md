# Implantação Gratuita do Gravewright VTT no Google Cloud Free Program (GCP)

[English](../../docs/en/gcp-free-tier.md) · [Documentação Geral](../README.pt-BR.md)

Este guia ensina como hospedar o **Gravewright VTT** aproveitando o **Google Cloud Free Tier**, incluindo a instância de computação **e2-micro Always Free** (vitalícia sem custos), além de **$300 USD de crédito gratuito** para novas contas, com suporte contínuo a Daphne ASGI, Redis, Nginx e WebSockets seguros (WSS).

---

## 1. Vantagens e Recursos do Google Cloud Free Tier

O Google Cloud oferece um dos níveis gratuitos vitalícios (*Always Free*) mais conhecidos:
- **Compute Engine (Always Free Vitalício):**
  - **1 instância de VM `e2-micro` não preemptível** por mês (2 vCPUs compartilhadas, 1 GB de memória RAM).
  - Elegível nas seguintes regiões dos EUA:
    - Oregon: `us-west1`
    - Iowa: `us-central1`
    - Carolina do Sul: `us-east1`
  - **Armazenamento:** 30 GB por mês de disco permanente padrão (Standard Persistent Disk).
  - **Rede:** 1 GB de tráfego de saída gratuito para a internet por mês (mais créditos promocionais).
- **Crédito de Boas-Vindas:** $300 USD de avaliação gratuita para utilizar em até 90 dias em qualquer serviço ou regiões mais próximas (ex: `southamerica-east1` / São Paulo).

> [!IMPORTANT]
> A máquina `e2-micro` possui 1 GB de RAM. Configurar **2 GiB a 4 GiB de memória swap** é obrigatório para evitar travamentos ou interrupções pelo Linux OOM killer durante instalação de pacotes e inicialização do servidor.

---

## 2. Passo a Passo de Criação da Instância no GCP

1. Acesse o [Google Cloud Console](https://console.cloud.google.com/).
2. Abra o menu de navegação e vá em **Compute Engine > Instâncias de VM**.
3. Clique em **Criar Instância**.
4. **Configurações Principais:**
   - **Nome:** `gravewright-vtt`.
   - **Região / Zona:** Selecione uma das regiões *Always Free* gratuitas: `us-central1` (Iowa), `us-east1` (Carolina do Sul) ou `us-west1` (Oregon).
   - **Configuração da Máquina:** Família **Uso Geral** > Série **E2** > Tipo de máquina **`e2-micro` (2 vCPUs, 1 GB de memória)**.
5. **Disco de Inicialização (Boot Disk):**
   - Clique em **Alterar**.
   - **Sistema Operacional:** `Ubuntu`.
   - **Versão:** `Ubuntu 24.04 LTS` ou `Ubuntu 22.04 LTS` (x86/64).
   - **Tipo de disco de inicialização:** `Disco permanente padrão` (Standard persistent disk).
   - **Tamanho:** `30 GB` (limite exato da gratuidade Always Free).
6. **Firewall:**
   - Marque as caixas:
     - ☑ **Permitir tráfego HTTP** (porta 80).
     - ☑ **Permitir tráfego HTTPS** (porta 443).
7. Clique em **Criar** e aguarde a VM ficar ativa com sinal verde.
8. **IP Externo Estático:** Em **Rede VPC > Endereços IP externos**, promova o IP efêmero da sua instância para **Estático** (reserva gratuita enquanto a instância estiver em execução).

---

## 3. Acesso SSH e Preparação do Sistema

Conecte-se via SSH direto pelo botão **SSH** do console da GCP ou via terminal gcloud / cliente SSH local:
```bash
# Se usar SSH tradicional com par de chaves:
ssh -i ~/.ssh/id_rsa usuario@<IP_EXTERNO_GCP>
```

### 3.1. Criar Arquivo de Swap (Essencial na e2-micro)
```bash
sudo fallocate -l 3G /swapfile
sudo chmod 600 /swapfile
sudo mkswap /swapfile
sudo swapon /swapfile
echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab
```

### 3.2. Instalação de Dependências
```bash
sudo apt update && sudo apt upgrade -y
sudo apt install -y curl git build-essential redis-server nginx certbot python3-certbot-nginx

sudo systemctl enable --now redis-server
redis-cli ping # Deve retornar PONG

curl -LsSf https://astral.sh/uv/install.sh | sh
source $HOME/.local/bin/env
```

---

## 4. Instalação e Preparação do Gravewright VTT

```bash
sudo mkdir -p /srv/gravewright
sudo chown -R $USER:$USER /srv/gravewright
cd /srv/gravewright

# Baixar release ou clonar o projeto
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

Migrações e coleta de arquivos estáticos:
```bash
mkdir -p /srv/gravewright/data/media /srv/gravewright/staticfiles
uv run --locked --no-dev python manage.py migrate --noinput
uv run --locked --no-dev python manage.py collectstatic --noinput
uv run --locked --no-dev python manage.py check --deploy
```

---

## 5. Serviço Systemd (Daphne ASGI)

Crie o arquivo `/etc/systemd/system/gravewright.service` (substitua `usuario` pelo seu usuário Linux na GCP):

```bash
sudo tee /etc/systemd/system/gravewright.service << EOF
[Unit]
Description=Gravewright VTT Server (GCP Compute Engine)
After=network.target redis-server.service

[Service]
Type=simple
User=$USER
WorkingDirectory=/srv/gravewright
EnvironmentFile=/srv/gravewright/.env
ExecStart=$HOME/.local/bin/uv run --locked --no-dev daphne -b 127.0.0.1 -p 3000 config.asgi:application
Restart=always
RestartSec=5
LimitNOFILE=65535

[Install]
WantedBy=multi-user.target
EOF
```

Ative e inicialize:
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

Ative o site e emita o certificado SSL:
```bash
sudo ln -s /etc/nginx/sites-available/gravewright /etc/nginx/sites-enabled/
sudo certbot --nginx -d vtt.seudominio.com
sudo nginx -t && sudo systemctl reload nginx
```
