# 🪜 Arquitetura da Cascata de Fallback & Checkpoint Human-in-the-Loop

> **Autor:** Charles Corrêa · **Versão:** `0.1.0-beta`

## Fluxo Decisório Oficial

```mermaid
flowchart TD
    Start(["Solicitação Web"]) --> Grill["Gate 1: Entrevista grill-me"]
    Grill --> Audit["check_engines.py"]
    Audit --> L1["Camada 1: HTTP/Markdown, Jina, Firecrawl, Crawl4AI"]
    L1 --> Check1{"CAPTCHA / Turnstile / WAF / 2FA?"}
    Check1 -- "Sim" --> Stop["Checkpoint Gate 3: Pausa exit 42 + Handoff Visível"]
    Stop --> Resume{"Usuário concluiu na UI?"}
    Resume -- "Sim" --> L3["Retoma em Camada 3: MCP / Sessão Real"]
    Check1 -- "Não" --> Ok1{"Conteúdo >= 120 chars & sem interação?"}
    Ok1 -- "Sim" --> Done(["Entrega + Pós-processamento Skills"])
    Ok1 -- "Não (SPA/vazio/cliques)" --> L2["Camada 2: agent-browser (@e1), playwright-cli, dev-browser"]
    L2 --> Check2{"CAPTCHA / WAF / 2FA?"}
    Check2 -- "Sim" --> Stop
    Check2 -- "Não" --> Ok2{"Sucesso CLI?"}
    Ok2 -- "Sim" --> Done
    Ok2 -- "Não (ESCALATE_TO_MCP exit 2)" --> L3
    L3 --> Check3{"Precisa sandbox Docker / agente visual autônomo?"}
    Check3 -- "Sim" --> L4["Camada 4: Lightpanda, Steel, PinchTab, Browser-Use, Skyvern"]
    Check3 -- "Não" --> Done
    L4 --> Done
```

## Fallback Técnico vs. Barreira Humana (Regra de Ouro)

| Situação Observada | Natureza | Ação Permitida |
| :--- | :--- | :--- |
| HTML veio só com `<div id="root"></div>` (`< 120` chars de texto) | **Falha Técnica** (SPA JS) | Escalar: `http_markdown` → `firecrawl`/`agent-browser` → MCP |
| Host é `localhost` ou `127.0.0.1` | **Topologia Local** | Pular `r.jina.ai` automaticamente; usar leitura local / CLI |
| Binário CLI não está instalado | **Dependência Ausente** | Pular motor e seguir para o próximo da cascata |
| `HTTP 429/503` com `Retry-After` explícito e **sem** desafio anti-bot | **Rate Limit Legítimo** | Respeitar espera do `Retry-After` ou usar API oficial |
| `cf-turnstile`, `g-recaptcha`, `hcaptcha`, `datadome`, `verify you are human`, `403/429/503` com gate WAF, ou `2FA` | **Barreira Humana (Gate 3)** | **PARAR IMEDIATAMENTE** (`exit 42`, `BLOCKED_HUMAN_REQUIRED`), sem tentar outro motor de evasão; pausar para resolução manual em UI visível e retomar depois |

## Comparativo de Custo de Tokens

| Camada | Tokens Médios / Página | Caso Ideal |
| :--- | :--- | :--- |
| **Camada 1 (HTTP/Markdown)** | ~500 – 2.500 tokens | Artigos, docs, catálogos estáticos, JSONs públicos |
| **Camada 2 (CLI `@e1/@e2`)** | ~1.500 – 5.000 tokens | Formulários, filtros, fluxos multi-etapas com `storageState` |
| **Camada 3 (MCP / Sessão Real)** | ~5.000 – 15.000 tokens | Apps complexos autenticados, inspeção DevTools, Human-in-the-Loop |
| **Camada 4 (Docker / Autônomo)** | ~10.000+ tokens | Workflows visuais abertos (`Skyvern`/`Browser-Use`) ou isolamento `Steel` |
