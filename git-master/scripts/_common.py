"""Helpers compartilhados do git-master. Autor: Charles Corrêa. Somente stdlib."""
import re
import subprocess
import sys
from pathlib import Path


def git(*args, check=True, cwd=None):
    r = subprocess.run(["git", *args], capture_output=True, text=True,
                       encoding="utf-8", cwd=cwd)
    if check and r.returncode != 0:
        sys.exit(f"Erro: git {' '.join(args)}\n{r.stderr.strip()}")
    return r.stdout.strip()


def repo_root() -> Path:
    r = subprocess.run(["git", "rev-parse", "--show-toplevel"],
                       capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        sys.exit("Erro: execute dentro de um repositório Git.")
    return Path(r.stdout.strip())


BRANCH_RE = re.compile(r"^[^/]+/(\d+)-.*")


def spec_id_from_branch(branch: str):
    m = BRANCH_RE.match(branch or "")
    return m.group(1) if m else None


def find_spec_dir(root: Path, spec_id):
    if not spec_id:
        return None
    for d in sorted((root / "specs").glob(f"{spec_id}-*")):
        if d.is_dir():
            return d
    return None


def parse_whitelist(plan_text: str):
    """Caminhos entre crases (contendo '/') na seção '## ... Whitelist'."""
    allowed, in_wl = set(), False
    for line in plan_text.splitlines():
        if re.match(r"^## .*Whitelist", line):
            in_wl = True
            continue
        if line.startswith("## ") and in_wl:
            break
        if in_wl:
            for p in re.findall(r"`([^`]+)`", line):
                if "/" in p and "**" not in p:
                    allowed.add(p)
    return allowed
