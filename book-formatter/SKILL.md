---
name: book-formatter
description: Book formatting and RPG book diagramming suite for AI agents. Installs any required document-reading toolchain (PDF with or without OCR, TXT, DOCX, DOC, CSV/TSV, XLSX/XLS, HTML, EPUB, images OCR) and orchestrates book diagramming delivering a TXT with the texts, a Markdown and a duly diagrammed PDF preserving the original layout. Orquestra 10 subagentes cobrindo Direção Editorial, Specs, PRs, SSD & Handoff SemVer, Ingestão PDF Oxide, Tipografia e Fontes, Regras RPG, Tradução em Lotes de 5 Páginas, Revisão Semântica, Diagramação Fiel, Auditoria de Páginas e Documentação Bilíngue. Use when formatting books, e-books (EPUB/PDF/DOCX), or long manuscripts.
---

# Book Formatter / Diagramador de Livros 📕➡️📄
> *by Charles Corrêa* • **Suíte Federada de 10 Subagentes de Diagramação Editorial (0.9.0-beta)**

---

## 🏛️ Topologia dos 10 Subagentes Especializados

Para erradicar omissões e garantir fidelidade tipográfica e visual idêntica ao original:

```mermaid
flowchart TD
    User([Usuário / Autor / GM]) --> Showrunner[1. Showrunner & Diretor Editorial]
    Showrunner --> SpecHandoff[2. Specs, PRs, SSD, Escopo & Handoff]
    SpecHandoff --> Extractor[3. Ingestão PDF Oxide/OCR]
    Extractor --> Typographer[4. Tipografia, Fontes & Margens]
    Extractor --> RpgAnalyst[5. Regras & Glossário RPG]
    Typographer & RpgAnalyst --> BatchTranslator[6. Tradutor em Lotes de 5 Páginas]
    BatchTranslator --> SemanticReviewer[7. Revisor Semântico & Fórmulas]
    SemanticReviewer --> Diagrammer[8. Diagramador PDF/MD/EPUB]
    Diagrammer --> QualityAuditor[9. Auditor Geral de Fidelidade Visual]
    QualityAuditor --> TechnicalWriter[10. Documentador Bilíngue EN/PT-BR]
    TechnicalWriter --> SpecHandoff
    SpecHandoff --> OutputFinal([Pacote Entregue: TXT, MD e PDF Fiel])
```

---

## ⚡ Regras Canônicas & Portões Obrigatórios (Fast Gates)

1. **PDF Oxide & PyMuPDF em 1º Lugar:** Para qualquer extração/leitura de PDF, use `pdf_oxide` (Rust/Python) ou `PyMuPDF (fitz)` com extração estruturada de blocos e spans.
2. **Desduplicação de Camada Drop-Shadow (Anti-Ghosting):** Detectar e expurgar camadas duplicadas de fontes com sombra que duplicam letras e palavras (`““EEnnffrreennttee...”`) usando chave vetorial `(palavra, round(x0, 1), round(y0, 1))`.
3. **Expurgo de Glifos Espúrios C1/ANSI (`IND` e `BS`):** Filtrar imediatamente bytes `\x80-\x9F`, `0x83`, `0x84` (`„`), `0x90`, BOM `\ufeff` e `\ufffd` que degradam leitores Markdown modernos com caixas de controle pretas `IND`.
4. **Cura de Kerning em Fontes Manuscritas (RockSalt/Handwritten):** Corrigir rupturas léxicas intra-palavra causadas por fontes artísticas (`' R ed'` ➔ `'Red'`, `sempr e` ➔ `sempre`, `livr o` ➔ `livro`, `mestr a/o` ➔ `mestra/o`, `personag em` ➔ `personagem`, `enr ascadas` ➔ `enrascadas`) e renderizar notas de personagens como blockquotes (`> 📝 **Nota:** ...`).
5. **Reconstrução Tabular GFM (Anti-Achatamento Vertical):** Tabelas de armas, blindagens, perícias e custos jamais podem ser colapsadas em linhas verticais ou falsos títulos (`### 8`, `### 2/1`). Devem ser reconstruídas em Markdown tabular canônico (`| Item | Dano | PA | ... |`).
6. **Mapeamento Bilateral de Habilidades (Ancestralidades/Poderes):** Linhas com valor numérico à esquerda e corpo à direita devem ser unificadas em tabelas de duas colunas (`| Valor | Habilidade |`).
7. **Tradução em Lotes de 5 Páginas:** Nunca processe ou traduza o livro inteiro de uma só vez; opere em micro-lotes para evitar amnésia e perda de termos técnicos.
8. **Glossário & Consistência:** Mantenha glossário bilíngue estrito (ver `glossarys/`) para mecânicas e termos de RPG.
9. **Preservação Visual de Página:** Manter contagem de páginas, marcadores `<!-- PÁGINA X -->`, separação bicolunar limpa e remoção de artefatos de margens verticais (`SAVAGE WORLDS` na borda externa).
10. **SemVer 2.0.0 & Padrão Bilíngue:** Releases e documentações estritamente em EN e PT-BR sob autoria de **Charles Corrêa**.
11. **Portão de Auditoria Visual:** O Auditor compara página a página antes da homologação final.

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
- [Arquitetura dos 10 Subagentes](references/arquitetura-subagentes-book-formatter.md): Perfis e fluxo de trabalho de cada agente.
- [Guia Completo de Diagramação (Português)](references/book-formatter-guide-ptbr.md): As 8 fases obrigatórias de diagramação, protocolos Karpathy e regras de tradução.
- [Complete Diagramming Guide (English)](references/book-formatter-guide-en.md): Full extraction matrix, SOTA AI engines, format matrix and quality checklists.
- [Guia do Motor PDF Oxide](pdf-oxide-guide.md): Instalação e uso de pdf-oxide para alta velocidade em Rust/Python/Node.
- [Cheatsheet Rápido](cheatsheet.md): Comandos e atalhos rápidos de conversão.
- [Design Systems](design-systems/): Paletas, fontes, ornamentos e tipografia para WoD, Fantasia e Sci-Fi.
- [Neurodiversidade](neurodiversity/): Diretrizes para acessibilidade visual, dislexia e contraste confortável.
- [Glossários de RPG](glossarys/): Dicionários de termos técnicos para World of Darkness e sistemas D20.
- [SEO & Otimização de Busca](references/seo-otimizacao-busca.md): Core Web Vitals, on-page/off-page, E-E-A-T, schema.org, ferramentas.
- [Marketing, Crescimento & Aquisição](references/marketing-crescimento-aquisicao.md): Growth framework, canais de aquisição, retenção/expansão, branding, growth loops.
- [Design & Branding — Sistema Visual](references/design-branding-sistema-visual.md): Design system, tokens, acessibilidade (WCAG 2.2 AA), UI patterns, handoff, responsivo.
- [Qualidade, Testes, Documentação & Versionamento](references/qualidade-testes-documentacao-versionamento.md): Pirâmide de testes, docs as code, ADR, SemVer, Conventional Commits, quality gates.
- [Financeiro & Gestão Financeira](references/financeiro-gestao-financeira.md): Contabilidade, controladoria, tesouraria, fiscal, FP&A, automação financeira.

## ⚙️ Limite de Recursos (Máx. 35% CPU & RAM)

- **Abrangência Global:** Válido para **toda e qualquer tarefa, neste ou em qualquer outro projeto**.
- **Detecção Dinâmica Obrigatória (Nunca Fixe Hardware):** Antes de rodar subagentes, builds, scripts paralelos ou lotes CLI, consulte a CPU lógica e a RAM total da máquina atual (`nproc` + `free -m` no Linux; `sysctl -n hw.ncpu hw.memsize` no macOS; `Win32_Processor.NumberOfLogicalProcessors` + `Win32_OperatingSystem.TotalVisibleMemorySize` no Windows) e calcule `max_workers = max(1, floor(logical_cpus * 0.35))` e `max_ram_mb = floor(total_ram_mb * 0.35)`.
- **Execução Segura:** Proibido abrir 1 janela/processo por item em paralelo; processe em 1 processo sequencial ou em lotes `<= max_workers`, limitando runtimes/builds ao teto de 35% (`-j<max_workers>`, `GOMAXPROCS=<max_workers>`, `NODE_OPTIONS=--max-old-space-size=<max_ram_mb>`).
- **Zero Janelas Novas & Instalação em 1 Processo Sequencial (Windows / Linux / macOS):** execute tudo **headless/inline na sessão atual**. Windows: proibido `Start-Process` sem `-NoNewWindow`/`-WindowStyle Hidden`, `cmd /c start`, `wt`/`wt.exe` e `subprocess` sem `CREATE_NO_WINDOW` (+ `STARTUPINFO`/`SW_HIDE`). Linux: proibido `gnome-terminal`, `konsole`, `xfce4-terminal`, `xterm`, `x-terminal-emulator`, `kitty`, `alacritty` e loops disparando processos com `&`. macOS: proibido `open -a Terminal`/`iTerm` e `osascript` abrindo janelas. Instalações em lote (`npx skills`, `npm`, `pip`, `git clone`) = **1 único comando/clone/script sequencial**, nunca 1 janela/processo por skill ou diretório-alvo; injete `NODE_OPTIONS=--max-old-space-size=<max_ram_mb>` e `GOMAXPROCS=<max_workers>` no `env` dos subprocessos.
