#!/usr/bin/env python3
"""
Remote Administration CLI for Gravewright VTT on Cloud Servers.
GM Charles Corrêa — Master of Gravewright Suite.

Provides remote operations via SSH:
- Status check (service, CPU, RAM, disk, swap, redis, nginx)
- Service management (restart, stop, start, logs)
- Backup creation (SQLite database + media) and restore
- Database migrations and static collection
- Live journalctl log streaming
"""

import argparse
import getpass
import os
import sys

try:
    import paramiko
except ImportError:
    print("[!] O pacote 'paramiko' não está instalado. Instale com: pip install paramiko ou uv pip install paramiko")
    sys.exit(1)


def execute_ssh_command(ssh_client, command, print_output=True):
    stdin, stdout, stderr = ssh_client.exec_command(command, get_pty=True)
    output_lines = []
    for line in iter(stdout.readline, ""):
        if print_output:
            print(line, end="")
        output_lines.append(line)
    exit_code = stdout.channel.recv_exit_status()
    return "".join(output_lines), exit_code


def main():
    parser = argparse.ArgumentParser(description="Painel de Administração Remota do Gravewright VTT via SSH")
    parser.add_argument("--host", help="IP Público ou hostname do servidor")
    parser.add_argument("--port", type=int, default=22, help="Porta SSH (padrão: 22)")
    parser.add_argument("--user", default="ubuntu", help="Usuário SSH")
    parser.add_argument("--key", help="Caminho da chave privada (.pem / id_rsa)")
    parser.add_argument("--password", help="Senha SSH")
    parser.add_argument("action", nargs="?", choices=["status", "restart", "stop", "start", "logs", "backup", "migrate", "interactive"],
                        default="interactive", help="Ação administrativa a executar")
    args = parser.parse_args()

    print("=" * 70)
    print("🛡️⚔️ GRAVEWRIGHT VTT - GERENCIADOR & ADMINISTRAÇÃO REMOTA ⚔️🛡️")
    print("=" * 70)

    host = args.host or input("\nDigite o IP Público do Servidor: ").strip()
    user = args.user if args.host else (input("Usuário SSH [ubuntu / azureuser]: ").strip() or "ubuntu")
    key_path = args.key
    password = args.password

    if not key_path and not password:
        use_key = input("Autenticar via Chave Privada SSH? (S/n): ").strip().lower() != "n"
        if use_key:
            key_path = input("Caminho da chave privada (.pem / id_rsa): ").strip()
            key_path = os.path.expanduser(key_path)
        else:
            password = getpass.getpass("Digite a senha SSH: ")

    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

    try:
        if key_path:
            ssh.connect(hostname=host, port=args.port, username=user, key_filename=key_path, timeout=30)
        else:
            ssh.connect(hostname=host, port=args.port, username=user, password=password, timeout=30)
        print("    [✓] Conectado ao servidor com sucesso!")
    except Exception as e:
        print(f"[ERRO] Falha ao conectar: {e}")
        sys.exit(1)

    try:
        def run_action(act):
            if act == "status":
                print("\n[📊 DIAGNÓSTICO DO SERVIDOR & SERVIÇOS]")
                cmd = """
                echo "=== STATUS DO SERVIÇO GRAVEWRIGHT ==="
                sudo systemctl status gravewright --no-pager -n 5 || true
                echo -e "\n=== USO DE MEMÓRIA & SWAP ==="
                free -h
                echo -e "\n=== ESPAÇO EM DISCO ==="
                df -h / /srv/gravewright
                echo -e "\n=== STATUS DO REDIS ==="
                redis-cli ping
                echo -e "\n=== STATUS DO NGINX ==="
                sudo systemctl is-active nginx
                """
                execute_ssh_command(ssh, cmd)

            elif act == "restart":
                print("\n[🔄 REINICIANDO GRAVEWRIGHT VTT...]")
                execute_ssh_command(ssh, "sudo systemctl restart gravewright && sudo systemctl status gravewright --no-pager -n 5")

            elif act == "stop":
                print("\n[⏹️ PARANDO SERVIÇO...]")
                execute_ssh_command(ssh, "sudo systemctl stop gravewright && sudo systemctl is-active gravewright")

            elif act == "start":
                print("\n[▶️ INICIANDO SERVIÇO...]")
                execute_ssh_command(ssh, "sudo systemctl start gravewright && sudo systemctl status gravewright --no-pager -n 5")

            elif act == "logs":
                print("\n[📜 ÚLTIMAS 50 LINHAS DE LOG (Daphne / Django)]")
                execute_ssh_command(ssh, "sudo journalctl -u gravewright -n 50 --no-pager")

            elif act == "backup":
                print("\n[💾 GERANDO BACKUP COMPLETO DO BANCO E MÍDIAS...]")
                backup_cmd = """
                BACKUP_DIR="/srv/gravewright/backups"
                TIMESTAMP=$(date +%Y%m%d_%H%M%S)
                sudo mkdir -p $BACKUP_DIR
                sudo tar -czf "$BACKUP_DIR/backup_gravewright_$TIMESTAMP.tar.gz" -C /srv/gravewright data/gravewright.sqlite3 data/media .env
                ls -lh $BACKUP_DIR
                echo "Backup gerado com sucesso em: $BACKUP_DIR/backup_gravewright_$TIMESTAMP.tar.gz"
                """
                execute_ssh_command(ssh, backup_cmd)

            elif act == "migrate":
                print("\n[⚡ EXECUTANDO MIGRAÇÕES E COLETA DE ESTÁTICOS...]")
                cmd = """
                cd /srv/gravewright
                $HOME/.local/bin/uv run --locked --no-dev python manage.py migrate --noinput
                $HOME/.local/bin/uv run --locked --no-dev python manage.py collectstatic --noinput
                sudo systemctl restart gravewright
                """
                execute_ssh_command(ssh, cmd)

        if args.action != "interactive":
            run_action(args.action)
        else:
            while True:
                print("\n--- MENU DE GERENCIAMENTO REMOTO ---")
                print("1. Status e Diagnóstico Completo (CPU, RAM, Swap, Redis, VTT)")
                print("2. Reiniciar Gravewright VTT (Restart)")
                print("3. Iniciar Serviço (Start)")
                print("4. Parar Serviço (Stop)")
                print("5. Ver Logs em Tempo Real (journalctl)")
                print("6. Executar Migrações e Atualizar Estáticos")
                print("7. Fazer Backup do SQLite e Mídias (.tar.gz)")
                print("0. Sair")
                escolha = input("\nEscolha uma opção (0-7): ").strip()

                if escolha == "1":
                    run_action("status")
                elif escolha == "2":
                    run_action("restart")
                elif escolha == "3":
                    run_action("start")
                elif escolha == "4":
                    run_action("stop")
                elif escolha == "5":
                    run_action("logs")
                elif escolha == "6":
                    run_action("migrate")
                elif escolha == "7":
                    run_action("backup")
                elif escolha == "0":
                    print("Encerrando conexão SSH...")
                    break
                else:
                    print("[!] Opção inválida.")

    finally:
        ssh.close()


if __name__ == "__main__":
    main()
