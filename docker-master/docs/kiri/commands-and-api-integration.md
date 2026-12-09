# Guia Completo de Comandos do Kiri (`v0.3.0`), Kiri Forge (`kfg`) & Docker API ⚡

> **Fontes Oficiais:** [runkiri.com](https://runkiri.com/) · [runkiri.com/forge](https://runkiri.com/forge/) · [docs.runkiri.com](https://docs.runkiri.com/)  
> **Objetivo:** Documentar os comandos reais do `kiri`, do `kfg` ([Kiri Forge](kiri-forge.md)) e o roteamento transparente da Docker Engine API.

---

## 🔌 1. Substituição Transparente da API Docker (Drop-in Replacement)

O Kiri responde diretamente à **Docker Engine API** a partir de um **daemon único em Rust** (sem `dockerd`, `containerd`, `shim` ou `runc`). Ferramentas como `docker`, `docker compose`, `docker buildx`, Testcontainers, Dev Containers do VS Code e plugins JetBrains funcionam sem alteração.

### 📍 Localização do Socket & Contexto
- **macOS / Linux:** `/var/run/docker.sock` ou socket dedicado do Kiri (o Kiri já registra seu contexto `kiri` e inclui seus próprios binários `docker`, Compose v5.8.0 e `buildx`).
- **Windows:** Named Pipe `\\.\pipe\docker_engine` e socket dentro do **WSL 2** (`/var/run/docker.sock`).

```bash
# Parar Docker Desktop antes de migrar:
# macOS: killall "Docker Desktop" 2>/dev/null
# Windows PowerShell: Stop-Process -Name "Docker Desktop" -ErrorAction SilentlyContinue

# Selecionar contexto Kiri e validar resposta da API:
docker context ls
docker context use kiri
docker version
docker info
```

Caso alguma ferramenta legada ignore `docker context`, defina `DOCKER_HOST`:
- **Linux / macOS:** `export DOCKER_HOST="unix:///var/run/docker.sock"`
- **Windows PowerShell:** `[Environment]::SetEnvironmentVariable('DOCKER_HOST', 'npipe:////./pipe/docker_engine', 'User')`

---

## 💻 2. Referência de Comandos do Kiri (`kiri` v0.3.0)

### 🚀 Ciclo de Contêineres & Gêmeos do `docker`
```bash
kiri run --rm alpine echo "kiri"
kiri run -d --name web nginx
kiri ps                             # Mesmo daemon visto por `docker ps`
curl -s http://web.kiri.localhost   # Acesso automático via DNS local
```

### 🔨 Builds & Alternância de Builder (Forge vs. BuildKit)
```bash
kiri build -t minha-app:latest .    # Usa Kiri Forge por padrão no Kiri 0.3.0+ (fallback BuildKit)
kiri builder use buildkit           # Volta o `kiri build` para BuildKit se precisar de bake/frontend
kiri builder update                 # Atualiza o Kiri Forge embutido dentro do Kiri
docker build -t minha-app:latest .  # Continua usando BuildKit por padrão
```

### 🌐 Kiri Share — Túnel HTTPS Público (`runkiri.cloud`)
```bash
kiri share web                      # Expõe o contêiner `web` em https://web.runkiri.cloud
kiri share 8080                     # Expõe uma aplicação rodando na porta local 8080
```
*(Sem abrir portas no roteador; primeira visita externa exibe uma página de aviso do Kiri; desconectar na UI encerra o link na hora.)*

### ⚙️ Engine, Diagnóstico, Segurança & Armazenamento (`v0.3.0`)
```bash
kiri doctor                         # Verifica integridade da instalação e ambiente do host
kiri engine                         # Controla status/ciclo da engine do Kiri
kiri storage reclaim                # Libera espaço não utilizado do store de dados/imagens
kiri scan minha-app:latest          # Escaneia imagem em busca de vulnerabilidades conhecidas (CVEs)
kiri registry                       # Configura mirrors de registry
kiri update                         # Atualiza a versão do Kiri
```

### ☸️ Kubernetes Local (`k3s`) & Máquinas Linux Completas
```bash
kiri k8s start                      # Inicia cluster k3s local em ~20 segundos
kiri machine create dev --distro ubuntu  # Cria máquina Linux com seu usuário, sudo e $HOME
```

---

## 🔨 3. Referência da CLI Kiri Forge (`kfg` v0.1.3)

Para builds ultra-rápidos sem daemon, dentro do Kiri ou standalone em CI/CD ([guia detalhado em `kiri-forge.md`](kiri-forge.md)):

```bash
kfg version
kfg update                                               # Atualiza instalação standalone

# Build standalone / OCI / Docker tar / diretório local:
kfg build -t myapp:latest .
kfg build -t myapp:latest -o type=tar,dest=myapp.tar .
kfg build -t myapp:latest -o type=oci,dest=myapp-oci.tar .
kfg build -t myapp:latest -o type=local,dest=./out .

# Push para registry com cache compartilhado em registry ou pasta local:
kfg build -t ghcr.io/org/app:latest --push \
  --cache-from type=registry,ref=ghcr.io/org/app:cache \
  --cache-to type=registry,ref=ghcr.io/org/app:cache .

# Worker persistente via Unix socket + SCM_RIGHTS:
kfg worker --socket /run/kiri/forge.sock --state /var/lib/kiri/build
```

---

## 🛠️ 4. Comandos Docker / Compose Compatíveis no Kiri

```bash
docker run -d --name web -p 80:80 nginx:alpine
docker ps -a
docker logs -f web
docker exec -it web sh
docker compose up -d
docker compose down
docker system df
docker system prune -af --volumes   # Filtro por label corrigido na v0.3.0 para não remover sem label
```

> ⚠️ **Atenção no Compose (Kiri v0.3.0+):** Remova `com.docker.network.bridge.name` dos seus `docker-compose.yml` — nomes customizados de bridge são recusados a partir da v0.3.0.
