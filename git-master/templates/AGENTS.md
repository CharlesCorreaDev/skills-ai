# AGENTS.md — Governança SDD (Spec-Driven Development) + SemVer 2.0.0

Nenhum código de produção sem spec ativa em `specs/<id>-<slug>/`.

## 1. Descoberta
1. `git branch --show-current` (padrão `<tipo>/<id>-<slug>`).
2. Leia, nesta ordem: `spec.md`, `plan.md` (Whitelist), `tasks.md`, `handoff.md`.
3. `Status: Draft` ou artefatos ausentes → **pare** e peça aprovação.
4. Se `handoff.md` registra `[~]`/próximo passo, retome dali, após comparar `git status --short` e `git diff --stat HEAD` com o bloco `GIT_SNAPSHOT`; divergência → pare e pergunte.

## 2. Guardrails
- Edite só a Whitelist de `plan.md` + `specs/<id>-<slug>/`.
- Sem refatoração paralela, dependências novas ou mudança de contrato não previstos.
- Ambiguidade → interrompa (Stop-on-Ambiguity).
- Proibido sem autorização: `git push`, `--force`, `reset --hard`, `--no-verify`, `clean -fd`. MCP/API: só leitura.

## 3. Execução (`tasks.md`)
Uma tarefa por vez: `[~]` → implementar mínimo → Verificação → `[x]` somente se passar.

## 4. Handoff
Atualize `handoff.md` (`python scripts/update_handoff.py`) a cada 2 tarefas, em bloqueio, pausa ou limite de contexto. Não remova os marcadores `GIT_SNAPSHOT`.

## 5. Encerramento
`python scripts/check_whitelist.py --base origin/main`; confira `CA-XX`; commits `spec(<id>): ...` / `<tipo>(<id>): ... [T-XX]`; versão via SemVer 2.0.0 (`scripts/semver_bump.py`).
