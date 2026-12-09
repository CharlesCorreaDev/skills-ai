# Como Criar, Otimizar e Publicar Imagens no Kiri e Podman 📦⚡

> **Objetivo:** Guia completo de ponta a ponta ensinando a construir imagens de sistemas operacionais, serviços de backend, bancos de dados e aplicações web no **Kiri** e **Podman**, aplicando multi-stage builds, boas práticas de segurança (rootless/distroless), auditoria de camadas com **Dive** e publicação nos principais registros de contêineres (**Docker Hub**, **GitHub Packages - GHCR** e **Quay.io**).

---

## 🏗️ 1. Padrões de Criação de Imagens (Dockerfile / Containerfile)

Tanto o Kiri quanto o Podman seguem as especificações da **OCI (Open Container Initiative)**. No Kiri utiliza-se `Dockerfile`, enquanto no Podman você pode usar tanto `Dockerfile` quanto `Containerfile` (nome canônico do ecossistema Podman/Buildah).

---

### 🌟 Exemplo 1: Aplicação Node.js / TypeScript com Multi-Stage Build

```dockerfile
# ==========================================
# Estágio 1: Build & Compilação
# ==========================================
FROM node:22-alpine AS builder

WORKDIR /app

# Aproveitamento agressivo do cache de camadas
COPY package*.json tsconfig.json ./
RUN npm ci

COPY src ./src
RUN npm run build && npm prune --production

# ==========================================
# Estágio 2: Imagem Final de Produção (Ultraleve)
# ==========================================
FROM node:22-alpine AS runner

WORKDIR /app
ENV NODE_ENV=production

# Segurança Rootless: Não rodar como root
USER node

COPY --chown=node:node --from=builder /app/package*.json ./
COPY --chown=node:node --from=builder /app/node_modules ./node_modules
COPY --chown=node:node --from=builder /app/dist ./dist

EXPOSE 3000

CMD ["node", "dist/index.js"]
```

---

### 🌟 Exemplo 2: API em PHP 8.4 com Nginx / FrankenPHP

```dockerfile
FROM dunglas/frankenphp:latest-alpine

ENV SERVER_NAME=":80"
WORKDIR /app

# Instalação de extensões do PHP
RUN install-php-extensions \
    pdo_mysql \
    pdo_pgsql \
    redis \
    opcache \
    intl

COPY composer.json composer.lock ./
RUN composer install --no-dev --optimize-autoloader --no-scripts

COPY . /app

# Permissões seguras
RUN chown -R www-data:www-data /app/storage /app/bootstrap/cache 2>/dev/null || true
```

---

## ⚡ 2. Construindo Imagens no Kiri (`kiri build` / Kiri Forge `kfg` vs. BuildKit)

A partir do **Kiri v0.3.0** (30/11/2026), existem dois caminhos complementares de build (veja o guia completo em [`docs/kiri/kiri-forge.md`](kiri/kiri-forge.md)):

1. **Kiri Forge (`kiri build` ou `kfg build` standalone):** Motor escrito em Rust sem daemon, com **cache granular por arquivo**, ***layer splicing*** (recorta arquivos inalterados da camada `COPY` anterior ao editar 1 arquivo), parser selado e estágios multi-stage paralelos — até **23×** mais rápido no 1º build e **39×** em no-op rebuild vs. BuildKit (com *fallback* automático para BuildKit se o Dockerfile usar diretiva customizada).
2. **BuildKit (`docker build` / `docker buildx build`):** Permanece como padrão em `docker build` no Kiri (ou via `kiri builder use buildkit`), sendo indicado quando você precisa de `docker buildx bake`, `# syntax=` customizados, builders remotos/Kubernetes ou cache `--type=gha`/`s3`.

### Compilação com Kiri Forge (`kiri build` / `kfg`) & Docker CLI:
```bash
# 1. Build com Kiri Forge integrado (dentro do Kiri 0.3.0+):
kiri build -t meu-usuario/minha-app:1.0.0 .

# 2. Build standalone sem daemon/Docker usando kfg (Linux, macOS ou WSL 2):
kfg build -t ghcr.io/meu-usuario/minha-app:1.0.0 --push \
  --cache-from type=registry,ref=ghcr.io/meu-usuario/minha-app:cache \
  --cache-to type=registry,ref=ghcr.io/meu-usuario/minha-app:cache .

# 3. Exportar tarball OCI/Docker diretamente com kfg:
kfg build -t minha-app:1.0.0 -o type=oci,dest=minha-app-oci.tar .

# 4. Build clássico via BuildKit / Multi-Arquitetura com Docker Context do Kiri:
docker context use kiri
docker buildx build --platform linux/amd64,linux/arm64 -t meu-usuario/minha-app:1.0.0 .
```

### GitHub Actions Oficial do Kiri Forge:
```yaml
- uses: libracoder/kiri-forge-action@v1
  with:
    tags: ghcr.io/${{ github.repository }}:${{ github.sha }}
    push: true
    cache-registry: ghcr.io/${{ github.repository }}:cache
```

---

## 🦭 3. Construindo Imagens no Podman

No Podman, a criação de imagens é executada através da ferramenta nativa `podman build` (baseada na tecnologia `Buildah`), dispensando totalmente daemons de root:

### Compilação Padrão:
```bash
# Usando Dockerfile ou Containerfile:
podman build -t meu-usuario/minha-app:1.0.0 -f Containerfile .

# Ou com Dockerfile comum:
podman build -t meu-usuario/minha-app:1.0.0 .
```

### Build Multi-Arquitetura no Podman:
```bash
podman build --platform linux/amd64,linux/arm64 --manifest meu-usuario/minha-app:1.0.0 .
```

---

## 🔍 4. Auditoria de Camadas com o Dive antes de Publicar

Antes de publicar qualquer imagem na internet ou em ambiente de produção corporativo, utilize o **Dive** para checar se você não esqueceu dependências temporárias ou lixo dentro das camadas:

```bash
# No Kiri (Docker):
dive meu-usuario/minha-app:1.0.0

# No Podman:
# Exportar a imagem para o Dive analisar ou via pipe:
podman save meu-usuario/minha-app:1.0.0 | dive docker-archive:/dev/stdin
```

**Meta de Qualidade:** O score de eficiência (`Image efficiency`) reportado pelo Dive deve ser de **98% a 100%**, com 0 bytes de desperdício em arquivos apagados tardiamente.

---

## 🚀 5. Como Publicar Imagens nos Registros (Registries)

### 🔹 Opção A: Docker Hub (`docker.io`)

#### 1. Autenticação:
- **No Kiri (Docker CLI):**
  ```bash
  docker login
  # Digite seu usuário e token de acesso pessoal (PAT)
  ```
- **No Podman:**
  ```bash
  podman login docker.io
  # As credenciais são salvas de forma segura em ~/.config/containers/auth.json
  ```

#### 2. Taguear e Publicar:
- **No Kiri:**
  ```bash
  docker tag meu-app:1.0.0 docker.io/meu-usuario/meu-app:1.0.0
  docker tag meu-app:1.0.0 docker.io/meu-usuario/meu-app:latest
  docker push docker.io/meu-usuario/meu-app:1.0.0
  docker push docker.io/meu-usuario/meu-app:latest
  ```
- **No Podman:**
  ```bash
  podman tag meu-app:1.0.0 docker.io/meu-usuario/meu-app:1.0.0
  podman push docker.io/meu-usuario/meu-app:1.0.0
  ```

---

### 🔹 Opção B: GitHub Packages / GitHub Container Registry (`ghcr.io`)
Ideal para repositórios no GitHub, com integração direta ao GitHub Actions e controle de permissões por organização.

#### 1. Autenticação via GitHub CLI (`gh`) ou Token:
```bash
# Autenticação automática usando o GitHub CLI:
gh auth token | docker login ghcr.io -u SEU_USUARIO_GITHUB --password-stdin
# Ou com Podman:
gh auth token | podman login ghcr.io -u SEU_USUARIO_GITHUB --password-stdin
```

#### 2. Taguear e Publicar no GHCR:
```bash
# No Kiri / Docker:
docker tag meu-app:1.0.0 ghcr.io/seu-usuario-ou-org/meu-app:1.0.0
docker push ghcr.io/seu-usuario-ou-org/meu-app:1.0.0

# No Podman:
podman tag meu-app:1.0.0 ghcr.io/seu-usuario-ou-org/meu-app:1.0.0
podman push ghcr.io/seu-usuario-ou-org/meu-app:1.0.0
```

---

### 🔹 Opção C: Quay.io (Registro Oficial mantido pela Red Hat)
Muito utilizado em ecossistemas de Kubernetes corporativos e projetos Open Source.

```bash
# Login no Quay:
podman login quay.io

# Taguear e Publicar:
podman tag meu-app:1.0.0 quay.io/meu-usuario/meu-app:1.0.0
podman push quay.io/meu-usuario/meu-app:1.0.0
```

---

## 🤖 6. Automação de Publicação via GitHub Actions (CI/CD)

Crie um arquivo `.github/workflows/publish-container.yml` no seu repositório:

```yaml
name: Build and Publish Container Image

on:
  push:
    tags:
      - 'v*.*.*'

jobs:
  build-and-push:
    runs-on: ubuntu-latest
    permissions:
      contents: read
      packages: write

    steps:
      - name: Checkout Código
        uses: actions/checkout@v4

      - name: Setup QEMU (Multi-arquitetura)
        uses: docker/setup-qemu-action@v3

      - name: Setup Docker Buildx
        uses: docker/setup-buildx-action@v3

      - name: Login no GitHub Container Registry (GHCR)
        uses: docker/login-action@v3
        with:
          registry: ghcr.io
          username: ${{ github.actor }}
          password: ${{ secrets.GITHUB_TOKEN }}

      - name: Extrair Metadados (Tags e Labels)
        id: meta
        uses: docker/metadata-action@v5
        with:
          images: ghcr.io/${{ github.repository }}

      - name: Build e Push Multi-Arch
        uses: docker/build-push-action@v5
        with:
          context: .
          platforms: linux/amd64,linux/arm64
          push: true
          tags: ${{ steps.meta.outputs.tags }}
          labels: ${{ steps.meta.outputs.labels }}
          cache-from: type=gha
          cache-to: type=gha,mode=max
```

