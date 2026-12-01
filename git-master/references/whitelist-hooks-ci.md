# Whitelist, hooks e CI (Camila)

## Camadas
1. **Agente** — `templates/AGENTS.md` (copie; `CLAUDE.md` pode apenas apontar `@AGENTS.md`).
2. **Local** — `.githooks/pre-commit` → `scripts/check_whitelist.py --staged`; ativar com `git config core.hooksPath .githooks`. Contornável com `--no-verify`, por isso exige a camada 3.
3. **CI** — `templates/ci/github-whitelist.yml` (GitHub Actions): `check_whitelist.py --base origin/$BASE --branch $HEAD_REF` + exigência de `handoff.md` atualizado quando `tasks.md` mudou com tarefas `[ ]`/`[~]`. Marque o check como obrigatório em *Settings → Branches/Rulesets*.
   - GitLab CI: job com `python scripts/check_whitelist.py --base origin/$CI_MERGE_REQUEST_TARGET_BRANCH_NAME --branch $CI_MERGE_REQUEST_SOURCE_BRANCH_NAME`.
   - Gitea/Forgejo/Codeberg Actions: sintaxe compatível com GitHub Actions.
   - Bitbucket Pipelines: `pull-requests: '**'` com o mesmo comando Python.

## Instalação
`python <skill>/scripts/install.py [--force]` copia hook, AGENTS.md, workflow e scripts, e ajusta `core.hooksPath`.

## Escape legítimo
Ampliar a Whitelist no próprio `plan.md` (commit `spec(...)`) — rastreável. `ALLOW_OUTSIDE_WHITELIST=1` só pontual e justificado ao usuário.

## Exigir handoff? / Require handoff?
Só no CI, só quando há tarefas abertas. Não no pre-commit padrão (ruído). Opcional local: variável `REQUIRE_HANDOFF_ON_TASKS=1`.

## Modelos de CI por forge / CI templates per forge (	emplates/ci/)
| Forge | Modelo | Destino |
|---|---|---|
| GitHub | github-whitelist.yml, github-semver-tag.yml | .github/workflows/ |
| GitLab | gitlab-ci.yml | .gitlab-ci.yml |
| Bitbucket | itbucket-pipelines.yml | itbucket-pipelines.yml |
| Gitea | gitea-forgejo-codeberg-actions.yml | .gitea/workflows/ |
| Forgejo / Codeberg | gitea-forgejo-codeberg-actions.yml | .forgejo/workflows/ |
| Codeberg (Woodpecker) | woodpecker.yaml | .woodpecker/ |

Instalar: `python <skill>/scripts/install.py --ci gitlab`. **Status beta:** modelos escritos conforme a documentação de cada plataforma, ainda não executados em runners reais; ajuste rótulos de runner e imagens. Os jobs exigem que o repositório contenha `scripts/` (o `install.py` copia).

## Release por tag SemVer / Tag-driven release
Modelos: `github-release.yml`, `gitlab-release.yml`, `gitea-forgejo-codeberg-release.yml`, `bitbucket-release.yml`. Fluxo: tag `vX.Y.Z` → valida SemVer → extrai a seção `## [X.Y.Z]` do `CHANGELOG.md` (`scripts/publish_release.py`) → cria o release (pré-release automático no GitHub se houver `-`).
- GitLab: o `install.py` grava `.gitlab-ci.release.yml`; inclua-o com `include: - local: .gitlab-ci.release.yml` e declare o stage `deploy`.
- Bitbucket: grava `bitbucket-pipelines.release.yml`; mescle o bloco `tags` em `bitbucket-pipelines.yml` (sem API de releases).
- Gitea/Forgejo/Codeberg: defina o secret `<FORGE>_TOKEN` (escopo de escrita em releases); ajuste `FORGE` e as variáveis do modelo.
- O release só é criado ao empurrar a tag; criar/enviar tag exige autorização do usuário.
