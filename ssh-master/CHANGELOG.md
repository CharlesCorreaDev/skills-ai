# Changelog

## [0.1.1-beta] - 2026-12-10

### Fixed
- Regra **Zero Janelas Novas & Execução Sequencial** (Windows/Linux/macOS) e `headless-shim` (`CREATE_NO_WINDOW`) em scripts Python (#8, #9).

All notable changes to `ssh-master` will be documented in this file.

## [0.1.0-beta] - 2026-12-10
### Added
- Skill `ssh-master` (beta) cobrindo OpenSSH (`ssh`, `sshd`, `ssh-keygen`, `ssh-agent`, `ssh-add`, `ssh-keyscan`, `scp`, `sftp`), hardening, túneis (`-L/-R/-D`, `ProxyJump`) e troubleshooting.
- Guias específicos para Oracle Cloud (OCI), Hostinger, Cloudflare Tunnel/Zero Trust (`cloudflared` + Coolify), AWS EC2/Transfer, GCP, Azure, Alibaba Cloud, DigitalOcean, Hetzner, OVHcloud, Linode, Vultr, Contabo, Scaleway, Magalu Cloud, IBM Cloud e Dedicados (IPMI/iDRAC/iLO).
- Servidor MCP TypeScript (`mcp-server/`) com Code Mode (`ssh_search_tools`, `ssh_describe_tool`, `ssh_execute`) e Gate Pattern estrito (bloqueio de leitura de chaves privadas e trava `confirm: true`).
- Helper CLI `scripts/ssh-helper.mjs` para consulta de provedores e geração de blocos `~/.ssh/config`.
