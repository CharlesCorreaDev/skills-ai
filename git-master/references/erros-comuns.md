# Erros comuns do Git / Common Git errors (Lucas)

| Erro / Error | Causa | Solução |
|---|---|---|
| `! [rejected] (non-fast-forward)` | Remoto tem commits que você não tem | `git pull --rebase origin <b>` → `git push`; se reescreveu histórico próprio: `--force-with-lease` |
| `has no upstream branch` | Branch sem vínculo remoto | `git push -u origin <b>` |
| `refusing to merge unrelated histories` | Históricos independentes | `git pull origin main --allow-unrelated-histories` |
| `Permission denied (publickey)` / auth failed | Chave/token ausente ou expirado | `git remote -v`; `ssh -T git@github.com`; `ssh-add ~/.ssh/id_ed25519` |
| `local changes would be overwritten` | Mudanças locais conflitam com checkout/merge | `git stash push -u -m "wip"` → trocar → `git stash pop` |
| `detached HEAD` | Checkout de commit/tag | `git switch -c salvo` (manter) ou `git switch main` |
| `pathspec did not match` | Branch não existe local | `git fetch origin` → `git switch -c b origin/b` |
| `index.lock: File exists` | Processo git abortado | Confirmar que nenhum git roda; `rm -f .git/index.lock` |
| `Author identity unknown` | Sem user.name/email | `git config --global user.name/email` |
| `nothing added to commit` | Nada em staging | `git add <caminhos>` |
| Commit no branch errado | — | `git branch feat/x` → `git reset --hard HEAD~1` (**destrutivo; confirme**) → `git switch feat/x` |
| `CONFLICT (content)` | Mesmas linhas alteradas | ver `conflitos-recuperacao.md` |
| `rebase-merge directory already exists` | Rebase interrompido | `git rebase --continue` ou `--abort` |
| arquivo > 100 MB (GitHub) | Limite do servidor | `git rm --cached f` + `.gitignore` + `commit --amend`; se já em commits antigos: `git filter-repo`/Git LFS |
| Push bloqueado por branch protegido | Regra do servidor | Branch novo → `git push -u` → abrir PR/MR; **não** desative a proteção |

Regra: nunca `--force` em branch compartilhado (main/develop); nunca `--no-verify` para contornar o hook.
