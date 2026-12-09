#!/usr/bin/env python3
"""
Cloud, WebDev & ServerOps Architect - Sonda Segura de DNS, TCP e TLS (v0.0.1-beta.1)
Autor: Charles Corrêa
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import socket
import ssl
import sys
from typing import Any, Dict


def probe_tls(host: str, port: int = 443, timeout: float = 8.0) -> Dict[str, Any]:
    result: Dict[str, Any] = {
        "skill": "cloud-webops-architect",
        "version": "0.0.1-beta.1",
        "host": host,
        "port": port,
        "dns_ips": [],
        "tls_version": None,
        "days_remaining": None,
        "not_after": None,
        "status": "ERROR",
    }
    try:
        infos = socket.getaddrinfo(host, port, type=socket.SOCK_STREAM)
        result["dns_ips"] = sorted({item[4][0] for item in infos})

        ctx = ssl.create_default_context()
        with socket.create_connection((host, port), timeout=timeout) as sock:
            with ctx.wrap_socket(sock, server_hostname=host) as ssock:
                result["tls_version"] = ssock.version()
                cert = ssock.getpeercert()
                not_after_str = cert.get("notAfter") if cert else None
                result["not_after"] = not_after_str
                if not_after_str:
                    exp = dt.datetime.strptime(not_after_str, "%b %d %H:%M:%S %Y %Z").replace(tzinfo=dt.timezone.utc)
                    now = dt.datetime.now(dt.timezone.utc)
                    days = (exp - now).days
                    result["days_remaining"] = days
                    result["status"] = "WARN_EXPIRING_SOON" if days < 21 else "OK"
                else:
                    result["status"] = "OK"
    except Exception as exc:
        result["error"] = f"{type(exc).__name__}: {exc}"
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description="Verifica DNS, TCP e expiração de certificado TLS")
    parser.add_argument("--host", required=True, help="Hostname alvo (ex.: example.com)")
    parser.add_argument("--port", type=int, default=443)
    parser.add_argument("--timeout", type=float, default=8.0)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    res = probe_tls(args.host, port=args.port, timeout=args.timeout)
    if args.json:
        print(json.dumps(res, indent=2, ensure_ascii=False))
    else:
        print(f"[{res['status']}] {res['host']}:{res['port']} | IPs={res['dns_ips']} | TLS={res['tls_version']} | days_left={res['days_remaining']}")
        if "error" in res:
            print(f"Error: {res['error']}", file=sys.stderr)
    return 1 if res["status"] == "ERROR" else 0


if __name__ == "__main__":
    raise SystemExit(main())
