# Catálogo de comandos Git / Git command catalog (Rafael)
Docs oficiais / Official docs: https://git-scm.com/docs · Livro Pro Git: https://git-scm.com/book/pt-br/v2 · Ref: https://git-scm.com/docs/git

| Comando / Command | PT-BR | Exemplo / Example |
|---|---|---|
| `git init` | Cria repositório vazio (`.git/`). / Creates an empty repo. | `git init` |
| `git clone <url>` | Baixa repo completo e configura `origin`. / Clones full repo. | `git clone https://github.com/u/p.git` |
| `git status` | Estado da árvore e do índice. / Working tree state. | `git status -s` |
| `git diff` | Diferenças (`--staged` índice×HEAD). / Diffs. | `git diff --staged` |
| `git log` | Histórico. / History. | `git log --oneline --graph --decorate -n 10` |
| `git add` | Copia alterações ao índice. / Stage. | `git add src/a.php` |
| `git rm` | Remove do disco e índice (`--cached` só índice). | `git rm --cached config/local.env` |
| `git mv` | Move/renomeia rastreando. / Move/rename. | `git mv a.php app/a.php` |
| `git commit` | Grava snapshot (`--amend` altera o último; evite se já publicado). | `git commit -m "feat(014): ... [T-02]"` |
| `git branch` | Lista/cria/remove branches. | `git branch -d hotfix/x` |
| `git switch` / `git restore` | Troca branch / descarta alterações. | `git switch -c feat/014-x` · `git restore --staged f` |
| `git merge` | Integra outro branch. | `git merge feat/014-x` |
| `git rebase` | Reaplica commits sobre outra base (`-i` interativo: pick/reword/squash/fixup/drop). | `git rebase -i main` |
| `git cherry-pick` | Copia commits (`-x` registra origem, `-n` sem commit). | `git cherry-pick -x 7b4e91c` |
| `git stash` | Guarda alterações temporárias (`-u` inclui untracked). | `git stash push -u -m "wip"` |
| `git revert` | Novo commit inverso; seguro em histórico público. | `git revert a1b2c3d` |
| `git reset` | Move o branch (`--soft/--mixed/--hard`). **--hard destrói trabalho.** | `git reset --soft HEAD~1` |
| `git remote` | Gerencia remotos. | `git remote add upstream <url>` |
| `git fetch` | Baixa sem integrar. | `git fetch origin --prune` |
| `git pull` | fetch + merge/rebase. | `git pull --rebase origin main` |
| `git push` | Envia commits (`-u` upstream; prefira `--force-with-lease`). | `git push -u origin feat/014-x` |
| `git tag` | Marca releases (`-a` anotada; envie com `git push origin vX.Y.Z`). | `git tag -a v1.4.0 -m "Release 1.4.0"` |
| `git show` | Mostra objeto/commit/tag. | `git show v1.4.0` |
| `git reflog` | Histórico de movimentos do HEAD (resgate). | `git reflog -n 15 --date=short` |
| `git bisect` | Busca binária do commit que quebrou. | `git bisect start; git bisect bad; git bisect good v1.0.0` |
| `git format-patch` / `git am` / `git apply` | Exporta/aplica patches. | `git format-patch -1 9f4a21c` |
| `git bundle` | Repositório portátil em arquivo. | `git bundle create t.bundle HEAD~3..HEAD` |
| `git config` | Configuração (`core.editor`, `rerere.enabled`, `core.hooksPath`). | `git config --global core.editor "code --wait"` |

## Higiene / Hygiene
- `.gitignore` do projeto para builds (`vendor/`, `node_modules/`, `dist/`); global (`core.excludesFile`) só para lixo de SO/editor (`.DS_Store`, `*.swp`, `*.orig`, `*.rej`).
- Arquivo já rastreado: `git rm -r --cached <caminho>`.
- Antes de commitar: `git status` → `git diff --staged --stat`.
- Nunca `git add -A` às cegas; adicione caminhos explícitos.
- Sempre consulte `git <cmd> --help` quando em dúvida de flag.
