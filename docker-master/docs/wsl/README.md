# Guia Mestre de WSL & WSL 2 no Windows (Arquitetura, CLI, Rede, Contêineres & Troubleshooting) 🐧⚡

> *by Charles Corrêa — Ecossistema Skills AI* • **Referência Técnica Oficial para Agentes de Infraestrutura e Contêineres (`docker-master`)**

Este manual consolida o conhecimento técnico e operacional sobre o **Windows Subsystem for Linux (WSL)** — com foco em **WSL 2**, execução de contêineres (Kiri, Docker Engine nativo, Podman e Docker Desktop), ajuste fino de recursos e diagnóstico de problemas — baseado na documentação oficial da Microsoft Learn e no código-fonte open source do WSL.

> 👉 **Aprofundamento:** Consulte [`distros-tools-and-advanced.md`](distros-tools-and-advanced.md) para Ubuntu `cloud-init`/Pro, Debian, Kali Win-KeX, `wslu`, `wsl --mount`, `usbipd-win`, Firewall/`portproxy` e ajustes pós-import, e [`references-and-links.md`](references-and-links.md) para todas as fontes oficiais e links de referência.

---

## 1. Arquitetura Interna do WSL e o Marco Open Source (19/05/2025)

Em **19 de maio de 2025**, a Microsoft tornou o Windows Subsystem for Linux **open source sob licença MIT** no repositório [`microsoft/WSL`](https://github.com/microsoft/WSL), somando-se aos repositórios já abertos do kernel ([`microsoft/WSL2-Linux-Kernel`](https://github.com/microsoft/WSL2-Linux-Kernel)) e da pilha gráfica ([`microsoft/WSLg`](https://github.com/microsoft/WSLg)).

### Componentes Reais da Arquitetura

| Componente | Onde Roda | Papel na Arquitetura |
|---|---|---|
| **`wsl.exe` / `wslg.exe` / `wslconfig.exe`** | Windows (Host) | Binários de linha de comando para instalar, gerenciar, exportar, configurar e executar distribuições Linux. |
| **`wslservice.exe`** | Windows (Session 0 / `SYSTEM`) | Serviço privilegiado que gerencia sessões WSL, orquestra a Utility VM via Host Compute System (HCS) e configura distribuições. |
| **Utility VM Leve (WSL 2)** | Hyper-V HCS | Máquina virtual gerenciada com inicialização sub-segundo, alocação dinâmica de RAM e um **Kernel Linux real** compilado e mantido pela Microsoft. |
| **`init` & `systemd`** | Linux (Distro) | Processo de entrada da distro. Quando `systemd=true` em `/etc/wsl.conf`, `init` executa *fork* para iniciar `/sbin/init` (`systemd`) como **PID 1** e aguarda `systemctl is-system-running` (`running` ou `degraded`). |
| **Ponte de Arquivos Plan 9 (`9P` / `drvfs`)** | Windows ↔ Linux | Servidor e cliente `9P` que expõem o sistema de arquivos `ext4` do Linux ao Windows via `\\wsl.localhost\<Distro>` (e legado `\\wsl$\`) e os volumes NTFS do Windows ao Linux em `/mnt/c`, `/mnt/d`, etc. |
| **WSLg** | Utility VM + Host | Pilha **Wayland + XWayland + PulseAudio + FreeRDP (RAIL)** que integra aplicativos Linux gráficos (GUI) diretamente ao Menu Iniciar/barra de tarefas do Windows, com aceleração vGPU via `/dev/dxg` (DirectX 12 / DirectML / CUDA). |
| **WSL Container Runtime (`wslc.exe` / `WSLCSessionRuntime`)** | Utility VM | Runtime nativo de sessão OCI capaz de executar `dockerd` + `containerd` dentro de uma Utility VM dedicada. Além disso, runtimes como **Kiri** (ex.: instância `kiri` em WSL 2), **Podman** e **Docker Desktop** operam sobre distribuições/VMs WSL 2. |

---

## 2. Comparativo Técnico: WSL 1 vs WSL 2 (e Novidades do WSL 2)

| Critério | WSL 1 | WSL 2 (Padrão Recomendado) |
|---|---|---|
| **Arquitetura** | Camada de tradução de chamadas de sistema (`lxcore.sys`) no kernel do Windows | **Utility VM leve** com **Kernel Linux real** completo |
| **Compatibilidade de Syscalls** | Parcial (alguns recursos de kernel e namespaces ausentes) | **100% compatível** (cgroups, namespaces, overlayfs, eBPF, Docker, Kiri, Podman, Kind, K3s) |
| **I/O no Filesystem Linux (`/home/...`)** | Moderado (sobre NTFS) | **Muito rápido** (`ext4.vhdx` virtualizado) |
| **I/O Cruzado em `/mnt/c` (NTFS)** | Rápido (acesso direto) | **Mais lento** (tradução via protocolo de rede `9P`) |
| **Suporte a `systemd`** | Não | **Sim** (`[boot] systemd=true` em `/etc/wsl.conf`) |
| **Apps Gráficos (WSLg)** | Não nativo | **Sim** (Wayland, X11, áudio e aceleração vGPU) |
| **GPU Compute (CUDA / DirectML)** | Não | **Sim** (via `/dev/dxg` usando driver do Windows) |
| **Dispositivos USB (`usbipd-win`)** | Não | **Sim** |
| **Modos de Rede** | Compartilhada com o host | **NAT** (padrão) ou **Mirrored** (`networkingMode=mirrored` no Windows 11 22H2+) |

### Quando usar cada versão?
- **Use WSL 2** para **100% dos fluxos com contêineres** (Kiri, Docker Engine, Docker Desktop, Podman, Kubernetes local), builds em Linux, IA/CUDA e serviços com `systemd`.
- **Use WSL 1** apenas em cenários legados específicos que manipulem intensivamente arquivos diretamente em NTFS (`/mnt/c`) sem necessidade de contêineres ou syscalls modernas de kernel.

---

## 3. Instalação e Provisionamento (Windows 10/11, Manual e Windows Server)

### 3.1 Instalação Simplificada (Windows 10 build 19041+ e Windows 11)
Execute no PowerShell ou Prompt de Comando como Administrador:

```powershell
# Instala o WSL 2, kernel, WSLg e a distribuição padrão (Ubuntu)
wsl --install

# Listar distribuições oficiais disponíveis online
wsl --list --online
# ou abreviado:
wsl -l -o

# Instalar uma distribuição específica (ex.: Debian ou Ubuntu-24.04)
wsl --install -d Debian

# Instalar apenas a plataforma WSL sem baixar nenhuma distro (ideal antes de instalar Kiri ou importar tar/vhdx)
wsl --install --no-distribution

# Ambientes corporativos com Microsoft Store bloqueada (baixa direto dos releases do GitHub)
wsl --install --web-download
```

### 3.2 Instalação Manual / Offline (Builds Antigos ou Ambientes Restritos)
1. Habilitar os recursos opcionais via DISM (PowerShell Administrador):
   ```powershell
   dism.exe /online /enable-feature /featurename:Microsoft-Windows-Subsystem-Linux /all /norestart
   dism.exe /online /enable-feature /featurename:VirtualMachinePlatform /all /norestart
   ```
2. Reiniciar o Windows.
3. Instalar o pacote MSI de atualização do kernel Linux do WSL 2 (`wsl_update_x64.msi` ou pacote `.msixbundle` oficial).
4. Definir o WSL 2 como padrão:
   ```powershell
   wsl --set-default-version 2
   ```

### 3.3 Instalação no Windows Server
- **Windows Server 2022** (com atualizações cumulativas recentes) e **Windows Server 2025**: suportam `wsl --install` com WSL 2 completo (garantindo virtualização habilitada e suporte de Hyper-V/VirtualMachinePlatform).
- **Windows Server 2019**: requer o fluxo manual habilitando `Microsoft-Windows-Subsystem-Linux` (limitado ao **WSL 1**, sem suporte a Utility VM WSL 2).

### 3.4 Atualizações e Recursos Insider / Pre-release
```powershell
# Atualiza o kernel e o pacote WSL pela Store / GitHub
wsl --update

# Atualiza para o canal pre-release (útil para testar melhorias recentes de rede e kernel)
wsl --update --pre-release
```

---

## 4. Referência Completa da CLI `wsl.exe`

### 4.1 Inspeção e Execução
```powershell
wsl --status                               # Exibe distro padrão, versão padrão e status geral
wsl --version                              # Exibe versões exatas do WSL, Kernel, WSLg, MSRDC e Direct3D
wsl --list --verbose                       # (wsl -l -v) Lista distros, estado (Running/Stopped) e versão (1 ou 2)
wsl ~                                      # Abre a distro padrão diretamente no $HOME do Linux (evita cair em /mnt/c)
wsl -d <Distro> -u <Usuario> -- <comando>  # Executa comando em distro e usuário específicos
wsl --cd <Caminho>                         # Define o diretório inicial de execução
```

### 4.2 Ciclo de Vida, Conversão e Backup
```powershell
wsl --set-default <Distro>                 # Define a distribuição padrão
wsl --set-version <Distro> 2               # Converte uma distro existente entre WSL 1 e WSL 2
wsl --terminate <Distro>                   # (wsl -t <Distro>) Encerra imediatamente uma distro específica
wsl --shutdown                             # Desliga todas as distros e a Utility VM do WSL 2
```

> [!CAUTION]
> **Comando Destrutivo (`--unregister`):**
> `wsl --unregister <Distro>` **apaga permanentemente** a distribuição e todo o seu disco virtual (`ext4.vhdx`). Sempre execute um backup com `wsl --export` e obtenha confirmação explícita do usuário antes de rodar `--unregister`.

### 4.3 Exportação, Importação, Clonagem e Gerenciamento de VHD
```powershell
# Exportar backup completo em .tar ou .vhdx (o --vhd só é suportado em WSL 2)
wsl --export <Distro> D:\Backups\ubuntu-backup.tar
wsl --export <Distro> D:\Backups\ubuntu-backup.vhdx --vhd

# Importar criando uma nova distro isolada (ex.: em outro SSD)
wsl --import <NovoNome> D:\WSL\<NovoNome> D:\Backups\ubuntu-backup.tar --version 2
wsl --import <NovoNome> D:\WSL\<NovoNome> D:\Backups\ubuntu-backup.vhdx --vhd

# Registrar um VHDX já existente no local atual sem copiar arquivos
wsl --import-in-place <Distro> D:\WSL\<Distro>\ext4.vhdx

# Ativar disco esparso (permite devolver espaço livre do ext4 para o Windows automaticamente)
wsl --manage <Distro> --set-sparse true

# Mover uma distro instalada para outro diretório ou unidade
wsl --manage <Distro> --move D:\WSL\<Distro>

# Definir o usuário padrão após importar uma imagem
wsl --manage <Distro> --set-default-user <usuario>
```

---

## 5. Configuração Avançada: `.wslconfig` (Global) vs `/etc/wsl.conf` (Por Distro)

- **`%USERPROFILE%\.wslconfig`** (no Windows): configurações globais aplicadas à **Utility VM** e compartilhadas por **todas** as distros WSL 2.
- **`/etc/wsl.conf`** (dentro de cada distro Linux): configurações locais aplicadas exclusivamente àquela distribuição.
- **Regra dos 8 segundos:** após alterar qualquer um dos dois arquivos, encerre as sessões abertas, execute `wsl --shutdown` no PowerShell e aguarde cerca de **8 segundos** para garantir que a Utility VM foi totalmente desligada antes de iniciar novamente.

### 5.1 Chaves Principais de `%USERPROFILE%\.wslconfig`
```ini
[wsl2]
memory=6GB                  # Limite máximo de RAM da Utility VM (evita consumo excessivo pelo vmmemWSL)
processors=4                # Quantidade máxima de vCPUs alocadas
swap=2GB                    # Tamanho do arquivo de swap
swapFile=C:\\Temp\\wsl-swap.vhdx
localhostForwarding=true    # Permite acessar portas do Linux via localhost no Windows
networkingMode=mirrored     # Windows 11 22H2+: espelha interfaces do host (resolve VPNs, IPv6, LAN e 127.0.0.1)
dnsTunneling=true           # Encapsula consultas DNS pelo Windows (mitiga falhas de DNS em VPNs corporativas)
firewall=true               # Aplica regras do Windows Firewall ao tráfego do WSL
autoProxy=true              # Herda automaticamente configurações de proxy HTTP do Windows
guiApplications=true        # Habilita suporte a aplicativos gráficos via WSLg
nestedVirtualization=true   # Permite virtualização aninhada (KVM)

[experimental]
autoMemoryReclaim=gradual   # Devolve memória em cache para o Windows: gradual | dropCache | disabled
sparseVhd=true              # Novos discos ext4.vhdx nascem esparsos (recolhimento automático de espaço livre)
hostAddressLoopback=true    # Com mirrored: permite comunicação entre host e contêiner usando o IP local do host
ignoredPorts=3000,9000      # Com mirrored: permite que o Linux faça bind mesmo se a porta estiver em uso no Windows
bestEffortDnsParsing=true   # Com dnsTunneling: tenta resolver DNS ignorando registros desconhecidos
```

### 5.2 Chaves Principais de `/etc/wsl.conf`
```ini
[boot]
systemd=true                # Habilita systemd como PID 1 (necessário para Docker Engine nativo, Snap, serviços)
# command="service ssh start"

[automount]
enabled=true
root=/mnt/
options="metadata,umask=22,fmask=11"  # Habilita metadados POSIX (chmod/chown) em drives montados

[interop]
enabled=true                # Permite chamar binários .exe do Windows a partir do Linux
appendWindowsPath=true      # Inclui o PATH do Windows no Linux (mude para false se o autocomplete do shell ficar lento)

[network]
hostname=dev-wsl
generateHosts=true
generateResolvConf=true

[user]
default=seu_usuario         # Usuário padrão ao iniciar a distro
```

---

## 6. Runtimes de Contêineres no WSL 2 (Kiri, Docker Engine Nativo, Podman & GPU)

### Opção 1 — Kiri sobre WSL 2 (Recomendado no Windows)
O **Kiri** ([docs.runkiri.com](https://docs.runkiri.com/)) executa uma instância enxuta dedicada no WSL 2 (listada como `kiri` em `wsl -l -v`), oferecendo:
- Compatibilidade total com `docker` e `docker compose` no PowerShell e nas demais distros WSL 2.
- Devolução dinâmica de memória RAM para o Windows.
- Domínios locais `.kiri` com HTTPS automático, sem o peso de interface gráfica do Docker Desktop.

### Opção 2 — Docker Engine Nativo Dentro do WSL 2 (Sem Docker Desktop)
Ideal quando você deseja rodar o daemon `dockerd` diretamente dentro do seu Ubuntu/Debian no WSL 2:
1. Habilite `systemd=true` em `/etc/wsl.conf` e execute `wsl --shutdown` no PowerShell.
2. Abra a distro e instale os pacotes oficiais (`docker-ce`, `docker-ce-cli`, `containerd.io`, `docker-buildx-plugin`, `docker-compose-plugin`) via repositório APT oficial da Docker.
3. Adicione seu usuário ao grupo `docker` e habilite o serviço:
   ```bash
   sudo usermod -aG docker $USER
   sudo systemctl enable --now docker
   ```
   *(Reabra a sessão ou execute `newgrp docker` para usar `docker` sem `sudo`.)*

### Opção 3 — Podman Rootless no WSL 2
- **Nativo na distro Linux:** instale `podman` via gerenciador de pacotes (`sudo apt update && sudo apt install -y podman`) dentro do Ubuntu/Debian no WSL 2 para rodar contêineres *rootless* sem daemon central.
- **Via Windows CLI (`podman machine`):** o Podman Desktop / CLI cria sua máquina virtual gerenciada usando o backend WSL 2 automaticamente.

### Opção 4 — Docker Desktop com Backend WSL 2
Se políticas corporativas exigirem Docker Desktop:
1. Em **Settings > General**, habilite **Use the WSL 2 based engine**.
2. Em **Settings > Resources > WSL Integration**, ative apenas as distros em que você realmente desenvolve para evitar sobrecarga de sockets.

### 6.1 GPU & IA em Contêineres no WSL 2 (Regra Crítica)
> [!IMPORTANT]
> **NUNCA instale drivers de vídeo Linux (`nvidia-driver-*`) dentro de uma distribuição WSL 2!**
> O WSL 2 expõe a GPU do host por paravirtualização (`/dev/dxg`) usando as bibliotecas montadas automaticamente em `/usr/lib/wsl/lib`. Instalar um driver Linux sobrescreve essas bibliotecas e quebra a aceleração gráfica e CUDA.

**Fluxo correto para CUDA em contêineres no WSL 2:**
1. Instale o driver atualizado da GPU (NVIDIA Game Ready / Studio / Data Center) **apenas no Windows**.
2. Dentro da distro WSL 2, instale somente o **CUDA Toolkit sem driver** (se compilar localmente) e o **`nvidia-container-toolkit`**:
   ```bash
   sudo nvidia-ctk runtime configure --runtime=docker
   sudo systemctl restart docker
   docker run --rm --gpus all nvidia/cuda:12.4.1-base-ubuntu22.04 nvidia-smi
   ```

---

## 7. Fluxo de Desenvolvimento: I/O, VS Code, WSLg (GUI) e Interoperabilidade

### 7.1 Regra de Ouro de Performance de I/O
- **Mantenha código-fonte, `node_modules`, `vendor/`, `.venv` e volumes de banco sempre no filesystem nativo do Linux** (`/home/<usuario>/projetos/...`).
- Evite rodar `docker compose up`, builds pesados ou *hot-reload* com projetos armazenados em `/mnt/c/...`: o tráfego cruzado pelo protocolo 9P torna leituras de milhares de arquivos pequenos até **10x mais lentas**.
- Para acessar arquivos do Linux pelo Windows Explorer, use `\\wsl.localhost\<Distro>\home\<usuario>` ou execute `explorer.exe .` de dentro do terminal Linux.

### 7.2 VS Code + Remote WSL
1. No Windows, instale o VS Code e a extensão oficial **WSL** (`ms-vscode-remote.remote-wsl`).
2. Abra o terminal da distro Linux, navegue até `/home/<usuario>/projetos/meu-app` e execute `code .`.
3. O VS Code iniciará o `vscode-server` diretamente no ambiente Linux, garantindo terminal integrado nativo, extensões rodando no Linux e I/O instantâneo.

### 7.3 Aplicativos Gráficos Linux (WSLg)
Com o WSLg habilitado (`guiApplications=true`), é possível executar navegadores Linux, suítes de testes E2E com interface (Playwright/Cypress), ferramentas GTK/Qt e clientes gráficos diretamente do terminal Linux sem configurar servidores X11 de terceiros.

### 7.4 Interoperabilidade Windows ↔ Linux e Git
- **Chamar ferramentas do Windows no Linux:** `clip.exe` (copiar saída para a área de transferência do Windows: `cat ~/.ssh/id_ed25519.pub | clip.exe`), `explorer.exe .`, `powershell.exe`.
- **Variável `WSLENV`:** compartilha variáveis de ambiente entre Windows e Linux com flags de conversão:
  - `/p`: traduz caminhos entre estilo Windows e Linux (`C:\...` ↔ `/mnt/c/...`).
  - `/l`: indica lista de caminhos separados por `;` (Windows) ou `:` (Linux).
  - `/u`: passa a variável apenas do Windows para o WSL.
  - `/w`: passa a variável apenas do WSL para o Windows.
- **Git Credential Manager compartilhado (dentro do WSL):**
  ```bash
  git config --global credential.helper "/mnt/c/Program\ Files/Git/mingw64/bin/git-credential-manager.exe"
  ```
- **Proteção contra CRLF em contêineres:** configure `git config --global core.autocrlf input` no Linux e use `.gitattributes` com `*.sh text eol=lf` para impedir que scripts `entrypoint.sh` quebrem dentro de contêineres Linux por conter `\r\n`.

---

## 8. Recuperação de Disco (`ext4.vhdx`) e Troubleshooting de Erros Comuns

### 8.1 Como Compactar um `ext4.vhdx` Inflado
Discos virtuais VHDX crescem conforme arquivos/imagens são gravados, mas não encolhem automaticamente ao apagar arquivos sem suporte esparso ou compactação:

1. **Limpe dados não utilizados dentro da distro:**
   ```bash
   docker system prune -af --volumes   # ou podman system prune -af --volumes
   sudo fstrim -av
   ```
2. **Se o disco já estiver em modo esparso (`sparseVhd=true` ou `wsl --manage <Distro> --set-sparse true`):** o espaço liberado pelo `fstrim` retorna ao Windows automaticamente.
3. **Caso contrário, compacte manualmente no PowerShell (Administrador):**
   ```powershell
   wsl --shutdown
   # Opção A (Windows Pro/Enterprise com módulo Hyper-V instalado):
   Optimize-VHD -Path "$env:LOCALAPPDATA\Packages\<PacoteDistro>\LocalState\ext4.vhdx" -Mode Full

   # Opção B (Qualquer edição do Windows, via diskpart):
   diskpart
   # No prompt do diskpart:
   # select vdisk file="C:\caminho\para\ext4.vhdx"
   # attach vdisk readonly
   # compact vdisk
   # detach vdisk
   # exit
   ```

### 8.2 Matriz de Diagnóstico Rápido

| Sintoma / Erro | Causa Provável | Resolução Recomendada |
|---|---|---|
| Lentidão extrema em `npm`/`composer`/watch/volumes | Projeto hospedado em `/mnt/c/...` (tráfego 9P) | Mover o repositório para `/home/<user>/projetos/...` no filesystem ext4 nativo. |
| Sem internet ou DNS falhando ao ativar VPN corporativa | Modo NAT clássico não propaga rotas/DNS da VPN | Configurar `networkingMode=mirrored` e `dnsTunneling=true` em `%USERPROFILE%\.wslconfig` e rodar `wsl --shutdown`. |
| Processo `vmmem` / `vmmemWSL` consumindo RAM excessiva | Cache de páginas Linux retido sem teto definido | Definir `memory=` e `autoMemoryReclaim=gradual` em `.wslconfig` (ou limpar cache pontual: `echo 3 \| sudo tee /proc/sys/vm/drop_caches`). |
| `WslRegisterDistribution failed` (`0x80370102` / `0x80370114`) | Virtualização desativada na BIOS ou Hypervisor parado | Habilitar VT-x / AMD-V na BIOS, ativar `VirtualMachinePlatform` e conferir `bcdedit /enum \| findstr -i hypervisorlaunchtype` (`bcdedit /set hypervisorlaunchtype auto`). |
| `exec user process caused: no such file or directory` no contêiner | Script `entrypoint.sh` salvo com CRLF (`\r\n`) | Converter para LF (`sed -i 's/\r$//' entrypoint.sh`) e padronizar `.gitattributes` com `*.sh text eol=lf`. |
| Erro `EACCES` ou falha de bind em porta no Windows | Faixa de portas reservada pelo Hyper-V / WinNAT | Verificar com `netsh interface ipv4 show excludedportrange protocol=tcp`; usar outra porta ou configurar `ignoredPorts` no modo `mirrored`. |
| Conflito de nome ou socket ao migrar Docker Desktop → Kiri | Contexto antigo do Docker ainda selecionado | Executar `docker context ls` e `docker context use default` (ou reiniciar Kiri) após desinstalar/pausar o Docker Desktop. |
