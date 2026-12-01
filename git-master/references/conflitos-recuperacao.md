# Conflitos, rerere, rebase -i, cherry-pick e recuperação (Beatriz & Marina)
EN: conflicts, rerere, interactive rebase, cherry-pick, recovery. Docs: https://git-scm.com/docs/git-rebase · /git-rerere · /git-reflog

## 1. Conflitos / Conflicts
| | merge | rebase |
|---|---|---|
| Pausa | uma vez | a cada commit conflitante |
| Após `git add` | `git commit` | `git rebase --continue` |
| Cancelar | `git merge --abort` | `git rebase --abort` |
| Histórico | commit de merge | hashes reescritos (linear) |

Passos: `git status` (Unmerged) → editar removendo `<<<<<<<`, `=======`, `>>>>>>>` → `git add <arq>` → continuar. Nunca use `git commit` no meio de rebase.

## 2. rerere
`git config --global rerere.enabled true` (+ `rerere.autoupdate true` opcional). Cache local em `.git/rr-cache/` (não vai ao remoto). Úteis: `git rerere status|diff|forget <arq>|gc`. Sempre revise com `git diff`.

## 3. rebase -i
Só em commits **não publicados em branch compartilhado**. `git rebase -i HEAD~4` ou `-i main`. Ações: `reword`, `squash` (une, combina mensagens), `fixup` (une, descarta mensagem), `drop`, reordenar linhas. Após publicar em branch próprio: `git push --force-with-lease`.

## 4. cherry-pick
`git cherry-pick <h>` · vários: `<h1> <h2>` · intervalo: `A^..B` · flags `-n`, `-e`, `-x` · conflito: resolver → `git add` → `--continue` / `--abort`. Use para hotfix/backport; evite para features que serão mescladas depois.

## 5. Recuperação em camadas (Marina)
1. `git rebase --abort` se ainda em andamento.
2. `git reflog -n 20 --date=short` → hash anterior → `git show <h> --stat`.
3. Restaurar: `git switch -c resgate <h>` (**seguro**) ou `git reset --hard <h>` (**destrutivo; antes `git stash push -u`**).
4. Commit perdido em squash/drop: `git log -g --grep="trecho"`; extrair só ele: `git diff <h>^ <h> | git apply --index` ou `git cherry-pick <h>`.
5. Fora do reflog: `git fsck --unreachable --no-reflogs --dangling` → `git show <h>`.
6. Outros clones/remotos: `git fetch --all --tags` e `git log --all --grep=...`.
7. Sem objeto: histórico local do editor (VS Code *Local History*), backups/snapshots; compare com `diff -u` antes de copiar.

## 6. Transferência sem remoto / Offline transfer
- Commits: `git format-patch -1 <h> -o /tmp/p` → `git am p/*.patch`. Falha: `git am --abort`; `git apply --3way --whitespace=fix`; `git apply --reject` (revisar `.rej` antes de apagar).
- Vários commits: `git bundle create t.bundle <rev>..HEAD` → `git fetch t.bundle HEAD:refs/heads/resgate`.
- Não commitado: `git add -N .` + `git diff HEAD > x.patch` → `git apply --index x.patch`; desfazer `-N`: `git reset -- <arq>`. Binários/untracked: `git ls-files --others --exclude-standard -z | tar --null -czf u.tgz -T -`.
- Remova o `.patch` específico depois; nunca `rm -rf /tmp/*`.
