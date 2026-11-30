# Implantação Gratuita do Gravewright VTT na Microsoft Azure Free Services

[English](../../docs/en/azure-free-tier.md) · [Documentação Geral](../README.pt-BR.md)

Este guia ensina como hospedar o **Gravewright VTT** aproveitando os serviços gratuitos da **Microsoft Azure**, incluindo **750 horas mensais** de máquina virtual **B1s (1 vCPU, 1 GB RAM)** nos primeiros 12 meses e créditos de avaliação para novas contas, com suporte completo a Daphne ASGI, Redis, Nginx e WebSockets seguros (WSS).

---

## 1. Recursos da Azure Free Tier

- **12 Meses Gratuitos:**
  - **Azure Virtual Machines:** 750 horas por mês de VM Linux na série **B1s (1 vCPU, 1 GiB de memória RAM)**.
  - **Managed Disks:** 2 discos SSD de 64 GB (P6) inclusos gratuitamente nos primeiros 12 meses.
  - **Transferência de Saída:** 15 GB gratuitos de dados de saída para a internet por mês (mais 100 GB pela CDN Azure, se aplicável).
- **Crédito Inicial:** Normalmente $200 USD (ou R$ 1.000+) de crédito válido por 30 dias para novas contas.

> [!IMPORTANT]
> A VM `B1s` possui 1 GiB de RAM. É **obrigatório criar um arquivo de swap de pelo menos 2 GiB a 4 GiB** para garantir que a compilação de pacotes Python (`uv`) e a inicialização do Django/Daphne e Redis ocorram sem interrupções por falta de memória.

---

## 2. Criação da Máquina Virtual no Portal Azure

1. Acesse o [Portal da Azure](https://portal.azure.com/).
2. Na barra de pesquisa, digite **Máquinas Virtuais** (Virtual Machines) e clique em **Criar > Máquina virtual do Azure**.
3. **Configurações Básicas:**
   - **Grupo de Recursos:** Crie um novo, ex: `rg-gravewright-vtt`.
   - **Nome da Máquina Virtual:** `vm-gravewright-vtt`.
   - **Região:** Escolha a mais próxima (ex: `East US` ou `Brazil South` elegível ao free tier).
   - **Imagem:** **Ubuntu Server 24.04 LTS - x64 Gen2** ou 22.04 LTS.
   - **Tamanho:** **Standard_B1s** (1 vCPU, 1 GiB de memória - elegível para o nível gratuito).
4. **Conta de Administrador:**
   - Tipo de autenticação: **Chave pública SSH**.
   - Nome de usuário: `azureuser`.
   - Gere e baixe o par de chaves SSH (`.pem`).
5. **Regras de Porta de Entrada (Networking / NSG):**
   - Selecione para permitir: **SSH (22)**, **HTTP (80)** e **HTTPS (443)**.
6. **Discos:**
   - Disco de SO: Standard SSD de 30 a 64 GB.
7. Clique em **Revisar + Criar** e aguarde a implantação.
8. No painel da VM criada, vá em **Rede** (Networking) e marque o IP público como **Estático** para evitar trocas após reinicialização.

---

## 3. Preparação do Servidor via SSH

Conecte-se à VM:
```bash
ssh -i /caminho/chave.pem azureuser@<IP_PUBLICO_AZURE>
```

### 3.1. Configuração Obrigatória de Swap (2GB a 4GB)
```bash
sudo fallocate -l 3G /swapfile
sudo chmod 600 /swapfile
sudo mkswap /swapfile
sudo swapon /swapfile
echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab
```

### 3.2. Instalação dos Pacotes Essenciais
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
sudo chown azureuser:azureuser /srv/gravewright
cd /srv/gravewright

# Sincronizar dependências em modo de produção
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

Migrações e estáticos:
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

Ative e inicie o serviço:
```bash
sudo systemctl daemon-reload
sudo systemctl enable --now gravewright
```

---

## 6. Nginx com SSL Let's Encrypt & WebSockets

Configure `/etc/nginx/sites-available/gravewright`:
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
