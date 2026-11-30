# Diretriz de Segurança e Mitigação de Vulnerabilidades Críticas de Kernel e Runtimes

[English](../../docs/en/security-kernel-runtimes.md) · [Documentação Geral](../README.pt-BR.md)

Este documento estabelece o protocolo de segurança, auditoria contínua e mitigação de vulnerabilidades críticas de **Kernel Linux** e runtimes (**Next.js, React, Node.js, Python, PHP, Redis**) para servidores de VTT na nuvem (Oracle Cloud, AWS, Azure, GCP e VPS).

---

## 1. Vulnerabilidades Críticas de Kernel Linux (Auditoria & Correção)

As instâncias de nuvem hospedando servidores de RPG com WebSockets e portas abertas para a internet devem ser imunizadas contra as seguintes vulnerabilidades conhecidas:

### 1.1. NoisyTCP (CVE-2026-99288)
- **Gravidade:** Crítica (CVSS 9.8).
- **Vetor:** Falha de 11 anos de existência na pilha TCP do kernel. Permite ataques remotos não autenticados que esgotam e corrompem a tabela de alocação de sockets TCP, causando Kernel Panic ou negação de serviço (DoS) completa do servidor.
- **Diagnóstico:** Verificar versão do kernel com `uname -r`.
- **Mitigação & Correção:**
  1. Atualizar imediatamente os pacotes do kernel Linux para os patches de segurança estáveis:
     ```bash
     sudo apt update && sudo apt install --only-upgrade -y linux-image-generic linux-headers-generic
     ```
  2. Ajustar parâmetros de proteção TCP no `sysctl` (`/etc/sysctl.d/99-noisytcp-hardening.conf`):
     ```ini
     net.ipv4.tcp_syncookies = 1
     net.ipv4.tcp_max_syn_backlog = 8192
     net.ipv4.tcp_synack_retries = 2
     net.ipv4.tcp_abort_on_overflow = 1
     ```
     Aplicar com: `sudo sysctl --system`.

---

### 1.2. Vghost (CVE-2026-74580)
- **Gravidade:** Crítica (CVSS 9.3).
- **Vetor:** Falha no componente `vhost` (usado para aceleração de rede em ambientes virtualizados KVM, QEMU e nuvens públicas como AWS, Oracle, Azure e GCP) em kernels entre 4.11 e 7.2. Permite leitura e escrita arbitrária na memória do host, escalação para `root` ou escape de máquina virtual (*VM escape*).
- **Mitigação & Correção:**
  1. Atualizar o kernel do sistema operacional e reiniciar a instância:
     ```bash
     sudo apt update && sudo apt dist-upgrade -y && sudo reboot
     ```
  2. Se a aceleração `vhost-net` não for necessária internamente, desativar o módulo:
     ```bash
     echo "blacklist vhost_net" | sudo tee /etc/modprobe.d/vhost_net-blacklist.conf
     sudo update-initramfs -u
     ```

---

### 1.3. Erro de Digitação Use-After-Free no Firewall nf_tables (CVE-2026-23111)
- **Gravidade:** Alta (CVSS 7.8).
- **Vetor:** Erro do tipo *use-after-free* no subsistema de firewall `nf_tables` do kernel Linux, causado por um erro de digitação (ponto de exclamação `!` incorreto no código-fonte). Permite que usuários comuns ou processos sem privilégios obtenham privilégios de `root`.
- **Mitigação & Correção:**
  1. Atualização imediata do kernel Linux mantido pela distribuição (`sudo apt update && sudo apt install --only-upgrade linux-image-generic`).
  2. Desabilitar criação não privilegiada de user namespaces (vetor comum de exploração de falhas em `nf_tables`):
     ```bash
     echo "kernel.unprivileged_userns_clone = 0" | sudo tee -a /etc/sysctl.d/99-userns-hardening.conf
     sudo sysctl --system
     ```

---

### 1.4. Fragnesia (CVE-2026-46300)
- **Gravidade:** Alta (CVSS 7.8).
- **Vetor:** Vulnerabilidade no subsistema XFRM ESP-in-TCP (IPsec). Permite que um usuário local ou container não privilegiado corrompa o cache de página de arquivos somente leitura e escale privilégios para `root`.
- **Mitigação & Correção:**
  1. Atualização do kernel para os pacotes mantidos com backport da distribuição.
  2. Desabilitar encapsulamento XFRM não utilizado se não houver túneis IPsec ativos:
     ```bash
     echo "net.ipv4.conf.all.disable_xfrm = 1" | sudo tee -a /etc/sysctl.d/99-xfrm-hardening.conf
     sudo sysctl --system
     ```

---

### 1.5. Copyfail (CVE-2026-31431)
- **Gravidade:** Alta (CVSS 7.8).
- **Vetor:** Falha no template criptográfico `authencesn` / `algif_aead` do kernel presente desde 2017. Usuários sem privilégios conseguem manipular ponteiros e injetar dados forjados no Page Cache, alterando binários em memória e escalando para root ou escapando de containers (Docker/Kubernetes).
- **Mitigação & Correção:**
  1. Restringir carregamento de módulos AF_ALG desnecessários:
     ```bash
     echo "install af_alg /bin/true" | sudo tee /etc/modprobe.d/af_alg-disable.conf
     ```
  2. Atualização completa do pacote do kernel.

---

### 1.6. DirtyClone & Pedit COW (Copy-On-Write Memory Corruption)
- **Gravidade:** Alta.
- **Vetor:** Manipulação de cópia em gravação (COW) e gerenciamento de memória virtual que permite modificar executáveis e bibliotecas mapeadas como somente leitura diretamente na RAM, contornando proteções em disco e dificultando detecção por antivírus.
- **Mitigação & Correção:**
  - Habilitar proteção restrita de ponteiros e desativação de ptrace para processos não-filhos:
    ```ini
    # /etc/sysctl.d/99-memory-hardening.conf
    fs.protected_hardlinks = 1
    fs.protected_symlinks = 1
    fs.protected_fifos = 2
    fs.protected_regular = 2
    kernel.yama.ptrace_scope = 2
    kernel.kptr_restrict = 2
    kernel.dmesg_restrict = 1
    ```

---

## 2. Hardening e Atualização de Runtimes & Frameworks Web

### 2.1. Next.js & React2Shell (CVE-2025-66478 / CVE-2025-55182 — CVSS 10.0 RCE Máxima)
- **O que acontece:** Vulnerabilidade crítica de Execução Remota de Código com nota máxima (CVSS 10.0) em React Server Components (RSC) e protocolo Flight (`react-server-dom-*`).
- **Novas Falhas Críticas de Outubro de 2026 no Next.js:**
  1. **RCE em Funções do Cache (`use cache`):** Falha crítica no App Router quando funções `use cache` retornam múltiplos arrays tipados (*typed arrays*), permitindo RCE sem autenticação.
  2. **RCE na Otimização de Imagens (SVG / sharp):** Corrupção de memória na biblioteca `sharp` rodando em Linux glibc.
  3. **DoS com Server Actions:** Requisições maliciosas causam consumo de 100% da CPU em processos com Server Actions ativas.
- **Correção Mandatória no Next.js & React:**
  - **Next.js Linha v16:** Atualizar imediatamente para **`v16.4.1` ou superior**.
  - **Next.js Linha v15:** Atualizar imediatamente para **`v15.5.28` ou superior**.
  - **Biblioteca sharp:** Atualizar para **`0.35.5` ou superior**:
    ```bash
    npm install sharp@^0.35.5
    npm audit --audit-level=high
    ```

---

### 2.2. Node.js & Broccoli2Shell (CVE-2026-111497 — CVSS 9.8 RCE)
- **O que acontece:** Falha de escrita fora dos limites (*out-of-bounds write*) no decodificador Brotli integrado ao Node.js.
- **Outras falhas:** CVE-2026-105483 / CVE-2026-106069 (Bypass TLS) e CVE-2026-105482 (Truncamento NUL em `dns.resolve`).
- **Versões afetadas:** Ramo 22.x (< 22.23.4), Ramo 24.x (< 24.22.1), Ramo 26.x (< 26.12.1). Ramo 20.x atingiu EOL (sem correção).
- **Correção Mandatória:** Atualizar para **`22.23.4+`** ou **`24.22.1+`** (`sudo apt update && sudo apt install --only-upgrade -y nodejs`).

---

### 2.3. Python & Brechas Críticas na Pillow (CVE-2026-112900 — CVSS 9.2 RCE)
- **O que acontece:** RCE ao processar imagens manipuladas no formato EPS via Ghostscript sem sanitização, além de JPEG (CVE-2026-112403) e TIFF (CVE-2026-112393).
- **Correção:** Atualizar Pillow para `>= 13.0.0` e desinstalar Ghostscript se desnecessário (`sudo apt purge -y ghostscript`). Auditar dependências com `uv run pip-audit`.

---

### 2.4. PHP & Epidemia PHP2Shell (CVE-2026-109618, CVE-2026-109619 e CVE-2026-115560 — CVSS 9.2)
- **O que acontece:** RCE sem autenticação em servidores Web e CMS (WordPress/Drupal) via manipulação de memória e `session.upload_progress`.
- **Correção:** Atualizar PHP para **8.5.12+, 8.4.27+, 8.3.36+ ou 8.2.35+** e aplicar `session.upload_progress.enabled = 0` no `php.ini`.

---

### 2.5. Redis Server (Cache e WebSockets Channels)
- Vincular estritamente a `127.0.0.1:6379`. Desativar comandos arriscados (`CONFIG`, `FLUSHALL`, `FLUSHDB`, `DEBUG`).

---

## 3. Script Automatizado de Auditoria e Hardening

Execute o script unificado para auditar e blindar seu host contra todas essas vulnerabilidades:
```bash
python3 scripts/security_audit_hardening.py --apply-hardening
```
