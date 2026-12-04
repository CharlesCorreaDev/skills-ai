#!/usr/bin/env python3
"""Cria o esqueleto de uma skill. Uso:
  python scaffold_skill.py <nome> --dir <destino> [--target antigravity|claude|codex|cursor|gemini] [--no-scripts]
"""
import argparse
import datetime
import pathlib
import re

GLOBAL_DIRS = {"antigravity": ".gemini/config/skills", "claude": ".claude/skills", "codex": ".codex/skills",
               "cursor": ".cursor/skills", "gemini": ".gemini/skills"}
TARGET_DIRS = {
    "antigravity": ".agents/skills", "claude": ".claude/skills", "codex": ".codex/skills",
    "cursor": ".cursor/skills", "gemini": ".gemini/skills",
}

SKILL = """---
name: {name}
description: TODO — diga o que a skill faz e QUANDO usar (gatilhos). / TODO — what it does and when to use it.
---

# {title}

## 🇧🇷 Instruções
1. TODO

## 🇺🇸 Instructions
1. TODO
"""
README = """# {title}

TODO: resumo, estrutura, uso rápido.

## Instalação / Installation

Substitua `{name}` se necessário. Pasta do agente: `{pdir}` (projeto) ou a pasta global do agente (ver `references/compatibilidade-agentes.md`).

### Linux
- **Manual:** copie a pasta `{name}/` para `<projeto>/{pdir}/` ou `~/{gdir}/`.
- **Terminal:**
```bash
git clone <URL-DO-REPOSITORIO> && cd <repo>
mkdir -p ~/{gdir} && cp -r {name} ~/{gdir}/
```

### macOS
- **Manual:** no Finder, copie `{name}` para `~/{gdir}/` (Cmd+Shift+. mostra pastas ocultas).
- **Terminal:**
```bash
mkdir -p ~/{gdir} && cp -R {name} ~/{gdir}/
```

### Windows
- **Manual:** copie a pasta `{name}` para `%USERPROFILE%\\{gdirw}\\` (ou `<projeto>\\{pdirw}\\`).
- **PowerShell:**
```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\\{gdirw}" | Out-Null
Copy-Item -Recurse -Force .\\{name} "$env:USERPROFILE\\{gdirw}\\"
```

Reinicie o agente e confirme que a skill `{name}` aparece na lista.
"""
CHANGELOG = "# Changelog\n\n## [1.0.0] - {date}\n### Added\n- Versão inicial.\n"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("name")
    p.add_argument("--dir", default=".")
    p.add_argument("--target", choices=TARGET_DIRS, default="antigravity")
    p.add_argument("--no-scripts", action="store_true")
    a = p.parse_args()
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", a.name) or len(a.name) > 64:
        raise SystemExit("nome inválido: use minúsculas e hífens (≤64)")
    root = pathlib.Path(a.dir) / a.name
    if root.exists():
        raise SystemExit(f"já existe: {root}")
    title = a.name.replace("-", " ").title()
    (root / "references").mkdir(parents=True)
    if not a.no_scripts:
        (root / "scripts").mkdir()
    (root / "SKILL.md").write_text(SKILL.format(name=a.name, title=title), encoding="utf-8")
    (root / "README.md").write_text(README.format(title=title, name=a.name, pdir=TARGET_DIRS[a.target],
                                                         gdir=GLOBAL_DIRS[a.target],
                                                         gdirw=GLOBAL_DIRS[a.target].replace('/', '\\'),
                                                         pdirw=TARGET_DIRS[a.target].replace('/', '\\')), encoding="utf-8")
    (root / "VERSION").write_text("1.0.0\n", encoding="utf-8")
    (root / "CHANGELOG.md").write_text(CHANGELOG.format(date=datetime.date.today()), encoding="utf-8")
    print(f"Criado: {root}\nInstalar em: <projeto>/{TARGET_DIRS[a.target]}/{a.name}")


if __name__ == "__main__":
    main()
