#!/usr/bin/env python3
"""
Cloud, WebDev & ServerOps Architect - Inventário Local de CLIs (v0.0.1-beta.1)
Autor: Charles Corrêa
"""

from __future__ import annotations

import argparse
import json
import platform
import shutil
from typing import Any, Dict


TOOL_GROUPS = {
    "iac_config": ("terraform", "tofu", "ansible", "ansible-playbook", "packer"),
    "cloud_clis": ("aws", "gcloud", "az", "oci", "doctl", "mgc", "linode-cli", "cloudflared", "wrangler"),
    "containers_k8s": ("docker", "kiri", "kfg", "podman", "kubectl", "helm", "kustomize", "kind"),
    "web_servers": ("nginx", "apache2", "httpd", "caddy", "traefik", "haproxy", "lswsctrl", "frankenphp"),
    "webdev_runtimes": ("php", "composer", "python", "uv", "node", "npm", "git", "gh"),
    "net_ops": ("ssh", "openssl", "curl", "wg", "tailscale"),
}


def collect_audit() -> Dict[str, Any]:
    results: Dict[str, Dict[str, bool]] = {}
    for group, bins in TOOL_GROUPS.items():
        results[group] = {b: bool(shutil.which(b) or shutil.which(f"{b}.exe")) for b in bins}
    return {
        "skill": "cloud-webops-architect",
        "version": "0.0.1-beta.1",
        "platform": platform.system(),
        "arch": platform.machine(),
        "groups": results,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Audita CLIs de Cloud, IaC, Containers, WebDev e Rede")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    data = collect_audit()
    if args.json:
        print(json.dumps(data, indent=2, ensure_ascii=False))
    else:
        print(f"=== Cloud WebOps Architect Audit ({data['platform']} / {data['arch']}) ===")
        for group, items in data["groups"].items():
            ok = [k for k, v in items.items() if v]
            print(f"  [{group}] ({len(ok)}/{len(items)}): {', '.join(ok) or '(none)'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
