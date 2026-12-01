#!/usr/bin/env python3
"""Atualiza o bloco GIT_SNAPSHOT de um handoff.md. Uso: update_handoff.py [caminho]"""
import re
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from _common import git, repo_root, spec_id_from_branch, find_spec_dir

START, END = "<!-- GIT_SNAPSHOT_START -->", "<!-- GIT_SNAPSHOT_END -->"


def main():
    root = repo_root()
    if len(sys.argv) > 1:
        target = Path(sys.argv[1])
    else:
        d = find_spec_dir(root, spec_id_from_branch(git("branch", "--show-current", check=False)))
        if not d:
            sys.exit("Erro: informe o caminho do handoff.md.")
        target = d / "handoff.md"
    if not target.exists():
        sys.exit(f"Erro: {target} não existe.")
    text = target.read_text(encoding="utf-8")
    if START not in text or END not in text:
        sys.exit("Erro: marcadores GIT_SNAPSHOT_START/END ausentes.")

    def or_default(v, d):
        return v if v else d

    snap = f"""{START}
- **Atualizado em:** {datetime.now().astimezone().strftime('%Y-%m-%d %H:%M:%S %z')}
- **Branch:** `{or_default(git('branch', '--show-current', check=False), 'detached-HEAD')}`
- **HEAD:** `{or_default(git('rev-parse', '--short', 'HEAD', check=False), 'sem-commit')}` — {or_default(git('log', '-1', '--pretty=%s', check=False), 'nenhum commit')}

### `git status --short`
```text
{or_default(git('status', '--short', check=False), '(working tree limpo)')}
```

### `git diff --stat HEAD`
```text
{or_default(git('diff', '--stat', 'HEAD', check=False), '(sem diferenças)')}
```

### `git stash list`
```text
{or_default(git('stash', 'list', check=False), '(nenhum stash)')}
```
{END}"""
    new = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: snap, text, flags=re.S)
    target.write_text(new, encoding="utf-8")
    print(f"Snapshot atualizado em: {target}")


if __name__ == "__main__":
    main()
