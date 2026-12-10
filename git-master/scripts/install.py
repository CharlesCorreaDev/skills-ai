#!/usr/bin/env python3
"""Instala governança SDD no projeto atual: .githooks/pre-commit, AGENTS.md, CI de Whitelist.
Uso: install.py [--force] [--ci github|gitlab|bitbucket|gitea|forgejo|codeberg] [--ci github|gitlab|bitbucket|gitea|forgejo|codeberg]. Não sobrescreve sem --force."""
import shutil
import stat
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

SK = Path(__file__).resolve().parent.parent
force = "--force" in sys.argv
root = Path(subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True,
                           text=True).stdout.strip() or ".")


def put(src, dst):
    dst = root / dst
    if dst.exists() and not force:
        print(f"= mantido: {dst.relative_to(root)}")
        return
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst)
    print(f"+ criado:  {dst.relative_to(root)}")
    return dst


hook = put(SK / "templates" / "pre-commit", ".githooks/pre-commit")
if hook:
    hook.chmod(hook.stat().st_mode | stat.S_IXUSR)
put(SK / "templates" / "AGENTS.md", "AGENTS.md")
put(SK / "templates" / ".gitattributes", ".gitattributes")
CI = {  # forge -> [(template, destino)]
    "github": [("github-whitelist.yml", ".github/workflows/sdd-whitelist-check.yml"),
               ("github-semver-tag.yml", ".github/workflows/semver-tag.yml"),
               ("github-release.yml", ".github/workflows/release.yml"),
               ("antivirus-scan.yml", ".github/workflows/antivirus-scan.yml"),
               ("security-suite.yml", ".github/workflows/security-suite.yml")],
    "gitlab": [("gitlab-ci.yml", ".gitlab-ci.yml"),
               ("gitlab-release.yml", ".gitlab-ci.release.yml"),
               ("gitlab-security-scan.yml", ".gitlab-ci.security.yml")],
    "bitbucket": [("bitbucket-pipelines.yml", "bitbucket-pipelines.yml"), ("bitbucket-release.yml", "bitbucket-pipelines.release.yml")],
    "gitea": [("gitea-forgejo-codeberg-actions.yml", ".gitea/workflows/sdd-whitelist-check.yml"),
              ("gitea-forgejo-codeberg-release.yml", ".gitea/workflows/release.yml")],
    "forgejo": [("gitea-forgejo-codeberg-actions.yml", ".forgejo/workflows/sdd-whitelist-check.yml"),
               ("gitea-forgejo-codeberg-release.yml", ".forgejo/workflows/release.yml")],
    "codeberg": [("gitea-forgejo-codeberg-actions.yml", ".forgejo/workflows/sdd-whitelist-check.yml"),
                 ("woodpecker.yaml", ".woodpecker/sdd-whitelist.yaml"),
                 ("gitea-forgejo-codeberg-release.yml", ".forgejo/workflows/release.yml")],
}

PR_TEMPLATES = {
    "github": ".github/pull_request_template.md",
    "gitlab": ".gitlab/merge_request_templates/Default.md",
    "bitbucket": ".bitbucket/PULL_REQUEST_TEMPLATE.md",
    "gitea": ".gitea/pull_request_template.md",
    "forgejo": ".forgejo/pull_request_template.md",
    "codeberg": ".forgejo/pull_request_template.md",
}
forge = "github"
if "--ci" in sys.argv:
    forge = sys.argv[sys.argv.index("--ci") + 1]
    if forge not in CI:
        sys.exit("--ci inválido. Opções: " + ", ".join(CI))
for tpl, dst in CI[forge]:
    put(SK / "templates" / "ci" / tpl, dst)

# Instala PR template correspondente ao forge
if forge in PR_TEMPLATES:
    put(SK / "templates" / "pull_request_template.md", PR_TEMPLATES[forge])
(root / "scripts").mkdir(exist_ok=True)
for n in ("_common.py", "check_whitelist.py", "update_handoff.py", "new_spec.py", "semver_bump.py", "publish_release.py", "git_perf.py", "pr_helper.py", "security_scan.py"):
    put(SK / "scripts" / n, f"scripts/{n}")
(root / "scripts" / "mcp").mkdir(parents=True, exist_ok=True)
for n in ("forge_core.py",):
    put(SK / "scripts" / "mcp" / n, f"scripts/mcp/{n}")
subprocess.run(["git", "config", "core.hooksPath", ".githooks"], cwd=root)
print("core.hooksPath = .githooks")
