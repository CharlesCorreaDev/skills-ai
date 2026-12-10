# Hardening (`sshd_config`), Túneis SSH & Troubleshooting

## 1. Hardening Recomendado no Servidor (`/etc/ssh/sshd_config`)
> **Regra de ouro:** Sempre mantenha **uma sessão SSH aberta de reserva** e rode `sudo sshd -t` antes de reiniciar o serviço (`sudo systemctl reload sshd` ou `ssh`), para nunca se trancar fora do servidor.

```ini
# /etc/ssh/sshd_config.d/99-hardening.conf (ou /etc/ssh/sshd_config)
Port 22
PermitRootLogin no
PasswordAuthentication no
PubkeyAuthentication yes
PermitEmptyPasswords no
ChallengeResponseAuthentication no
KbdInteractiveAuthentication no
MaxAuthTries 3
LoginGraceTime 30
X11Forwarding no
AllowAgentForwarding no
AllowUsers deploy ubuntu opc
```
- **Validação de sintaxe:** `sudo sshd -t`
- **Firewall + Proteção contra Brute Force:** libere apenas sua porta SSH no `ufw`/`firewalld`/Security Group e habilite **Fail2ban** (ou substitua a exposição da porta 22 por **Cloudflare Tunnel**).

## 2. Túneis SSH (Port Forwarding) & `ProxyJump`
| Tipo | Comando | Caso de uso |
|---|---|---|
| **Local (`-L`)** | `ssh -N -L 5432:127.0.0.1:5432 prod-api` | Acessar banco Postgres/Redis remoto privado como se fosse `localhost:5432`. |
| **Remoto (`-R`)** | `ssh -N -R 8080:127.0.0.1:3000 prod-api` | Expor servidor local (`localhost:3000`) na porta `8080` do servidor remoto. |
| **Dinâmico SOCKS5 (`-D`)** | `ssh -N -D 1080 prod-api` | Proxy SOCKS5 seguro para navegar via rede do servidor remoto. |
| **Bastion / Jump (`-J` / `ProxyJump`)** | `ssh -J bastion-host private-db` | Pular por um Bastion Host sem copiar chaves privadas para o servidor intermediário. |

## 3. Troubleshooting Rápido (`ssh -vvv`)
| Erro | Causa mais provável | Solução |
|---|---|---|
| `Permission denied (publickey)` | Usuário errado (`root` vs `ubuntu` vs `opc`), chave errada ou permissão aberta em `~/.ssh/authorized_keys` no servidor | Confira usuário da distro/cloud; no servidor garanta `chmod 700 ~/.ssh && chmod 600 ~/.ssh/authorized_keys`. |
| `UNPROTECTED PRIVATE KEY FILE` | Permissão aberta na chave privada local | `chmod 600` (Linux/macOS) ou `icacls /inheritance:r` (Windows). |
| `Connection timed out` | Firewall local, Security Group/NSG ou VCN bloqueando TCP 22 | Libere seu IP público no painel da cloud (Security Group / VCN / Firewall) ou use Serial Console. |
| `Connection refused` | `sshd` parado ou ouvindo em outra porta | Verifique via Serial Console: `systemctl status sshd` e `ss -tlnp \| grep ssh`. |
| `Too many authentication failures` | `ssh-agent` tentando várias chaves antes da correta | Passe `-o IdentitiesOnly=yes` ou configure no `~/.ssh/config`. |
| `REMOTE HOST IDENTIFICATION HAS CHANGED` | Servidor foi recriado/reinstalado no mesmo IP | Confirme se a troca é legítima e execute `ssh-keygen -R <IP_OU_HOST>`. |

---

## 4. Métodos & Dicas Práticas de Uso (SSH & SFTP)
1. **Multiplexing (`ControlMaster`) para acelerar SSH/SCP/SFTP:** reutilize uma única conexão TCP autenticada em múltiplas abas/comandos (Linux/macOS):
   ```sshconfig
   Host *
     ControlMaster auto
     ControlPath ~/.ssh/cm-%r@%h:%p
     ControlPersist 10m
   ```
2. **Sequência de Escape de Emergência:** se uma sessão SSH travar por queda de rede, digite `Enter` seguido de `~.` (`Enter` → `~` → `.`) para encerrar o cliente imediatamente.
3. **Retomada e Preservação no SFTP:** use `reget arquivo.tar.gz` / `reput arquivo.tar.gz` para retomar downloads/uploads interrompidos e `get -p` / `put -p` para preservar permissões e timestamps.
4. **Expiração no `ssh-agent`:** carregue chaves com tempo limitado (`ssh-add -t 2h ~/.ssh/id_ed25519`) para não deixar chaves destravadas indefinidamente na memória.

## 5. Dicas Avançadas de Segurança (SSH & SFTP)
1. **Nunca use `StrictHostKeyChecking=no` em produção:** isso desativa a proteção contra MITM. Prefira `StrictHostKeyChecking=yes` (com `known_hosts` validado) ou, no máximo, `accept-new` em provisionamento inicial controlado.
2. **Restrições por Chave no `~/.ssh/authorized_keys`:** limite o que uma chave de automação/CI pode fazer:
   ```text
   from="203.0.113.50",no-port-forwarding,no-X11-forwarding,no-agent-forwarding,command="/usr/local/bin/deploy.sh" ssh-ed25519 AAAA... ci-bot
   ```
3. **Auditoria e Isolamento SFTP (`internal-sftp`):**
   - Configure `Subsystem sftp internal-sftp -l INFO` no `sshd_config` para registrar uploads/downloads/remoções no `auth.log`/`journald`.
   - Para usuários exclusivos de SFTP, defina shell `/usr/sbin/nologin`, `ChrootDirectory /srv/sftp/%u` (`chown root:root`, `chmod 755`), `ForceCommand internal-sftp` e `AllowTcpForwarding no`.
4. **Evite `ForwardAgent yes` em servidores não confiáveis:** um `root` comprometido no servidor intermediário pode usar o socket do seu `ssh-agent`; prefira sempre `ProxyJump` (`-J`).
5. **Certificados SSH Efêmeros (CA) & 2FA:** em ambientes corporativos maiores, adote OpenSSH User/Host Certificates (curta duração) ou Cloudflare Zero Trust Access (`cloudflared`) no lugar de chaves estáticas eternas.
