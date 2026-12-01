#!/usr/bin/env python3
"""Publica release a partir de uma tag SemVer, usando a seção do CHANGELOG.md.

  publish_release.py <github|gitlab|gitea|forgejo|codeberg> <tag> [--repo owner/repo] [--changelog CHANGELOG.md] [--dry-run]
Tokens por env (GITHUB_TOKEN, GITLAB_TOKEN, GITEA_TOKEN+GITEA_URL, ...). --repo padrão: env RELEASE_REPO.
Escreve em um forge: use apenas em CI/após autorização do usuário.
"""
import argparse
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(Path(__file__).parent / "mcp"))
from semver_bump import parse  # noqa: E402


def notes_for(version, changelog):
    text = Path(changelog).read_text(encoding="utf-8")
    m = re.search(rf"^## \[{re.escape(version)}\][^\n]*\n(.*?)(?=^## \[|\Z)", text, re.S | re.M)
    if not m:
        sys.exit(f"Seção [{version}] não encontrada em {changelog}.")
    return m.group(1).strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("forge")
    ap.add_argument("tag")
    ap.add_argument("--repo", default=os.environ.get("RELEASE_REPO", ""))
    ap.add_argument("--changelog", default="CHANGELOG.md")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    version = a.tag[1:] if a.tag.startswith("v") else a.tag
    try:
        parse(version)
    except ValueError as e:
        sys.exit(str(e))
    notes = notes_for(version, a.changelog)
    if a.dry_run:
        print(f"[dry-run] {a.forge} {a.tag}\n{notes}")
        return 0
    if a.forge == "bitbucket":
        sys.exit("Bitbucket não tem API de releases; a tag e o CHANGELOG já são o registro.")
    if "/" not in a.repo:
        sys.exit("Informe --repo owner/repo ou RELEASE_REPO.")
    owner, repo = a.repo.split("/", 1)
    import forge_core as fc
    forge = fc.PROVIDERS[a.forge]()
    try:
        out = fc.call_tool(forge, "create_release", {
            "owner": owner, "repo": repo, "tag": a.tag, "name": a.tag, "body": notes, "confirm": True})
    except ValueError as e:
        sys.exit(f"Erro: {e}")
    print(out[:500])
    return 0


if __name__ == "__main__":
    sys.exit(main())
