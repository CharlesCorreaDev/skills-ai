#!/usr/bin/env python3
"""
Cloudflare Expert - Diagnóstico Local de CLIs & Sonda Edge/TLS (v0.0.1-beta.1)
Autor: Charles Corrêa
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import platform
import shutil
import socket
import ssl
import urllib.request
from typing import Any, Dict


CF_TOOLS = ("wrangler", "cloudflared", "terraform", "tofu", "curl", "dig", "openssl")


def probe_domain(domain: str, timeout: float = 8.0) -> Dict[str, Any]:
    info: Dict[str, Any] = {
        "domain": domain,
        "dns_ips": [],
        "tls_version": None,
        "cert_days_remaining": None,
        "cloudflare_edge": False,
        "cf_ray": None,
    }
    try:
        import ipaddress, re
        if not re.fullmatch(r"[A-Za-z0-9.-]+", domain) or ".." in domain:
            info["probe_error"] = "Invalid hostname"
            return info
        addrs = socket.getaddrinfo(domain, 443, type=socket.SOCK_STREAM)
        info["dns_ips"] = sorted({a[4][0] for a in addrs})
        for ip_str in info["dns_ips"]:
            ip_obj = ipaddress.ip_address(ip_str)
            if ip_obj.is_private or ip_obj.is_loopback or ip_obj.is_link_local or ip_obj.is_reserved:
                info["probe_error"] = "Blocked private or loopback address"
                return info
        ctx = ssl.create_default_context()
        with socket.create_connection((domain, 443), timeout=timeout) as sock:
            with ctx.wrap_socket(sock, server_hostname=domain) as ssock:
                info["tls_version"] = ssock.version()
                cert = ssock.getpeercert()
                if cert and cert.get("notAfter"):
                    exp = dt.datetime.strptime(cert["notAfter"], "%b %d %H:%M:%S %Y %Z").replace(tzinfo=dt.timezone.utc)
                    info["cert_days_remaining"] = (exp - dt.datetime.now(dt.timezone.utc)).days

        req = urllib.request.Request(f"https://{domain}/", method="HEAD", headers={"User-Agent": "CloudflareExpertDoctor/0.0.1"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            hdrs = {k.lower(): v for k, v in resp.headers.items()}
            info["cf_ray"] = hdrs.get("cf-ray")
            info["cloudflare_edge"] = bool(hdrs.get("cf-ray") or "cloudflare" in hdrs.get("server", "").lower())
    except Exception as exc:
        info["probe_error"] = f"{type(exc).__name__}: {exc}"
    return info


def main() -> int:
    parser = argparse.ArgumentParser(description="Audita CLIs Cloudflare e sonda edge/TLS de domínio")
    parser.add_argument("--domain", help="Domínio opcional para testar TLS/cf-ray")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    tools = {t: bool(shutil.which(t) or shutil.which(f"{t}.exe")) for t in CF_TOOLS}
    report: Dict[str, Any] = {
        "skill": "cloudflare-expert",
        "version": "0.0.1-beta.1",
        "platform": platform.system(),
        "tools": tools,
        "domain_probe": probe_domain(args.domain) if args.domain else None,
    }
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(f"=== Cloudflare Expert Doctor ({report['platform']}) ===")
        for k, v in tools.items():
            print(f"  - {k:<12}: {'OK' if v else 'MISSING'}")
        if report["domain_probe"]:
            p = report["domain_probe"]
            print(f"Domain {p['domain']}: edge={p['cloudflare_edge']} cf_ray={p['cf_ray']} tls={p['tls_version']} days={p['cert_days_remaining']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
