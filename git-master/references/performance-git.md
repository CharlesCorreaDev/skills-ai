# Performance e Otimização de Repositórios Git / Git Performance & Large Repos (Rafael)

Quando repositórios crescem em volume de arquivos ou histórico de commits (dezenas a centenas de milhares), comandos corriqueiros como `git status`, `git add` ou `git log` podem sofrer lentidão por excesso de I/O de disco. O Git possui mecanismos embutidos para contornar esses gargalos.

A skill fornece o utilitário determinístico `scripts/git_perf.py` para consultar e alternar essas opções facilmente.

---

## 1. As 3 Otimizações Fundamentais de I/O

### 1.1 File System Monitor (`core.fsmonitor`)
- **Como funciona:** Inicia um daemon em segundo plano (built-in monitor do Git) que escuta eventos de alteração de arquivos do sistema operacional (ReadDirectoryChangesW no Windows, FSEvents no macOS, inotify no Linux).
- **Efeito:** Em vez de fazer `stat()` em cada arquivo do projeto a cada chamada de `git status` ou `git diff`, o Git pergunta ao daemon apenas quais arquivos foram modificados desde o último timestamp, reduzindo drasticamente o tempo de resposta.
- **Configuração:**
  ```bash
  git config core.fsmonitor true
  ```

### 1.2 Large-Repository Index (`feature.manyFiles`)
- **Como funciona:** Agrupamento de configurações oficiais do Git recomendadas para repositórios com muitos arquivos.
- **Efeito:**
  - Define o formato do arquivo de índice (`.git/index`) para a **versão 4** (`index.version = 4`), que utiliza compressão de prefixo de caminhos para reduzir o tamanho do índice no disco e o tempo de leitura/escrita.
  - Ativa automaticamente o `core.untrackedCache = true`.
- **Configuração:**
  ```bash
  git config feature.manyFiles true
  ```

### 1.3 Untracked Cache (`core.untrackedCache`)
- **Como funciona:** Mantém um cache em memória/disco do estado dos diretórios que não contêm arquivos rastreados nem modificados.
- **Efeito:** Pula a re-varredura recursiva de diretórios já inspecionados quando seus mtimes não mudaram, acelerando a detecção de *untracked files*.
- **Configuração:**
  ```bash
  git config core.untrackedCache true
  ```

---

## 2. Otimização de Histórico: Commit Graph (`core.commitGraph`)
- **Como funciona:** Pré-computa a árvore DAG de commits em um arquivo binário estruturado (`.git/objects/info/commit-graph`).
- **Efeito:** Acelera operações como `git log --graph`, merge-base lookups e detecção de ancestralidade em até 10x em repositórios com milhares de commits.
- **Configuração:**
  ```bash
  git config core.commitGraph true
  git config fetch.writeCommitGraph true
  git commit-graph write --reachable --changed-paths
  ```

---

## 3. Uso do Utilitário `scripts/git_perf.py`

Verificar estado atual das otimizações:
```bash
python scripts/git_perf.py status
```

Ativar tudo com um único comando:
```bash
python scripts/git_perf.py enable --all
```

Ativar recursos individualmente:
```bash
python scripts/git_perf.py enable --fsmonitor
python scripts/git_perf.py enable --many-files
python scripts/git_perf.py enable --untracked-cache
python scripts/git_perf.py enable --commit-graph
```

Desativar:
```bash
python scripts/git_perf.py disable --all
```

---

## 4. Cuidados e Boas Práticas
- **Drives de rede ou SMB/NFS:** O `core.fsmonitor` opera com base em eventos locais do kernel. Em pastas compartilhadas remotas ou montagens virtuais lentas, o monitor pode não capturar eventos confiavelmente. Use apenas em discos locais (SSD/NVMe).
- **Index v4:** É perfeitamente retrocompatível com qualquer versão do Git moderna (Git 2.x+).
- **Verificação com o usuário:** Antes de ativar em massa em máquinas compartilhadas ou repositórios de clientes, certifique-se de validar se o ambiente é local ou em rede.
