# Changelog
## [0.1.1-beta] - 2026-12-10

### Fixed
- Regra **Zero Janelas Novas & Execução Sequencial** (Windows/Linux/macOS) e `headless-shim` (`CREATE_NO_WINDOW`) em scripts Python (#8, #9).

Formato [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/) · [SemVer 2.0.0](https://semver.org/lang/pt-BR/)

## [0.1.0-beta] - 2026-12-01
### Added
- Skill `git-master` com 13 agentes (Helena, Rafael, Beatriz, Lucas, Marina, Eduardo, Camila, Henrique, Isabela, Gabriel, Sofia, Thiago, Letícia).
- Governança SDD/SSD (`new_spec.py`, `check_whitelist.py`, `update_handoff.py`), SemVer 2.0.0 (`semver_bump.py`) e instalador (`install.py --ci`).
- 6 servidores MCP stdio (GitHub, GitLab, Bitbucket, Codeberg, Gitea, Forgejo) sobre `forge_core.py`, incluindo `create_issue`.
- Modelos de CI e release por tag SemVer para GitHub, GitLab, Bitbucket, Gitea, Forgejo e Codeberg (Actions e Woodpecker) + `publish_release.py`.
- Verificação semanal de novas versões (`update_check.py`) apontada para `CharlesCorreaDev/skills-ai` (`tag_prefix: git-master-v`) e relato automático de casos não tratados (`report_issue.py`) direcionado ao repositório do criador.
- Otimização autônoma de performance e higiene Git (`git_perf.py`: FSMonitor, `feature.manyFiles`, `untrackedCache`, `commitGraph`, auditoria `.gitattributes`/LFS/segredos e `cleanup`).
- Regras canônicas e automação de Pull Requests / Merge Requests (`pr_helper.py`, `templates/pull_request_template.md`, `references/regras-pull-request.md`).
- Auditoria de segurança, antivírus e suíte DevSecOps (`security_scan.py`, ClamAV, Semgrep, Gitleaks, GHAS e correção segura de SSL `schannel`).
- Guias completos de referência, cheatsheet rápido e guia didático neutro sobre funcionamento e operações do Git.
