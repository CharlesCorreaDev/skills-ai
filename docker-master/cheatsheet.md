# Cheatsheet / Guia Rápido - Docker Master

## 🧹 Limpeza e Manutenção do Sistema

| Ação | Comando | Descrição |
|---|---|---|
| **Limpeza Geral** | `docker system prune -a --volumes` | Remove **tudo** que não está sendo usado no momento (imagens, contêineres parados, redes, volumes órfãos). Cuidado: Destrutivo. |
| **Limpeza Leve** | `docker system prune` | Remove apenas contêineres parados e imagens dangling (sem tag/camada órfã). |
| **Ver Espaço** | `docker system df` | Mostra exatamente onde o espaço do Docker está sendo utilizado. |

## 🐋 Comandos Diários de Contêiner

```bash
# Iniciar stack (Compose V2)
docker compose up -d

# Derrubar stack e remover volumes atrelados
docker compose down -v

# Ver logs em tempo real
docker logs -f <container_id_ou_nome>

# Entrar no shell do contêiner rodando (Linux/sh)
docker exec -it <container_id_ou_nome> sh

# Inspecionar detalhes técnicos
docker inspect <container_id_ou_nome>
```

## 🏗️ Construção de Imagens Avançada

```bash
# BuildKit (Garante uso do novo motor de build, mais rápido)
DOCKER_BUILDKIT=1 docker build -t meu_app:latest .

# Build forçando ignorar o cache local
docker build --no-cache -t meu_app:latest .
```

## 🔌 Troubleshooting Básico
- Se um container iniciar e parar logo em seguida, remova o `-d` do compose (`docker compose up`) ou use `docker logs` para ler a falha imediata.
- No Windows (WSL2), se houver lentidão de leitura/escrita, garanta que os arquivos fonte não estão no File System montado do Windows (`/mnt/c`), mas sim no file system nativo do WSL (`/home/user/`).

## 🛡️ Segurança e Vulnerabilidades (Docker Scout)

```bash
# Analisar vulnerabilidades locais da imagem (CVEs)
docker scout cves minha_imagem:latest

# Obter recomendações para corrigir vulnerabilidades (ex: mudar imagem base)
docker scout recommendations minha_imagem:latest

# Analisar impacto se eu atualizar a imagem base
docker scout update minha_imagem:latest
```

## 🚀 Publicando Imagens no Docker Hub

Para enviar sua imagem customizada para o mundo (ou para seu time):

```bash
# 1. Autenticar no Docker Hub (via CLI)
docker login -u seu_usuario

# 2. Fazer o Build já com a Tag do seu repositório
docker build -t seu_usuario/nome_da_imagem:v1.0 .

# 3. (Opcional) Adicionar Tag em uma imagem já existente
docker tag minha_imagem_local seu_usuario/nome_da_imagem:latest

# 4. Enviar a imagem para o Docker Hub
docker push seu_usuario/nome_da_imagem:v1.0
docker push seu_usuario/nome_da_imagem:latest
```

## 🐧 Comandos Essenciais do WSL 2 (Windows)

```powershell
# Instalar WSL 2 (ou listar distros disponíveis)
wsl --install
wsl --list --online

# Inspecionar versões (WSL, Kernel, WSLg) e distros instaladas
wsl --status
wsl --version
wsl -l -v

# Atualizar kernel/plataforma WSL e desligar a Utility VM (após editar .wslconfig)
wsl --update
wsl --shutdown

# Backup, clonagem e disco esparso (ext4.vhdx)
wsl --export <Distro> backup.tar
wsl --import <NovoNome> D:\WSL\<NovoNome> backup.tar --version 2
wsl --manage <Distro> --set-sparse true
```

## ⚡ Kiri (`v0.3.0`) & Kiri Forge (`kfg` `v0.1.3`)

```bash
# Runtime Kiri (substituto leve do Docker Desktop)
kiri run -d --name web nginx          # Sobe contêiner (acessível em http://web.kiri.localhost)
kiri share web                        # Gera link público HTTPS em https://web.runkiri.cloud
kiri k8s start                        # Inicia cluster k3s local em ~20s
kiri machine create dev --distro ubuntu # Cria máquina Linux completa integrada
kiri doctor && kiri storage reclaim   # Diagnóstico e recuperação de espaço em disco
kiri scan minha-app:latest            # Varredura de vulnerabilidades da imagem

# Motor de Build Kiri Forge (sem daemon, escrito em Rust)
kiri build -t minha-app:latest .      # Usa Kiri Forge por padrão (fallback automático BuildKit)
kiri builder use buildkit             # Alterna builder padrão para BuildKit se necessário
kiri builder update                   # Atualiza o Kiri Forge dentro do Kiri
kfg build -t minha-app:latest .       # Build standalone (Linux, macOS ou WSL 2)
kfg build -t ghcr.io/org/app:1.0 --push --cache-from type=registry,ref=ghcr.io/org/app:cache --cache-to type=registry,ref=ghcr.io/org/app:cache .
```

## ⚡ Kiri (`v0.3.0`) & Kiri Forge (`kfg`)

```bash
# Runtime Kiri (contêineres, Compose v5.8.0, k3s e Share público)
kiri run -d --name web nginx
curl -s http://web.kiri.localhost
kiri share web                     # Link HTTPS público em https://web.runkiri.cloud
kiri k8s start                     # Cluster k3s em ~20s
kiri doctor && kiri storage reclaim

# Kiri Forge (build engine em Rust sem daemon — padrão em `kiri build`)
kiri build -t meu_app:latest .
kiri builder use buildkit          # Alterna `kiri build` para BuildKit quando precisar de bake/frontend
kfg build -t meu_app:latest -o type=tar,dest=meu_app.tar .
kfg build -t ghcr.io/org/app:latest --push --cache-from type=registry,ref=ghcr.io/org/app:cache --cache-to type=registry,ref=ghcr.io/org/app:cache .
```
