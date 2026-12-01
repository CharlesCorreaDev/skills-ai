# 🐳 Motores Ultra-Leves, Docker & Agentes Autônomos (Camada 4)

> **Autor:** Charles Corrêa · **Versão:** `0.1.0-beta`

A Camada 4 atende cenários em que é necessário **isolamento em contêiner**, **menor footprint de RAM** ou **execução autônoma orientada por visão/DOM** em fluxos longos (mantendo estritamente as regras de confirmação Gate 4 e checkpoint Gate 3).

## 1. Motores & Perfis Docker ([`docker-compose.browsers.yml`](../templates/docker-compose.browsers.yml))

| Motor | Perfil / Instalação | Ponto Forte |
| :--- | :--- | :--- |
| **Lightpanda** | Binário nativo headless (`lightpanda`) | Engine headless ultrarrápida em Zig/V8 com uso mínimo de memória |
| **Steel Browser** | `docker compose -f templates/docker-compose.browsers.yml --profile steel up -d` | Browser-as-a-Service em Docker isolado com endpoint CDP (`:9223`) |
| **PinchTab** | HTTP/CDP server leve em Go | Gerenciamento multi-aba com consumo mínimo de RAM e tokens |
| **Firecrawl Self-Hosted** | `--profile firecrawl up -d` | API local de crawling e conversão para Markdown/JSON na porta `3002` |
| **Browser-Use** | `pip install browser-use` (`--profile full`) | Agente Python que planeja cliques/formulários sobre Playwright |
| **Skyvern** | `--profile skyvern up -d` | Automação visual + LLM para portais sem API oficial |

## 2. Boas Práticas na Camada 4

- Faça binding apenas em `127.0.0.1` (como configurado no `docker-compose.browsers.yml`) para não expor portas de depuração na rede local.
- Em tarefas de preenchimento com **Browser-Use** ou **Skyvern**, habilite modo de **revisão antes do submit** (Gate 4) para ações financeiras, cadastros ou exclusões.
- Ao surgir verificação humana ou `2FA`, interrompa a autonomia e faça handoff para o usuário em sessão visível (Camada 3).
