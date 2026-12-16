# Catálogo de Skills, Pacote Obrigatório & Ecossistema Estudado / Mandatory Bundle & Studied Skills Catalog

## 1. Skills Autorais (`CharlesCorreaDev/skills-ai` — 34 Skills)
Instaladas e sincronizadas globalmente via `python scripts/dexter_sync.py install-repo --yes` (que agora encadeia automaticamente o pacote obrigatório de skills companheiras e referências em **1 único processo sequencial headless**):
- **Construtores & Qualidade:** `dexter-architect`, `skill-builder-plus`, `mcp-builder`, `code-mode-builder`, `humanizer-plus`, `not-today-adhd`, `second-brain-plus`, `git-master`.
- **Infra, Cloud & Segurança:** `docker-master`, `kubernetes-master`, `cloud-webops-architect`, `cloudflare-expert`, `ssh-master`, `bitwarden-manager`.
- **Desenvolvimento & Dados:** `php-dev-expert`, `python-dev-expert`, `sql-expert`, `apache-superset-expert`, `bootstrap-ux-ui-plus`, `reverse-engineering-pro`.
- **Pagamentos, Mensageria, Conteúdo & Web:** `pagamentos-br-pro`, `sms-legal`, `rcs-manager`, `web-navigator-pro`, `website-for-markdown`, `website-for-skill`, `docs-for-markdown`, `docs-for-skill`, `video-to-md`, `image-to-prompt`, `book-formatter`, `escritor-pro`, `master-of-foundryvtt`, `master-of-gravewright`.

---

## 2. Pacote Obrigatório de Skills Companheiras & Referências (`install-repo --yes` / `install-companions --yes`)

Ao instalar o **`dexter-architect`**, os **35 pacotes Agent Skills** + **6 repositórios/ferramentas de referência** abaixo são parte obrigatória do arsenal:

### 2.1 Economia de Tokens, SDD, TDD, Code Review & SecOps (15)
1. `headroomlabs-ai/headroom` — Compressão inteligente de contexto.
2. `rtk-ai/rtk` — Redução de ruído de saída CLI/terminal.
3. `JuliusBrussee/caveman` — Respostas ultraconcisas de baixa latência/tokens.
4. `dietrichgebert/ponytail` — Controle de escopo e ledger de atalhos técnicos.
5. `noobygains/godmode` — Execução rigorosa ponta a ponta.
6. `addyosmani/agent-skills --skill=spec-driven-development` — Desenvolvimento orientado a especificações (SDD).
7. `mattpocock/skills --skill=grill-me` — Entrevista cirúrgica para alinhar decisões antes de codar.
8. `mattpocock/skills --skill=handoff` — Passagem de contexto estruturada entre sessões/agentes.
9. `mattpocock/skills --skill=tdd` — Ciclo Red-Green-Refactor estrito.
10. `aihero-dev/skills-code-review` — Revisão estruturada de diffs e PRs.
11. `multica-ai/andrej-karpathy-skills` — Princípios de simplicidade e zero overbuilding.
12. `cloudflare/security-audit-skill` — Auditoria adversarial de segurança em 6 fases.
13. `NVIDIA/auto-ontology` — Governança semântica e bloqueio anti-alucinação.
14. [`obra/superpowers`](https://github.com/obra/superpowers) — Framework completo de skills agênticas e metodologia de engenharia.
15. `pbakaus/impeccable` — Acabamento estético e revisão rigorosa de interface.

### 2.2 Descoberta, Criação de Skills, Workflow, QA Web & Terminal (7)
16. [`vercel-labs/skills --skill=find-skills`](https://github.com/vercel-labs/skills/blob/main/skills/find-skills/SKILL.md) — Descoberta dinâmica de skills no ecossistema `npx skills`.
17. [`anthropics/skills --skill=skill-creator`](https://github.com/anthropics/skills/tree/main/skills/skill-creator) — Guia oficial Anthropic para autoria de Agent Skills *(path lowercase `skills/skill-creator` validado)*.
18. [`anthropics/claude-plugins-official --skill=skill-creator`](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/skill-creator/skills/skill-creator/SKILL.md) — Variante oficial do diretório `claude-plugins-official`.
19. [`jahonn/dev-workflow-skill`](https://github.com/jahonn/dev-workflow-skill) — Fluxo estruturado em 6 fases (*Think → Plan → Build → Review → Test → Ship*) com subagentes por papel.
20. [`AutumnsGrove/ClaudeSkills --skill=webapp-testing`](https://github.com/AutumnsGrove/ClaudeSkills/blob/master/webapp-testing/SKILL.md) — Testes automatizados e verificação visual/funcional de aplicações web.
21. [`TerminalSkills/skills`](https://github.com/TerminalSkills/skills) — Biblioteca aberta de `SKILL.md` utilitárias de linha de comando para múltiplos agentes.
22. [`Power-Agent/PowerSkills`](https://github.com/Power-Agent/PowerSkills) — Skills especializadas em simulação, análise técnica e otimização de sistemas.

### 2.3 UX/UI, Anti-Slop, Direção Criativa, Canva & Web Artifacts (8)
23. [`nutlope/hallmark`](https://github.com/nutlope/hallmark) — Design skill anti-AI-slop para interfaces autênticas no Claude Code, Cursor, Codex e Antigravity.
24. [`mankidev/antialgorithm`](https://github.com/mankidev/antialgorithm) — Desvia o modelo da primeira escolha média/genérica em naming, ideias, logos, pôsteres e UI.
25. [`anthropics/skills --skill=frontend-design`](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md) — Direção estética intencional, tipografia e layouts frontend distintos.
26. [`canva-sdks/canva-skills`](https://github.com/canva-sdks/canva-skills/) — Skills oficiais Canva para fluxos criativos com o Canva Connector.
27. [`ComposioHQ/awesome-claude-skills --skill=canvas-design`](https://github.com/ComposioHQ/awesome-claude-skills/blob/master/canvas-design/SKILL.md) — Composição visual e design em canvas.
28. [`openai/plugins --skill=canva-design-feedback`](https://github.com/openai/plugins/blob/main/plugins/canva/skills/canva-design-feedback/SKILL.md) — Crítica visual estruturada e feedback acionável de peças no Canva.
29. [`nexu-io/open-design --skill=web-artifacts-builder`](https://github.com/nexu-io/open-design/blob/main/skills/web-artifacts-builder/SKILL.md) — Construção de artefatos web interativos, protótipos, dashboards e apresentações (`open-design`).
30. [`davila7/claude-code-templates --skill=web-artifacts-builder`](https://github.com/davila7/claude-code-templates/blob/main/cli-tool/components/skills/development/web-artifacts-builder/SKILL.md) — Template de componentes e artefatos web interativos (`claude-code-templates`).

### 2.4 Estratégia de Conteúdo, Obsidian & Bots Discord / Telegram (5)
31. [`coreyhaines31/marketingskills --skill=content-strategy`](https://github.com/coreyhaines31/marketingskills/blob/main/skills/content-strategy/SKILL.md) — Estratégia editorial, posicionamento, SEO e engenharia de crescimento.
32. [`obsidianmd/obsidian-skills --skill=obsidian-markdown`](https://github.com/obsidianmd/obsidian-skills/tree/main/plugins/obsidian/skills/obsidian-markdown) — Domínio oficial de Obsidian Flavored Markdown, Bases e JSON Canvas.
33. [`AceDataCloud/Skills --skill=discordbot`](https://github.com/AceDataCloud/Skills/blob/main/skills/discordbot/SKILL.md) — Construção, automação e operação de bots e integrações para Discord.
34. [`awrshift/skill-telegram`](https://github.com/awrshift/skill-telegram) — Leitura de mensagens, parsing de canais e notas de voz no Telegram via User API (Telethon).
35. [`serejaris/telegram-skills`](https://github.com/serejaris/telegram-skills) — Telegram Bot API 10.5+: rich messages, enquetes, widgets, Mini Apps e Telegram Stars.

### 2.5 Ferramentas, MCPs, SDKs & Catálogos de Referência Obrigatórios (6)
36. [`Panniantong/agent-reach`](https://github.com/Panniantong/agent-reach) (`agent-reach`) — CLI única sem custo de API para busca/leitura na web, GitHub, YouTube, Reddit e X/Twitter.
37. [`MCP-Builder-ai/mcpbuilder-ai`](https://github.com/MCP-Builder-ai/mcpbuilder-ai) (`mcpbuilder-ai`) — SDK para assistentes alimentados por MCP (streaming, consentimento de tools e autenticação MCP).
38. [`upstash/context7`](https://github.com/upstash/context7) (`context7-docs`) — Documentação viva e atualizada por versão de bibliotecas e SDKs.
39. [`vinta/awesome-python`](https://github.com/vinta/awesome-python) (`awesome-python-ref`) — Índice curado definitivo de pacotes e ferramentas Python por problema.
40. [`ohmyzsh/ohmyzsh`](https://github.com/ohmyzsh/ohmyzsh) (`ohmyzsh-plugins-ref`) — Framework Zsh e catálogo de 300+ plugins de produtividade de terminal.
41. [`public-apis/public-apis`](https://github.com/public-apis/public-apis) (`public-apis-catalog`) — Diretório colaborativo de APIs públicas e gratuitas para integrações rápidas.

---

## 3. Catálogo Sob Demanda por Domínio (Incluindo Automação & n8n)

| Domínio / Domain | Skills & Repositórios / Skills & Repositories | Subagente Dexter |
|---|---|---|
| **Automação & Workflows n8n** | **[`n8n-io/skills`](https://github.com/n8n-io/skills/tree/main/skills)** (`npx skills@latest add n8n-io/skills` — skills oficiais do n8n para criação, revisão, expressões, nós HTTP/Webhook e agentes n8n) | `01-arquiteto-sdd.md` / `05-infra-iac-cloud.md` |
| **Orquestração & Specs** | `obra/superpowers`, `jahonn/dev-workflow-skill`, `vercel-labs/skills` (`find-skills`), `anthropics/skills` (`skill-creator`), `MCP-Builder-ai/mcpbuilder-ai`, `bmad-code-org/BMAD-METHOD`, `addyosmani/agent-skills`, `grill-me`, `handoff`, `OthmanAdi/planning-with-files`, `rohitg00/pro-workflow`, `wshobson/agents`, `VoltAgent/awesome-agent-skills` | `01-arquiteto-sdd.md` |
| **Tokens & Memória** | `headroom`, `rtk`, `caveman`, `ponytail`, `obsidianmd/obsidian-skills` (`obsidian-markdown`), `thedotmack/claude-mem`, `NevaMind-AI/memU`, `BayramAnnakov/claude-reflect` | `07-memoria-e-higiene.md` |
| **Grafo, Docs Vivas & APIs** | `upstash/context7`, `Panniantong/agent-reach`, `public-apis/public-apis`, `vinta/awesome-python`, `Graphify-Labs/graphify`, `Egonex-AI/Understand-Anything`, `tt-a1i/archify` | `01` / `06` |
| **Segurança & AppSec** | `cloudflare/security-audit-skill`, `openai/codex-security`, `OWASP/wstg`, `OWASP/mastg`, `promptfoo`, `ComplianceAsCode/content`, `usestrix/strix`, `KeygraphHQ/shannon` | `02-secops-auditor.md` |
| **UX/UI, Anti-Slop, Canva, Artifacts & Design System** | `pbakaus/impeccable`, `nutlope/hallmark`, `mankidev/antialgorithm`, `anthropics/skills` (`frontend-design`), `canva-sdks/canva-skills`, `canvas-design`, `canva-design-feedback`, `nexu-io/open-design` (`web-artifacts-builder`), `davila7/claude-code-templates` (`web-artifacts-builder`), `nextlevelbuilder/ui-ux-pro-max-skill`, `leonxlnx/taste-skill`, `design-branding-sistema-visual.md` (ref) | `03-ux-ui-design.md` |
| **TDD, QA Web, Terminal & Engenharia** | `tdd`, `AutumnsGrove/ClaudeSkills` (`webapp-testing`), `TerminalSkills/skills`, `ohmyzsh/ohmyzsh`, `Power-Agent/PowerSkills`, `aihero-dev/skills-code-review`, `andrej-karpathy-skills`, `godmode`, `NVIDIA/auto-ontology` | `04-engenharia-tdd-review.md` |
| **Cloud, IaC, Bots & DevOps** | `AceDataCloud/Skills` (`discordbot`), `awrshift/skill-telegram`, `serejaris/telegram-skills`, `antonbabenko/terraform-skill`, `aws-samples/well-architected-iac-analyzer`, `itsmostafa/aws-agent-skills` | `05-infra-iac-cloud.md` |
| **Produto, Conteúdo, SEO & Dados** | `coreyhaines31/marketingskills` (`content-strategy`), `deanpeters/Product-Manager-Skills`, `phuryn/product-engineering`, `seo-audit-skill`, `K-Dense-AI/scientific-agent-skills`, `mvanhorn/last30days-skill`, `seo-otimizacao-busca.md` (ref), `marketing-crescimento-aquisicao.md` (ref), `friendly-url-seo.md` (ref), `financeiro-gestao-financeira.md` (ref) | `06-pesquisa-produto-growth.md` |

---

## 4. Comandos de Instalação Sequencial Headless (35% CPU & RAM)
```bash
# Instala todas as 34 skills autorais + 35 skills companheiras + 6 referências obrigatórias em 1 processo sequencial
python scripts/dexter_sync.py install-repo --yes

# Inspecionar ou reinstalar apenas o pacote obrigatório de companheiras e referências
python scripts/dexter_sync.py install-companions --dry-run
python scripts/dexter_sync.py install-companions --yes
```
