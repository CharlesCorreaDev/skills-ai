#!/usr/bin/env python3
"""Cria o esqueleto de uma skill. Uso:
  python scaffold_skill.py <nome> --dir <destino> [--target antigravity|claude|codex|cursor|gemini] [--no-scripts]
"""
import argparse
import datetime
import pathlib
import re
import shutil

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

## ⚙️ Limite de Recursos (Máx. 35% CPU & RAM)

- **Abrangência Global:** Válido para **toda e qualquer tarefa, neste ou em qualquer outro projeto**.
- **Detecção Dinâmica Obrigatória (Nunca Fixe Hardware):** Antes de rodar subagentes, builds, scripts paralelos ou lotes CLI, consulte a CPU lógica e a RAM total da máquina atual (`nproc` + `free -m` no Linux; `sysctl -n hw.ncpu hw.memsize` no macOS; `Win32_Processor.NumberOfLogicalProcessors` + `Win32_OperatingSystem.TotalVisibleMemorySize` no Windows) e calcule `max_workers = max(1, floor(logical_cpus * 0.35))` e `max_ram_mb = floor(total_ram_mb * 0.35)`.
- **Execução Segura:** Proibido abrir 1 janela/processo por item em paralelo; processe em 1 processo sequencial ou em lotes `<= max_workers`, limitando runtimes/builds ao teto de 35% (`-j<max_workers>`, `GOMAXPROCS=<max_workers>`, `NODE_OPTIONS=--max-old-space-size=<max_ram_mb>`).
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
    (root / "scripts").mkdir(exist_ok=True)
    maint_src = pathlib.Path(__file__).resolve().parent / "skill_maintenance.py"
    if maint_src.is_file():
        shutil.copy2(maint_src, root / "scripts" / "skill_maintenance.py")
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
