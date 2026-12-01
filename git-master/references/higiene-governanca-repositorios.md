# Padrões de Higiene, Governança e Otimização de Repositórios Git (Rafael & Thiago)

Este guia consolida os 5 pilares críticos de engenharia que completam o ciclo de vida de repositórios profissionais e previnem degradação de performance, vazamento de segredos e inconsistência de histórico.

---

## 1. Tratamento de Arquivos Grandes & Binários (Git LFS)

Repositórios Git armazenam o histórico completo de cada versão. Comitar arquivos binários grandes (vídeos, dumps SQL, `.zip`, `.tar`, `.exe`, modelos de ML) infla a pasta `.git` permanentemente para todos os desenvolvedores.

### Regras Obrigatórias:
1. **Regra dos 50MB:** Nenhum arquivo > 50MB deve ser comitado diretamente no Git comum (o GitHub bloqueia com > 100MB e emite aviso em 50MB).
2. **Git LFS (Large File Storage):** Utilize Git LFS para arquivos binários pesados indispensáveis.
   ```bash
   git lfs install
   git lfs track "*.psd" "*.zip" "*.mp4" "*.tar.gz" "*.bin"
   git add .gitattributes
   ```
3. **Se um arquivo gigante já foi comitado por engano:**
   - No último commit ainda não enviado:
     ```bash
     git rm --cached caminho/arquivo-grande.zip
     echo "caminho/arquivo-grande.zip" >> .gitignore
     git commit --amend --no-edit
     ```
   - No histórico antigo (exige reescrita via `git filter-repo`):
     ```bash
     git filter-repo --strip-blobs-bigger-than 50M
     ```

---

## 2. Prevenção de Vazamento de Segredos (Anti-Leak)

Segredos comitados (chaves privadas, `.env`, tokens AWS/GitHub, senhas de banco) tornam-se públicos permanentemente no histórico e em forks.

### Regras de Governança:
1. **Padrão `.env.example`:** Repositórios nunca devem conter arquivos `.env`, `.env.local` ou chaves de produção. Apenas esqueletos vazios com documentação (`.env.example`).
2. **Hook de Inspeção Prévia:**
   A skill audita no staging se algum arquivo com padrão sensível está sendo adicionado:
   - Bloquear: `.env`, `.pem`, `.key`, `id_rsa`, `credentials.json`.
3. **Se comitado por engano:** O segredo deve ser revogado **imediatamente** no provedor externo antes mesmo de limpar o repositório com `git filter-repo`.

---

## 3. Higiene de Fim de Linha (CRLF vs LF) e `.gitattributes`

Conflitos "fantasmas" (onde o git acusa que o arquivo inteiro mudou linha a linha) acontecem devido à discrepância de line-endings entre Windows (`\r\n`) e Linux/macOS (`\n`).

### Regra Obrigatória (`.gitattributes` na raiz):
```gitattributes
# Normalização global automática
* text=auto eol=lf

# Arquivos de script executáveis exigem LF estrito
*.sh text eol=lf
*.bash text eol=lf
.githooks/* text eol=lf

# Scripts Windows
*.bat text eol=crlf
*.cmd text eol=crlf
*.ps1 text eol=crlf

# Binários intactos (sem conversão)
*.png binary
*.jpg binary
*.jpeg binary
*.gif binary
*.ico binary
*.pdf binary
*.zip binary
*.tar.gz binary
*.exe binary
```

---

## 4. Manutenção de Repositório e Coleta de Lixo (`git maintenance` & `git gc`)

Com o tempo, operações de rebase, stashes e commits órfãos geram centenas de objetos soltos (*dangling objects*).

### Rotina Periódica:
1. **Background Maintenance (Nativo do Git 2.30+):**
   Inicia tarefas agendadas no SO para otimizar o repositório em segundo plano:
   ```bash
   git maintenance start
   ```
2. **Limpeza e Compactação de Objetos:**
   ```bash
   # Empacota referências soltas e poda objetos órfãos com mais de 14 dias
   git gc --auto
   # Otimização agressiva (para repositórios antigos e pesados):
   git gc --aggressive --prune=now
   ```

---

## 5. Limpeza de Branches Mortos / Órfãos (Branch Hygiene)

Branches de features e fixes já mesclados acumulam na máquina local e no servidor remoto, gerando poluição visual e lentidão de navegação.

### Rotina de Limpeza de Branches:
1. **Poda de referências remotas inexistentes:**
   ```bash
   git fetch --prune origin
   ```
2. **Remoção de branches locais já mesclados na base (`main`):**
   ```bash
   # Lista branches locais já mesclados na main
   git branch --merged main
   
   # Remove todos os branches mesclados exceto main/master/develop (PowerShell)
   git branch --merged main | Where-Object { $_ -notmatch 'main|master|develop|\*' } | ForEach-Object { git branch -d $_.Trim() }
   ```

---

## 6. Múltiplos Espaços de Trabalho Concorrentes (`git worktree`)

Ao trabalhar em uma feature longa sob SDD e precisar atender a um hotfix urgente sem sujar a working tree atual e sem clonar o repositório inteiro novamente:

```bash
# Adiciona um novo diretório de trabalho apontando para outro branch
git worktree add ../hotfix-urgente hotfix/020-ajuste-login

# Ao concluir o trabalho e deletar o branch:
git worktree remove ../hotfix-urgente
git worktree prune
```

---

## 7. Integração no `scripts/git_perf.py`

O script foi expandido para suportar auditoria dessas regras:
- `python scripts/git_perf.py hygiene`: Audita `.gitattributes`, verifica integridade de `.env`/segredos no staging e detecta arquivos > 50MB.
- `python scripts/git_perf.py cleanup`: Executa `git fetch --prune`, poda de worktrees e `git maintenance start`.
