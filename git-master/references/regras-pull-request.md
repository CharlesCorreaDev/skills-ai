# Regras e Boas Práticas para Criação de Pull Requests / Merge Requests (Beatriz & Thiago)

No fluxo de trabalho profissional do Git e em desenvolvimento orientado a especificações (**SDD**), um Pull Request (GitHub, Bitbucket, Gitea, Forgejo, Codeberg) ou Merge Request (GitLab) não é apenas um pedido de merge: é um **contrato de auditoria e transferência de conhecimento**.

---

## 1. Regras Fundamentais (Os 5 Mandamentos do PR)

1. **Rastreabilidade Obrigatória com a Spec (SDD):**
   - Todo PR/MR deve estar estritamente vinculado à sua pasta de especificação `specs/<id>-<slug>/`.
   - O título e o corpo do PR devem citar o ID da spec (`[SPEC-<id>]`).
2. **Escopo Fechado (Zero Violação de Whitelist):**
   - Arquivos alterados no PR devem corresponder **100%** à Whitelist declarada no `plan.md`.
   - Antes de abrir o PR, `python scripts/check_whitelist.py --base origin/<base>` deve passar com sucesso (`exit code 0`).
3. **PR Atômico e Tamanho Controlado:**
   - Evite "mega-PRs". PRs ideais contêm de 1 a 5 commits atômicos, menos de 300-400 linhas alteradas e resolvem um único objetivo.
   - PRs grandes aumentam a fadiga de revisão e o risco de bugs em produção.
4. **Critérios de Aceite (CA) Verificáveis:**
   - O corpo do PR deve conter a comprovação dos critérios de aceite (`CA-01`, `CA-02`, etc.) da `spec.md`, seja por testes automatizados passando ou evidência de teste manual.
5. **Histórico Limpo e Linear:**
   - O branch de trabalho deve estar rebaseado com o branch alvo antes da abertura (`git pull --rebase origin <base>`), eliminando merges reversos intermediários.
   - Commits intermediários como `wip`, `ajuste`, `fix typo` devem ser organizados via `git rebase -i` (squash/fixup) antes do envio.

---

## 2. Nomenclatura Padrão

### 2.1 Título do PR
Formato canônico:
```
[SPEC-<id>] <Tipo>: <Descrição clara e imperativa no presente>
```
*Exemplos:*
- `[SPEC-014] Feat: Sincronização incremental de dados`
- `[SPEC-019] Fix: Tratamento de timeout na validação do webhook`
- `[SPEC-022] Refactor: Extração do serviço de cálculo de impostos`

### 2.2 Branches
Sempre criado a partir de:
```
<tipo>/<id-spec>-<slug-curto>
```
*(ex.: `feat/014-sincronizacao-incremental`)*

---

## 3. Estrutura do Corpo do PR / Template Universal

Todo PR gerado pelo agente ou desenvolvedor deve conter as 6 seções canônicas:

```markdown
## 📋 Especificação & Rastreabilidade
- **Spec:** `specs/<id>-<slug>/spec.md`
- **Plano:** `specs/<id>-<slug>/plan.md`
- **Tarefas:** `specs/<id>-<slug>/tasks.md`
- **Status da Spec:** `Done` / `Approved`

## 🎯 Resumo das Alterações
- [Descrição direta de 2-3 frases do problema resolvido e implementação realizada]

## 🧪 Critérios de Aceite Validados (spec.md)
- [x] **CA-01:** [Descrição do critério] — *Validação:* [Comando de teste ou evidência]
- [x] **CA-02:** [Tratamento de erro] — *Validação:* [Comando de teste ou evidência]

## 🛡️ Auditoria de Escopo e Whitelist
- [x] Executado `python scripts/check_whitelist.py --base origin/<base>` (0 violações).
- [x] Nenhum arquivo fora da Whitelist de `plan.md` foi alterado.
- [x] Sem arquivos temporários (`.log`, `.rej`, `.orig`, `.tmp`).

## 🔄 Impactos, Configurações e Migrações
- **Novas variáveis de ambiente:** [Nenhuma ou listar]
- **Migrações de banco:** [Não aplicável ou listar]
- **Breaking changes (SemVer):** [Não ou explicação se houver]

## 📸 Evidências / Logs (Opcional)
```text
[Saída resumida de testes automatizados ou linters passando com sucesso]
```
```

---

## 4. Onde Configurar os Templates por Plataforma

O script `install.py` já provê os arquivos necessários para cada forge:

| Forge | Caminho do Template no Repositório |
|---|---|
| **GitHub** | `.github/pull_request_template.md` |
| **GitLab** | `.gitlab/merge_request_templates/Default.md` |
| **Bitbucket** | `.bitbucket/PULL_REQUEST_TEMPLATE.md` |
| **Gitea / Forgejo / Codeberg** | `.gitea/pull_request_template.md` / `.forgejo/pull_request_template.md` |

---

## 5. Ferramenta de Automação: `scripts/pr_helper.py`

A skill disponibiliza o script `pr_helper.py` para gerar automaticamente a descrição completa do PR preenchida com os dados da spec ativa:

```bash
# Gera a descrição do PR baseada na spec do branch atual
python scripts/pr_helper.py generate

# Valida se o branch está pronto para abrir PR (whitelist, testes, rebase)
python scripts/pr_helper.py check --base origin/main
```
