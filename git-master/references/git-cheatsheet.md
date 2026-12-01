# Git Cheatsheet — Guia Rápido de Bolso (Rafael & Letícia)
> *Os comandos que você usa de verdade no dia a dia, em português e direto ao ponto.*  
> Baseado no *Git Master Cheatsheet* (Cpp Moderno): `https://cppmoderno.com/wp-content/uploads/2026/11/git-master-cheatsheet.pdf`

```text
 working dir (modified) ──[ git add ]──> staging (staged) ──[ git commit ]──> repositório local ──[ git push ]──> remote origin
```

---

## 01. Configuração Inicial

```bash
git config --global user.name "<nome>"                # Seu nome em todos os commits
git config --global user.email "<email>"              # Seu e-mail (o mesmo do GitHub)
git config --global core.editor "code --wait"         # Editor das mensagens de commit
git config --global init.defaultBranch main           # Branch padrão dos novos repositórios
git config --global alias.lg "log --oneline --graph"  # Cria o atalho git lg
git config --list --show-origin                       # Lista as configs e de onde vem cada uma
```
> *Dica:* Sem `--global`, a configuração vale estritamente para o repositório atual.

---

## 02. Criar e Clonar

```bash
git init                       # Transforma a pasta atual em repositório
git init <pasta>               # Cria a pasta já como repositório
git clone <url>                # Baixa o repositório com todo o histórico
git clone <url> <pasta>        # Clona com outro nome de pasta
git clone --depth 1 <url>      # Só o último commit (clone raso, mais rápido)
```

---

## 03. Fluxo Diário

```bash
git status -sb                 # O que mudou, em formato curto + branch
git add <arquivo>              # Coloca a mudança no staging
git add -p                     # Escolhe pedaço por pedaço o que entra
git add .                      # Adiciona tudo a partir da pasta atual
git commit -m "<mensagem>"     # Grava o que está no staging
git commit -am "<mensagem>"    # add + commit (só arquivos já rastreados)
git diff                       # Diferenças ainda fora do staging
git diff --staged              # O que vai entrar no próximo commit
git log --oneline --graph --all # Histórico compacto, com os branches
git log -p <arquivo>           # Histórico de um arquivo, com o diff
git rm <arquivo>               # Apaga o arquivo e já coloca a remoção no staging
git mv <antigo> <novo>         # Renomeia ou move sem perder o histórico
```

---

## 04. Branches

```bash
git branch                     # Lista os branches locais (-a inclui remotos)
git switch <branch>            # Muda para um branch existente
git switch -c <novo-branch>    # Cria o branch e já muda para ele
git switch -                   # Volta para o branch anterior
git branch -m <novo-nome>      # Renomeia o branch atual
git branch -d <branch>         # Apaga um branch já unido (-D força remoção)
git merge <branch>             # Une <branch> ao branch atual
git merge --no-ff <branch>     # Sempre cria um commit de merge
git merge --abort              # Desiste do merge com conflito
git rebase <base>              # Reaplica seus commits em cima de <base>
git rebase -i HEAD~<n>         # Edita, junta ou reordena os últimos n commits
git rebase --continue          # Segue após resolver o conflito (--abort desiste)
```
> ⚠️ **Regra de ouro:** Não faça rebase de commits que outras pessoas já baixaram.

---

## 05. Repositórios Remotos

```bash
git remote -v                  # Lista os remotes e suas URLs
git remote add origin <url>    # Conecta o repositório local a um remote
git fetch                      # Baixa as novidades sem mexer no seu branch
git fetch --prune              # Remove refs de branches apagados no remote
git pull                       # fetch + merge do branch rastreado
git pull --rebase              # fetch + rebase: histórico linear
git push                       # Envia seus commits para o remote
git push -u origin <branch>    # Primeiro push: liga o branch ao remote
git push --force-with-lease    # [CUIDADO] Força só se ninguém enviou nada antes
git push origin --delete <branch> # Apaga o branch no remote
```

---

## 06. Desfazer e Salvar Trabalho

```bash
git restore <arquivo>          # [CUIDADO] Descarta as mudanças fora do staging
git restore --staged <arquivo> # Tira do staging, mantém a mudança no disco
git reset --soft HEAD~1        # Desfaz o commit, mudanças ficam no staging
git reset --mixed HEAD~1       # Desfaz o commit e o staging (padrão)
git reset --hard HEAD~1        # [CUIDADO] Desfaz o commit e apaga as mudanças
git revert <hash>              # [SEGURO] Novo commit que desfaz outro
git stash push -m "<mensagem>" # Guarda o trabalho em andamento (-u inclui novos)
git stash list                 # Lista o que está guardado
git stash pop                  # Reaplica e remove da pilha (apply mantém)
git cherry-pick <hash>         # Copia um commit para o branch atual
```
> 💡 *Dica:* Commit já foi para o remote? Prefira `git revert`: não reescreve o histórico compartilhado.

---

## 07. Inspeção e Diagnóstico

```bash
git show <hash>                # Detalhes e diff de um commit
git show <hash>:<arquivo>      # O arquivo como estava naquele commit
git blame -L <ini>,<fim> <arquivo> # Quem mudou cada linha, e em qual commit
git log -S "<texto>"           # Commits que adicionaram ou removeram o texto
git reflog                     # Tudo por onde o HEAD passou: o salva-vidas
git reset --hard HEAD@{<n>}    # Volta a um ponto do reflog
git bisect start               # Busca binária pelo commit que trouxe o bug
git bisect bad                 # Marca o commit ruim
git bisect good <hash>         # Marca um commit bom (repita até achar)
git bisect reset               # Encerra e volta ao ponto de partida
```

---

## 08. Dicas Rápidas

```bash
echo "build/" >> .gitignore     # Ignora arquivos e pastas gerados
git rm --cached <arquivo>       # Para de rastrear, sem apagar do disco
git commit --amend --no-edit    # Inclui no último commit o que esqueceu
git commit --amend -m "<msg>"   # Corrige a mensagem do último commit
git tag -a <tag> -m "<msg>"     # Cria uma tag anotada (ex.: v1.0.0)
git push origin --tags          # Envia as tags (o push normal não envia)
git clean -n                    # Mostra arquivos não rastreados (-fd apaga de vez)
```
