#!/usr/bin/env python3
"""
Kubernetes Master - Diagnóstico de CLIs, Contexto & MCPs (v0.0.1-beta.1)
Autor: Charles Corrêa

Inventaria ferramentas Kubernetes/Cloud instaladas no ambiente e o contexto ativo do
kubectl (sem expor tokens, certificados ou segredos de kubeconfig).
"""

from __future__ import annotations

import argparse
import json
import platform
import shutil
import subprocess
from typing import Any, Dict, List


CLI_TOOLS = (
    "kubectl",
    "helm",
    "kustomize",
    "kubectx",
    "kubens",
    "kind",
    "k3s",
    "minikube",
    "oc",
    "gcloud",
    "az",
    "aws",
    "oci",
    "doctl",
    "mgc",
    "linode-cli",
    "cilium",
    "argocd",
    "flux",
    "docker",
    "kiri",
)


def _run_short(cmd: List[str], timeout: int = 5) -> str | None:
    try:
        proc = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=timeout,
            encoding="utf-8",
            errors="replace",
        )
        return proc.stdout.strip() if proc.returncode == 0 else None
    except Exception:
        return None


def collect_k8s_env() -> Dict[str, Any]:
    tools = {name: bool(shutil.which(name) or shutil.which(f"{name}.exe")) for name in CLI_TOOLS}
    current_context = None
    if tools["kubectl"]:
        current_context = _run_short(["kubectl", "config", "current-context"])

    return {
        "skill": "kubernetes-master",
        "version": "0.0.1-beta.1",
        "platform": platform.system(),
        "arch": platform.machine(),
        "current_context": current_context or "(none)",
        "tools": tools,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Audita ferramentas Kubernetes e contexto ativo")
    parser.add_argument("--json", action="store_true", help="Saída JSON estruturada")
    args = parser.parse_args()

    data = collect_k8s_env()
    if args.json:
        print(json.dumps(data, indent=2, ensure_ascii=False))
    else:
        print(f"=== Kubernetes Master Doctor ({data['platform']} / {data['arch']}) ===")
        print(f"Active kubectl context: {data['current_context']}")
        present = [k for k, v in data["tools"].items() if v]
        missing = [k for k, v in data["tools"].items() if not v]
        print(f"Present ({len(present)}): {', '.join(present) or '(none)'}")
        print(f"Missing ({len(missing)}): {', '.join(missing) or '(none)'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
