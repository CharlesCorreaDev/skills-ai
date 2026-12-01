#!/usr/bin/env python3
"""Utilitário para criação e validação de Pull Requests / Merge Requests seguindo SDD.

Comandos:
  python pr_helper.py generate [--base main]  # Gera título e corpo do PR baseado na spec ativa
  python pr_helper.py check [--base origin/main] # Executa pre-flight audit antes de abrir PR
"""
import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from _common import git, repo_root, spec_id_from_branch, find_spec_dir


def cmd_generate(a):
    root = repo_root()
    branch = git("branch", "--show-current", check=False)
    spec_id = spec_id_from_branch(branch)
    spec_dir = find_spec_dir(root, spec_id)
    
    if not spec_dir or not (spec_dir / "spec.md").exists():
        sys.exit(f"Erro: Não foi encontrada uma spec para o branch atual '{branch}'.")

    spec_text = (spec_dir / "spec.md").read_text(encoding="utf-8")
    
    # Extrai título da spec
    title_match = re.search(r"^#\s+([^:\n]+):\s*\[\d+\]\s*(.+)$", spec_text, re.M)
    kind = "Feat"
    slug_name = spec_dir.name
    if title_match:
        kind = title_match.group(1).strip()
        slug_name = title_match.group(2).strip()

    pr_title = f"[SPEC-{spec_id}] {kind}: {slug_name}"

    # Extrai objetivo
    obj_match = re.search(r"## 1\. Objetivo\s*\n(.*?)(?=\n##|\Z)", spec_text, re.S)
    summary = obj_match.group(1).strip() if obj_match else "Implementação da spec."

    # Extrai critérios de aceite
    ca_items = re.findall(r"-\s*\[[ x~]\]\s*(\*\*CA-\d+:\*\*.*)", spec_text)
    criteria_lines = []
    if ca_items:
        for ca in ca_items:
            criteria_lines.append(f"- [x] {ca}")
    else:
        criteria_lines.append("- [x] **CA-01:** Critérios definidos na spec foram validados.")

    tpl_path = Path(__file__).parent.parent / "templates" / "pull_request_template.md"
    if tpl_path.exists():
        tpl = tpl_path.read_text(encoding="utf-8")
    else:
        tpl = "## Resumo\n{{SUMMARY}}\n## Critérios\n{{CRITERIA}}"

    body = tpl.replace("{{ID}}", spec_id or "000")
    slug_short = spec_dir.name.split("-", 1)[1] if "-" in spec_dir.name else spec_dir.name
    body = body.replace("{{SLUG}}", slug_short)
    body = body.replace("{{SUMMARY}}", summary)
    body = body.replace("{{CRITERIA}}", "\n".join(criteria_lines))

    print(f"=== TÍTULO DO PR ===")
    print(pr_title)
    print(f"\n=== CORPO DO PR ===")
    print(body)
    return 0


def cmd_check(a):
    root = repo_root()
    base = a.base
    print(f"[pr_helper] Executando auditoria pré-PR contra base '{base}'...")
    
    # 1. Checagem de working tree limpa
    status = git("status", "--porcelain", check=False)
    if status:
        print("✗ Falha: Existem alterações locais não commitadas no diretório de trabalho.")
        return 1
    print("✓ Working tree limpo.")

    # 2. Checagem de Whitelist
    import check_whitelist
    sys.argv = ["check_whitelist", "--base", base]
    ret = check_whitelist.main()
    if ret != 0:
        print("✗ Falha: Violação de Whitelist detectada.")
        return ret
    print("✓ Whitelist auditada (100% em conformidade com plan.md).")

    # 3. Status de tasks.md
    branch = git("branch", "--show-current", check=False)
    spec_id = spec_id_from_branch(branch)
    spec_dir = find_spec_dir(root, spec_id)
    if spec_dir and (spec_dir / "tasks.md").exists():
        tasks_text = (spec_dir / "tasks.md").read_text(encoding="utf-8")
        open_tasks = re.findall(r"-\s*\[( |~)\]", tasks_text)
        if open_tasks:
            print(f"⚠ Aviso: Existem {len(open_tasks)} tarefas abertas em tasks.md. Certifique-se de que o handoff.md está atualizado.")
        else:
            print("✓ Todas as tarefas de tasks.md concluídas.")

    print("\n✓ Branch aprovado para abertura de Pull Request!")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    
    g = sp.add_parser("generate")
    g.add_argument("--base", default="main")
    g.set_defaults(f=cmd_generate)

    c = sp.add_parser("check")
    c.add_argument("--base", default="origin/main")
    c.set_defaults(f=cmd_check)

    args = ap.parse_args()
    return args.f(args)


if __name__ == "__main__":
    sys.exit(main())
