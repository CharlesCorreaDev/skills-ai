# 🔗 Integração Bidirecional no Ecossistema de Skills

> **Autor:** Charles Corrêa · **Versão:** `0.1.0-beta`

A `web-navigator-pro` atua como **camada de aquisição, navegação autenticada e captura resiliente** conectada bidirecionalmente às 7 skills abaixo:

| Skill Integrada | Papel no Fluxo Combinado | Direção de Handoff |
| :--- | :--- | :--- |
| [`website-for-markdown`](../../website-for-markdown/SKILL.md) | Quando um portal exige SPA complexo, sessão real ou fallback multi-camada antes de gerar `.md`, `web-navigator-pro` captura os HTMLs/Markdowns brutos e entrega ao normalizador. | Bidirecional |
| [`website-for-skill`](../../website-for-skill/SKILL.md) | Permite compilar documentação técnica de portais autenticados ou JS-pesados em uma nova skill (`SKILL.md` + `chapters/`) usando a cascata como coletor de entrada. | Bidirecional |
| [`docs-for-markdown`](../../docs-for-markdown/SKILL.md) | Após navegar e baixar PDFs, DOCX, XLSX ou relatórios em portais web (preenchendo filtros de busca), encaminha os binários baixados ao conversor universal para Markdown. | `web-navigator-pro` → `docs-for-markdown` |
| [`docs-for-skill`](../../docs-for-skill/SKILL.md) | Converte manuais/anexos obtidos via navegação web (Gate 1–4) em uma skill modular estruturada e indexada. | `web-navigator-pro` → `docs-for-skill` |
| [`humanizer-plus`](../../humanizer-plus/SKILL.md) | Higieniza textos e documentações extraídas de páginas web (removendo caracteres zero-width, lixo sintético e normalizando redação) antes de publicação ou envio em formulários. | Bidirecional |
| [`mcp-builder`](../../mcp-builder/SKILL.md) | Quando uma sequência de navegação repetitiva precisa virar ferramenta reutilizável, empacota os fluxos validados (`Playwright` / HTTP / `cascade_runner`) em um servidor MCP próprio seguro. | `web-navigator-pro` → `mcp-builder` |
| [`code-mode-builder`](../../code-mode-builder/SKILL.md) | Compacta catálogos extensos de ferramentas MCP de browser (dezenas de tools do `@playwright/mcp` ou `chrome-devtools-mcp`) nas primitivas `search` + `execute` (CodeAct), reduzindo tokens de contexto em até 90%. | `web-navigator-pro` ↔ `code-mode-builder` |

---

## Pipelines Recomendados

1. **Coleta Autenticada → Documentação / Skill:**
   `web-navigator-pro` (Camada 2/3 com confirmação de usuário) → `website-for-markdown` / `docs-for-markdown` → `humanizer-plus` → `website-for-skill` / `docs-for-skill`.
2. **Automação Recorrente → MCP Enxuto:**
   `web-navigator-pro` (fluxo validado em UI) → `mcp-builder` (servidor MCP tipado + SAST) → `code-mode-builder` (interface programática `execute` em sandbox).
