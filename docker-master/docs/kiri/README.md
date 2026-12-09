# Documentação Completa do Kiri (Runkiri v0.3.0) ⚡

> **Site Oficial:** [runkiri.com](https://runkiri.com/) · **Docs:** [docs.runkiri.com](https://docs.runkiri.com/) · **Releases:** [runkiri.com/releases](https://runkiri.com/releases/)  
> **Repositórios:** [github.com/libracoder/kiri](https://github.com/libracoder/kiri) · [github.com/libracoder/kiri-forge](https://github.com/libracoder/kiri-forge)  
> **Motor de Build:** [Kiri Forge (`kfg` v0.1.3)](kiri-forge.md)

---

## 📖 1. Visão Geral & Arquitetura Real (v0.3.0)

O **Kiri** é um runtime moderno e ultraleve de contêineres escrito em **Rust** para **macOS, Windows (WSL 2) e Linux**, projetado como substituto direto (*drop-in replacement*) do Docker Desktop e do Docker Engine tradicional.

### 🌟 Como o Kiri Elimina Camadas Intermediárias
Enquanto Docker Desktop e OrbStack passam cada comando por **5 processos encadeados** (`docker CLI → dockerd → containerd → shim → runc → container`), o Kiri usa um **único daemon Rust** que fala direto com o kernel via `clone3`:
- **Rota Kiri:** `docker CLI → kiri daemon → clone3 → container` (0 processos shim por contêiner — enquanto o OrbStack manteve ~1,13 GB em shims com 143 contêineres ativos).
- **Drop-in Replacement Total:** Expõe a Docker Engine API diretamente (`docker`, `docker compose` v5.8.0 out of beta, `docker buildx`, Testcontainers, Dev Containers).
- **Métricas Oficiais (Apple Silicon, 2 CPUs / 8 GB):**
  - `docker run --rm alpine true` mediano: **22 ms** no Kiri (**8× mais rápido** que Docker Desktop a 178 ms, **7×** que Colima a 152 ms e **13×** que OrbStack a 279 ms).
  - Ciclo completo de contêiner via Docker API: **3,1 ms**.
  - Daemon em idle: **~15 MB**; VM no macOS hiberna após 1 min idle e acorda em **0,15 s** (boot frio em **112 ms**, round-trip *vsock* em **31 µs**) com devolução dinâmica de RAM ao host.

---

## 🚀 2. Instalação por Plataforma (`v0.3.0`, 30 Nov 2026)

| Plataforma | Arquitetura de Execução | Instaladores / Pacotes Oficiais ([runkiri.com/download](https://runkiri.com/download/)) |
| :--- | :--- | :--- |
| **macOS 14 Sonoma+** | Uma micro-VM Linux leve via Apple `Virtualization.framework` + `vsock` + Rosetta para imagens `amd64` | `brew install --cask libracoder/kiri/kiri` ou `.dmg` (`arm64` 56 MB / `x86_64` 67 MB). Migra imagens, volumes e contêineres de Docker Desktop/OrbStack em um passo pela interface. |
| **Windows 10 / 11** | App Win32 + WebView2 com o daemon rodando dentro do **WSL 2** e Docker API via Named Pipe *(em beta)* | Instaladores `.msi` (`x86_64` 73 MB / `arm64` 66 MB) com auto-updates assinados digitalmente. |
| **Linux (Sem VM)** | Daemon nativo como serviço `systemd` direto no kernel do host (com tray icon em 42 idiomas) | Pacotes completos (`.deb` / `.rpm` x64 e ARM) ou **`kiri-lite`** (*engine-only*, apenas **5,5–6,7 MB**). |

---

## 🔨 3. Ecossistema Kiri Completo (Além de Contêineres)

1. **Kiri Forge (`kfg` v0.1.3 — [Guia Completo](kiri-forge.md)):**
   - Motor de build próprio escrito em Rust para substituir BuildKit/Buildx. Embutido desde o **Kiri v0.3.0**: `kiri build` já usa Forge por padrão (até **23×** mais rápido no 1º build e **39×** em no-op rebuild), colocando `kfg` no `PATH`.
   - `docker build` permanece no BuildKit por padrão; alternável via `kiri builder use buildkit` ou *Settings → Builds*.
2. **Kiri Share (`runkiri.cloud`):**
   - `kiri share <container|porta>` cria um link HTTPS público com certificado TLS real (ex.: `https://web.runkiri.cloud`) sem abrir portas no roteador; permite reservar subdomínios (`myapp.runkiri.cloud`) e exibe página de aviso de segurança na primeira visita.
3. **Kubernetes Local em ~20s:** `kiri k8s start` sobe um cluster **k3s** integrado com Pods e Services visíveis na janela do Kiri.
4. **Linux Machines Completas:** `kiri machine create dev --distro ubuntu` cria máquinas Linux completas com seu usuário, `sudo` e pasta `/home` espelhada.
5. **Kiri Plugins, Kiri Registry & Scanner:** Suporte a plugins integrados com painel próprio, imagens assinadas/endurecidas e `kiri scan` de vulnerabilidades.
6. **Controle de Armazenamento & Diagnóstico (v0.3.0):** Mova o diretório de dados em *Settings → Storage*, recupere espaço com `kiri storage reclaim` e valide a instalação com `kiri doctor`.

---

## 🌐 4. Redes, Domínios Locais e HTTPS

- **Domínios `.kiri.localhost`:** Todo contêiner passa a responder automaticamente em **`http://<nome>.kiri.localhost`** (ex.: `http://web.kiri.localhost`), e serviços Compose em **`http://<servico>.<projeto>.kiri.localhost`**, sem editar `/etc/hosts`.
- **Domínios `.kiri.local` & HTTPS (macOS):** Habilitáveis na configuração com Autoridade Certificadora local do Kiri limitada exclusivamente a assinar domínios do Kiri.

---

## ⚠️ 5. Breaking Changes & Correções de Segurança (`Kiri 0.3.0`)

- **Compose — Redes Bridge Customizadas:** Nomes manuais via opção `com.docker.network.bridge.name` passaram a ser **recusados**; remova essa propriedade dos `docker-compose.yml` para que a rede seja criada.
- **Linux Firewall:** O Kiri injeta suas regras nas cadeias `DOCKER-USER`, `FORWARD` e `firewalld` e limpa automaticamente ao parar a engine.
- **Windows Update:** Atualizar o Kiri encerra contêineres em execução cuja política seja `restart: no` (reinicie-os após o update).
- **Endurecimento de Segurança (v0.3.0):** Recusa imagens cujas camadas divergem da configuração declarada; bloqueia acesso de contêineres ao disco de dados da VM via mounts/volumes; isola redes `--internal` via firewall e DNS do host; verifica assinatura digital em auto-updates do Windows.

---

## ⚖️ 6. Comparativo: Kiri vs. Docker Desktop vs. OrbStack vs. Colima

| Critério | Kiri (`v0.3.0`) ⚡ | Docker Desktop | OrbStack | Colima |
| :--- | :--- | :--- | :--- | :--- |
| **`docker run --rm alpine true` (mediano)** | **22 ms** | 178 ms (8× mais lento) | 279 ms (13× mais lento) | 152 ms (7× mais lento) |
| **Arquitetura de Processos** | **Daemon Rust único (`clone3`)** | 5 processos (`dockerd → containerd → shim → runc`) | 5 processos + shim por contêiner | Lima VM + Docker/Containerd |
| **Daemon / Shims em Idle** | **~15 MB / 0 shims** | Alto (~2,5–4,5 GB VM) | ~400–600 MB + shims | Médio |
| **Domínios & Túnel Público** | **`.kiri.localhost` + `kiri share` HTTPS** | Manual (Traefik/ngrok) | `.orb.local` | Manual |
| **Motor de Build Dedicado** | **Kiri Forge (`kfg`) + BuildKit fallback** | BuildKit / Buildx | BuildKit / Buildx | BuildKit / Buildx |
| **Plataformas** | **macOS 14+, Windows (WSL2), Linux (nativo/`kiri-lite`)** | Mac, Windows, Linux | Exclusivo macOS | macOS, Linux |

---

## 📚 Guias Complementares
- [Kiri Forge (`kfg` v0.1.3) — Build Engine sem Daemon & Benchmarks](kiri-forge.md)
- [Comandos Completos (`kiri`, `kfg`, `docker`) e Socket API](commands-and-api-integration.md)
