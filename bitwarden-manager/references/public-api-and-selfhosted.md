# Public API (Organization API) & Self-Hosted On-Premises

> Baseado em `https://bitwarden.com/help/public-api/` e `https://bitwarden.com/help/install-on-premise-linux/`.

## 1. Public API (Organization API)
Use **exclusivamente** para administração organizacional (membros, grupos, coleções, políticas e logs de auditoria). Ela **não** lê nem descriptografa itens do cofre.

### Autenticação OAuth 2.0 (`client_credentials`)
- **Token URL:**
  - US: `https://identity.bitwarden.com/connect/token`
  - EU: `https://identity.bitwarden.eu/connect/token`
  - Self-Hosted: `https://seu-dominio/identity/connect/token`
- **Requisição (`POST`, `application/x-www-form-urlencoded`):**
  - `grant_type=client_credentials`
  - `scope=api.organization`
  - `client_id=organization.<CLIENT_ID>`
  - `client_secret=<CLIENT_SECRET>`

### Base URL & Recursos (`/public/`)
- **Base URL:** `https://api.bitwarden.com` (US) | `https://api.bitwarden.eu` (EU) | `https://seu-dominio/api`
- **Header:** `Authorization: Bearer <ACCESS_TOKEN>`
- **Endpoints principais:**
  - `/public/members` — listar, convidar, atualizar tipo/grupos, remover membros
  - `/public/groups` — gerenciar grupos e associações
  - `/public/collections` — listar, atualizar ou excluir coleções compartilhadas
  - `/public/policies/{type}` — ler e atualizar políticas organizacionais
  - `/public/events` — consultar logs de auditoria com filtros de data e ator
  - `/public/organization` — configurações e SCIM

## 2. Self-Hosted On-Premises (Linux + Docker)
1. Configure DNS e libere portas **80** e **443** (HTTPS consistente obrigatório).
2. Obtenha `Installation ID` e `Installation Key` em `https://bitwarden.com/host`.
3. Execute o instalador oficial Linux (cria `./bwdata/` com Docker Compose + banco).
4. Ajuste `./bwdata/env/global.override.env` (especialmente SMTP para convites e 2FA).
5. Para apontar `bw`, `bws`, SDKs ou o MCP para o servidor self-hosted:
   - `bw config server https://seu-dominio`
   - `BW_API_URL=https://seu-dominio/api` e `BW_IDENTITY_URL=https://seu-dominio/identity`
   - `bws --server-url https://seu-dominio` (ou variáveis de ambiente equivalentes).
