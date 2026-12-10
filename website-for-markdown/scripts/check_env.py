#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Multi-platform environment & hardware budget check for 'website-for-markdown'.
Verificação de ambiente e orçamento de hardware multiplataforma para a Skill 'website-for-markdown'.
"""
import importlib.util
import os
import platform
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
from pathlib import Path

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

# Import hardware profiler from scrape_to_md / Importa o perfilador de hardware do scrape_to_md
sys.path.insert(0, str(Path(__file__).resolve().parent))
from scrape_to_md import detect_hardware_budget


def check_package(pkg, display):
    spec = importlib.util.find_spec(pkg)
    if spec:
        print(f"  ✅ {display}")
        return True
    print(f"  ❌ {display} NÃO instalado.")
    return False


def main():
    budget = detect_hardware_budget()

    print("=================================================================")
    print("🔍 Verificação de Ambiente & Hardware: Website For Markdown")
    print(f"💻 OS: {platform.system()} | 🐍 Python: {sys.version.split()[0]}")
    print("=================================================================\n")

    print("🖥️ Diagnóstico da Máquina Operante (Auto-Tuning Eco):")
    print(f"  ├─ Processador : {budget['cpu_model']}")
    print(f"  ├─ Núcleos CPU : {budget['cpu_cores']} lógicos")
    print(f"  ├─ Memória RAM : {budget['avail_ram_gb']} GB livres de {budget['total_ram_gb']} GB ({budget['ram_used_percent']}% em uso)")
    print(f"  ├─ Perfil Eco  : {budget['tier']}")
    print(f"  └─ Limite Auto : {budget['workers']} worker(s) | Lote: {budget['batch_size']} págs | Pausa: {budget['delay_ms']}ms\n")

    print("📦 Dependências Base (Conversão HTML -> Markdown):")
    check_package("bs4", "beautifulsoup4 (Limpeza cirúrgica de DOM e extração de links)")
    check_package("markdownify", "markdownify (Conversor HTML -> Markdown de baixo uso de RAM)")
    check_package("markitdown", "markitdown (Conversor universal fallback)")

    print("\n🎭 Modo Local (Playwright - Para Sites com JS / SPAs):")
    if check_package("playwright", "playwright (Automação de Navegador Headless)"):
        print("  ℹ️ Playwright instalado (configurado com limite de memória JS e reúso de contexto).")
    else:
        print("  ⚠️ playwright não instalado. Instale com: pip install playwright && python -m playwright install chromium")

    print("\n🌐 Modo Nuvem Opcional (Firecrawl API):")
    if check_package("firecrawl", "firecrawl-py (SDK Opcional do Firecrawl)"):
        if os.environ.get("FIRECRAWL_API_KEY"):
            print("  ✅ FIRECRAWL_API_KEY encontrada no ambiente.")
        else:
            print("  ℹ️ FIRECRAWL_API_KEY não definida (o crawler local gratuito será utilizado automaticamente).")

    print("\n🛠️ GitHub CLI (`gh`) Obrigatório:")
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

    print("\n✅ Verificação concluída.")


if __name__ == "__main__":
    main()
