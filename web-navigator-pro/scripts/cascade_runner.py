#!/usr/bin/env python3
"""
Web Navigator Pro - Executor de Cascata de Leitura & Raspagem (v0.1.0-beta)
Autor: Charles Corrêa

Executa motores de Camada 1 e Camada 2 em ordem de menor custo de tokens.
Para IMEDIATAMENTE (código de saída 42, status BLOCKED_HUMAN_REQUIRED) ao detectar
qualquer CAPTCHA, desafio anti-bot (Turnstile/reCAPTCHA/hCaptcha/DataDome) ou 2FA,
proibindo tentativas de evasão ou bypass.
"""

from __future__ import annotations

import argparse
import html
import ipaddress
import json
import re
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
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


EXIT_OK = 0
EXIT_ESCALATE_MCP = 2
EXIT_BLOCKED_HUMAN = 42

DEFAULT_ENGINES = ("http_markdown", "jina", "firecrawl", "agent_browser", "playwright_cli")
MIN_USEFUL_CHARS = 120

CHALLENGE_MARKERS = (
    "cf-turnstile",
    "challenges.cloudflare.com",
    "g-recaptcha",
    "h-captcha",
    "hcaptcha",
    "datadome",
    "verify you are human",
    "just a moment...",
    "enable javascript and cookies to continue",
    "captcha",
)


class _MarkdownHTMLParser(HTMLParser):
    """Converte HTML básico em texto/Markdown limpo removendo scripts e estilos."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self._skip_depth = 0
        self._chunks: List[str] = []
        self._link_href: Optional[str] = None
        self._link_text: List[str] = []

    def handle_starttag(self, tag: str, attrs: List[Tuple[str, Optional[str]]]) -> None:
        t = tag.lower()
        if t in ("script", "style", "noscript", "svg", "template"):
            self._skip_depth += 1
            return
        if self._skip_depth:
            return
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        if t in ("h1", "h2", "h3", "h4"):
            level = "#" * int(t[1])
            self._chunks.append(f"\n\n{level} ")
        elif t in ("p", "div", "section", "article", "li", "tr", "br"):
            prefix = "- " if t == "li" else ""
            self._chunks.append(f"\n{prefix}")
        elif t == "a" and attr_map.get("href"):
            self._link_href = attr_map["href"]
            self._link_text = []

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t in ("script", "style", "noscript", "svg", "template"):
            if self._skip_depth > 0:
                self._skip_depth -= 1
            return
        if self._skip_depth:
            return
        if t == "a" and self._link_href is not None:
            label = "".join(self._link_text).strip()
            href = self._link_href
            self._link_href = None
            self._link_text = []
            if label:
                self._chunks.append(f"[{label}]({href})")

    def handle_data(self, data: str) -> None:
        if self._skip_depth:
            return
        if self._link_href is not None:
            self._link_text.append(data)
        else:
            self._chunks.append(data)

    def markdown(self) -> str:
        raw = html.unescape("".join(self._chunks))
        raw = re.sub(r"[ \t]+", " ", raw)
        raw = re.sub(r"\n{3,}", "\n\n", raw)
        return "\n".join(line.strip() for line in raw.splitlines()).strip()


def html_to_markdown(raw_html: str) -> str:
    parser = _MarkdownHTMLParser()
    parser.feed(raw_html)
    parser.close()
    return parser.markdown()


def is_local_host(url: str) -> bool:
    """Retorna True para localhost, loopbacks, IPs privados/link-local ou domínios .local."""
    import socket
    parsed = urllib.parse.urlparse(url)
    host = (parsed.hostname or "").lower()
    if not host or host in ("localhost", "::1") or host.endswith(".local"):
        return True
    try:
        ip_obj = ipaddress.ip_address(host)
        return ip_obj.is_private or ip_obj.is_loopback or ip_obj.is_link_local or ip_obj.is_reserved or ip_obj.is_multicast
    except ValueError:
        try:
            for info in socket.getaddrinfo(host, None):
                resolved = ipaddress.ip_address(info[4][0])
                if resolved.is_private or resolved.is_loopback or resolved.is_link_local or resolved.is_reserved or resolved.is_multicast:
                    return True
        except OSError:
            return False
        return False


def detect_challenge(
    status_code: Optional[int],
    body: str,
    headers: Optional[Dict[str, str]] = None,
) -> Optional[str]:
    """Detecta barreiras humanas/anti-bot. Qualquer ocorrência exige parada imediata (exit 42)."""
    low = (body or "").lower()
    hdrs = {k.lower(): v.lower() for k, v in (headers or {}).items()}

    for marker in CHALLENGE_MARKERS:
        if marker in low:
            return f"Detected challenge marker '{marker}'"

    if status_code in (403, 429, 503):
        if "cf-mitigated" in hdrs or "cloudflare" in hdrs.get("server", ""):
            return f"HTTP {status_code} anti-bot/WAF challenge"
        if any(tok in low for tok in ("access denied", "attention required", "robot", "human")):
            return f"HTTP {status_code} verification gate"

    return None


def _http_fetch(url: str, timeout: int) -> Tuple[int, Dict[str, str], str]:
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme not in ("http", "https"):
        raise ValueError(f"Esquema de URL não permitido: {parsed.scheme}")
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "WebNavigatorPro/0.1.0-beta (Compliance-First Reader)",
            "Accept": "text/html,application/xhtml+xml,text/markdown,text/plain;q=0.9,*/*;q=0.8",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            status = getattr(resp, "status", 200)
            hdrs = {k: v for k, v in resp.headers.items()}
            charset = resp.headers.get_content_charset() or "utf-8"
            body = resp.read().decode(charset, errors="replace")
            return status, hdrs, body
    except urllib.error.HTTPError as err:
        hdrs = {k: v for k, v in (err.headers.items() if err.headers else [])}
        body = err.read().decode("utf-8", errors="replace") if err.fp else ""
        return err.code, hdrs, body


def _which(*names: str) -> Optional[str]:
    for n in names:
        hit = shutil.which(n)
        if hit:
            return hit
    return None


def try_http_markdown(url: str, timeout: int) -> Dict[str, Any]:
    try:
        status, hdrs, body = _http_fetch(url, timeout)
    except Exception as exc:
        return {"engine": "http_markdown", "ok": False, "skipped": False, "reason": f"network_error: {exc}"}

    challenge = detect_challenge(status, body, hdrs)
    if challenge:
        return {"engine": "http_markdown", "blocked": True, "reason": f"{challenge} (HTTP {status})"}

    if status >= 400:
        return {"engine": "http_markdown", "ok": False, "skipped": False, "reason": f"http_status_{status}"}

    content = html_to_markdown(body) if "<" in body else body.strip()
    if len(content) < MIN_USEFUL_CHARS:
        return {
            "engine": "http_markdown",
            "ok": False,
            "skipped": False,
            "reason": f"insufficient_content_spa_likely ({len(content)} chars < {MIN_USEFUL_CHARS})",
        }
    return {"engine": "http_markdown", "ok": True, "content": content, "chars": len(content)}


def try_jina(url: str, timeout: int) -> Dict[str, Any]:
    if is_local_host(url):
        return {"engine": "jina", "ok": False, "skipped": True, "reason": "skipped_localhost"}
    jina_url = f"https://r.jina.ai/{url}"
    try:
        status, hdrs, body = _http_fetch(jina_url, timeout)
    except Exception as exc:
        return {"engine": "jina", "ok": False, "skipped": False, "reason": f"network_error: {exc}"}

    challenge = detect_challenge(status, body, hdrs)
    if challenge:
        return {"engine": "jina", "blocked": True, "reason": f"{challenge} (HTTP {status})"}
    if status >= 400 or len(body.strip()) < MIN_USEFUL_CHARS:
        return {"engine": "jina", "ok": False, "skipped": False, "reason": f"insufficient_or_http_{status}"}
    return {"engine": "jina", "ok": True, "content": body.strip(), "chars": len(body.strip())}


def _run_cli_engine(engine: str, cmd: List[str], timeout: int) -> Dict[str, Any]:
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, encoding="utf-8", errors="replace")
    except subprocess.TimeoutExpired:
        return {"engine": engine, "ok": False, "skipped": False, "reason": "timeout"}
    except Exception as exc:
        return {"engine": engine, "ok": False, "skipped": False, "reason": f"exec_error: {exc}"}

    combined = f"{proc.stdout}\n{proc.stderr}"
    challenge = detect_challenge(None, combined, None)
    if challenge:
        return {"engine": engine, "blocked": True, "reason": challenge}

    out = proc.stdout.strip()
    if proc.returncode != 0 or len(out) < MIN_USEFUL_CHARS:
        return {
            "engine": engine,
            "ok": False,
            "skipped": False,
            "reason": f"rc={proc.returncode}, chars={len(out)}",
        }
    return {"engine": engine, "ok": True, "content": out, "chars": len(out)}


def try_firecrawl(url: str, timeout: int) -> Dict[str, Any]:
    exe = _which("firecrawl", "firecrawl.cmd")
    if not exe:
        return {"engine": "firecrawl", "ok": False, "skipped": True, "reason": "binary_missing"}
    return _run_cli_engine("firecrawl", [exe, "scrape", url, "--format", "markdown"], timeout)


def try_agent_browser(url: str, mode: str, timeout: int) -> Dict[str, Any]:
    exe = _which("agent-browser", "agent-browser.cmd")
    if not exe:
        return {"engine": "agent_browser", "ok": False, "skipped": True, "reason": "binary_missing"}

    open_res = _run_cli_engine("agent_browser", [exe, "open", url], timeout)
    if open_res.get("blocked") or not open_res.get("ok"):
        return open_res

    subcmd = "snapshot" if mode == "inspect" else "get"
    args = [exe, subcmd, "-i"] if subcmd == "snapshot" else [exe, "get", "text", "body"]
    res = _run_cli_engine("agent_browser", args, timeout)
    if not res.get("ok") and not res.get("blocked") and subcmd == "get":
        res = _run_cli_engine("agent_browser", [exe, "snapshot", "-i"], timeout)
    return res


def try_playwright_cli(url: str, timeout: int) -> Dict[str, Any]:
    exe = _which("playwright-cli", "playwright-cli.cmd")
    if not exe:
        return {"engine": "playwright_cli", "ok": False, "skipped": True, "reason": "binary_missing"}
    return _run_cli_engine("playwright_cli", [exe, "open", url], timeout)


def run_cascade(url: str, mode: str, engines: List[str], timeout: int) -> Tuple[int, Dict[str, Any]]:
    attempts: List[Dict[str, Any]] = []

    for eng in engines:
        if eng == "http_markdown":
            res = try_http_markdown(url, timeout)
        elif eng == "jina":
            res = try_jina(url, timeout)
        elif eng == "firecrawl":
            res = try_firecrawl(url, timeout)
        elif eng == "agent_browser":
            res = try_agent_browser(url, mode, timeout)
        elif eng == "playwright_cli":
            res = try_playwright_cli(url, timeout)
        else:
            res = {"engine": eng, "ok": False, "skipped": True, "reason": "unknown_engine"}

        attempts.append({k: v for k, v in res.items() if k != "content"})

        if res.get("blocked"):
            payload = {
                "status": "BLOCKED_HUMAN_REQUIRED",
                "url": url,
                "engine": eng,
                "reason": res.get("reason", "Human verification barrier detected"),
                "handoff": (
                    "Checkpoint Human-in-the-Loop ativado: abra a URL em navegador visível "
                    "(BrowserMCP, chrome-devtools-mcp --remote-debugging-port=9222 ou playwright-cli visível), "
                    "resolva manualmente o desafio/CAPTCHA/2FA na UI e confirme para retomar o fluxo do mesmo passo "
                    "(sem tentativa de bypass automático)."
                ),
                "attempts": attempts,
            }
            return EXIT_BLOCKED_HUMAN, payload

        if res.get("ok"):
            payload = {
                "status": "OK",
                "url": url,
                "mode": mode,
                "engine": eng,
                "chars": res["chars"],
                "content": res["content"],
                "attempts": attempts,
            }
            return EXIT_OK, payload

    payload = {
        "status": "ESCALATE_TO_MCP",
        "url": url,
        "mode": mode,
        "reason": "Nenhum motor CLI/HTTP entregou conteúdo suficiente sem interação visual.",
        "recommendation": "Escalar para Camada 3 (@playwright/mcp, chrome-devtools-mcp, Stagehand ou BrowserMCP).",
        "attempts": attempts,
    }
    return EXIT_ESCALATE_MCP, payload


def main() -> int:
    parser = argparse.ArgumentParser(description="Executor em cascata da skill web-navigator-pro")
    parser.add_argument("--url", required=True, help="URL alvo")
    parser.add_argument("--mode", choices=["read", "inspect", "extract"], default="read", help="Modo de execução")
    parser.add_argument("--engines", default=",".join(DEFAULT_ENGINES), help="Lista CSV de motores em ordem")
    parser.add_argument("--output", help="Arquivo opcional para salvar conteúdo capturado")
    parser.add_argument("--timeout", type=int, default=20, help="Timeout por motor em segundos (padrão: 20)")
    parser.add_argument("--json", action="store_true", help="Saída estruturada em JSON")
    args = parser.parse_args()

    engines = [e.strip() for e in args.engines.split(",") if e.strip()]
    code, result = run_cascade(args.url, args.mode, engines, args.timeout)

    if code == EXIT_OK and args.output:
        out_path = Path(args.output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(result["content"], encoding="utf-8")

    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        if code == EXIT_OK:
            print(result["content"])
        else:
            print(f"[{result['status']}] engine={result.get('engine', '-')} :: {result['reason']}", file=sys.stderr)
            if "handoff" in result:
                print(f"HANDOFF: {result['handoff']}", file=sys.stderr)
    return code


if __name__ == "__main__":
    raise SystemExit(main())
