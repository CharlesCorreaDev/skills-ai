---
name: website-for-skill
description: End-to-end orchestration pipeline that crawls live websites, API documentation, and technical portals and compiles them into structured, token-efficient AI skills (SKILL.md, chapters/_INDEX.md, cheatsheet, glossary, patterns) with preserved internal links. Use when converting live websites or docs portals into structured Agent Skills.
---

# Website for Skill 🌐➡️🧠
> *by Charles Corrêa — Ecossistema Skills AI* • **Suíte Multiagente de Compilação Web para Skills (0.5.0-beta)**

---

## 🏛️ Topologia dos 6 Subagentes Especializados

Para erradicar ruído web, links quebrados e desorganização de capítulos, a suíte atua de forma orquestrada:

```mermaid
flowchart TD
    User([Usuário / Desenvolvedor]) --> Showrunner[1. Orquestrador de Crawling & Compilação]
    Showrunner --> CrawlerEngineer[2. Engenheiro de Rastreamento HTTP/Playwright/Firecrawl]
    CrawlerEngineer --> ContentSanitizer[3. Sanitizador de Ruído HTML & Parser DOM]
    ContentSanitizer --> LinkRewriter[4. Especialista em Grafo & Links Internos .md]
    LinkRewriter --> SkillSynthesizer[5. Compilador de Skill SKILL.md/Cheatsheet/Glossary]
    SkillSynthesizer --> QualityAuditor[6. Auditor de Integridade & Token Efficiency]
    QualityAuditor --> OutputFinal([Skill Estruturada, Enxuta e Pronta para Uso])
```

---

## ⚡ Regras Canônicas & Portões Obrigatórios (Fast Gates)

1. **Eficiência Máxima de Contexto:** O SKILL.md gerado deve atuar apenas como índice mestre sob demanda (< 200 linhas).
2. **Remoção Estrita de Ruído:** Banners, menus e footers de portais devem ser purgados antes da compilação em Markdown.
3. **Preservação de Links Internos:** Links para outras páginas da documentação devem apontar para os arquivos .md locais gerados.
4. **Portão de Auditoria de Capítulos:** Capítulos individuais mantidos entre 15KB e 40KB para carregamento otimizado.

---

## 🔗 Protocolo de Skills Companheiras (SDD, Handoff, TDD & Rigor)
```bash
# Stack Supremo de Economia de Tokens & Otimizacao
npx skills@latest add headroomlabs-ai/headroom
npx skills@latest add rtk-ai/rtk
npx skills@latest add JuliusBrussee/caveman
npx skills@latest add dietrichgebert/ponytail

# Suite de Engenharia Rigorosa, SDD, TDD, Handoff & GodMode
npx skills@latest add noobygains/godmode
npx skills@latest add addyosmani/agent-skills --skill=spec-driven-development
npx skills@latest add mattpocock/skills --skill=grill-me
npx skills@latest add mattpocock/skills --skill=handoff
npx skills@latest add mattpocock/skills --skill=tdd
npx skills@latest add mattpocock/skills --skill=code-review
npx skills@latest add awesome-skills/code-review-skill
npx skills@latest add multica-ai/andrej-karpathy-skills
npx skills@latest add cloudflare/security-audit-skill
npx skills@latest add NVIDIA/auto-ontology
`

---

## 📚 Índice Modular de Referências (Carregamento Sob Demanda)

- [Metodologias SDD, Handoff, Grill-Me & TDD](references/sdd-handoff-grillme-tdd.md): Especificação rigorosa, alinhamento, TDD e handoff.
- [Arquitetura dos 6 Subagentes](references/arquitetura-subagentes-website-for-skill.md): Perfis e responsabilidades de cada especialista.
- [Scripts de Compilação](Scripts/): Automação de crawling e compilação estruturada.
- [Changelog de Versões](CHANGELOG.md): Histórico de melhorias da suíte.
- [SEO & Otimização de Busca](references/seo-otimizacao-busca.md): Core Web Vitals, on-page/off-page, E-E-A-T, schema.org, ferramentas.
- [Marketing, Crescimento & Aquisição](references/marketing-crescimento-aquisicao.md): Growth framework, canais de aquisição, retenção/expansão, branding, growth loops.
- [Qualidade, Testes, Documentação & Versionamento](references/qualidade-testes-documentacao-versionamento.md): Pirâmide de testes, docs as code, ADR, SemVer, Conventional Commits, quality gates.
- [Financeiro & Gestão Financeira](references/financeiro-gestao-financeira.md): Contabilidade, controladoria, tesouraria, fiscal, FP&A, automação financeira.

## 🌐 Integração com Web Navigator Pro

- Para compilar skills a partir de portais SPAs complexos ou portais autenticados que exigem interação prévia de UI/cookies reais, acione [`web-navigator-pro`](../web-navigator-pro/SKILL.md) na camada de aquisição antes de executar o pipeline de indexação, capítulos e síntese desta skill.

## ⚙️ Limite de Recursos (Máx. 35% CPU & RAM)

- **Abrangência Global:** Válido para **toda e qualquer tarefa, neste ou em qualquer outro projeto**.
- **Detecção Dinâmica Obrigatória (Nunca Fixe Hardware):** Antes de rodar subagentes, builds, scripts paralelos ou lotes CLI, consulte a CPU lógica e a RAM total da máquina atual (`nproc` + `free -m` no Linux; `sysctl -n hw.ncpu hw.memsize` no macOS; `Win32_Processor.NumberOfLogicalProcessors` + `Win32_OperatingSystem.TotalVisibleMemorySize` no Windows) e calcule `max_workers = max(1, floor(logical_cpus * 0.35))` e `max_ram_mb = floor(total_ram_mb * 0.35)`.
- **Execução Segura:** Proibido abrir 1 janela/processo por item em paralelo; processe em 1 processo sequencial ou em lotes `<= max_workers`, limitando runtimes/builds ao teto de 35% (`-j<max_workers>`, `GOMAXPROCS=<max_workers>`, `NODE_OPTIONS=--max-old-space-size=<max_ram_mb>`).
- **Zero Janelas Novas & Instalação em 1 Processo Sequencial (Windows / Linux / macOS):** execute tudo **headless/inline na sessão atual**. Windows: proibido `Start-Process` sem `-NoNewWindow`/`-WindowStyle Hidden`, `cmd /c start`, `wt`/`wt.exe` e `subprocess` sem `CREATE_NO_WINDOW` (+ `STARTUPINFO`/`SW_HIDE`). Linux: proibido `gnome-terminal`, `konsole`, `xfce4-terminal`, `xterm`, `x-terminal-emulator`, `kitty`, `alacritty` e loops disparando processos com `&`. macOS: proibido `open -a Terminal`/`iTerm` e `osascript` abrindo janelas. Instalações em lote (`npx skills`, `npm`, `pip`, `git clone`) = **1 único comando/clone/script sequencial**, nunca 1 janela/processo por skill ou diretório-alvo; injete `NODE_OPTIONS=--max-old-space-size=<max_ram_mb>` e `GOMAXPROCS=<max_workers>` no `env` dos subprocessos.
