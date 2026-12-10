# Changelog

## [1.0.1] - 2026-12-10

### Fixed
- Regra **Zero Janelas Novas & Execução Sequencial** (Windows/Linux/macOS) e `headless-shim` (`CREATE_NO_WINDOW`) em scripts Python (#8, #9).

All notable changes to `rcs-manager` will be documented in this file.

## [1.0.0] - 2026-12-10
### Added
- Skill `rcs-manager` com base técnica de protocolo RCS (GSMA UP / Google Jibe), aparelhos compatíveis (Android e iOS 18+), operadoras BR (Vivo, TIM, Claro), custos (Non-Conversational vs Conversational 24h), servidor RBM API v1 vs BSPs e arquitetura de Painel Administrativo.
- Exemplos funcionais completos em 9 linguagens: PHP, Python, Go, Rust, Node.js, JS, cURL, C# e Delphi.
- Servidor MCP TypeScript (`mcp-server/`) com Code Mode (`rcs_search_tools`, `rcs_describe_tool`, `rcs_execute`), Gate Pattern e testes unitários.
- Helper CLI `scripts/rcs-helper.mjs` para normalização E.164 e estimativa de custos de campanhas.
