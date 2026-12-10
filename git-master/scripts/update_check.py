#!/usr/bin/env python3
"""Verificação semanal de nova versão da skill git-master (SemVer 2.0.0).

Fonte: tags SemVer do repositório Git configurado (qualquer forge) via `git ls-remote --tags`.
Config: <skill>/update.json {"repo": "<url git>", "path": "<subpasta da skill no repo>", "tag_prefix": "git-master-v"}
        (monorepo: só tags <tag_prefix><SemVer>, ex.: git-master-v0.2.0-beta)
        ou env GIT_MASTER_REPO / GIT_MASTER_PATH.

Subcomandos:
  check [--force] [--quiet]   verifica no máx. 1x/7 dias; grava ~/.git-master/pending-update.json
  apply --approved            atualiza (SÓ após autorização explícita do usuário); faz backup
  schedule [--remove]         agenda verificação semanal (schtasks no Windows; cron: imprime linha)
  status                      mostra versão atual, última checagem e pendência
A verificação NUNCA atualiza sozinha; só `apply --approved` altera arquivos.
"""
import argparse
import json
import os
import platform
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
import tempfile
import time
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from semver_bump import SEMVER, compare, parse  # noqa: E402

SK = Path(__file__).resolve().parent.parent
STATE_DIR = Path(os.environ.get("GIT_MASTER_HOME", Path.home() / ".git-master"))
STATE = STATE_DIR / "state.json"
PENDING = STATE_DIR / "pending-update.json"
WEEK = 7 * 24 * 3600
TASK = "GitMasterWeeklyUpdateCheck"


def current_version():
    return (SK / "VERSION").read_text(encoding="utf-8").strip()


def config():
    cfg = {}
    f = SK / "update.json"
    if f.exists():
        cfg = json.loads(f.read_text(encoding="utf-8"))
    repo = os.environ.get("GIT_MASTER_REPO") or cfg.get("repo", "")
    path = os.environ.get("GIT_MASTER_PATH") or cfg.get("path", "")
    if not repo:
        sys.exit("Fonte de atualização não configurada. Defina 'repo' em update.json "
                 "ou GIT_MASTER_REPO (URL git do repositório que publica a skill).")
    if not (repo.startswith(("https://", "ssh://", "git@")) or Path(repo).is_dir()):
        sys.exit("Somente URLs https/ssh são aceitas.")
    return repo, path


def tag_prefix():
    f = SK / "update.json"
    c = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    return os.environ.get("GIT_MASTER_TAG_PREFIX") or c.get("tag_prefix", "")


def load_state():
    try:
        return json.loads(STATE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def save(p, data):
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")


def latest_tag(repo, include_pre, prefix=""):
    r = subprocess.run(["git", "ls-remote", "--tags", "--refs", repo], capture_output=True,
                       text=True, encoding="utf-8", timeout=60,
                       env={**os.environ, "GIT_TERMINAL_PROMPT": "0"})
    if r.returncode != 0:
        raise RuntimeError(r.stderr.strip() or "git ls-remote falhou")
    best = None
    for line in r.stdout.splitlines():
        tag = line.split("refs/tags/")[-1].strip()
        if prefix:
            if not tag.startswith(prefix):
                continue
            v = tag[len(prefix):]
        else:
            v = tag[1:] if tag.startswith("v") else tag
        m = SEMVER.match(v)
        if not m or (m.group(4) and not include_pre):
            continue
        if best is None or compare(v, best[0]) > 0:
            best = (v, tag)
    return best


def cmd_check(a):
    st = load_state()
    if not a.force and time.time() - st.get("last_check", 0) < WEEK:
        if PENDING.exists() and not a.quiet:
            p = json.loads(PENDING.read_text(encoding="utf-8"))
            print(f"[git-master] Atualização pendente: {p['current']} -> {p['latest']}. "
                  "Pergunte ao usuário se autoriza `update_check.py apply --approved`.")
        return 0
    cur = current_version()
    repo, _ = config()
    try:
        found = latest_tag(repo, include_pre=bool(parse(cur)[3]), prefix=tag_prefix())
    except (RuntimeError, subprocess.TimeoutExpired) as e:
        print(f"[git-master] Não foi possível verificar atualização: {e}", file=sys.stderr)
        return 0  # falha de rede não deve quebrar o fluxo
    st["last_check"] = time.time()
    st["last_check_iso"] = datetime.now().astimezone().isoformat(timespec="seconds")
    save(STATE, st)
    if found and compare(found[0], cur) > 0:
        save(PENDING, {"current": cur, "latest": found[0], "tag": found[1], "repo": repo})
        print(f"[git-master] Nova versão disponível: {cur} -> {found[0]}.\n"
              "Peça autorização ao usuário. Se aprovado: "
              f"python \"{Path(__file__)}\" apply --approved")
    else:
        PENDING.unlink(missing_ok=True)
        if not a.quiet:
            print(f"[git-master] Você está na versão mais recente ({cur}).")
    return 0


def installed_dirs():
    home = Path.home()
    cands = [SK] + [home / p / "git-master" for p in
                    (".gemini/config/skills", ".claude/skills", ".cursor/skills", ".agents/skills")]
    seen, out = set(), []
    for c in cands:
        if (c / "SKILL.md").exists() and c.resolve() not in seen:
            seen.add(c.resolve()); out.append(c)
    return out


def cmd_apply(a):
    if not a.approved:
        sys.exit("Recusado: atualização exige autorização explícita do usuário (--approved).")
    if not PENDING.exists():
        sys.exit("Nenhuma atualização pendente. Rode `check --force` primeiro.")
    p = json.loads(PENDING.read_text(encoding="utf-8"))
    repo, sub = config()
    with tempfile.TemporaryDirectory() as tmp:
        r = subprocess.run(["git", "clone", "--depth", "1", "--branch", p["tag"], repo, tmp + "/src"],
                           capture_output=True, text=True, encoding="utf-8",
                           env={**os.environ, "GIT_TERMINAL_PROMPT": "0"})
        if r.returncode != 0:
            sys.exit(f"Falha ao baixar {p['tag']}: {r.stderr.strip()}")
        src = Path(tmp) / "src" / sub
        new_ver = (src / "VERSION").read_text(encoding="utf-8").strip() if (src / "VERSION").exists() else ""
        if not (src / "SKILL.md").exists() or new_ver != p["latest"]:
            sys.exit(f"Pacote inválido (SKILL.md ausente ou VERSION '{new_ver}' != tag '{p['latest']}'). Nada alterado.")
        stamp = datetime.now().strftime("%Y%m%d%H%M%S")
        for dst in installed_dirs():
            bak = dst.with_name(f"{dst.name}.bak-{p['current']}-{stamp}")
            shutil.copytree(dst, bak)
            keep = dst / "update.json"
            cfg = keep.read_bytes() if keep.exists() else None
            for child in dst.iterdir():
                shutil.rmtree(child) if child.is_dir() else child.unlink()
            for child in src.iterdir():
                if child.name == ".git":
                    continue
                (shutil.copytree if child.is_dir() else shutil.copy2)(child, dst / child.name)
            if cfg and not (dst / "update.json").exists():
                (dst / "update.json").write_bytes(cfg)
            print(f"Atualizado: {dst}  (backup: {bak})")
    PENDING.unlink(missing_ok=True)
    print(f"git-master {p['current']} -> {p['latest']} concluído.")
    return 0


def cmd_schedule(a):
    me = f'python "{Path(__file__)}" check --force --quiet'
    if platform.system() == "Windows":
        if a.remove:
            subprocess.run(["schtasks", "/Delete", "/TN", TASK, "/F"])
        else:
            subprocess.run(["schtasks", "/Create", "/TN", TASK, "/SC", "WEEKLY", "/D", "MON",
                            "/ST", "09:00", "/TR", me, "/F"])
    else:
        print("Adicione ao crontab (crontab -e):\n0 9 * * 1 " + me)
    return 0


def cmd_status(_):
    st = load_state()
    print(f"Versão atual: {current_version()}")
    print(f"Última checagem: {st.get('last_check_iso', 'nunca')}")
    print("Pendente: " + (PENDING.read_text(encoding='utf-8') if PENDING.exists() else "nenhuma"))
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    c = sp.add_parser("check"); c.add_argument("--force", action="store_true"); c.add_argument("--quiet", action="store_true")
    c.set_defaults(f=cmd_check)
    ap_ = sp.add_parser("apply"); ap_.add_argument("--approved", action="store_true"); ap_.set_defaults(f=cmd_apply)
    s = sp.add_parser("schedule"); s.add_argument("--remove", action="store_true"); s.set_defaults(f=cmd_schedule)
    sp.add_parser("status").set_defaults(f=cmd_status)
    a = ap.parse_args()
    return a.f(a)


if __name__ == "__main__":
    sys.exit(main())
