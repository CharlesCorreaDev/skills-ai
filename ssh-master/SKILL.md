---
name: ssh-master
description: Especialista em criação, administração, hardening, tunelamento e gerenciamento de servidores via OpenSSH (ssh, sshd, ssh-keygen, ssh-agent, ssh-add, ssh-keyscan, scp, sftp) e provedores globais (OCI, Hostinger, Cloudflare Tunnel Zero Trust, AWS EC2, GCP, Azure, Alibaba Cloud, DigitalOcean, Hetzner, OVHcloud, Linode, Vultr, Contabo, Magalu Cloud e Dedicados IPMI/iDRAC/iLO), com Servidor MCP TypeScript (Code Mode + Gate Pattern). Use ao conectar em servidores, gerar chaves Ed25519, configurar ~/.ssh/config, blindar sshd_config, criar túneis ou diagnosticar falhas SSH. / Manage, harden, tunnel, and troubleshoot servers via OpenSSH and Multi-Cloud providers with TypeScript MCP Server.
---

# SSH Master 🔐🖥️

> *by Charles Corrêa* · **v0.1.0-beta** · OpenSSH + 15+ Provedores Cloud/VPS/Dedicados + Servidor MCP TypeScript (Code Mode & Gate Pattern).

## 🇧🇷 Regras de Segurança Obrigatórias (Gate Pattern)
1. **Nunca ler ou vazar chaves privadas:** Jamais leia, imprima ou peça ao usuário para colar conteúdo de chaves privadas (`id_ed25519`, `id_rsa`, `*.pem`) ou passphrases no chat. Use apenas caminhos (`IdentityFile`) e chaves públicas (`.pub`).
2. **Confirmação em ações com efeito colateral:** Qualquer execução remota (`ssh_exec`), transferência/leitura SFTP (`ssh_scp_transfer`, `ssh_sftp_transfer` `read`/`put`/`get`), edição de `~/.ssh/config` (`ssh_add_host_config`) ou geração de chave (`ssh_generate_key`) exige `confirm: true` após confirmação do usuário. Suporta trava `SSH_READ_ONLY=true`.
3. **Hardening seguro:** Antes de reiniciar `sshd`, mantenha sempre uma sessão SSH de reserva aberta e valide com `sudo sshd -t`.
4. **Prefira Ed25519 e Zero Trust:** Recomende chaves `ed25519` (`ssh-keygen -t ed25519`) e, quando possível, Cloudflare Tunnel (`cloudflared`) / Bastion / SSM em vez de expor a porta `22` publicamente.

## 🧭 Roteador por Tarefa / Task Router

| Se a tarefa é... | Ferramenta / Caminho | Referência |
|---|---|---|
| Gerar chaves Ed25519, `ssh-agent`, `known_hosts`, `scp`, `sftp`, `~/.ssh/config` | `ssh_list_hosts`, `ssh_generate_key`, `ssh_add_host_config` | [references/openssh-core-chaves-e-config.md](references/openssh-core-chaves-e-config.md) |
| Blindar `sshd_config`, túneis (`-L/-R/-D`), `ProxyJump` e troubleshooting (`-vvv`) | `ssh_audit_sshd_config`, `ssh_test_connection` | [references/hardening-tuneis-e-troubleshooting.md](references/hardening-tuneis-e-troubleshooting.md) |
| Expor/conectar SSH sem porta 22 via Cloudflare Tunnel (`cloudflared` / Coolify) | `ProxyCommand cloudflared access ssh` | [references/cloudflare-tunnel-zero-trust-ssh.md](references/cloudflare-tunnel-zero-trust-ssh.md) |
| Conectar em OCI, AWS EC2/Transfer, GCP, Azure ou Alibaba Cloud | `node scripts/ssh-helper.mjs provider <cloud>` | [references/clouds-oci-aws-gcp-azure-alibaba.md](references/clouds-oci-aws-gcp-azure-alibaba.md) |
| Conectar em Hostinger, DigitalOcean, Hetzner, OVH, Linode, Vultr, Magalu, Dedicados | `node scripts/ssh-helper.mjs provider <vps>` | [references/vps-hostinger-do-hetzner-ovh-dedicados.md](references/vps-hostinger-do-hetzner-ovh-dedicados.md) |
| Desenvolver client SSH em PHP, Python, Go ou Rust | `phpseclib`, `paramiko`, `x/crypto/ssh`, `ssh2`/`russh` | [references/desenvolvimento-client-ssh-php-python-rust-go.md](references/desenvolvimento-client-ssh-php-python-rust-go.md) |

## ⚡ Fluxo Padrão (MCP & Code Mode)
1. **Diagnosticar:** rode `ssh_status` (MCP) ou `node scripts/ssh-helper.mjs --help`.
2. **Descobrir (Code Mode):** use `ssh_search_tools` e `ssh_describe_tool`; execute via `ssh_execute` ou pela ferramenta tipada direta.
3. **Configurar & Auditar:** liste hosts com `ssh_list_hosts`, audite políticas com `ssh_audit_sshd_config` e teste conectividade com `ssh_test_connection`.
4. **Executar / Transferir:** peça confirmação explícita e chame `ssh_exec` ou `ssh_scp_transfer` com `confirm: true`.

## 🇺🇸 English Summary
- **Never** read or expose private keys (`*.pem`, `id_ed25519`) or passphrases in prompts/responses.
- Require `confirm: true` for remote execution, SCP transfers, key generation, and `~/.ssh/config` edits; honor `SSH_READ_ONLY=true`.
- Use the Task Router above for OpenSSH man-page workflows, Cloudflare Zero Trust SSH tunnels, and multi-cloud/VPS/bare-metal providers.

## ⚙️ Limite de Recursos (Máx. 35% CPU & RAM)

- **Abrangência Global:** Válido para **toda e qualquer tarefa, neste ou em qualquer outro projeto**.
- **Detecção Dinâmica Obrigatória (Nunca Fixe Hardware):** Antes de rodar subagentes, builds, scripts paralelos ou lotes CLI, consulte a CPU lógica e a RAM total da máquina atual (`nproc` + `free -m` no Linux; `sysctl -n hw.ncpu hw.memsize` no macOS; `Win32_Processor.NumberOfLogicalProcessors` + `Win32_OperatingSystem.TotalVisibleMemorySize` no Windows) e calcule `max_workers = max(1, floor(logical_cpus * 0.35))` e `max_ram_mb = floor(total_ram_mb * 0.35)`.
- **Execução Segura:** Proibido abrir 1 janela/processo por item em paralelo; processe em 1 processo sequencial ou em lotes `<= max_workers`, limitando runtimes/builds ao teto de 35% (`-j<max_workers>`, `GOMAXPROCS=<max_workers>`, `NODE_OPTIONS=--max-old-space-size=<max_ram_mb>`).
- **Zero Janelas Novas & Instalação em 1 Processo Sequencial (Windows / Linux / macOS):** execute tudo **headless/inline na sessão atual**. Windows: proibido `Start-Process` sem `-NoNewWindow`/`-WindowStyle Hidden`, `cmd /c start`, `wt`/`wt.exe` e `subprocess` sem `CREATE_NO_WINDOW` (+ `STARTUPINFO`/`SW_HIDE`). Linux: proibido `gnome-terminal`, `konsole`, `xfce4-terminal`, `xterm`, `x-terminal-emulator`, `kitty`, `alacritty` e loops disparando processos com `&`. macOS: proibido `open -a Terminal`/`iTerm` e `osascript` abrindo janelas. Instalações em lote (`npx skills`, `npm`, `pip`, `git clone`) = **1 único comando/clone/script sequencial**, nunca 1 janela/processo por skill ou diretório-alvo; injete `NODE_OPTIONS=--max-old-space-size=<max_ram_mb>` e `GOMAXPROCS=<max_workers>` no `env` dos subprocessos.
