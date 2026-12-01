#!/usr/bin/env python3
"""
Web Navigator Pro - Auditoria de Motores & Servidores MCP (v0.1.0-beta)
Autor: Charles Corrêa

Suporte multiplataforma completo: Windows, macOS (Darwin) e Linux.
Inventaria runtimes, CLIs das Camadas 1-4, Chrome/Chromium + porta CDP 9222 e
servidores MCP configurados (sem expor tokens ou segredos).
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
import platform
import shutil
import socket
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional


BROWSER_MCP_KEYS = ("playwright", "chrome-devtools", "browsermcp", "stagehand", "browse")


def get_claude_desktop_config_path(system_name: Optional[str] = None) -> Path:
    """Retorna o caminho canônico do Claude Desktop conforme o sistema operacional."""
    sys_name = system_name or platform.system()
    if sys_name == "Windows":
        appdata = Path(os.environ.get("APPDATA", str(Path.home() / "AppData" / "Roaming")))
        return appdata / "Claude" / "claude_desktop_config.json"
    if sys_name == "Darwin":
        return Path.home() / "Library" / "Application Support" / "Claude" / "claude_desktop_config.json"
    return Path.home() / ".config" / "Claude" / "claude_desktop_config.json"


def get_known_mcp_configs() -> List[tuple[str, Path]]:
    return [
        ("antigravity", Path.home() / ".gemini" / "antigravity" / "mcp_config.json"),
        ("gemini_cli", Path.home() / ".gemini" / "settings.json"),
        ("claude_code", Path.home() / ".claude" / "settings.json"),
        ("claude_legacy", Path.home() / ".claude.json"),
        ("claude_desktop", get_claude_desktop_config_path()),
        ("cursor", Path.home() / ".cursor" / "mcp.json"),
        ("windsurf", Path.home() / ".codeium" / "windsurf" / "mcp_config.json"),
        ("copilot_cli", Path.home() / ".copilot" / "mcp-config.json"),
    ]


def which_bin(*candidates: str) -> str | None:
    """Resolve o primeiro executável disponível no PATH (inclusive shims Windows)."""
    for name in candidates:
        found = shutil.which(name)
        if found:
            return found
    return None


def detect_chrome_binary(system_name: Optional[str] = None) -> Optional[str]:
    """Detecta binário Chrome/Chromium instalado no Windows, macOS ou Linux."""
    sys_name = system_name or platform.system()
    if sys_name == "Windows":
        candidates = [
            os.path.expandvars(r"%ProgramFiles%\Google\Chrome\Application\chrome.exe"),
            os.path.expandvars(r"%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe"),
            os.path.expandvars(r"%LocalAppData%\Google\Chrome\Application\chrome.exe"),
            os.path.expandvars(r"%ProgramFiles%\Chromium\Application\chrome.exe"),
        ]
        for p in candidates:
            if p and Path(p).exists():
                return p
        return which_bin("chrome", "chrome.exe", "msedge.exe")
    if sys_name == "Darwin":
        candidates = [
            "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
            "/Applications/Chromium.app/Contents/MacOS/Chromium",
            str(Path.home() / "Applications" / "Google Chrome.app" / "Contents" / "MacOS" / "Google Chrome"),
        ]
        for p in candidates:
            if Path(p).exists():
                return p
        return which_bin("google-chrome", "chromium")
    return which_bin("google-chrome", "google-chrome-stable", "chromium", "chromium-browser")


def get_cdp_launch_command(cdp_port: int, chrome_bin: Optional[str], system_name: Optional[str] = None) -> str:
    """Retorna comando pronto para abrir navegador visível com porta CDP ativa."""
    sys_name = system_name or platform.system()
    if sys_name == "Windows":
        exe = chrome_bin or r"C:\Program Files\Google\Chrome\Application\chrome.exe"
        return f'"{exe}" --remote-debugging-port={cdp_port} --user-data-dir="%TEMP%\\chrome-cdp-{cdp_port}"'
    if sys_name == "Darwin":
        exe = chrome_bin or "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
        return f'"{exe}" --remote-debugging-port={cdp_port} --user-data-dir="/tmp/chrome-cdp-{cdp_port}"'
    exe = chrome_bin or "google-chrome"
    return f'"{exe}" --remote-debugging-port={cdp_port} --user-data-dir="/tmp/chrome-cdp-{cdp_port}"'


def has_py_module(module_name: str) -> bool:
    """Verifica disponibilidade de módulo Python sem executá-lo."""
    try:
        return importlib.util.find_spec(module_name) is not None
    except Exception:
        return False


def check_tcp_port(host: str, port: int, timeout: float = 0.3) -> bool:
    """Testa conectividade TCP rápida (ex.: Chrome DevTools --remote-debugging-port)."""
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except OSError:
        return False


def audit_mcp_configs() -> List[Dict[str, Any]]:
    """Audita arquivos de configuração MCP listando apenas nomes dos servidores configurados."""
    results: List[Dict[str, Any]] = []
    for label, path in get_known_mcp_configs():
        entry: Dict[str, Any] = {
            "client": label,
            "path": str(path),
            "exists": path.exists(),
            "valid_json": False,
            "servers": [],
            "browser_servers": [],
        }
        if path.exists():
            try:
                raw = path.read_text(encoding="utf-8-sig")
                data = json.loads(raw)
                entry["valid_json"] = True
                servers = data.get("mcpServers", {}) if isinstance(data, dict) else {}
                if isinstance(servers, dict):
                    names = sorted(str(k) for k in servers.keys())
                    entry["servers"] = names
                    entry["browser_servers"] = [
                        n for n in names if any(b in n.lower() for b in BROWSER_MCP_KEYS)
                    ]
            except Exception as exc:
                entry["error"] = f"{type(exc).__name__}"
        results.append(entry)
    return results


def collect_inventory(cdp_port: int = 9222) -> Dict[str, Any]:
    """Coleta inventário completo across runtimes e camadas 1 a 4."""
    sys_name = platform.system()
    runtimes = {
        "python": sys.executable,
        "pip": which_bin("pip", "pip3"),
        "uv": which_bin("uv"),
        "node": which_bin("node"),
        "npm": which_bin("npm", "npm.cmd"),
        "npx": which_bin("npx", "npx.cmd"),
        "git": which_bin("git"),
        "docker": which_bin("docker"),
        "curl": which_bin("curl"),
    }

    layer1 = {
        "curl": bool(runtimes["curl"]),
        "firecrawl_cli": which_bin("firecrawl", "firecrawl.cmd"),
        "crawl4ai_py": has_py_module("crawl4ai"),
    }

    layer2 = {
        "agent_browser": which_bin("agent-browser", "agent-browser.cmd"),
        "playwright_cli": which_bin("playwright-cli", "playwright-cli.cmd"),
        "playwright": which_bin("playwright", "playwright.cmd"),
        "playwright_py": has_py_module("playwright"),
        "dev_browser": which_bin("dev-browser", "dev-browser.cmd"),
    }

    chrome_bin = detect_chrome_binary(sys_name)
    cdp_cmd = get_cdp_launch_command(cdp_port, chrome_bin, sys_name)
    mcp_configs = audit_mcp_configs()
    configured_browser_mcps = sorted(
        {
            srv
            for cfg in mcp_configs
            for srv in cfg.get("browser_servers", [])
        }
    )

    layer3 = {
        "chrome_binary": chrome_bin,
        "cdp_port": cdp_port,
        "cdp_open": check_tcp_port("127.0.0.1", cdp_port),
        "cdp_launch_command": cdp_cmd,
        "configured_browser_mcps": configured_browser_mcps,
        "mcp_configs": mcp_configs,
    }

    layer4 = {
        "lightpanda": which_bin("lightpanda"),
        "docker": bool(runtimes["docker"]),
        "browser_use_py": has_py_module("browser_use"),
    }

    recommendations: List[str] = []
    if not layer2["agent_browser"]:
        recommendations.append("Instale Vercel Agent Browser: npm install -g agent-browser")
    if not layer1["crawl4ai_py"]:
        recommendations.append("Instale Crawl4AI: pip install crawl4ai")
    if not configured_browser_mcps:
        recommendations.append("Configure @playwright/mcp / chrome-devtools-mcp via scripts/install.py")

    return {
        "skill": "web-navigator-pro",
        "version": "0.1.0-beta",
        "platform": sys_name,
        "os": os.name,
        "runtimes": {k: bool(v) for k, v in runtimes.items()},
        "runtime_paths": runtimes,
        "layers": {
            "layer1_read_scrape": layer1,
            "layer2_compact_cli": layer2,
            "layer3_mcp_session": layer3,
            "layer4_light_docker_autonomous": layer4,
        },
        "recommendations": recommendations,
    }


def render_table(inv: Dict[str, Any]) -> str:
    """Formata saída legível em terminal."""
    lines: List[str] = [
        f"=== Web Navigator Pro v0.1.0-beta :: Engine Audit ({inv['platform']}) ===",
        "",
        "[Runtimes]",
    ]
    for name, ok in inv["runtimes"].items():
        lines.append(f"  - {name:<14}: {'OK' if ok else 'MISSING'}")

    l1 = inv["layers"]["layer1_read_scrape"]
    l2 = inv["layers"]["layer2_compact_cli"]
    l3 = inv["layers"]["layer3_mcp_session"]
    l4 = inv["layers"]["layer4_light_docker_autonomous"]

    lines.extend([
        "",
        "[Layer 1 - Read & Scraping]",
        f"  - curl          : {'OK' if l1['curl'] else 'MISSING'}",
        f"  - firecrawl CLI : {'OK' if l1['firecrawl_cli'] else 'MISSING'}",
        f"  - crawl4ai (py) : {'OK' if l1['crawl4ai_py'] else 'MISSING'}",
        "",
        "[Layer 2 - Compact Browser CLIs]",
        f"  - agent-browser : {'OK' if l2['agent_browser'] else 'MISSING'}",
        f"  - playwright-cli: {'OK' if l2['playwright_cli'] else 'MISSING'}",
        f"  - playwright    : {'OK' if l2['playwright'] or l2['playwright_py'] else 'MISSING'}",
        f"  - dev-browser   : {'OK' if l2['dev_browser'] else 'MISSING'}",
        "",
        "[Layer 3 - MCP & Real User Session]",
        f"  - Chrome binary : {l3['chrome_binary'] or 'NOT FOUND'}",
        f"  - Chrome CDP :{l3['cdp_port']} : {'OPEN' if l3['cdp_open'] else 'CLOSED'}",
        f"  - Launch CDP    : {l3['cdp_launch_command']}",
        f"  - Browser MCPs  : {', '.join(l3['configured_browser_mcps']) or '(none)'}",
    ])
    for cfg in l3["mcp_configs"]:
        if cfg["exists"]:
            status = "valid" if cfg["valid_json"] else f"invalid({cfg.get('error', 'json')})"
            lines.append(
                f"    * {cfg['client']} [{status}] -> {', '.join(cfg['servers']) or '(empty)'}"
            )

    lines.extend([
        "",
        "[Layer 4 - Light / Docker / Autonomous]",
        f"  - lightpanda    : {'OK' if l4['lightpanda'] else 'MISSING'}",
        f"  - docker        : {'OK' if l4['docker'] else 'MISSING'}",
        f"  - browser_use   : {'OK' if l4['browser_use_py'] else 'MISSING'}",
    ])
    if inv["recommendations"]:
        lines.append("")
        lines.append("[Recommendations]")
        for rec in inv["recommendations"]:
            lines.append(f"  * {rec}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Audita motores e MCPs da skill web-navigator-pro")
    parser.add_argument("--json", action="store_true", help="Emite relatório estruturado em JSON")
    parser.add_argument("--cdp-port", type=int, default=9222, help="Porta CDP do Chrome (padrão: 9222)")
    args = parser.parse_args()

    inv = collect_inventory(cdp_port=args.cdp_port)
    if args.json:
        print(json.dumps(inv, indent=2, ensure_ascii=False))
    else:
        print(render_table(inv))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
