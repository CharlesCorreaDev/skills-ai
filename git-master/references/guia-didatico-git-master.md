# Guia Didático: Funcionamento, Conceitos e Operações do Git (Rafael & Letícia)
> *Documento técnico e didático para esclarecimento, nivelamento de conceitos e domínio operacional do Git.*

---

## 🧭 Visão Geral do Ciclo de Operações

```text
[1. Modelo Mental] ──> [2. Conceitos & 3 Estados] ──> [3. Branches & Merges]
        │
        ▼
[4. Histórico & Linha do Tempo] ──> [5. Inspecionando, Revertendo & Descartando] ──> [6. Resolução de Conflitos]
        │
        ▼
[7. Sincronização & Repositórios Remotos] ──> [8. Área Temporária (Stash) & Diagnóstico (Reflog)]
```

---

## 1. Funcionamento e Modelo Mental do Git

### 1.1 Snapshots versus Deltas
Sistemas de controle de versão legados tratavam o histórico como um conjunto de arquivos e uma lista cumulativa de diferenças linha a linha (deltas) ao longo do tempo.

O Git opera por meio de **snapshots** (fotografias completas do estado dos arquivos):
- A cada commit gravado, o Git registra o estado exato de todos os arquivos do projeto naquele instante.
- Para manter alta eficiência e baixo consumo de disco, caso um arquivo não tenha sofrido alterações, o Git não duplica seu conteúdo: ele armazena apenas uma referência para o arquivo idêntico já salvo no banco de objetos.

### 1.2 Integridade e Imutabilidade
O Git utiliza criptografia e hashing SHA para identificar cada objeto (commits, árvores e arquivos):
- Cada alteração é indexada pelo hash do seu conteúdo.
- Operações comuns no Git apenas **acrescentam dados** ao diretório `.git/objects`.
- É quase impossível corromper ou perder dados salvos caso um commit tenha sido registrado, pois as referências históricas permanecem auditáveis no banco de dados local.

### 1.3 Configuração Inicial de Ambiente
Parâmetros fundamentais definidos no perfil de usuário:
```bash
git config --global user.name "Nome do Desenvolvedor"
git config --global user.email "email@exemplo.com"
git config --global core.editor "code --wait"
git config --global init.defaultBranch main
```

---

## 2. Conceitos Básicos e os Três Estados

### 2.1 Repositório Local
Um repositório Git é uma pasta gerenciada contendo um subdiretório oculto `.git/`. Nele reside o banco de objetos comprimidos, metadados, ponteiros de branches e configurações.
- Iniciar na pasta atual: `git init`
- Iniciar criando um novo diretório: `git init meu-projeto`

### 2.2 Os Três Estados Fundamentais do Arquivo
Qualquer arquivo dentro de um repositório Git reside em um destes três estados formais (ou está no estado *untracked*):

```text
+-----------------------+       git add       +-----------------------+      git commit      +-----------------------+
|  Working Directory    |  ────────────────>  |     Staging Area      |  ─────────────────>  |    Git Repository     |
| (Arquivos Modificados)|                     |    (Index / Preparado)|                      |  (Commit no Banco .git) |
+-----------------------+  <────────────────  +-----------------------+  <─────────────────  +-----------------------+
                              git restore             git restore                                  git reset
                                --staged                --staged
```

1. **Modified (Modificado):** O arquivo sofreu alterações no disco/editor, mas essas mudanças ainda não foram marcadas para inclusão no próximo commit.
2. **Staged (Preparado / Index):** O arquivo foi adicionado à área de preparação (`git add`). O snapshot daquele arquivo está congelado para o próximo registro.
3. **Committed (Consolidado):** O snapshot foi formalmente registrado no banco de dados local do Git (`git commit`), recebendo um hash de rastreamento.

### 2.3 Inspeção de Estado Rápida: `git status -sb`
Fornece um resumo conciso do branch ativo e das alterações pendentes:
- `M` (vermelho): Modificado no disco, fora do staging.
- `M` / `A` (verde): Preparado no staging pronto para commit.
- `??`: Arquivo novo não rastreado (*untracked*).

---

## 3. Gerenciamento de Branches

### 3.1 O que é um Branch?
No Git, um branch não é uma duplicação física da pasta do projeto. Um branch é formalmente um **ponteiro móvel de texto** (com cerca de 41 bytes) que referencia o hash do commit mais recente daquela linha de desenvolvimento.

### 3.2 Comandos Essenciais de Branches
- Criar e mudar para um novo branch:
  ```bash
  git switch -c feat/modulo-autenticacao
  ```
- Retornar ao branch anterior:
  ```bash
  git switch -
  ```
- Remover branch local já integrado:
  ```bash
  git branch -d feat/modulo-autenticacao
  ```
- Forçar remoção de branch descartado:
  ```bash
  git branch -D feat/experimento-descartado
  ```

### 3.3 Integração via `git merge`
Une o histórico de um branch ao branch ativo:
- **Fast-forward (FF):** Se o branch de destino não teve novos commits desde a bifurcação, o Git apenas move o ponteiro para a frente.
- **Commit de Merge (`--no-ff`):** Cria um commit explícito de convergência com dois pais, mantendo a demarcação da entrega no histórico:
  ```bash
  git switch main
  git merge --no-ff feat/modulo-autenticacao
  ```

---

## 4. Gerenciamento de Histórico

### 4.1 Visualização Estruturada: `git log`
- Exibição compacta em grafo:
  ```bash
  git log --oneline --graph --decorate --all
  ```
- Rastrear alterações linha a linha de um arquivo específico:
  ```bash
  git log -p caminho/arquivo.ext
  ```

### 4.2 Ajuste do Último Commit: `git commit --amend`
Permite incorporar arquivos esquecidos ou ajustar a mensagem do commit mais recente sem criar um novo nó:
```bash
git add arquivo-esquecido.ext
git commit --amend --no-edit
```
> *Nota de governança:* Utilize `--amend` apenas em commits locais ainda não compartilhados no repositório remoto.

---

## 5. Inspeção, Reversão e Descarte de Mudanças

### 5.1 Comparação de Estados com `git diff`
- `git diff`: Diferenças entre a árvore de trabalho (disco) e a área de staging.
- `git diff --staged`: Diferenças entre o que está preparado no staging e o último commit.
- `git diff HEAD~1`: Diferenças comparando com o commit pai anterior.

### 5.2 Matriz de Comandos para Desfazer Alterações
| Comando | Efeito Prático | Impacto nos Arquivos |
|---|---|---|
| `git restore <arquivo>` | Descarta alterações locais no disco, restaurando o último commit | ⚠️ Irreversível para código não salvo |
| `git restore --staged <arquivo>` | Retira o arquivo da área de staging, mantendo as alterações intactas no disco | 🛡️ Seguro |
| `git reset --soft HEAD~1` | Desfaz o commit; as alterações voltam intactas para o staging | 🛡️ Seguro |
| `git reset --mixed HEAD~1` | Desfaz o commit e esvazia o staging; alterações permanecem no disco | 🛡️ Seguro (comportamento padrão) |
| `git reset --hard HEAD~1` | Desfaz o commit e descarta todas as alterações do disco | ⚠️ Destrutivo |
| `git revert <hash>` | Cria um novo commit que aplica a operação inversa do commit alvo | 🛡️ Seguro e auditável para histórico público |

---

## 6. Resolução Metódica de Conflitos

### 6.1 Identificação do Conflito
Ocorre quando dois branches alteram as mesmas linhas de um arquivo de formas divergentes. O Git pausa o processo e insere marcadores no código:
```text
<<<<<<< HEAD (Branch ativo)
$timeout = 30;
=======
$timeout = 60;
>>>>>>> feat/ajuste-timeout (Branch de entrada)
```

### 6.2 Etapas de Resolução:
1. Abrir o arquivo afetado no editor de texto.
2. Definir o conteúdo final correto e remover as linhas com marcadores (`<<<<<<<`, `=======`, `>>>>>>>`).
3. Registrar a resolução no índice:
   ```bash
   git add caminho/arquivo.ext
   ```
4. Concluir a operação:
   - Em caso de merge: `git commit`
   - Em caso de rebase: `git rebase --continue`
   - Cancelar e restaurar o estado original: `git merge --abort` ou `git rebase --abort`.

---

## 7. Repositórios Remotos e Sincronização em Equipe

### 7.1 Compreensão do `origin`
`origin` é o apelido (*alias*) padrão atribuído à URL do servidor remoto de onde o repositório foi clonado ou para onde os dados são enviados.

### 7.2 Comandos de Sincronização:
- `git fetch`: Baixa novos commits, tags e branches do servidor para o banco local sem alterar a working tree ou o branch atual.
- `git fetch --prune`: Remove do rastreamento local as referências de branches que foram deletados no servidor remoto.
- `git pull`: Executa um `fetch` seguido de um `merge` no branch ativo.
- `git pull --rebase`: Executa o `fetch` e reaplica os commits locais sobre a ponta do branch remoto, gerando um histórico linear.
- `git push -u origin main`: Envia os commits locais e estabelece o rastreamento (*upstream*) formal.
- `git push --force-with-lease`: Força o envio com proteção, garantindo que nenhum commit remoto de outro desenvolvedor seja sobrescrito acidentalmente.

---

## 8. Área de Trabalho Temporária (`git stash`)

Permite salvar o trabalho em andamento sem a necessidade de gerar um commit incompleto:
- Guardar alterações (incluindo novos arquivos não rastreados):
  ```bash
  git stash push -u -m "wip: implementacao parcial"
  ```
- Listar itens armazenados:
  ```bash
  git stash list
  ```
- Restaurar as alterações e remover da pilha:
  ```bash
  git stash pop
  ```
- Restaurar mantendo cópia na pilha:
  ```bash
  git stash apply
  ```
- Descartar itens da pilha:
  ```bash
  git stash drop      # Remove o mais recente
  git stash clear     # Remove todos os stashes
  ```

---

## 9. Recuperação Avançada de Referências (`git reflog`)

O `reflog` registra cronologicamente todas as movimentações do apontador `HEAD` no repositório local (checkouts, resets, rebases e commits).

Se um commit ou branch for perdido acidentalmente:
```bash
git reflog -n 15 --date=short
```
Localize o hash anterior à operação indesejada (exemplo: `c4a1b2d`) e recupere o estado por meio da criação de um branch de resgate:
```bash
git switch -c branch-resgatado c4a1b2d
```
No banco de dados do Git, qualquer conteúdo comitado permanece recuperável enquanto não expirar a coleta de lixo periódica.
