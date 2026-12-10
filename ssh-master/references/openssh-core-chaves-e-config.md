# OpenSSH Core, Chaves Criptográficas & `~/.ssh/config`

> Baseado nas man pages oficiais do OpenBSD/OpenSSH (`ssh.1`, `sshd.8`, `ssh-keygen.1`, `ssh-agent.1`, `ssh-add.1`, `ssh-keyscan.1`, `scp.1`, `sftp.1`, `ssh_config.5`).

## 1. Geração de Chaves (`ssh-keygen`)
- **Padrão moderno obrigatório:** **Ed25519** (rápido, curto, resistente e nativo no OpenSSH moderno):
  ```bash
  ssh-keygen -t ed25519 -C "charles@empresa-prod" -f ~/.ssh/id_ed25519_prod
  ```
- **Legado / sistemas antigos que não aceitam Ed25519** (ex.: alguns equipamentos antigos ou AWS/Azure específicos):
  ```bash
  ssh-keygen -t rsa -b 4096 -C "charles@legado" -f ~/.ssh/id_rsa_legado
  ```
- **Permissões estritas obrigatórias (Linux/macOS):**
  ```bash
  chmod 700 ~/.ssh
  chmod 600 ~/.ssh/id_ed25519*
  chmod 644 ~/.ssh/id_ed25519*.pub
  chmod 600 ~/.ssh/config
  ```
- **Windows (PowerShell):** evite permissão herdada aberta na chave `.pem`/privada usando `icacls`:
  ```powershell
  icacls "$env:USERPROFILE\.ssh\minha-chave.pem" /inheritance:r /grant:r "$($env:USERNAME):(R)"
  ```

## 2. Agente de Chaves & `known_hosts`
- **`ssh-agent` e `ssh-add`:** mantêm a chave descriptografada na memória durante a sessão (evita digitar passphrase a cada conexão):
  ```bash
  eval "$(ssh-agent -s)"
  ssh-add ~/.ssh/id_ed25519_prod
  ssh-add -l   # lista chaves carregadas
  ```
- **`ssh-keyscan`:** captura fingerprints públicos do servidor para `~/.ssh/known_hosts` (útil em CI/CD, sempre valide o fingerprint em canais confiáveis contra MITM):
  ```bash
  ssh-keyscan -H -p 22 203.0.113.10 >> ~/.ssh/known_hosts
  ```

## 3. Arquivo `~/.ssh/config` (Aliases, KeepAlive e Multiplexing)
```sshconfig
Host *
  ServerAliveInterval 60
  ServerAliveCountMax 3
  IdentitiesOnly yes

Host prod-api
  HostName 203.0.113.10
  User ubuntu
  Port 22
  IdentityFile ~/.ssh/id_ed25519_prod
```
- `IdentitiesOnly yes` evita `Too many authentication failures` quando há várias chaves no `ssh-agent`.

## 4. Transferência de Arquivos (`scp` e `sftp`)
- **`scp`:**
  ```bash
  scp -i ~/.ssh/id_ed25519_prod ./dist.tar.gz ubuntu@203.0.113.10:/var/www/
  scp -P 2222 -r ./pasta ubuntu@203.0.113.10:/tmp/
  ```
- **`sftp` (interativo, em lote `-b` e chroot `internal-sftp`):**
  ```bash
  # Sessão interativa
  sftp -i ~/.ssh/id_ed25519_prod -P 22 ubuntu@203.0.113.10
  # comandos internos: ls, lls, cd, lcd, get -r pasta, put -r pasta, mget *.log, chmod 644 arq, exit

  # Modo não-interativo / automação (batch file)
  sftp -b deploy.sftp -o BatchMode=yes -i ~/.ssh/id_ed25519_prod ubuntu@203.0.113.10
  # Exemplo deploy.sftp:
  # cd /var/www/app
  # put ./dist/bundle.tar.gz
  # chmod 644 bundle.tar.gz
  ```
- **SFTP-only com Chroot Jail no servidor (`/etc/ssh/sshd_config`):**
  ```ini
  Match Group sftpusers
    ChrootDirectory /srv/sftp/%u
    ForceCommand internal-sftp
    AllowTcpForwarding no
    X11Forwarding no
  ```
  *(Requer que o diretório `ChrootDirectory` pertença a `root:root` com permissão `755`.)*
- Para cargas grandes/incrementais, prefira `rsync -avz -e "ssh -i ~/.ssh/id_ed25519_prod"`.
