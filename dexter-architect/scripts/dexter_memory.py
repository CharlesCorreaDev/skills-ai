#!/usr/bin/env python3
"""Memória Episódica do Dexter Architect (sucessos, erros, causa-raiz e soluções)."""

import argparse
import datetime
import json
import math
import os
import pathlib
import re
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

SKILL_DIR = pathlib.Path(__file__).resolve().parent.parent
LEDGER_DIR = SKILL_DIR / ".dexter-memory"
LEDGER_FILE = LEDGER_DIR / "ledger.json"

ANSI_RE = re.compile(r"\x1b\[[0-9;?]*[ -/]*[@-~]")
CTRL_RE = re.compile(r"[\x00-\x08\x0b-\x1f\x7f-\x9f]")
SECRET_RE = re.compile(
    r"(-----BEGIN\s+[A-Z0-9 ]*PRIVATE KEY-----[\s\S]*?-----END\s+[A-Z0-9 ]*PRIVATE KEY-----|"
    r"-----BEGIN\s+[A-Z0-9 ]*PRIVATE KEY-----|"
    r"sk-[A-Za-z0-9_-]{20,}|gh[pousr]_[A-Za-z0-9]{30,}|glpat-[A-Za-z0-9_-]{20,}|"
    r"xox[baprs]-[0-9a-zA-Z-]{10,}|AIza[0-9A-Za-z_-]{35}|AKIA[0-9A-Z]{16}|"
    r"\beyJ[A-Za-z0-9_-]+\.eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\b|"
    r"https?://[^:\s/@]+:[^@\s]+@|"
    r"(?i:(?:password|passwd|pwd|senha|token|api[_-]?key|secret)\s*[:=]\s*['\"]?[^\s'\"]+)|"
    r"Bearer\s+[A-Za-z0-9._~+/=-]+)"
)


def sanitize_and_redact(text: str) -> str:
    clean = CTRL_RE.sub("", ANSI_RE.sub("", str(text)))
    return SECRET_RE.sub("[REDACTED]", clean)


def get_resource_budget() -> dict:
    logical_cpus = os.cpu_count() or 1
    total_ram_mb = 4096
    try:
        if sys.platform == "win32":
            out = subprocess.check_output(
                ["powershell", "-NoProfile", "-Command",
                 "(Get-CimInstance Win32_OperatingSystem).TotalVisibleMemorySize"],
                text=True, timeout=5
            ).strip()
            if out.isdigit():
                total_ram_mb = int(out) // 1024
        elif sys.platform == "darwin":
            out = subprocess.check_output(["sysctl", "-n", "hw.memsize"], text=True, timeout=5).strip()
            if out.isdigit():
                total_ram_mb = int(out) // (1024 * 1024)
        else:
            with open("/proc/meminfo", encoding="utf-8") as f:
                for line in f:
                    if line.startswith("MemTotal:"):
                        total_ram_mb = int(line.split()[1]) // 1024
                        break
    except Exception:
        pass

    max_workers = max(1, math.floor(logical_cpus * 0.35))
    max_ram_mb = max(512, math.floor(total_ram_mb * 0.35))
    return {
        "logical_cpus": logical_cpus,
        "total_ram_mb": total_ram_mb,
        "max_workers": max_workers,
        "max_ram_mb": max_ram_mb,
        "env_hints": {
            "MAKEFLAGS": f"-j{max_workers}",
            "GOMAXPROCS": str(max_workers),
            "NODE_OPTIONS": f"--max-old-space-size={max_ram_mb}",
        },
    }


def load_ledger() -> dict:
    if LEDGER_FILE.is_file():
        try:
            data = json.loads(LEDGER_FILE.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                return {
                    "successes": data["successes"] if isinstance(data.get("successes"), list) else [],
                    "errors": data["errors"] if isinstance(data.get("errors"), list) else [],
                }
        except Exception:
            pass
    return {"successes": [], "errors": []}


def save_ledger(data: dict) -> None:
    LEDGER_DIR.mkdir(parents=True, exist_ok=True)
    if os.name != "nt":
        os.chmod(LEDGER_DIR, 0o700)
    fd, tmp_path = tempfile.mkstemp(prefix=".ledger-", suffix=".tmp", dir=str(LEDGER_DIR))
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        if os.name != "nt":
            os.chmod(tmp_path, 0o600)
        os.replace(tmp_path, LEDGER_FILE)
    except Exception:
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)
        raise


def main() -> int:
    p = argparse.ArgumentParser(description="Dexter Architect — Memória Episódica & Hardware Budget (35%%)")
    sub = p.add_subparsers(dest="cmd", required=True)

    s_ok = sub.add_parser("log-success", help="Registrar sucesso reutilizável")
    s_ok.add_argument("--task", required=True)
    s_ok.add_argument("--approach", required=True)
    s_ok.add_argument("--result", required=True)

    s_err = sub.add_parser("log-error", help="Registrar erro, causa-raiz e solução")
    s_err.add_argument("--task", required=True)
    s_err.add_argument("--error", required=True)
    s_err.add_argument("--root-cause", required=True)
    s_err.add_argument("--fix", required=True)

    s_find = sub.add_parser("search", help="Buscar sucessos e erros anteriores por palavra-chave")
    s_find.add_argument("query")

    sub.add_parser("stats", help="Estatísticas da memória")
    sub.add_parser("resource-budget", help="Calcula teto dinâmico de 35%% CPU e RAM")

    args = p.parse_args()

    if args.cmd == "resource-budget":
        print(json.dumps(get_resource_budget(), indent=2, ensure_ascii=False))
        return 0

    data = load_ledger()
    ts = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")

    if args.cmd == "log-success":
        entry = {
            "timestamp": ts,
            "task": sanitize_and_redact(args.task),
            "approach": sanitize_and_redact(args.approach),
            "result": sanitize_and_redact(args.result),
        }
        data["successes"].append(entry)
        save_ledger(data)
        print(json.dumps({"logged": "success", **entry}, indent=2, ensure_ascii=False))
        return 0

    if args.cmd == "log-error":
        entry = {
            "timestamp": ts,
            "task": sanitize_and_redact(args.task),
            "error": sanitize_and_redact(args.error),
            "root_cause": sanitize_and_redact(args.root_cause),
            "fix": sanitize_and_redact(args.fix),
        }
        data["errors"].append(entry)
        save_ledger(data)
        print(json.dumps({"logged": "error", **entry}, indent=2, ensure_ascii=False))
        return 0

    if args.cmd == "search":
        q = sanitize_and_redact(args.query).strip().lower()
        if not q:
            print(json.dumps({"query": "", "successes": [], "errors": []}, indent=2, ensure_ascii=False))
            return 0
        hits_ok = [e for e in data["successes"] if q in json.dumps(e, ensure_ascii=False).lower()]
        hits_err = [e for e in data["errors"] if q in json.dumps(e, ensure_ascii=False).lower()]
        print(json.dumps({"query": q, "successes": hits_ok, "errors": hits_err}, indent=2, ensure_ascii=False))
        return 0

    if args.cmd == "stats":
        print(json.dumps({
            "successes": len(data["successes"]),
            "errors": len(data["errors"]),
            "ledger_path": str(LEDGER_FILE),
        }, indent=2, ensure_ascii=False))
        return 0

    return 1


if __name__ == "__main__":
    sys.exit(main())
