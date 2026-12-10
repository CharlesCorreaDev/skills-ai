#!/usr/bin/env python3
"""
Code Mode Diagnostics
Checks Node.js, Python, uv and sandbox runtimes available on the host machine.
"""

import sys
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

def check_command(cmd, name):
    path = shutil.which(cmd)
    if path:
        try:
            ver = subprocess.run([cmd, "--version"], capture_output=True, text=True, timeout=5)
            version_str = ver.stdout.strip() or ver.stderr.strip()
            print(f"✅ [OK] {name}: {version_str} ({path})")
            return True
        except Exception:
            print(f"✅ [OK] {name}: Found at {path}")
            return True
    else:
        print(f"⚠️ [NOT FOUND] {name} is not on system PATH.")
        return False

def main():
    print("=" * 65)
    print("  ⚡ CODE MODE BUILDER — RUNTIME DIAGNOSTICS")
    print("=" * 65)
    print("\n🔍 Checking Language Runtimes & Package Managers:")
    
    node_ok = check_command("node", "Node.js (V8 Runtime)")
    py_ok = check_command("python", "Python 3")
    uv_ok = check_command("uv", "Astral uv")
    cargo_ok = check_command("cargo", "Rust Cargo")
    docker_ok = check_command("docker", "Docker Engine (Container Isolation)")
    
    print("\n📦 Verdict / Veredito:")
    if node_ok or py_ok:
        print("🎉 [READY] O ambiente possui os requisitos mínimos para executar Code Mode.")
    else:
        print("❌ [INCOMPLETE] Instale Node.js ou Python para habilitar sandboxes de Code Mode.")

if __name__ == "__main__":
    main()

