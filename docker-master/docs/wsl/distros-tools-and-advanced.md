# Distribuições Especializadas, Utilitários (`wslu`), Discos Físicos & Rede Corporativa no WSL 2 🐧🛠️

> *by Charles Corrêa — Ecossistema Skills AI* • **Guia Avançado Complementar ao [`README.md`](README.md) de WSL / WSL 2 (`docker-master`)**

---

## 1. Distribuições Especializadas no WSL 2

### 1.1 Ubuntu on WSL (`cloud-init`, Snap e Ubuntu Pro)
A Canonical fornece suporte oficial a provisionamento declarativo e recursos corporativos no WSL 2:

- **Provisionamento Automático com `cloud-init`:**
  - Pré-requisito obrigatório: **`systemd=true`** e **interoperabilidade habilitada** em `/etc/wsl.conf`.
  - Crie no host Windows o arquivo `%USERPROFILE%\.cloud-init\<NomeDistro>.user-data` (ex.: `Ubuntu-24.04.user-data`) antes da primeira inicialização da distro:
    ```yaml
    #cloud-config
    locale: pt_BR
    users:
      - name: dev
        gecos: Desenvolvedor
        groups: [adm, dialout, cdrom, floppy, sudo, audio, dip, video, plugdev, netdev]
        sudo: ALL=(ALL) NOPASSWD:ALL
        shell: /bin/bash

    write_files:
      - path: /etc/wsl.conf
        append: true
        content: |
          [user]
          default=dev

    packages: [curl, git, build-essential]
    ```
- **Suporte a Snap:** funciona nativamente após habilitar `[boot] systemd=true` em `/etc/wsl.conf` e reiniciar com `wsl --shutdown`.
- **Ubuntu Pro:** para anexar uma assinatura Ubuntu Pro (ESM/compliance) dentro da instância WSL:
  ```bash
  sudo pro attach
  ```

### 1.2 Debian no WSL (Minimalista para Servidores, CI e Contêineres)
Recomendado quando se busca uma base leve, estável e com menor consumo de memória RAM:
```powershell
wsl --install --distribution Debian
wsl -d Debian
```
Combine o Debian com **Windows Terminal** (perfil apontando para o diretório Linux `//wsl.localhost/Debian/home/<usuario>`) e **VS Code Remote - WSL** (`ms-vscode-remote.remote-wsl`) para manter todo o toolchain isolado no `ext4`.

### 1.3 Kali Linux no WSL & Win-KeX (Auditoria de Segurança / Pentest)
Instalação oficial e interface gráfica integrada com o Windows:
```powershell
wsl --install -d kali-linux
```
Dentro do Kali Linux, atualize e instale o **Win-KeX** (e metapacotes conforme necessidade: `kali-linux-headless` ou `kali-linux-default`):
```bash
sudo apt update && sudo apt upgrade -y
sudo apt install -y kali-win-kex
```

**Os 3 Modos Oficiais do Win-KeX:**
- **Window Mode:** abre o desktop XFCE do Kali em uma janela dedicada (`kex --win -s`).
- **Seamless Mode (`SL`):** integra o painel superior do Kali diretamente ao desktop do Windows sem separação visual, com suporte a áudio via `--sound` / `-s`:
  ```bash
  kex --sl -s
  # Encerrar a sessão Seamless pelo terminal:
  kex --sl --stop
  ```
- **Enhanced Session Mode (`ESM`):** conecta via RDP local com melhor suporte a resolução/área de transferência (`kex --esm -s`).

> [!WARNING]
> **Windows Defender & Ferramentas de Auditoria:** O Windows Defender ou EDRs corporativos costumam colocar pacotes legítimos de auditoria/pentest do Kali em quarentena. Configure exclusões apenas em ambientes autorizados e nunca desative a proteção em máquinas de uso geral sem política explícita.

---

## 2. Ecossistema de Produtividade (`wslu` + Windows Terminal)

### 2.1 `wslu` (WSL Utilities)
Coleção open source de utilitários para integrar o shell Linux diretamente com o Windows. Em instalações mínimas do Ubuntu que não trazem o pacote pré-instalado:
```bash
sudo add-apt-repository ppa:wslutilities/wslu
sudo apt update
sudo apt install -y wslu
```

| Utilitário | Aliases | Finalidade Prática |
|---|---|---|
| **`wslview <url-ou-arq>`** | `wview`, `wstart` | Abre URLs ou arquivos no navegador/aplicativo padrão do Windows (`wslview https://wsl.dev`). |
| **`wslusc`** | — | Cria atalhos nativos na Área de Trabalho do Windows para apps Linux GUI ou CLI. |
| **`wslvar <VAR>`** | — | Consulta variáveis de ambiente do Windows diretamente de dentro do Linux. |
| **`wslsys`** | — | Exibe resumo técnico do host Windows e do runtime WSL ativo. |
| **`wslfetch`** | — | Exibe informações do sistema e distro Linux em layout estilo fetch. |
| **`wslact`** | — | Ações rápidas de manutenção (ex.: sincronização manual de relógio com o Windows). |

### 2.2 Windows Terminal (Configuração Recomendada)
O **Windows Terminal** detecta automaticamente todas as distribuições WSL instaladas. Para evitar que novas abas abram em `/mnt/c/Users/<Usuario>` (o que induz comandos lentos em NTFS), configure no perfil da distro em *Settings > Startup directory*:
```text
//wsl.localhost/<Distro>/home/<seu_usuario>
```

---

## 3. Montagem de Discos Físicos Linux (`wsl --mount`) e USB (`usbipd-win`)

### 3.1 Montando um Disco ou Partição Física (`ext4` / `btrfs`) no WSL 2
Por padrão, o Windows não lê partições Linux nativas. No WSL 2 (PowerShell como Administrador):

1. **Identificar o disco físico (`DeviceID` no formato `\\.\PHYSICALDRIVE*`):**
   ```powershell
   Get-CimInstance -Query "SELECT * from Win32_DiskDrive"
   ```
2. **Anexar em modo *bare* (disponibiliza o dispositivo de bloco sem montar):**
   ```powershell
   wsl.exe --mount \\.\PHYSICALDRIVE1 --bare
   ```
3. **Inspecionar partições e tipos de filesystem dentro do WSL 2:**
   ```bash
   lsblk
   blkid /dev/sdb1
   ```
4. **Montar uma partição específica (padrão `ext4` se `--type` for omitido):**
   ```powershell
   wsl.exe --mount \\.\PHYSICALDRIVE1 --partition 1 --type ext4
   ```
   - Opções adicionais da CLI: `--vhd` (para arquivos `.vhdx`), `--name <PontoMontagem>`, `--options <OpcoesEspecificasDoFS>` (apenas opções específicas do filesystem, não genéricas como `ro`/`rw`).
5. **Desmontar com segurança antes de desconectar o hardware:**
   ```powershell
   wsl.exe --unmount \\.\PHYSICALDRIVE1
   ```

### 3.2 Passthrough de Dispositivos USB (`usbipd-win`)
Para acessar portas seriais, gravadores embarcados, chaves de hardware ou webcams USB dentro do WSL 2:
```powershell
# Listar dispositivos USB conectados no Windows
usbipd list

# Compartilhar o dispositivo (PowerShell Administrador, 1x por dispositivo)
usbipd bind --busid <BUSID>

# Anexar o dispositivo USB à distro WSL 2 ativa
usbipd attach --wsl --busid <BUSID>
```

---

## 4. Rede Corporativa, Firewall Hyper-V e `portproxy`

### 4.1 WSL sem Rede em Ambientes Corporativos / Enterprise
Se uma máquina gerenciada via Intune/GPO perder conectividade dentro do WSL:
1. Abra **Windows Defender Firewall with Advanced Security** (Firewall com Segurança Avançada).
2. Clique com o botão direito na raiz → **Properties** → aba **Public Profile** → **Customize...** em *Settings*.
3. Verifique **Rule Merging**: se estiver definido como **"No"**, regras locais necessárias para o tráfego do WSL são bloqueadas pelo perfil corporativo. É necessário habilitar *Rule Merging* ou configurar regras explícitas no **Hyper-V Firewall**.

### 4.2 Exposição na Rede Local (LAN) em Modo NAT (`netsh interface portproxy`)
No Windows 11 22H2+, prefira `networkingMode=mirrored` em `%USERPROFILE%\.wslconfig`. Quando estiver no modo **NAT** legado e precisar expor uma porta do WSL 2 para outros dispositivos da LAN:

```powershell
# Encaminha tráfego da porta do Windows (0.0.0.0) para o IP atual da VM WSL 2
netsh interface portproxy add v4tov4 listenport=<PortaHost> listenaddress=0.0.0.0 connectport=<PortaWSL> connectaddress=(wsl hostname -I)

# Listar encaminhamentos ativos / remover posteriormente:
netsh interface portproxy show all
netsh interface portproxy delete v4tov4 listenport=<PortaHost> listenaddress=0.0.0.0
```

---

## 5. Dicas Práticas de Campo (Pós-Restauração & Limites Reais de Desempenho)

### 5.1 Usuário Volta como `root` Após `wsl --import`
Ao importar um backup `.tar`, o WSL pode iniciar logado como `root`. Corrija no PowerShell ou via `/etc/wsl.conf`:
```powershell
wsl --manage <Distro> --set-default-user <seu_usuario>
wsl --shutdown
```
Ou dentro da distro em `/etc/wsl.conf`:
```ini
[user]
default=<seu_usuario>
```

### 5.2 Terminal Sem Cores Após Restauração ou Migração
Se o prompt do Bash perder a coloração padrão, verifique se `~/.bash_profile` está carregando `~/.bashrc`:
```bash
if [[ -f ~/.bashrc ]]; then
  . ~/.bashrc
fi
```
Aplique na sessão atual com `source ~/.bashrc`.

### 5.3 Instalação Offline Clássica via `.appx` (Sem Microsoft Store)
Em ambientes restritos sem acesso à Store onde `--web-download` não se aplica, é possível baixar o pacote `.appx` manualmente e instalar via PowerShell:
```powershell
Invoke-WebRequest -Uri <URL_Pacote_Distro> -OutFile Distro.appx -UseBasicParsing
Add-AppxPackage .\Distro.appx
```

### 5.4 Quando Usar vs. Quando Evitar o WSL 2 (Desempenho Real)
- **Use WSL 2:** stacks completas de desenvolvimento Linux, ferramentas CLI (`git`, `ssh`, `curl`, `gcc`, `python`, `php`, `node`) e contêineres (Kiri, Docker Engine, Podman) com código-fonte e volumes armazenados no filesystem nativo `ext4`.
- **Evite no WSL 2:** I/O intensivo cruzando `/mnt/c/...` (NTFS via `9P`), bancos de dados pesados com perfil de produção rodando dentro da VM desktop e fluxos que dependam de drivers proprietários de hardware diretos sem suporte `usbipd`/`/dev/dxg`.
