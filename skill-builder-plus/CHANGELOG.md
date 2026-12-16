# Changelog

## [1.8.0-beta] - 2026-12-16

### Added
- **Integração obrigatória com `agent-reach`** (`Panniantong/agent-reach`) no Pesquisador (Fase 2): pesquisa na internet sem taxas de API (Web, GitHub, YouTube, Reddit, X/Twitter, Bilibili) quando não há conhecimento sobre a tarefa.
- Novo artefato `knowledge/web-research.md` salvo no workspace com resultados da pesquisa na internet.
- Atualização em `references/pesquisa-e-fontes.md`: `agent-reach` agora é **fonte obrigatória** para pesquisa na internet (multi-plataforma sem taxas de API).
- Atualização em `agents/02-pesquisador.md`: uso obrigatório de `agent-reach` para pesquisar como a tarefa funciona quando não há conhecimento.
- Atualização no `SKILL.md`: `agent-reach` adicionado à lista de skills combinadas; regra de ouro 3 atualizada.

## [1.7.0-beta] - 2026-12-16

### Added
- **Integração obrigatória com `find-skills`** (`vercel-labs/skills`) no Pesquisador (Fase 2): busca automática de skills existentes por palavra-chave/categoria antes de pesquisar na web.
- Novo artefato `knowledge/skills-relacionadas.md` salvo no workspace com skills encontradas (nome, repo, descrição, gatilhos, qualidade).
- Atualização em `references/pesquisa-e-fontes.md`: `find-skills` agora é a **primeira fonte obrigatória** no pipeline de pesquisa.
- Atualização em `agents/02-pesquisador.md`: passo obrigatório de busca de skills relacionadas antes de web search.
- Atualização no `SKILL.md`: `find-skills` adicionado à lista de skills combinadas; regra de ouro 3 atualizada.

## [1.6.1-beta] - 2026-12-10

### Fixed
- Regra **Zero Janelas Novas & Execução Sequencial** (Windows/Linux/macOS) e `headless-shim` (`CREATE_NO_WINDOW`) em scripts Python (#8, #9).

## [1.6.0-beta] - 2026-12-09
### Added
- Guia [`references/publicacao-opensource-skills-sh.md`](references/publicacao-opensource-skills-sh.md) baseado no padrão oficial Vercel Agent Skills (`npx skills`, `skills.sh`, `skills-lock.json`, indexação automática e checklist open-source).

## [1.5.0-beta] - 2026-12-04
### Changed
- Fusão com `skill-builder`: incorporadas as referências avançadas (`references/`) e `scripts/build_skill.py` na `skill-builder-plus`; pasta `skill-builder` removida.

## [1.4.0-beta] - 2026-12-04
### Added
- `scripts/check_env.ps1` e `scripts/check_env.sh`: verificam dependências (Python, Node, PHP, Git, GH, Docker, Java, Go, Rust) e skills auxiliares, com suporte a `scripts/requirements.txt` nas skills geradas.

## [1.3.1-beta] - 2026-12-04
### Changed
- Issues automáticas bloqueiam texto sensível (--user-approved); backup de update na pasta temporária.
- Pasta de trabalho .skill-workspace, plano B sem Python; validador acusa TODO; backup fora da pasta de skills; pasta global correta no README gerado.

## [1.1.0-beta] - 2026-12-04
### Added
- Checagem semanal de versão e atualização com autorização (scripts/skill_maintenance.py).
- Abertura automática de issues de melhoria em CharlesCorreaDev/skills-ai.

## [1.0.0] - 2026-12-04
### Added
- Pipeline de 5 papéis (Entrevistador, Pesquisador, Arquiteto, Redator, Validador).
- `scaffold_skill.py` e `validate_skill.py`.
- Referências de anatomia, pesquisa/fontes e compatibilidade entre agentes.


