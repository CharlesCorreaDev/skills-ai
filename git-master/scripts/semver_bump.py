#!/usr/bin/env python3
"""SemVer 2.0.0 (https://semver.org): validar, incrementar, comparar, sugerir por commits.

  semver_bump.py --validate 1.2.3-rc.1+build.5
  semver_bump.py 1.2.3 minor
  semver_bump.py 1.2.3 prerelease --pre rc          -> 1.2.4-rc.1 (ou rc.N+1 se já rc)
  semver_bump.py 1.2.3 patch --build sha.abc123
  semver_bump.py --compare 1.0.0-alpha 1.0.0
  semver_bump.py --from-commits 1.2.3 [--since v1.2.3]
"""
import argparse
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

# Regex oficial do semver.org
SEMVER = re.compile(
    r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"
    r"(?:-((?:0|[1-9]\d*|\d*[a-zA-Z-][0-9a-zA-Z-]*)(?:\.(?:0|[1-9]\d*|\d*[a-zA-Z-][0-9a-zA-Z-]*))*))?"
    r"(?:\+([0-9a-zA-Z-]+(?:\.[0-9a-zA-Z-]+)*))?$"
)


def parse(v):
    m = SEMVER.match(v)
    if not m:
        raise ValueError(f"Versão inválida (SemVer 2.0.0): {v!r}")
    M, m_, p, pre, build = m.groups()
    return int(M), int(m_), int(p), pre, build


def fmt(M, m, p, pre=None, build=None):
    return f"{M}.{m}.{p}" + (f"-{pre}" if pre else "") + (f"+{build}" if build else "")


def _cmp_ident(a, b):
    an, bn = a.isdigit(), b.isdigit()
    if an and bn:
        return (int(a) > int(b)) - (int(a) < int(b))
    if an != bn:
        return -1 if an else 1
    return (a > b) - (a < b)


def compare(x, y):
    """Precedência SemVer §11 (build metadata ignorada)."""
    a, b = parse(x), parse(y)
    for i in range(3):
        if a[i] != b[i]:
            return -1 if a[i] < b[i] else 1
    pa, pb = a[3], b[3]
    if pa is None and pb is None:
        return 0
    if pa is None:
        return 1
    if pb is None:
        return -1
    la, lb = pa.split("."), pb.split(".")
    for i, j in zip(la, lb):
        c = _cmp_ident(i, j)
        if c:
            return c
    return (len(la) > len(lb)) - (len(la) < len(lb))


def bump(cur, kind, pre=None, build=None):
    M, m, p, cpre, _ = parse(cur)
    if kind == "major":
        return fmt(M + 1, 0, 0, pre and f"{pre}.1", build)
    if kind == "minor":
        return fmt(M, m + 1, 0, pre and f"{pre}.1", build)
    if kind == "patch":
        # patch sobre pré-release apenas finaliza a versão (§9/§11)
        if cpre and not pre:
            return fmt(M, m, p, None, build)
        return fmt(M, m, p + 1, pre and f"{pre}.1", build)
    if kind == "prerelease":
        pre = pre or "rc"
        if cpre:
            parts = cpre.split(".")
            if parts[0] == pre and len(parts) > 1 and parts[-1].isdigit():
                parts[-1] = str(int(parts[-1]) + 1)
                return fmt(M, m, p, ".".join(parts), build)
            return fmt(M, m, p, f"{pre}.1", build)
        return fmt(M, m, p + 1, f"{pre}.1", build)
    raise ValueError(kind)


def from_commits(cur, since):
    rng = f"{since}..HEAD" if since else "HEAD"
    out = subprocess.run(["git", "log", rng, "--pretty=%s%n%b%x00"], capture_output=True,
                         text=True, encoding="utf-8")
    if out.returncode != 0:
        sys.exit(out.stderr)
    level = None
    for c in filter(None, out.stdout.split("\x00")):
        head = c.strip().splitlines()[0] if c.strip() else ""
        if "BREAKING CHANGE" in c or re.match(r"^\w+(\([^)]*\))?!:", head):
            level = "major"
            break
        if re.match(r"^feat(\([^)]*\))?:", head):
            level = "minor"
        elif re.match(r"^(fix|perf|refactor)(\([^)]*\))?:", head) and level is None:
            level = "patch"
    if not level:
        return cur, None
    if parse(cur)[0] == 0 and level == "major":
        print("Aviso: 0.y.z é desenvolvimento inicial (§4); breaking pode virar MINOR.", file=sys.stderr)
    return bump(cur, level), level


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("current", nargs="?")
    ap.add_argument("kind", nargs="?", choices=["major", "minor", "patch", "prerelease"])
    ap.add_argument("--pre")
    ap.add_argument("--build")
    ap.add_argument("--validate", metavar="VERSION")
    ap.add_argument("--compare", nargs=2, metavar=("A", "B"))
    ap.add_argument("--from-commits", metavar="CURRENT")
    ap.add_argument("--since")
    a = ap.parse_args()
    try:
        if a.validate:
            parse(a.validate)
            print("válida")
        elif a.compare:
            print({-1: "<", 0: "=", 1: ">"}[compare(*a.compare)])
        elif a.from_commits:
            v, lvl = from_commits(a.from_commits, a.since)
            print(f"{v} ({lvl or 'sem mudança'})")
        elif a.current and a.kind:
            print(bump(a.current, a.kind, a.pre, a.build))
        else:
            ap.print_help()
            return 2
    except ValueError as e:
        print(e, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
