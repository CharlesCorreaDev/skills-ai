# Kiri Forge (`kfg` v0.1.3) — Motor de Build Sem Daemon em Rust 🔨⚡

> **Site Oficial:** [runkiri.com/forge](https://runkiri.com/forge/) · **Repositório:** [github.com/libracoder/kiri-forge](https://github.com/libracoder/kiri-forge)  
> **GitHub Action Oficial:** [libracoder/kiri-forge-action](https://github.com/libracoder/kiri-forge-action) · **Licença:** Apache-2.0  
> **Lançamento Integrado:** Kiri **v0.3.0** + Kiri Forge **v0.1.3** (30 de novembro de 2026)

---

## 🧭 1. Kiri vs. Kiri Forge — Peças Complementares (Não Concorrentes)

A diferença entre **Kiri** e **Kiri Forge (`kfg`)** é exatamente a mesma que existe entre **Docker (Engine/Desktop)** e **Docker Buildx/BuildKit**:

| Papel | Ecossistema Docker | Ecossistema Kiri | Responsabilidade |
| :--- | :--- | :--- | :--- |
| **Runtime & Plataforma Completa** | Docker Engine / Docker Desktop | **Kiri (`kiri`, v0.3.0)** | Executa contêineres, gerencia redes, volumes, Compose, Kubernetes (`k3s`), micro-VMs Linux, DNS `.kiri.localhost` e links `Kiri Share`. |
| **Motor de Build (Compilador de Imagens)** | Docker Buildx / BuildKit | **Kiri Forge (`kfg`, v0.1.3)** | Pega um `Dockerfile` + contexto e transforma em imagem OCI/Docker, com foco em velocidade extrema, zero daemon e cache granular por arquivo. |

> 💡 **Comportamento no Kiri v0.3.0+:**
> - `kiri build` usa o **Kiri Forge** por padrão (e adiciona `kfg` ao seu `PATH`), fazendo *fallback* automático para o BuildKit caso alguma diretiva customizada ainda não seja suportada.
> - `docker build` continua usando **BuildKit** por padrão (para máxima compatibilidade com flags/frontends antigos).
> - Para alternar manualmente no Kiri: `kiri builder use buildkit` (ou *Settings → Builds*). Para atualizar apenas o Forge dentro do Kiri: `kiri builder update`.

---

## ⚡ 2. Arquitetura Técnica & Diferenciais Frente ao BuildKit

Escrito do zero em **Rust** (sem código herdado de daemon), o Forge se destaca do BuildKit/Buildx tradicional por cinco pilares:

1. **Zero Daemon (Sem Serviço em Background):**
   - Ao contrário do `buildkitd` (que roda como servidor persistente ou builder container pesado), o `kfg` em modo CLI é um **binário único**: inicia, planeja o grafo de build, gera a imagem OCI e encerra imediatamente sem overhead de inicialização.
2. **Cache Granular por Conteúdo de Arquivo + *Layer Splicing*:**
   - Cada passo é cacheado exatamente pelo que lê: a instrução em si, o passo pai e o checksum do conteúdo real dos arquivos consumidos.
   - **Layer Splicing:** O Forge lembra a última leitura da pasta de build em disco e **recorta/emenda (*splices*)** os arquivos inalterados da camada `COPY` anterior quando apenas um arquivo muda — evitando reempacotar o diretório inteiro.
   - Instruções puramente de metadados (`ENV`, `ARG`, `LABEL`, `EXPOSE`, `USER`, `CMD`) **não invalidam o cache** de etapas posteriores que não leiam essas chaves.
3. **Parser Isolado e Selado:**
   - O parsing do `Dockerfile` ocorre em um processo filho **selado** (sem acesso à rede, sem acesso arbitrário ao disco fora do escopo e com orçamentos fixos), mitigando riscos de receitas maliciosas.
4. **Execução Paralela de Estágios (Multi-Stage):**
   - Estágios independentes de um multi-stage build (ex.: `web` e `api` antes do estágio final `FROM scratch`) rodam **lado a lado em paralelo**.
5. **Regras Compatíveis com BuildKit:**
   - Gera imagens OCI/Docker com configuração, histórico e camadas equivalentes às produzidas pelo `docker buildx build`.

---

## 📊 3. Benchmarks Oficiais (Forge v0.1.3 vs. BuildKit)

Medidos em Dockerfiles de **10 projetos open-source** com imagens base já presentes localmente (*warm base images*):

| Cenário de Build | Ganho do Kiri Forge vs. BuildKit | Observação Importante |
| :--- | :--- | :--- |
| **Primeiro build** (base em cache) | **Até 23× mais rápido** | Sem overhead de daemon/worker container |
| **Rebuild após editar 1 arquivo** | **Até 19× mais rápido** | Graças ao cache granular + *layer splicing* |
| **Rebuild sem alterações (no-op)** | **Até 39× mais rápido** | Verificação instantânea em grafo |
| **Máquina limpa (cold download)** | **Até 1,8× mais rápido** | Pull paralelo + ausência de bootstrap de builder |

> ⚠️ **Regra Honesta de Expectativa:** O Kiri Forge elimina overhead de daemon, paraleliza estágios e reaproveita camadas com precisão cirúrgica, mas **não acelera a execução interna de comandos `RUN` não cacheados** (uma compilação C++/Rust ou `npm install` fora de cache leva aproximadamente o mesmo tempo que no BuildKit).

---

## 🚀 4. Instalação & Os 3 Modos de Uso (`kfg`)

### Instalação Standalone (Sem Precisar de Kiri ou Docker)

| Plataforma | Comando / Requisito |
| :--- | :--- |
| **Linux & macOS (Script Oficial SHA-256)** | `curl -fsSL https://runkiri.com/forge/install.sh \| bash` *(instala em `~/.local/bin`, sem `sudo`)* |
| **macOS & Linux (Homebrew Tap)** | `brew install libracoder/kiri/kiri-forge` |
| **Windows (via WSL 2)** | Executar o script Linux dentro de um terminal **WSL 2**: `curl -fsSL https://runkiri.com/forge/install.sh \| bash` |
| **Dentro do Kiri v0.3.0+** | Já vem embutido (`kfg` instalado automaticamente no `PATH` e usado por `kiri build`) |

> **Comportamento por SO no `RUN`:** No **Linux**, o `kfg` é 100% independente (executa `RUN` no próprio namespace sandbox do kernel, sem Docker nem daemon). No **macOS**, Dockerfiles sem `RUN` rodam direto no macOS; Dockerfiles com `RUN` delegam o passo para qualquer engine Linux ativa (Kiri, Docker Desktop, OrbStack, Colima ou Rancher Desktop). No **Windows**, roda nativamente dentro do **WSL 2**.

### Modo 1 — CLI Standalone (`kfg build`)
```bash
# Verificar versão e atualizar instalação standalone:
kfg version
kfg update

# Build simples no store local / engine ativa:
kfg build -t myapp:latest .

# Exportar diretamente para tar OCI/Docker ou pasta local:
kfg build -t myapp:latest -o type=tar,dest=myapp.tar .
kfg build -t myapp:latest -o type=oci,dest=myapp-oci.tar .
kfg build -t myapp:latest -o type=local,dest=./rootfs-out .

# Build e push direto para registry (GHCR / Docker Hub) com cache remoto:
kfg build -t ghcr.io/org/app:1.0.0 --push \
  --cache-from type=registry,ref=ghcr.io/org/app:cache \
  --cache-to type=registry,ref=ghcr.io/org/app:cache .
```

### Modo 2 — Worker Persistente (`kfg worker`) para Kiri
O Kiri utiliza um worker persistente via Unix socket + `SCM_RIGHTS`, permitindo que `kiri` e `kiri-forge` tenham ciclos de release e atualização independentes:
```bash
kfg worker --socket /run/kiri/forge.sock --state /var/lib/kiri/build
```

### Modo 3 — Biblioteca Rust Embarcável (`kiri_forge`)
Disponível para integrar parser, planner isolado, walker de `.dockerignore`, engine `COPY`/`ADD` e *layer splicer* via três traits (execução de step, armazenamento de camadas e pull de imagens):
```toml
# Cargo.toml (Linux e macOS via chamadas Unix)
kiri-forge = { git = "https://github.com/libracoder/kiri-forge", tag = "v0.1.3" }
```

### Integração Pronta no GitHub Actions
```yaml
- uses: libracoder/kiri-forge-action@v1
  with:
    tags: ghcr.io/${{ github.repository }}:${{ github.sha }}
    push: true
    cache-registry: ghcr.io/${{ github.repository }}:cache
```

---

## ⚠️ 5. Limitações Atuais vs. BuildKit & Roadmap

### Quando Preferir Docker Buildx / BuildKit Hoje
- Uso de frontends customizados não-Dockerfile (`# syntax=...`).
- Orquestração declarativa via arquivos **`docker buildx bake`**.
- Drivers remotos ou Kubernetes builder (`docker buildx create --driver kubernetes`).
- Backends de cache além de `local`, `registry` e `inline` (ex.: `type=gha`, `type=s3`).

### Roadmap Oficial do Kiri Forge
1. **Hoje (`v0.1.3`):** Dockerfiles completos (directives, heredocs, `.dockerignore`, `COPY`/`ADD`, multi-stage paralelo) → **Imagens OCI / Docker**.
2. **Próximo:** Componentes **WebAssembly (Wasm)** e artefatos OCI a partir do mesmo motor.
3. **Futuro:** **Kirifiles** unificando builds de todo o ecossistema Kiri.
