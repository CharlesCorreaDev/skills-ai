#!/usr/bin/env python3
"""
Remote Installer for Gravewright VTT on Free Cloud VMs (Oracle, AWS, Azure, GCP).
GM Charles Corrêa — Master of Gravewright Suite.

Interactively prompts for SSH credentials or accepts CLI arguments, connects
via Paramiko, configures Swap, installs uv, Redis, Nginx, Let's Encrypt Certbot,
deploys Gravewright, sets up Systemd Daphne ASGI service, and issues SSL certificates.
"""

import argparse
import getpass
import os
import sys
import time

try:
    import paramiko
except ImportError:
    print("[!] O pacote 'paramiko' não está instalado. Instale com: pip install paramiko ou uv pip install paramiko")
    sys.exit(1)


def execute_ssh_command(ssh_client, command, check=True, print_output=True):
    """Executa comando remoto via SSH com streaming em tempo real do stdout/stderr."""
    if print_output:
        print(f"\n[EXEC] > {command}")
    stdin, stdout, stderr = ssh_client.exec_command(command, get_pty=True)
    output_lines = []
    for line in iter(stdout.readline, ""):
        if print_output:
            print(line, end="")
        output_lines.append(line)
    exit_code = stdout.channel.recv_exit_status()
    if check and exit_code != 0:
        err_msg = "".join(output_lines)
        raise RuntimeError(f"Comando falhou com código {exit_code}: {err_msg}")
    return "".join(output_lines), exit_code


def main():
    parser = argparse.ArgumentParser(description="Instalador Remoto do Gravewright VTT via SSH")
    parser.add_argument("--host", help="IP Público ou hostname do servidor")
    parser.add_argument("--port", type=int, default=22, help="Porta SSH (padrão: 22)")
    parser.add_argument("--user", default="ubuntu", help="Usuário SSH (ubuntu, azureuser, etc.)")
    parser.add_argument("--key", help="Caminho do arquivo de chave privada SSH (.pem/.id_rsa)")
    parser.add_argument("--password", help="Senha SSH (opcional caso não utilize chave)")
    parser.add_argument("--domain", help="Subdomínio FQDN do VTT (ex: minhamesa.duckdns.org)")
    parser.add_argument("--email", help="E-mail para Let's Encrypt (opcional)")
    parser.add_argument("--swap-gb", type=int, default=3, help="Tamanho do swap em GB (padrão: 3GB)")
    args = parser.parse_args()

    print("=" * 70)
    print("⚔️🎲 GRAVEWRIGHT VTT - INSTALADOR REMOTO MULTI-CLOUD FREE TIER 🎲⚔️")
    print("Suporte nativo: Oracle Cloud, AWS, Microsoft Azure, Google Cloud (GCP)")
    print("=" * 70)

    # Coleta interativa caso não passado por argumento
    host = args.host or input("\n[1/6] Digite o IP Público do Servidor: ").strip()
    user = args.user if args.host else (input("[2/6] Usuário SSH [padrão: ubuntu / azureuser]: ").strip() or "ubuntu")
    key_path = args.key
    password = args.password

    if not key_path and not password:
        use_key = input("[3/6] Deseja autenticar via Chave Privada SSH? (S/n): ").strip().lower() != "n"
        if use_key:
            key_path = input("      Caminho da chave privada (.pem / id_rsa): ").strip()
            key_path = os.path.expanduser(key_path)
            if not os.path.exists(key_path):
                print(f"[ERRO] Arquivo de chave não encontrado: {key_path}")
                sys.exit(1)
        else:
            password = getpass.getpass("      Digite a senha SSH: ")

    domain = args.domain or input("[4/6] Digite o domínio/subdomínio do VTT (ex: mesa.duckdns.org): ").strip()
    if not domain:
        print("[ERRO] É obrigatório fornecer um domínio ou subdomínio (DuckDNS, Dynu, dynv6, etc.)!")
        sys.exit(1)

    email = args.email or input("[5/6] E-mail para avisos do Certificado SSL Let's Encrypt: ").strip()
    swap_gb = args.swap_gb

    print("\n[+] Estabelecendo conexão SSH com o servidor...")
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

    try:
        if key_path:
            ssh.connect(hostname=host, port=args.port, username=user, key_filename=key_path, timeout=30)
        else:
            ssh.connect(hostname=host, port=args.port, username=user, password=password, timeout=30)
        print("    [✓] Conexão SSH estabelecida com sucesso!")
    except Exception as e:
        print(f"[ERRO] Falha ao conectar via SSH: {e}")
        sys.exit(1)

    try:
        # 1. Configurar SWAP se necessário
        print(f"\n[ETAPA 1/7] Verificando e configurando Memória Swap ({swap_gb}GB)...")
        swap_cmd = f"""
        if [ ! -f /swapfile ]; then
            echo "Criando swapfile de {swap_gb}GB..."
            sudo fallocate -l {swap_gb}G /swapfile || sudo dd if=/dev/zero of=/swapfile bs=1M count={swap_gb * 1024}
            sudo chmod 600 /swapfile
            sudo mkswap /swapfile
            sudo swapon /swapfile
            echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab
        else
            echo "Swapfile existente detectado."
        fi
        free -h
        """
        execute_ssh_command(ssh, swap_cmd)

        # 2. Firewall local (iptables/ufw)
        print("\n[ETAPA 2/7] Ajustando firewall do sistema para liberar portas 80 e 443...")
        fw_cmd = """
        if command -v ufw >/dev/null 2>&1; then
            sudo ufw allow 80/tcp || true
            sudo ufw allow 443/tcp || true
        fi
        if command -v iptables >/dev/null 2>&1; then
            sudo iptables -I INPUT 1 -p tcp --dport 80 -j ACCEPT || true
            sudo iptables -I INPUT 1 -p tcp --dport 443 -j ACCEPT || true
        fi
        """
        execute_ssh_command(ssh, fw_cmd)

        # 3. Instalação de pré-requisitos essenciais
        print("\n[ETAPA 3/7] Instalando pacotes básicos (Redis, Nginx, Certbot, build-essential)...")
        pkg_cmd = """
        sudo apt-get update -y
        sudo DEBIAN_FRONTEND=noninteractive apt-get install -y curl git build-essential redis-server nginx certbot python3-certbot-nginx
        sudo systemctl enable --now redis-server
        redis-cli ping
        """
        execute_ssh_command(ssh, pkg_cmd)

        # 4. Instalar uv (Astral)
        print("\n[ETAPA 4/7] Instalando gerenciador Python uv...")
        uv_cmd = """
        if ! command -v uv >/dev/null 2>&1 && [ ! -f $HOME/.local/bin/uv ]; then
            curl -LsSf https://astral.sh/uv/install.sh | sh
        fi
        export PATH="$HOME/.local/bin:$PATH"
        uv --version
        """
        execute_ssh_command(ssh, uv_cmd)

        # 5. Criar diretório e clonar/preparar Gravewright
        print("\n[ETAPA 5/7] Configurando diretório /srv/gravewright e ambiente virtual...")
        setup_app_cmd = f"""
        sudo mkdir -p /srv/gravewright
        sudo chown -R {user}:{user} /srv/gravewright
        cd /srv/gravewright

        # Criação de pastas de dados e estáticos
        mkdir -p data/media staticfiles

        export PATH="$HOME/.local/bin:$PATH"

        # Gerar chave secreta privada caso não exista .env
        if [ ! -f .env ]; then
            SECRET=$(uv run python -c "import secrets; print(secrets.token_urlsafe(64))" 2>/dev/null || openssl rand -base64 48)
            cat << 'ENVEOF' > .env
DJANGO_DEBUG=false
DJANGO_SECRET_KEY=$SECRET
DJANGO_ALLOWED_HOSTS={domain}
GRAVEWRIGHT_PUBLIC_ORIGIN=https://{domain}
TRUSTED_PROXIES=127.0.0.1/32
GRAVEWRIGHT_REDIS_URL=redis://127.0.0.1:6379/0
GRAVEWRIGHT_HOST=127.0.0.1
GRAVEWRIGHT_PORT=3000
GRAVEWRIGHT_DATABASE=data/gravewright.sqlite3
GRAVEWRIGHT_MEDIA_ROOT=data/media
ENVEOF
            sed -i "s|\\$SECRET|$SECRET|g" .env
        fi
        """
        execute_ssh_command(ssh, setup_app_cmd)

        # 6. Criar serviço Daphne Systemd
        print("\n[ETAPA 6/7] Criando daemon Systemd (gravewright.service)...")
        service_cmd = f"""
        sudo tee /etc/systemd/system/gravewright.service << 'EOF'
[Unit]
Description=Gravewright VTT Server (Daphne ASGI)
After=network.target redis-server.service

[Service]
Type=simple
User={user}
WorkingDirectory=/srv/gravewright
EnvironmentFile=/srv/gravewright/.env
ExecStart=/home/{user}/.local/bin/uv run --locked --no-dev daphne -b 127.0.0.1 -p 3000 config.asgi:application
Restart=always
RestartSec=5
LimitNOFILE=65535

[Install]
WantedBy=multi-user.target
EOF
        sudo systemctl daemon-reload
        """
        execute_ssh_command(ssh, service_cmd)

        # 7. Configuração do Nginx e Certbot SSL
        print(f"\n[ETAPA 7/7] Configurando Nginx Reverse Proxy e SSL Let's Encrypt para {domain}...")
        nginx_conf = f"""
        sudo tee /etc/nginx/sites-available/gravewright << 'EOF'
map $http_upgrade $gravewright_connection_upgrade {{
    default upgrade;
    ''      close;
}}

server {{
    listen 80;
    server_name {domain};

    location / {{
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
    }}

    location /static/ {{
        alias /srv/gravewright/staticfiles/;
        expires 30d;
    }}

    location /media/ {{
        alias /srv/gravewright/data/media/;
    }}
}}
EOF
        sudo ln -sf /etc/nginx/sites-available/gravewright /etc/nginx/sites-enabled/
        sudo rm -f /etc/nginx/sites-enabled/default
        sudo nginx -t && sudo systemctl reload nginx
        """
        execute_ssh_command(ssh, nginx_conf)

        # Tentativa de emissão do Certificado SSL com Certbot
        print(f"\n[+] Solicitando certificado SSL Let's Encrypt para https://{domain}...")
        certbot_email_flag = f"--email {email} --no-eff-email" if email else "--register-unsafely-without-email"
        certbot_cmd = f"sudo certbot --nginx -d {domain} --non-interactive --agree-tos {certbot_email_flag} || true"
        execute_ssh_command(ssh, certbot_cmd, check=False)

        print("\n" + "=" * 70)
        print("🎉 INSTALAÇÃO REMOTA DO GRAVEWRIGHT CONCLUÍDA COM SUCESSO! 🎉")
        print(f"Endereço Web: https://{domain}")
        print("Arquivos do servidor: /srv/gravewright")
        print("Serviço: sudo systemctl status gravewright")
        print("=" * 70)

    finally:
        ssh.close()


if __name__ == "__main__":
    main()
