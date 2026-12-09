#!/usr/bin/env python3
"""
Kubernetes Master - Auditor Estático de Segurança e Confiabilidade YAML/JSON (v0.0.1-beta.1)
Autor: Charles Corrêa

Analisa manifestos Kubernetes localmente sem tocar em nenhum cluster.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List


WORKLOAD_KINDS = {"Deployment", "StatefulSet", "DaemonSet", "Job", "CronJob", "Pod"}


def audit_manifest_text(raw: str) -> Dict[str, Any]:
    docs = [d.strip() for d in re.split(r"(?m)^---\s*$", raw) if d.strip()]
    findings: List[Dict[str, str]] = []

    for idx, doc in enumerate(docs, start=1):
        kind_m = re.search(r"(?m)^kind:\s*([A-Za-z0-9_]+)", doc)
        kind = kind_m.group(1) if kind_m else "Unknown"

        if re.search(r"(?m)^\s*privileged:\s*true\b", doc):
            findings.append({
                "severity": "CRITICAL",
                "doc": str(idx),
                "kind": kind,
                "rule": "PRIVILEGED_CONTAINER",
                "message": "Container com `privileged: true` quebra isolamento do nó; remova ou justifique formalmente.",
            })

        if re.search(r"(?m)^\s*allowPrivilegeEscalation:\s*true\b", doc):
            findings.append({
                "severity": "CRITICAL",
                "doc": str(idx),
                "kind": kind,
                "rule": "PRIVILEGE_ESCALATION",
                "message": "Defina `allowPrivilegeEscalation: false` em `securityContext`.",
            })

        if re.search(r"(?m)^\s*(hostNetwork|hostPID|hostIPC):\s*true\b", doc):
            findings.append({
                "severity": "CRITICAL",
                "doc": str(idx),
                "kind": kind,
                "rule": "HOST_NAMESPACE_SHARE",
                "message": "Evite `hostNetwork`, `hostPID` ou `hostIPC` em workloads de aplicação.",
            })

        if re.search(r"(?m)^\s*hostPath:\s*", doc):
            findings.append({
                "severity": "WARNING",
                "doc": str(idx),
                "kind": kind,
                "rule": "HOSTPATH_VOLUME",
                "message": "Substitua `hostPath` por `PersistentVolumeClaim` (CSI) para portabilidade e segurança.",
            })

        if kind in WORKLOAD_KINDS:
            if re.search(r"image:\s*[^\s#:]+:latest\b", doc) or re.search(r"(?m)^\s*image:\s*[^\s:]+$", doc):
                findings.append({
                    "severity": "WARNING",
                    "doc": str(idx),
                    "kind": kind,
                    "rule": "MUTABLE_IMAGE_TAG",
                    "message": "Evite tag `:latest` ou imagem sem tag fixa; fixe versão SemVer ou digest `@sha256:...`.",
                })

            if not re.search(r"(?m)^\s*resources:\s*", doc) or not (
                re.search(r"(?m)^\s*requests:\s*", doc) and re.search(r"(?m)^\s*limits:\s*", doc)
            ):
                findings.append({
                    "severity": "WARNING",
                    "doc": str(idx),
                    "kind": kind,
                    "rule": "MISSING_RESOURCES",
                    "message": "Defina `resources.requests` e `resources.limits` (CPU/memória) para evitar OOM e barulhos vizinhos.",
                })

            if kind in ("Deployment", "StatefulSet") and not (
                re.search(r"(?m)^\s*readinessProbe:\s*", doc) and re.search(r"(?m)^\s*livenessProbe:\s*", doc)
            ):
                findings.append({
                    "severity": "WARNING",
                    "doc": str(idx),
                    "kind": kind,
                    "rule": "MISSING_PROBES",
                    "message": "Configure `readinessProbe` e `livenessProbe` para rollouts seguros.",
                })

            if not re.search(r"(?m)^\s*runAsNonRoot:\s*true\b", doc):
                findings.append({
                    "severity": "WARNING",
                    "doc": str(idx),
                    "kind": kind,
                    "rule": "MISSING_NON_ROOT",
                    "message": "Defina `runAsNonRoot: true` no `securityContext` (Pod Security Standards Restricted).",
                })

            if kind == "Deployment" and re.search(r"\b(postgres|postgresql|mysql|mariadb|firebird|mongodb)\b", doc, re.I):
                findings.append({
                    "severity": "WARNING",
                    "doc": str(idx),
                    "kind": kind,
                    "rule": "DB_IN_DEPLOYMENT",
                    "message": "Banco de dados em `Deployment`: prefira DBaaS gerenciado na VPC ou Operator/`StatefulSet` com PVC `Retain`.",
                })

    criticals = sum(1 for f in findings if f["severity"] == "CRITICAL")
    warnings = sum(1 for f in findings if f["severity"] == "WARNING")
    return {
        "skill": "kubernetes-master",
        "version": "0.0.1-beta.1",
        "documents": len(docs),
        "critical": criticals,
        "warnings": warnings,
        "status": "FAIL" if criticals > 0 else ("WARN" if warnings > 0 else "OK"),
        "findings": findings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Auditor estático de manifestos Kubernetes")
    parser.add_argument("--file", required=True, help="Caminho do manifesto YAML/JSON")
    parser.add_argument("--strict", action="store_true", help="Falha também em warnings")
    parser.add_argument("--json", action="store_true", help="Saída em JSON")
    args = parser.parse_args()

    raw = Path(args.file).read_text(encoding="utf-8")
    res = audit_manifest_text(raw)

    if args.json:
        print(json.dumps(res, indent=2, ensure_ascii=False))
    else:
        print(f"=== K8s Manifest Auditor :: {res['status']} ({res['critical']} critical, {res['warnings']} warnings, {res['documents']} docs) ===")
        for f in res["findings"]:
            print(f"[{f['severity']}] doc#{f['doc']} ({f['kind']}) {f['rule']}: {f['message']}")

    if res["critical"] > 0 or (args.strict and res["warnings"] > 0):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
