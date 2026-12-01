# 🎤 Protocolo Pré-Tarefa `grill-me` ([`aihero.dev/skills-grill-me`](https://www.aihero.dev/skills-grill-me))

> **Autor:** Charles Corrêa · **Versão:** `0.1.0-beta`

Antes de iniciar qualquer navegação, preenchimento de formulário ou raspagem de dados em um alvo novo, conduza esta entrevista curta e estruturada para eliminar ambiguidades e evitar ações destrutivas ou desperdício de tokens.

## Árvore de Decisão em 5 Perguntas

Responda ou confirme cada ramo com o usuário em uma única mensagem objetiva:

1. **Alvo & Escopo (`URL` / Rotas):**
   - Qual a URL exata (ou padrão de rotas) e até quantas páginas/profundidade podem ser percorridas?
   - É ambiente local (`localhost`), intranet ou site público?
2. **Intenção (`read` vs `extract` vs `interact`):**
   - O objetivo é apenas **ler conteúdo** (`Markdown`/resumo), **extrair dados estruturados** (`JSON`/`CSV`) ou **agir na UI** (login, filtros, preenchimento de formulário)?
3. **Sessão & Autenticação:**
   - Exige conta logada ou cookies reais? Se sim, prefere reutilizar uma janela já aberta (`chrome-devtools-mcp :9222` / `BrowserMCP`) ou salvar `storageState` local via `playwright-cli`?
4. **Limites de Mutação & Checkpoint Human-in-the-Loop:**
   - Se for preencher formulários, posso **preencher para revisão** e pausar pedindo confirmação antes do botão final (`Enviar`, `Pagar`, `Excluir`)?
   - Ciente de que diante de **CAPTCHA / Turnstile / 2FA** a automação **pausa em checkpoint visível (`BLOCKED_HUMAN_REQUIRED`)** sem tentar bypass, retomando assim que você concluir na UI?
5. **Formato de Saída & Handoff no Ecossistema:**
   - Deseja entrega direta ou encadeamento com [`website-for-markdown`](../../website-for-markdown/SKILL.md), [`website-for-skill`](../../website-for-skill/SKILL.md), [`docs-for-markdown`](../../docs-for-markdown/SKILL.md), [`humanizer-plus`](../../humanizer-plus/SKILL.md) ou [`mcp-builder`](../../mcp-builder/SKILL.md)?

## Quando Dispensar Perguntas Redundantes

Se o usuário já especificou explicitamente URL, intenção somente leitura (`read`) e formato na solicitação original, resuma as premissas em 3 linhas e siga diretamente para `check_engines.py` e Camada 1. Para **qualquer mutação, login ou coleta multi-página**, confirme os itens 3 e 4 antes de executar.
