# Glossary / Glossário - Docker Master

## 📖 Dicionário de Termos Técnicos e Infraestrutura

- **Docker Daemon (`dockerd`)**: O serviço de background que gerencia objetos Docker (imagens, contêineres, redes e volumes). O CLI do Docker se comunica com este daemon.
- **Image (Imagem)**: Um template imutável e de leitura. Contém o sistema operacional base, código, bibliotecas e dependências.
- **Container (Contêiner)**: Uma instância em execução de uma Imagem. Ele isola a aplicação do resto do sistema hospedeiro usando recursos do kernel (cgroups e namespaces).
- **Bind Mount**: Mapeia um arquivo ou diretório exato do sistema hospedeiro (sua máquina física) direto para dentro do contêiner. Geralmente usado para desenvolvimento local (para atualizar o código em tempo real).
- **Volume**: Espaço de armazenamento gerenciado integralmente pelo Docker. É a forma recomendada de persistir dados de banco de dados, sendo isolado do file system principal do usuário e muito mais performático (especialmente no Windows/Mac).
- **WSL2 (Windows Subsystem for Linux 2)**: Arquitetura open source (MIT) da Microsoft que executa um Kernel Linux real dentro de uma Utility VM leve via Hyper-V HCS, oferecendo compatibilidade total de syscalls para Kiri, Docker Engine, Podman e Kubernetes.
- **WSLg**: Subsistema gráfico (Wayland, XWayland, PulseAudio e FreeRDP RAIL) integrado ao WSL 2 que permite rodar aplicativos Linux GUI com aceleração vGPU (`/dev/dxg`) diretamente no desktop do Windows.
- **9P / DrvFs**: Protocolo de sistema de arquivos em rede usado pelo WSL 2 para compartilhar arquivos entre o host Windows (`NTFS` via `/mnt/c`) e a distro Linux (`ext4` via `\\wsl.localhost\<Distro>`).
- **`ext4.vhdx`**: Disco virtual dinâmico onde reside o sistema de arquivos Linux nativo de cada distribuição WSL 2; suporta modo esparso (`sparseVhd=true`) e compactação via `fstrim` + `Optimize-VHD` / `diskpart`.
- **Mirrored Networking (`networkingMode=mirrored`)**: Modo de rede do WSL 2 no Windows 11 22H2+ que espelha as interfaces de rede do Windows dentro do Linux, resolvendo problemas de VPN corporativa, IPv6 e acesso loopback.
- **Alpine / Distroless**: Imagens base conhecidas por serem microscópicas (frequentemente < 5MB). Elas não trazem ferramentas do SO (como `bash` ou `apt`), garantindo máxima segurança e tamanho mínimo.
- **Containerd**: Um runtime de contêiner de nível da indústria. O Docker usa o containerd por baixo dos panos para gerenciar o ciclo de vida completo do contêiner.
