#!/usr/bin/env python3
"""Cria specs/<ID>-<slug>/ (spec, plan, tasks, handoff) e o branch <tipo>/<ID>-<slug>.

Uso: new_spec.py <slug> [feat|fix|refactor|spec|chore] [--commit] [--base main] [--no-branch]
"""
import argparse
import re
import sys
import unicodedata
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from _common import git, repo_root

TYPES = {
    "feat": ("Spec", "Descrever o problema de negócio e o novo comportamento esperado.",
             "Escopo fechado: implementar só o previsto na spec.",
             "Fluxo principal atende ao contrato.", "Cenários de erro tratados conforme especificado."),
    "fix": ("Fix", "Descrever o bug reproduzível, impacto e comportamento correto.",
            "Foco na causa raiz: sem features ou refatorações amplas.",
            "O cenário que reproduzia o bug funciona.", "Teste de regressão falha sem o fix e passa com ele."),
    "refactor": ("Refactor", "Reorganizar estrutura preservando 100% do comportamento externo.",
                 "Preservar contratos: proibido alterar regras, payloads ou schemas.",
                 "Comportamento externo idêntico ao anterior.", "Suíte existente passa sem regressão."),
}


def slugify(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("slug")
    ap.add_argument("kind", nargs="?", default="feat")
    ap.add_argument("--commit", "-c", action="store_true")
    ap.add_argument("--base", default="main")
    ap.add_argument("--no-branch", action="store_true")
    a = ap.parse_args()

    root = repo_root()
    if git("status", "--porcelain", cwd=root):
        sys.exit("Erro: há alterações não commitadas. Faça commit ou stash antes.")
    slug = slugify(a.slug)
    if not slug:
        sys.exit("Erro: slug inválido.")
    specs = root / "specs"
    specs.mkdir(exist_ok=True)
    ids = [int(m.group(1)) for d in specs.iterdir() if d.is_dir()
           for m in [re.match(r"^(\d+)-", d.name)] if m]
    sid = f"{max(ids, default=0) + 1:03d}"
    folder = f"{sid}-{slug}"
    path = specs / folder
    branch = f"{a.kind}/{folder}"
    if path.exists():
        sys.exit(f"Erro: {path} já existe.")
    if git("show-ref", "--verify", "--quiet", f"refs/heads/{branch}", check=False) == "" and \
            git("branch", "--list", branch, check=False):
        sys.exit(f"Erro: branch {branch} já existe.")

    if not a.no_branch:
        if git("branch", "--list", a.base, check=False):
            git("switch", a.base, cwd=root)
            if git("remote", check=False) and git("ls-remote", "--heads", "origin", a.base, check=False):
                git("pull", "--rebase", "origin", a.base, cwd=root)
        git("switch", "-c", branch, cwd=root)

    title, obj, guard, ca1, ca2 = TYPES.get(a.kind, TYPES["feat"])
    today = date.today().isoformat()
    path.mkdir(parents=True)
    (path / "spec.md").write_text(f"""# {title}: [{sid}] {a.slug}

- **Branch:** `{branch}`
- **Tipo:** `{a.kind}`
- **Status:** Draft
- **Data:** {today}

## 0. Guardrails do Agente (Obrigatório)
- **Permitido:** apenas a Whitelist de `plan.md` e `specs/{folder}/`.
- **{guard}**
- **Proibido:** alterar contratos não previstos; comandos destrutivos; dependências novas sem previsão.
- **Stop-on-Ambiguity:** em dúvida ou conflito com o código, pare e pergunte.

## 1. Objetivo
{obj}

## 2. Escopo
### Incluído
- [Item principal]

### Fora de Escopo
- [O que não deve ser tocado]

## 3. Regras de Negócio e Contratos
- **Regra 1:** [Condição / validação]
- **Tratamento de erro:** [Comportamento em falha]

## 4. Critérios de Aceite (Binários)
- [ ] **CA-01:** {ca1}
- [ ] **CA-02:** {ca2}
- [ ] **CA-03:** `git diff --name-only` só contém arquivos da Whitelist.
""", encoding="utf-8")
    (path / "plan.md").write_text(f"""# Plan ({title}): [{sid}] {a.slug}

Referência: `specs/{folder}/spec.md`

## 1. Whitelist de Arquivos (Únicos Alvos Permitidos)
### Criar
- `src/caminho/novo-arquivo.ext` — [responsabilidade]

### Modificar
- `src/caminho/existente.ext` — [alteração prevista]

## 2. Ferramentas e MCP Autorizados
- **Permitido:** leitura do repo, edição na Whitelist, testes locais.
- **Restrito:** MCP/APIs só leitura; sem `git push` automático.

## 3. Abordagem Técnica e Riscos
- **Abordagem:** [resumo]
- **Risco / Mitigação:** [ponto de atenção]
""", encoding="utf-8")
    (path / "tasks.md").write_text(f"""# Tasks ({title}): [{sid}] {a.slug}

Referência: `specs/{folder}/plan.md`
Legenda: `[ ]` pendente | `[~]` em andamento | `[x]` concluída

- [ ] **T-01:** Revisar/aprovar `spec.md` e `plan.md` (Status → Approved).
  - *Verificação:* Whitelist definida e consistente.
- [ ] **T-02:** Implementar conforme `plan.md`.
  - *Verificação:* testes/validação local passam.
- [ ] **T-03:** Auditar escopo.
  - *Verificação:* `python <skill>/scripts/check_whitelist.py --base origin/main` retorna OK.
""", encoding="utf-8")
    tpl = Path(__file__).parent.parent / "templates" / "handoff.md"
    h = tpl.read_text(encoding="utf-8").replace("{{ID}}", sid).replace("{{NAME}}", a.slug) \
        .replace("{{BRANCH}}", branch)
    (path / "handoff.md").write_text(h, encoding="utf-8")
    try:
        import update_handoff  # noqa: F401  (snapshot inicial)
        sys.argv = ["update_handoff", str(path / "handoff.md")]
        update_handoff.main()
    except SystemExit:
        pass

    print(f"\nSpec criada: specs/{folder}/  | Branch: {'(não criado)' if a.no_branch else branch}")
    msg = f"spec({sid}): define especificacao e plano de {slug}"
    if a.commit:
        git("add", str(path), cwd=root)
        git("commit", "-m", msg, cwd=root)
        print(f"Commit: {msg}")
    else:
        print(f'Próximo: git add specs/{folder}/ && git commit -m "{msg}"')


if __name__ == "__main__":
    main()
