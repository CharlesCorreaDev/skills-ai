#!/usr/bin/env python3
"""Instalador & Verificador Global de Skills (CharlesCorreaDev/skills-ai + Companion Skills)."""

import argparse
import json
import math
import os
import pathlib
import shlex
import shutil
import subprocess
# >>> headless-shim (issues #8/#9) >>>
# Zero Janelas Novas no Windows: todo subprocess nasce sem console visivel (CREATE_NO_WINDOW).
import sys as _hs_sys
if _hs_sys.platform == "win32" and not getattr(subprocess, "_headless_patched", False):
    _HS_POPEN = subprocess.Popen

    class _HeadlessPopen(_HS_POPEN):
        def __init__(self, *a, **k):
            fl = k.get("creationflags", 0)
            if not fl & (0x00000010 | 0x00000008):  # respeita CREATE_NEW_CONSOLE/DETACHED_PROCESS explicitos
                k["creationflags"] = fl | 0x08000000  # CREATE_NO_WINDOW
            super().__init__(*a, **k)

    subprocess.Popen = _HeadlessPopen
    subprocess._headless_patched = True
# <<< headless-shim <<<
import sys
import tempfile
import urllib.request

REPO = "CharlesCorreaDev/skills-ai"
SKILL_DIR = pathlib.Path(__file__).resolve().parent.parent
REPO_ROOT = SKILL_DIR.parent

COMPANION_SKILLS = [
    "headroomlabs-ai/headroom",
    "rtk-ai/rtk",
    "JuliusBrussee/caveman",
    "dietrichgebert/ponytail",
    "noobygains/godmode",
    "addyosmani/agent-skills --skill=spec-driven-development",
    "mattpocock/skills --skill=grill-me",
    "mattpocock/skills --skill=handoff",
    "mattpocock/skills --skill=tdd",
    "aihero-dev/skills-code-review",
    "multica-ai/andrej-karpathy-skills",
    "cloudflare/security-audit-skill",
    "NVIDIA/auto-ontology",
    "obra/superpowers",
    "pbakaus/impeccable",
]


RULE_MARK = "<!-- dexter-architect-global-rule -->"
GLOBAL_RULE_BLOCK = f"""{RULE_MARK}
## Protocolo Padrão Obrigatório (`dexter-architect`)
Antes de iniciar qualquer tarefa de código, arquitetura, automação, segurança ou diagnóstico:
1. **Orquestração & Memória:** Consulte `dexter-architect/SKILL.md` e rode `dexter_memory.py search "<tópico>"` para evitar repetir erros anteriores.
2. **Execução Segura:** Respeite o teto de **35% CPU & RAM**, **Zero Janelas Novas** (headless/inline no Windows/Linux/macOS) e instalações em **1 único processo sequencial**.
3. **Encerramento & Documentação:** Registre o resultado em `dexter_memory.py` (`log-success` / `log-error`) e documente decisões/resultados no cofre `.second-brain/` via `second-brain-plus` (`auto_sync.py --now`).
<!-- /dexter-architect-global-rule -->
"""


def ensure_global_agent_rules(project_root: pathlib.Path | None = None) -> list[str]:
    """Injeta a regra global do dexter-architect nos arquivos de instrução dos agentes (idempotente)."""
    home = pathlib.Path.home()
    targets = [
        home / ".gemini" / "GEMINI.md",
        home / ".claude" / "CLAUDE.md",
        home / ".codex" / "AGENTS.md",
    ]
    if project_root:
        targets.append(project_root / "AGENTS.md")
    updated = []
    for t in targets:
        t.parent.mkdir(parents=True, exist_ok=True)
        txt = t.read_text(encoding="utf-8") if t.is_file() else ""
        if RULE_MARK in txt:
            continue
        sep = "\n\n" if txt and not txt.endswith("\n\n") else ("\n" if txt and not txt.endswith("\n") else "")
        t.write_text(txt + sep + GLOBAL_RULE_BLOCK, encoding="utf-8")
        updated.append(str(t))
    return updated


def global_skills_dirs() -> list[pathlib.Path]:
    home = pathlib.Path.home()
    return [
        home / ".gemini" / "config" / "skills",
        home / ".agents" / "skills",
    ]


def list_local_skills(base: pathlib.Path) -> list[pathlib.Path]:
    if not base.is_dir():
        return []
    return sorted([d for d in base.iterdir() if d.is_dir() and (d / "SKILL.md").is_file()])


def cmd_check_all() -> int:
    skills = list_local_skills(REPO_ROOT)
    print(f"Skills locais encontradas: {len(skills)}")
    updates = []
    for s in skills:
        ver_file = s / "VERSION"
        loc = ver_file.read_text(encoding="utf-8").strip() if ver_file.is_file() else "unknown"
        url = f"https://raw.githubusercontent.com/{REPO}/main/{s.name}/VERSION"
        try:
            with urllib.request.urlopen(url, timeout=8) as r:
                rem = r.read().decode().strip()
        except Exception:
            rem = "unreachable"
        if rem != "unreachable" and rem != loc and loc != "unknown":
            updates.append({"skill": s.name, "local": loc, "remote": rem})
    print(json.dumps({"checked": len(skills), "updates_available": updates}, indent=2))
    return 0


def cmd_install_repo(yes: bool) -> int:
    if not yes:
        print("Modo dry-run: passe --yes para instalar/atualizar todas as skills de CharlesCorreaDev/skills-ai globalmente.")
        return 0
    targets = global_skills_dirs()
    local_skills = list_local_skills(REPO_ROOT)
    tmp_dir = None
    try:
        if len(local_skills) < 5:
            if not shutil.which("git"):
                sys.exit("git não encontrado para clonar CharlesCorreaDev/skills-ai.")
            tmp_dir = pathlib.Path(tempfile.mkdtemp(prefix="dexter-repo-"))
            subprocess.run(
                ["git", "clone", "--depth", "1", f"https://github.com/{REPO}.git", str(tmp_dir / "repo")],
                check=True,
            )
            local_skills = list_local_skills(tmp_dir / "repo")

        installed = 0
        for dest_root in targets:
            dest_root.mkdir(parents=True, exist_ok=True)
            for s in local_skills:
                dst = dest_root / s.name
                if dst.is_symlink():
                    dst.unlink()
                elif dst.exists():
                    shutil.rmtree(dst)
                shutil.copytree(s, dst, ignore=shutil.ignore_patterns("node_modules", ".git", "__pycache__", ".dexter-memory"))
                installed += 1
        print(f"Instaladas/sincronizadas {len(local_skills)} skills em {len(targets)} pastas globais ({installed} cópias).")
        updated_rules = ensure_global_agent_rules()
        if updated_rules:
            print("Regra global do dexter-architect aplicada em:", ", ".join(updated_rules))
    finally:
        if tmp_dir and tmp_dir.exists():
            shutil.rmtree(tmp_dir, ignore_errors=True)
    return 0


def cmd_install_companions(yes: bool, dry_run: bool = False) -> int:
    try:
        sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
        from dexter_memory import get_resource_budget
        budget = get_resource_budget()
    except Exception:
        max_w = max(1, math.floor((os.cpu_count() or 1) * 0.35))
        budget = {
            "max_workers": max_w,
            "max_ram_mb": 1024,
            "env_hints": {
                "GOMAXPROCS": str(max_w),
                "NODE_OPTIONS": "--max-old-space-size=1024",
            },
        }
    max_w = budget["max_workers"]
    if dry_run or not yes:
        print(f"Modo dry-run (max_workers={max_w}, max_ram_mb={budget['max_ram_mb']}): skills companheiras listadas:")
        for c in COMPANION_SKILLS:
            print(f"  npx skills@latest add {c}")
        print("Passe --yes após confirmação do usuário para instalar.")
        return 0
    npx = (shutil.which("npx.cmd") or shutil.which("npx")) if sys.platform == "win32" else shutil.which("npx")
    if not npx:
        sys.exit("npx não encontrado no PATH.")
    env = os.environ.copy()
    env.update(budget.get("env_hints", {}))
    failures = []
    for c in COMPANION_SKILLS:
        parts = shlex.split(c)
        proc = subprocess.run([npx, "skills@latest", "add", *parts, "-y"], env=env, check=False)
        if proc.returncode != 0:
            failures.append({"skill": c, "code": proc.returncode})
    if failures:
        print(json.dumps({"warnings": "Algumas skills companheiras falharam", "failures": failures}, indent=2))
    return 0


def main() -> int:
    p = argparse.ArgumentParser(description="Dexter Architect — Instalador e Verificador Global de Skills")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check-all", help="Verifica versões de todas as skills locais contra GitHub")
    s_ir = sub.add_parser("install-repo", help="Instala todas as skills de CharlesCorreaDev/skills-ai globalmente")
    s_ir.add_argument("--yes", action="store_true")
    s_ic = sub.add_parser("install-companions", help="Instala skills companheiras via npx skills")
    s_ic.add_argument("--yes", action="store_true")
    s_ic.add_argument("--dry-run", action="store_true")
    args = p.parse_args()

    if args.cmd == "check-all":
        return cmd_check_all()
    if args.cmd == "install-repo":
        return cmd_install_repo(args.yes)
    if args.cmd == "install-companions":
        return cmd_install_companions(args.yes, args.dry_run)
    return 1


if __name__ == "__main__":
    sys.exit(main())
