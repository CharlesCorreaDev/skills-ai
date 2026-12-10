#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Multi-platform environment & hardware budget check for 'website-for-skill'.
Verificação de ambiente e orçamento de hardware multiplataforma para a Skill 'website-for-skill'.
"""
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
import os
import platform
import sys
from pathlib import Path

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_skill import find_skill_script, get_system_memory_info


def check_skill(skill_name):
    script_dir = Path(__file__).resolve().parent
    repo_root = script_dir.parents[1]

    possible_paths = [
        repo_root / skill_name,
        script_dir.parent.parent / skill_name,
        Path.cwd() / skill_name,
        Path.cwd().parent / skill_name,
        Path.cwd() / "skills" / skill_name,
        Path.home() / ".agents" / "skills" / skill_name,
        Path.home() / ".gemini" / "config" / "skills" / skill_name,
        Path.home() / ".copilot" / "skills" / skill_name,
        Path.home() / ".claude" / "skills" / skill_name,
    ]

    for p in possible_paths:
        if p.exists() and (p / "SKILL.md").exists():
            print(f"  ✅ Skill '{skill_name}' encontrada em: {p.resolve()}")
            return True

    print(f"  ❌ Skill '{skill_name}' NÃO encontrada.")
    return False


def main():
    mem = get_system_memory_info()
    print("=================================================================")
    print("🔍 Verificação de Ambiente & Hardware: Website For Skill")
    print(f"💻 OS: {platform.system()} | 🐍 Python: {sys.version.split()[0]}")
    print(f"🧠 RAM Disponível: {mem['avail_gb']} GB livres de {mem['total_gb']} GB ({mem['used_percent']}% em uso)")
    print("=================================================================\n")

    print("📦 Verificando Skills Dependentes (Obrigatórias):")
    docs_md_ok = check_skill("docs-for-markdown")
    website_md_ok = check_skill("website-for-markdown")

    scrape_script = find_skill_script("website-for-markdown", "scrape_to_md.py")
    if scrape_script:
        sys.path.insert(0, str(scrape_script.parent))
        try:
            from scrape_to_md import detect_hardware_budget
            budget = detect_hardware_budget()
            print("\n🖥️ Orçamento Adaptativo Calculado para a Máquina Operante:")
            print(f"  ├─ Processador : {budget['cpu_model']} ({budget['cpu_cores']} núcleos)")
            print(f"  ├─ Perfil Eco  : {budget['tier']}")
            print(f"  └─ Limite Auto : {budget['workers']} worker(s) | Lote: {budget['batch_size']} págs | Pausa: {budget['delay_ms']}ms")
        except Exception:
            pass

    print("\n🛠️ GitHub CLI (`gh`) Obrigatório:")
    import shutil, subprocess
    gh_bin = shutil.which("gh")
    if gh_bin:
        print("  ✅ GitHub CLI (`gh`) encontrado no PATH.")
        try:
            res = subprocess.run(["gh", "auth", "status"], capture_output=True, text=True, encoding="utf-8")
            if res.returncode == 0:
                print("  ✅ Conta do GitHub conectada com sucesso via `gh`!")
            else:
                print("  ⚠️ GitHub CLI instalado, mas NÃO autenticado. Execute `gh auth login` para conectar sua conta.")
        except Exception:
            pass
    else:
        print("  ❌ GitHub CLI ausente. Instale (winget install GitHub.cli / brew install gh) e conecte com `gh auth login`.")

    print("\n-----------------------------------------------------------------")
    if docs_md_ok and website_md_ok:
        print("🎉 Todas as skills dependentes estão instaladas e prontas!")
        print("👉 Uso: python Scripts/build_skill.py <url> <nome_da_skill> [diretorio_saida] [--crawl]")
    else:
        print("⚠️ Verifique a presença das skills dependentes antes de prosseguir.")
    print("-----------------------------------------------------------------")


if __name__ == "__main__":
    main()
