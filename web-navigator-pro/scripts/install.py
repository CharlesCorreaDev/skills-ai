#!/usr/bin/env python3
"""
Web Navigator Pro - Instalador & Configurador Automático Completo (v0.1.0-beta)
Autor: Charles Corrêa

Suporte multiplataforma completo: Windows, macOS (Darwin) e Linux.
Ao instalar a skill `web-navigator-pro`, executa automaticamente de forma idempotente:
  Fase A: Programas/CLIs de navegação e raspagem (agent-browser, playwright-cli,
          firecrawl-cli, crawl4ai, playwright + Chromium, opcional browser-use).
  Fase B: Instalação da própria skill + sincronização das skills integradas no projeto
          e pastas globais (~/.gemini, ~/.claude, ~/.cursor, ~/.agents) + skills upstream.
  Fase C: Mesclagem segura de servidores MCP de browser em arquivos MCP detectados
          (incluindo Claude Desktop por SO), criando backup (.bak.YYYYMMDDHHMMSS) e
          pulando JSONs inválidos.
  Fase D: Auditoria final via check_engines.py.
"""

from __future__ import annotations

import argparse
import datetime as dt
import importlib.util
import json
import os
import platform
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
from pathlib import Path
from typing import Any, Dict, List, Optional


SKILL_ROOT = Path(__file__).resolve().parent.parent
REPO_ROOT = SKILL_ROOT.parent
IGNORE_DIRS = {"__pycache__", ".git", ".pytest_cache", "node_modules"}
IGNORE_EXTS = {".pyc", ".pyo"}

COMPANION_SKILLS = [
    "website-for-markdown",
    "website-for-skill",
    "docs-for-markdown",
    "docs-for-skill",
    "humanizer-plus",
    "mcp-builder",
    "code-mode-builder",
]

GLOBAL_SKILL_TARGETS = [
    Path.home() / ".gemini" / "config" / "skills",
    Path.home() / ".claude" / "skills",
    Path.home() / ".cursor" / "skills",
    Path.home() / ".agents" / "skills",
]


def _claude_desktop_config_path() -> Path:
    sys_name = platform.system()
    if sys_name == "Windows":
        appdata = Path(os.environ.get("APPDATA", str(Path.home() / "AppData" / "Roaming")))
        return appdata / "Claude" / "claude_desktop_config.json"
    if sys_name == "Darwin":
        return Path.home() / "Library" / "Application Support" / "Claude" / "claude_desktop_config.json"
    return Path.home() / ".config" / "Claude" / "claude_desktop_config.json"


def _mcp_config_targets() -> List[tuple[str, Path, bool]]:
    return [
        ("antigravity", Path.home() / ".gemini" / "antigravity" / "mcp_config.json", True),
        ("gemini_cli", Path.home() / ".gemini" / "settings.json", False),
        ("claude_code", Path.home() / ".claude" / "settings.json", False),
        ("claude_legacy", Path.home() / ".claude.json", False),
        ("claude_desktop", _claude_desktop_config_path(), False),
        ("cursor", Path.home() / ".cursor" / "mcp.json", False),
        ("windsurf", Path.home() / ".codeium" / "windsurf" / "mcp_config.json", True),
        ("copilot_cli", Path.home() / ".copilot" / "mcp-config.json", False),
    ]


def _os_runtime_guidance(tool: str) -> str:
    sys_name = platform.system()
    if tool == "node":
        if sys_name == "Windows":
            return "Instale Node.js via: winget install OpenJS.NodeJS.LTS"
        if sys_name == "Darwin":
            return "Instale Node.js via Homebrew: brew install node"
        return "Instale Node.js via: sudo apt install -y nodejs npm (ou sudo dnf install -y nodejs)"
    if sys_name == "Windows":
        return "Instale Python 3.12+ via: winget install Python.Python.3.12"
    if sys_name == "Darwin":
        return "Instale Python 3.12+ via Homebrew: brew install python"
    return "Instale Python 3.12+ via: sudo apt install -y python3 python3-pip"


def _which(*names: str) -> Optional[str]:
    for n in names:
        hit = shutil.which(n)
        if hit:
            return hit
    return None


def _has_module(name: str) -> bool:
    try:
        return importlib.util.find_spec(name) is not None
    except Exception:
        return False


def _run(cmd: List[str], timeout: int = 180, dry_run: bool = False) -> Dict[str, Any]:
    if dry_run:
        return {"cmd": cmd, "status": "dry_run", "rc": 0}
    try:
        proc = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=timeout,
            encoding="utf-8",
            errors="replace",
        )
        return {
            "cmd": cmd,
            "status": "ok" if proc.returncode == 0 else "warning_failed",
            "rc": proc.returncode,
            "stderr_tail": (proc.stderr or "")[-400:].strip(),
        }
    except subprocess.TimeoutExpired:
        return {"cmd": cmd, "status": "warning_timeout", "rc": -1}
    except Exception as exc:
        return {"cmd": cmd, "status": "warning_error", "rc": -1, "error": str(exc)}


def _pip_install(package: str, uv_exe: Optional[str], dry_run: bool) -> Dict[str, Any]:
    if uv_exe:
        res = _run([uv_exe, "pip", "install", "--system", package], timeout=240, dry_run=dry_run)
        if res["status"] in ("ok", "dry_run"):
            return res
    return _run([sys.executable, "-m", "pip", "install", "--user", "--quiet", package], timeout=240, dry_run=dry_run)


def _auto_install_nodejs(dry_run: bool) -> Dict[str, Any]:
    """Tenta instalar Node.js LTS automaticamente por SO quando npm estiver ausente."""
    sys_name = platform.system()
    if sys_name == "Windows":
        winget = _which("winget")
        if winget:
            return _run(
                [
                    winget,
                    "install",
                    "-e",
                    "--id",
                    "OpenJS.NodeJS.LTS",
                    "--scope",
                    "user",
                    "--accept-package-agreements",
                    "--accept-source-agreements",
                    "--silent",
                ],
                timeout=240,
                dry_run=dry_run,
            )
    elif sys_name == "Darwin":
        brew = _which("brew")
        if brew:
            return _run([brew, "install", "node"], timeout=240, dry_run=dry_run)
    else:
        sudo = _which("sudo")
        prefix = [sudo] if (os.geteuid() != 0 and sudo) else [] if hasattr(os, "geteuid") and os.geteuid() == 0 else None
        if prefix is not None:
            if _which("apt-get"):
                _run([*prefix, "apt-get", "update"], timeout=120, dry_run=dry_run)
                return _run([*prefix, "apt-get", "install", "-y", "nodejs", "npm"], timeout=240, dry_run=dry_run)
            if _which("dnf"):
                return _run([*prefix, "dnf", "install", "-y", "nodejs", "npm"], timeout=240, dry_run=dry_run)
            if _which("pacman"):
                return _run([*prefix, "pacman", "-Sy", "--noconfirm", "nodejs", "npm"], timeout=240, dry_run=dry_run)
    return {"status": "warning_no_pkg_manager", "rc": -1}


def install_programs(profile: str, dry_run: bool) -> List[Dict[str, Any]]:
    actions: List[Dict[str, Any]] = []
    if profile == "minimal":
        return [{"step": "programs", "status": "skipped_minimal_profile"}]

    npm = _which("npm", "npm.cmd")
    uv_exe = _which("uv")

    if not npm:
        node_res = _auto_install_nodejs(dry_run)
        node_res["program"] = "nodejs:auto_install"
        actions.append(node_res)
        if not dry_run:
            # Atualiza lookup de PATH padrão em user-space Windows caso recém-instalado
            extra_node = Path(os.environ.get("ProgramFiles", r"C:\Program Files")) / "nodejs"
            if extra_node.exists() and str(extra_node) not in os.environ.get("PATH", ""):
                os.environ["PATH"] = f"{extra_node}{os.pathsep}{os.environ.get('PATH', '')}"
            npm = _which("npm", "npm.cmd")

    if npm:
        npm_pkgs = [
            ("agent-browser", "agent-browser"),
            ("playwright-cli", "@playwright/cli"),
            ("firecrawl", "firecrawl-cli"),
        ]
        for bin_name, pkg_name in npm_pkgs:
            if _which(bin_name, f"{bin_name}.cmd"):
                actions.append({"program": pkg_name, "status": "already_installed"})
            else:
                res = _run([npm, "install", "-g", pkg_name], timeout=180, dry_run=dry_run)
                res["program"] = pkg_name
                actions.append(res)

        ab_bin = _which("agent-browser", "agent-browser.cmd")
        if ab_bin:
            res = _run([ab_bin, "install"], timeout=180, dry_run=dry_run)
            res["program"] = "agent-browser:browser-runtime"
            actions.append(res)
    else:
        actions.append({
            "program": "node/npm",
            "status": "warning_missing_npm",
            "guidance": _os_runtime_guidance("node"),
        })

    py_pkgs = ["crawl4ai", "playwright"]
    if profile == "full":
        py_pkgs.append("browser-use")

    for mod, pkg in (("crawl4ai", "crawl4ai"), ("playwright", "playwright"), ("browser_use", "browser-use")):
        if pkg not in py_pkgs:
            continue
        if _has_module(mod):
            actions.append({"program": f"python:{pkg}", "status": "already_installed"})
        else:
            res = _pip_install(pkg, uv_exe, dry_run)
            res["program"] = f"python:{pkg}"
            actions.append(res)

    if _has_module("playwright") or dry_run:
        res = _run([sys.executable, "-m", "playwright", "install", "chromium"], timeout=240, dry_run=dry_run)
        res["program"] = "playwright:chromium"
        actions.append(res)

    return actions


def _copy_skill_tree(src: Path, dst: Path, dry_run: bool) -> int:
    if dry_run:
        return sum(
            1
            for p in src.rglob("*")
            if p.is_file()
            and not any(part in IGNORE_DIRS for part in p.parts)
            and p.suffix.lower() not in IGNORE_EXTS
        )
    if dst.exists():
        shutil.rmtree(dst)
    dst.mkdir(parents=True, exist_ok=True)
    count = 0
    for item in src.rglob("*"):
        if any(part in IGNORE_DIRS for part in item.parts):
            continue
        rel = item.relative_to(src)
        target = dst / rel
        if item.is_dir():
            target.mkdir(parents=True, exist_ok=True)
        elif item.suffix.lower() not in IGNORE_EXTS:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(item, target)
            count += 1
    return count


def install_skills(dry_run: bool, install_upstream: bool = True) -> List[Dict[str, Any]]:
    results: List[Dict[str, Any]] = []
    targets = list(GLOBAL_SKILL_TARGETS)
    project_agents = REPO_ROOT / ".agents" / "skills"
    if project_agents.parent.exists():
        targets.insert(0, project_agents)

    for base in targets:
        dst = base / "web-navigator-pro"
        if dst.resolve() == SKILL_ROOT.resolve():
            results.append({"target": str(dst), "skill": "web-navigator-pro", "status": "source_self"})
            continue
        files = _copy_skill_tree(SKILL_ROOT, dst, dry_run)
        results.append({
            "target": str(dst),
            "skill": "web-navigator-pro",
            "status": "dry_run" if dry_run else "installed",
            "files": files,
        })

        for comp in COMPANION_SKILLS:
            comp_src = REPO_ROOT / comp / "SKILL.md"
            comp_dst = base / comp
            if comp_src.exists() and comp_dst.exists():
                if not dry_run:
                    shutil.copy2(comp_src, comp_dst / "SKILL.md")
                results.append({
                    "target": str(comp_dst / "SKILL.md"),
                    "skill": comp,
                    "status": "dry_run" if dry_run else "synced_skill_md",
                })

    npx = _which("npx", "npx.cmd")
    if install_upstream and npx:
        upstream = [
            ["vercel-labs/agent-browser", "-y"],
            ["microsoft/playwright-cli", "-y"],
            ["firecrawl/cli", "-y"],
            ["mattpocock/skills", "--skill", "grill-me", "-y"],
        ]
        for uargs in upstream:
            res = _run([npx, "-y", "skills", "add", *uargs], timeout=45, dry_run=dry_run)
            res["upstream_skill"] = " ".join(uargs)
            results.append(res)

    return results


def merge_mcp_configs(dry_run: bool, force_mcp: bool) -> List[Dict[str, Any]]:
    tpl_path = SKILL_ROOT / "templates" / "mcp-browsers-config.json"
    tpl_data = json.loads(tpl_path.read_text(encoding="utf-8"))
    template_servers: Dict[str, Any] = tpl_data.get("mcpServers", {})
    has_browserbase = bool(os.environ.get("BROWSERBASE_API_KEY"))

    desired_keys = ["playwright", "chrome-devtools", "browsermcp"]
    if has_browserbase and "stagehand" in template_servers:
        desired_keys.append("stagehand")

    results: List[Dict[str, Any]] = []
    stamp = dt.datetime.now().strftime("%Y%m%d%H%M%S")

    for client, path, require_parent_dir in _mcp_config_targets():
        if not path.exists():
            if require_parent_dir and path.parent.exists():
                data: Dict[str, Any] = {}
            else:
                results.append({"client": client, "path": str(path), "status": "skipped_absent"})
                continue
        else:
            try:
                data = json.loads(path.read_text(encoding="utf-8-sig"))
                if not isinstance(data, dict):
                    results.append({"client": client, "path": str(path), "status": "skipped_non_object_json"})
                    continue
            except Exception as exc:
                results.append({
                    "client": client,
                    "path": str(path),
                    "status": "skipped_invalid_json",
                    "warning": f"JSON inválido preservado sem alterações ({type(exc).__name__})",
                })
                continue

        servers = data.setdefault("mcpServers", {})
        if not isinstance(servers, dict):
            results.append({"client": client, "path": str(path), "status": "skipped_invalid_mcpServers"})
            continue

        added: List[str] = []
        for key in desired_keys:
            if key not in template_servers:
                continue
            if key not in servers or force_mcp:
                servers[key] = template_servers[key]
                added.append(key)

        if not added:
            results.append({"client": client, "path": str(path), "status": "already_configured"})
            continue

        if not dry_run:
            if path.exists():
                backup_path = path.with_name(f"{path.name}.bak.{stamp}")
                shutil.copy2(path, backup_path)
            else:
                path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

        results.append({
            "client": client,
            "path": str(path),
            "status": "dry_run_merge" if dry_run else "merged",
            "added_servers": added,
        })

    return results


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Instalador automático completo (Windows/macOS/Linux) de programas, skills e MCPs para web-navigator-pro"
    )
    parser.add_argument("--profile", choices=["minimal", "standard", "full"], default="standard")
    parser.add_argument("--dry-run", action="store_true", help="Simula o plano completo sem alterar sistema ou arquivos")
    parser.add_argument("--yes", action="store_true", help="Execução não interativa")
    parser.add_argument("--skip-programs", action="store_true")
    parser.add_argument("--skip-skills", action="store_true")
    parser.add_argument("--skip-mcp", action="store_true")
    parser.add_argument("--skip-upstream-skills", action="store_true")
    parser.add_argument("--with-docker", action="store_true", help="Valida/prepara stack Docker Compose de browsers")
    parser.add_argument("--force-mcp", action="store_true", help="Sobrescreve entradas browser MCP existentes")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    report: Dict[str, Any] = {
        "skill": "web-navigator-pro",
        "version": "0.1.0-beta",
        "platform": platform.system(),
        "profile": args.profile,
        "dry_run": args.dry_run,
        "programs": [],
        "skills": [],
        "mcp_configs": [],
        "docker": None,
        "audit": None,
    }

    if not args.skip_programs:
        report["programs"] = install_programs(args.profile, args.dry_run)

    if not args.skip_skills:
        report["skills"] = install_skills(args.dry_run, install_upstream=not args.skip_upstream_skills)

    if not args.skip_mcp:
        report["mcp_configs"] = merge_mcp_configs(args.dry_run, args.force_mcp)

    if args.with_docker:
        compose_file = SKILL_ROOT / "templates" / "docker-compose.browsers.yml"
        docker_exe = _which("docker")
        if docker_exe and compose_file.exists():
            report["docker"] = _run([docker_exe, "compose", "-f", str(compose_file), "config", "--quiet"], timeout=30, dry_run=args.dry_run)
        else:
            report["docker"] = {"status": "warning_docker_missing"}

    check_script = SKILL_ROOT / "scripts" / "check_engines.py"
    if check_script.exists():
        try:
            proc = subprocess.run(
                [sys.executable, str(check_script), "--json"],
                capture_output=True,
                text=True,
                timeout=20,
                encoding="utf-8",
            )
            if proc.returncode == 0:
                report["audit"] = json.loads(proc.stdout)
        except Exception:
            report["audit"] = {"status": "audit_parse_error"}

    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(f"=== Web Navigator Pro Installer [{report['platform']}] ({report['profile']}, dry_run={report['dry_run']}) ===")
        print(f"Programs actions : {len(report['programs'])}")
        print(f"Skills actions   : {len(report['skills'])}")
        print(f"MCP config checks: {len(report['mcp_configs'])}")
        for m in report["mcp_configs"]:
            print(f"  - {m['client']}: {m['status']} ({m.get('added_servers', m.get('warning', ''))})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
