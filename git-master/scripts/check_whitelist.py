#!/usr/bin/env python3
"""Audita arquivos alterados contra a Whitelist do plan.md da spec ativa.

Uso: check_whitelist.py --staged            (pre-commit)
     check_whitelist.py --base origin/main  (CI / pré-merge)
Escape: ALLOW_OUTSIDE_WHITELIST=1. Saída 1 em violação.
"""
import argparse
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from _common import git, repo_root, spec_id_from_branch, find_spec_dir, parse_whitelist


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--staged", action="store_true")
    ap.add_argument("--base", default=None)
    ap.add_argument("--branch", default=None, help="força o nome do branch (CI)")
    a = ap.parse_args()

    if os.environ.get("ALLOW_OUTSIDE_WHITELIST") == "1":
        return 0
    root = repo_root()
    branch = a.branch or git("branch", "--show-current", check=False)
    spec_dir = find_spec_dir(root, spec_id_from_branch(branch))
    if not spec_dir or not (spec_dir / "plan.md").exists():
        print("Sem plan.md aplicável ao branch; nada a validar.")
        return 0

    allowed = parse_whitelist((spec_dir / "plan.md").read_text(encoding="utf-8"))
    rel = spec_dir.relative_to(root).as_posix()
    allowed |= {f"{rel}/{n}" for n in ("spec.md", "plan.md", "tasks.md", "handoff.md")}

    if a.staged:
        out = git("diff", "--cached", "--name-only", "--diff-filter=ACMRD")
    else:
        out = git("diff", "--name-only", f"{a.base or 'origin/main'}...HEAD")
    changed = [l for l in out.splitlines() if l]
    bad = [f for f in changed if f not in allowed]
    if bad:
        print(f"BLOQUEADO (Whitelist de {rel}/plan.md). Fora do escopo:")
        for f in bad:
            print(f"  - {f}")
        print("Remova do staging (git restore --staged <arq>) ou atualize a Whitelist.")
        return 1
    print(f"OK: {len(changed)} arquivo(s) dentro da Whitelist.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
