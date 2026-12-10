# Changelog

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


