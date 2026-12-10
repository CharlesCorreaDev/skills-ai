# Changelog - Escritor Pro

## [1.5.2] - 2026-12-10

### Fixed
- Regra **Zero Janelas Novas & Execução Sequencial** (Windows/Linux/macOS) e `headless-shim` (`CREATE_NO_WINDOW`) em scripts Python (#8, #9).

Todas as alterações notáveis desta skill serão documentadas neste arquivo.

## [1.5.1] - 2026-12-09

### Adicionado / Corrigido
- Adicionada a skill companheira [`escrita-em-linguagem-simples-pt-br`](https://github.com/anatelgovbr/ai-skills/blob/main/.agents/skills/escrita-em-linguagem-simples-pt-br/SKILL.md) (`anatelgovbr/ai-skills`) às dependências oficiais em `SKILL.md`, `README.md`, `install.md` e `references/sdd-handoff-grillme-tdd.md`.
- Corrigida a delimitação do bloco de código da Seção 9 em `SKILL.md`.

---

## [1.5.0] - 2026-11-16

### Adicionado
- **Expansão da Topologia Editorial para 11 Subagentes Especializados**:
  - `Planejador Estratégico & Arquiteto de Arcos` (Subagente 2):
    - Criação do manual [`references/planejamento-e-arcos-narrativos.md`](references/planejamento-e-arcos-narrativos.md).
    - Mapeamento em 4 Quadrantes (0-25%, 25-50%, 50-75%, 75-100%) com ancoragem de Midpoint (50%) e Noite Escura da Alma (75%).
    - Matriz de arcos de personagem (Mentira, Verdade, Want, Need) e gestão de metas de palavras/capítulo em `mundo/planejamento-mestre.md`.
    - Comando `/planejar` ou `--modo plano`.
  - `Editor Crítico & Revisor de Desenvolvimento` (Subagente 8):
    - Criação do manual [`references/edicao-critica-e-desenvolvimento.md`](references/edicao-critica-e-desenvolvimento.md).
    - Diagnóstico das 6 patologias críticas (Barriga do Segundo Ato, Estupidez Induzida pelo Enredo, Exposição Descarada, Cabeças Flutuantes, etc.).
    - Relatório de Leitura Crítica (*Editorial Report*) com a matriz dos 3 verbos: **CORTAR, EXPANDIR ou REESTRUTURAR**.
    - Comando `/editar` ou `--modo edicao`.
- Atualização completa do fluxo e diagramas em [`SKILL.md`](SKILL.md), [`README.md`](README.md) e [`references/arquitetura-subagentes.md`](references/arquitetura-subagentes.md).

---

## [1.4.0] - 2026-11-16
- Inclusão do Sistema Dharma, ecossistema MoreEyesVerso (Edhen 3, SAGE, StoryFighter), Tio Nitro (2d6World/Solo), OpenD6 e sistemas de Afrofantasia.

## [1.3.0] - 2026-11-16
- Enciclopédia Arquitetural de mais de 50 Engines de RPG mundiais e nacionais.

## [1.2.0] - 2026-11-16
- Suporte léxico multilíngue (EN / ES) e módulo de falsos cognatos críticos.

## [1.1.0] - 2026-11-16
- Novo subagente Script Doctor, Thesaurus de Reações Corporais, Pacing e Idioletos.

## [1.0.0] - 2026-11-16
- Lançamento inicial da skill `escritor-pro`.
