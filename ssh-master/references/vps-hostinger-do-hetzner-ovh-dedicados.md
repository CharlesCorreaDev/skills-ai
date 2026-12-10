# VPS, Cloud Providers Globais & Servidores Dedicados (Bare Metal)

Guia prático com usuários padrão, portas, painéis e modos de resgate nos principais provedores globais e brasileiros.

## 1. Hostinger (Hospedagem Compartilhada/Cloud & VPS)
- **Hospedagem Compartilhada / Cloud (hPanel):**
  - Ative em **hPanel → Avançado → Acesso SSH**.
  - **Atenção:** hospedagem compartilhada da Hostinger usa **porta `65002`** (não `22`!) e usuário `u123456789` exibido no hPanel:
    ```bash
    ssh -p 65002 u123456789@<IP_OU_HOST>
    ```
- **VPS Hostinger (KVM):**
  - Usa **porta `22`** e usuário **`root`** (ou usuário criado no setup).
  - Cadastre sua chave pública no hPanel → *VPS → Gerenciar → Configurações → Chaves SSH* e use o **Terminal do Navegador (Browser Terminal)** se travar o firewall.

## 2. DigitalOcean (Droplets)
- **Usuário padrão:** **`root`** (ou usuário sudo criado via `cloud-init`).
- **Chaves:** selecione/adicione sua chave Ed25519 na criação do Droplet; caso bloqueie a porta 22, use o **Droplet Console / Recovery Console** no painel.

## 3. Tabela Global de Provedores VPS, Cloud & Dedicados
| Provedor | Usuário Padrão | Porta | Resgate / Console Fora de Banda |
|---|---|---|---|
| **Hetzner Cloud / Dedicated** | `root` | `22` | **Hetzner Rescue System** (Linux live via Robot/Cloud Console) + VNC Console |
| **OVHcloud (VPS / Bare Metal)** | `ubuntu` / `debian` / `root` (Bare Metal varia por template) | `22` | **OVH Rescue Mode** (netboot) + IPMI/KVM |
| **Akamai / Linode** | `root` | `22` | **LISH (Linode Shell)** / Glish no Cloud Manager |
| **Vultr** | `root` (ou `linuxuser`) | `22` | **View Console (noVNC)** no painel Vultr |
| **Contabo** | `root` | `22` | **VNC Console** + **Rescue System** no Customer Control Panel |
| **Scaleway** | `root` | `22` | **Serial / Web Console** no console Scaleway |
| **UpCloud** | `root` | `22` | **Web Console (VNC)** no painel UpCloud |
| **Magalu Cloud (BR)** | `ubuntu` / `debian` | `22` | Security Groups + chave SSH cadastrada no painel/CLI `mgc` |
| **IBM Cloud (VPC / Classic)** | `root` / `ubuntu` | `22` | **VNC / Serial Console** + Security Groups |
| **Bare Metal / Dedicados (Supermicro, Dell, HPE)** | `root` / admin do SO | `22` | **IPMI / Dell iDRAC / HPE iLO** (KVM remoto / Virtual Media / Serial-over-LAN) |

## 4. Boas Práticas Universais em VPS & Dedicados
1. No primeiro acesso como `root`, crie um usuário administrativo com `sudo` (`adduser deploy && usermod -aG sudo deploy`), copie `~/.ssh/authorized_keys` para o novo usuário e só então defina `PermitRootLogin no` e `PasswordAuthentication no`.
2. Use `ssh-master` helper para descobrir rapidamente usuário/porta padrão:
   `node scripts/ssh-helper.mjs provider hostinger-shared`
