# SDD (Spec-Driven Development / "SSD") no Git (Eduardo)

## Estrutura
```
specs/<id>-<slug>/ spec.md  plan.md  tasks.md  handoff.md
```
Gerar: `python scripts/new_spec.py <slug> [feat|fix|refactor] [--commit]` (calcula próximo ID, cria branch `<tipo>/<id>-<slug>`, valida árvore limpa, snapshot inicial no handoff).

## Papéis dos arquivos
- **spec.md** — Guardrails, objetivo, escopo (incluído/fora), contratos, critérios de aceite binários `CA-XX`, status `Draft|Approved|In Progress|Done`.
- **plan.md** — `## 1. Whitelist de Arquivos` (caminhos entre crases; seções Criar/Modificar/Somente leitura), ferramentas/MCP autorizados, riscos. O parser lê só caminhos com `/` dentro dessa seção.
- **tasks.md** — tarefas atômicas `T-XX` com *Verificação*; estados `[ ]`/`[~]`/`[x]`.
- **handoff.md** — ver `handoff.md`.

## Variantes por tipo
`fix`: causa raiz + teste de regressão. `refactor`: invariante comportamental + baseline de testes. `feat`: contrato + erros.

## Convenções
| Item | Padrão | Exemplo |
|---|---|---|
| Branch | `<tipo>/<id>-<slug>` | `feat/014-sincronizacao-firebird` |
| Commit spec | `spec(<id>): ação` | `spec(014): define contratos` |
| Commit código | `<tipo>(<id>): ação [T-XX]` | `feat(014): cria extrator [T-01]` |
| PR/MR | `[SPEC-<id>] <Tipo>: título` | `[SPEC-014] Feat: Sincronização incremental` |
`git log --grep="(014)" --oneline` lista a linha do tempo da entrega.

## Fluxo
1. `new_spec.py` → preencher spec/plan → Status `Approved` → commit `spec(...)`.
2. Executar tasks uma a uma; atualizar spec/plan se o contrato mudar (mesmo branch).
3. `check_whitelist.py` → PR → CI verde → `checklist-encerramento.md`.

Referências: https://github.com/addyosmani/agent-skills/blob/main/skills/spec-driven-development/SKILL.md · https://learn.microsoft.com/pt-br/training/modules/spec-driven-development-github-spec-kit-greenfield-intro/
