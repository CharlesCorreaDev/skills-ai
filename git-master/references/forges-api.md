# APIs e MCPs dos forges (Gabriel)

Docs oficiais:
- GitHub REST: https://docs.github.com/en/rest
- GitLab REST v4: https://docs.gitlab.com/ee/api/rest/
- Bitbucket Cloud 2.0: https://developer.atlassian.com/cloud/bitbucket/rest/intro/
- Gitea: https://docs.gitea.com/api/ (Swagger em `<instância>/api/swagger`)
- Forgejo: https://forgejo.org/docs/latest/user/api-usage/ (`/api/swagger`)
- Codeberg (Forgejo): https://docs.codeberg.org/advanced/api/

| | GitHub | GitLab | Bitbucket | Gitea / Forgejo / Codeberg |
|---|---|---|---|---|
| Base | `api.github.com` | `<host>/api/v4` | `api.bitbucket.org/2.0` | `<host>/api/v1` |
| Auth | `Authorization: Bearer` (PAT/fine-grained) | `PRIVATE-TOKEN` | Bearer (access token) ou Basic `user:app-password` | `Authorization: token <t>` |
| Repo | `/repos/{o}/{r}` | `/projects/{o%2Fr}` | `/repositories/{o}/{r}` | `/repos/{o}/{r}` |
| PR/MR | `/pulls` | `/merge_requests` | `/pullrequests` | `/pulls` |
| Release | `/releases` | `/releases` | (sem; usar tags) | `/releases` |
| Variável de token | `GITHUB_TOKEN` | `GITLAB_TOKEN` (+`GITLAB_URL`) | `BITBUCKET_TOKEN` (+`BITBUCKET_USERNAME`) | `CODEBERG_TOKEN`; `GITEA_TOKEN`+`GITEA_URL`; `FORGEJO_TOKEN`+`FORGEJO_URL` |

Vocabulário: PR (GitHub, Bitbucket, Gitea, Forgejo, Codeberg) = MR (GitLab).

## Servidores MCP (`scripts/mcp/`)
`forge_github.py`, `forge_gitlab.py`, `forge_bitbucket.py`, `forge_codeberg.py`, `forge_gitea.py`, `forge_forgejo.py` sobre `forge_core.py` (stdlib, stdio JSON-RPC, MCP `2024-11-05`).

Ferramentas por servidor (prefixo = provedor, ex. `github_`): `get_repo`, `list_branches`, `list_pull_requests`, `list_issues`, `get_file`, `list_tags`, `create_pull_request`*, `create_release`*.
\* Escrita: exige `confirm=true`; `create_release` valida tag SemVer 2.0.0.

Segurança: HTTPS obrigatório (exceto localhost); tokens só por ambiente, mascarados em erros; saída truncada a 20 000 caracteres; leitura por padrão. Use tokens com o menor escopo (leitura) até precisar escrever. Config: `templates/mcp-config.json` (substitua `<SKILL>` pelo caminho instalado).

Limitações (beta): sem paginação, sem merge/close, sem webhooks. Para essas ações, consulte a doc oficial e peça confirmação.

## Rate limits e boas práticas
Respeitar `X-RateLimit-*` (GitHub) e `Retry-After`; preferir `get_file`/`list_*` pontuais a varreduras; nunca logar tokens.
