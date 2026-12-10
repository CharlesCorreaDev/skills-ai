# Changelog

## [1.0.1] - 2026-12-10

### Fixed
- Regra **Zero Janelas Novas & Execução Sequencial** (Windows/Linux/macOS) e `headless-shim` (`CREATE_NO_WINDOW`) em scripts Python (#8, #9).

All notable changes to `bitwarden-manager` will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-12-10
### Added
- Skill `bitwarden-manager` com cobertura híbrida para Bitwarden Password Manager (`bw`, `bw serve`), Public API e Secrets Manager (`bws`, `@bitwarden/sdk-napi`, Python SDK, GitHub Actions, GitLab CI/CD).
- Servidor MCP próprio em TypeScript (`mcp-server/`) com primitivas Code Mode (`bw_search_tools`, `bw_describe_tool`, `bw_execute`) e ferramentas tipadas (`vault_*`, `sm_*`, `bw_status`, `vault_generate_password`).
- Gate Pattern de segurança: redação de senhas/TOTP/notas por padrão, confirmação explícita em escrita/exclusão (`confirm: true`), `BITWARDEN_READ_ONLY=true`, `execFile` sem shell injection e sanitização de controle ANSI/C1.
- Scripts de diagnóstico e gerador criptográfico (`scripts/bw-helper.mjs`, `check_env.ps1`, `check_env.sh`).
- Documentação modular em `references/` e templates de configuração MCP Multi-IDE.
