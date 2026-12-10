#!/usr/bin/env python3
"""Manutenção da skill: checagem semanal de atualização + abertura de issue de melhoria.
Maintenance: weekly update check + improvement issue reporting. (stdlib only)

Uso / Usage:
  python skill_maintenance.py check  [--force]            # no máx. 1x/semana; só informa
  python skill_maintenance.py update --yes                # SÓ após o usuário autorizar
  python skill_maintenance.py issue --title T --case C --solution S [--dry-run]
"""
import argparse
import datetime
import json
import os
import pathlib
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
import tempfile
import urllib.parse
import urllib.request

REPO = "CharlesCorreaDev/skills-ai"
BRANCH = "main"
SKILL_DIR = pathlib.Path(__file__).resolve().parent.parent
SKILL = SKILL_DIR.name
STATE = SKILL_DIR / ".maintenance-state.json"
WEEK = datetime.timedelta(days=7)


def parse(v):
    m = re.match(r"(\d+)\.(\d+)\.(\d+)(?:-([\w.]+))?", v.strip())
    if not m:
        return (0, 0, 0, "")
    return (int(m[1]), int(m[2]), int(m[3]), m[4] or "~")  # '~' > beta: release > prerelease


def local_version():
    vfile = SKILL_DIR / "VERSION"
    return vfile.read_text(encoding="utf-8").strip() if vfile.is_file() else "0.0.0"


def remote_version():
    url = f"https://raw.githubusercontent.com/{REPO}/{BRANCH}/{SKILL}/VERSION"
    with urllib.request.urlopen(url, timeout=15) as r:
        return r.read().decode().strip()


def load_state():
    try:
        return json.loads(STATE.read_text())
    except Exception:
        return {}


def cmd_check(a):
    st = load_state()
    last = st.get("last_check")
    if last and not a.force:
        try:
            if datetime.datetime.now() - datetime.datetime.fromisoformat(last) < WEEK:
                print("Checagem semanal já feita. Use --force para repetir.")
                return
        except ValueError:
            pass
    try:
        remote = remote_version()
    except Exception as e:  # rede indisponível não deve quebrar a skill
        print(f"Não foi possível checar atualizações: {e}")
        return
    st["last_check"] = datetime.datetime.now().isoformat(timespec="seconds")
    fd, tmp_state = tempfile.mkstemp(prefix=".maint-", suffix=".tmp", dir=str(SKILL_DIR))
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(st, f)
        os.replace(tmp_state, STATE)
    except Exception:
        if os.path.exists(tmp_state):
            os.unlink(tmp_state)
    loc = local_version()
    if parse(remote) > parse(loc):
        print(f"UPDATE_AVAILABLE {SKILL}: {loc} -> {remote}")
        print("Avise o usuário e pergunte se autoriza atualizar. Só então rode: update --yes")
    else:
        print(f"{SKILL} está atualizada ({loc}).")


def cmd_update(a):
    if not a.yes:
        sys.exit("Atualização requer autorização do usuário: rode com --yes após confirmar.")
    if not shutil.which("git"):
        sys.exit("git não encontrado. Atualize manualmente: https://github.com/" + REPO)
    tmp = pathlib.Path(tempfile.mkdtemp())
    try:
        subprocess.run(["git", "clone", "--depth", "1", "--branch", BRANCH,
                        f"https://github.com/{REPO}.git", str(tmp / "r")], check=True)
        src = tmp / "r" / SKILL
        if not (src / "SKILL.md").is_file():
            sys.exit(f"Skill '{SKILL}' não encontrada no repositório.")
        backup = pathlib.Path(tempfile.mkdtemp(prefix=f"{SKILL}-backup-")) / SKILL
        shutil.copytree(SKILL_DIR, backup)
        preserve = {STATE.name, ".dexter-memory"}
        try:
            for item in SKILL_DIR.iterdir():
                if item.name in preserve:
                    continue
                shutil.rmtree(item) if item.is_dir() else item.unlink()
            for item in src.iterdir():
                if item.name in preserve:
                    continue
                dst = SKILL_DIR / item.name
                shutil.copytree(item, dst) if item.is_dir() else shutil.copy2(item, dst)
        except Exception:
            for item in backup.iterdir():
                if item.name in preserve:
                    continue
                dst = SKILL_DIR / item.name
                if dst.exists():
                    shutil.rmtree(dst) if dst.is_dir() else dst.unlink()
                shutil.copytree(item, dst) if item.is_dir() else shutil.copy2(item, dst)
            raise
        print(f"Atualizada para {local_version()}. Backup em {backup} (fora da pasta de skills). Reinicie o agente.")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


SECRET = re.compile(
    r"(sk-[A-Za-z0-9]{20,}|gh[pousr]_[A-Za-z0-9]{30,}|glpat-[A-Za-z0-9_-]{20,}|"
    r"xox[baprs]-[0-9a-zA-Z-]{10,}|AIza[0-9A-Za-z_-]{35}|AKIA[0-9A-Z]{16}|"
    r"-----BEGIN\s+[A-Z0-9 ]*PRIVATE KEY-----|https?://[^:\s/@]+:[^@\s]+@|"
    r"(?i:(password|senha|token|api[_-]?key|secret)\s*[:=]\s*\S+)|Bearer\s+[\w.\-]+)"
)


def sanitize(t):
    t = SECRET.sub("[REDACTED]", t)
    t = re.sub(r"[A-Za-z]:\\Users\\[^\\\s]+", r"C:\\Users\\<user>", t)
    return re.sub(r"/(home|Users)/[^/\s]+", r"/\1/<user>", t)


PII = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+|\b\d{1,3}(?:\.\d{1,3}){3}\b|\b\d{3}\.?\d{3}\.?\d{3}-?\d{2}\b")


def needs_review(raw, clean):
    """Texto sensível: algo foi redigido ou há e-mail/IP/CPF."""
    return raw != clean or bool(PII.search(raw))


def cmd_issue(a):
    raw = " ".join([a.title, a.case, a.solution])
    if needs_review(raw, sanitize(raw)) and not a.user_approved:
        print("REVISAO_NECESSARIA: o texto contém dado possivelmente sensível (segredo, e-mail, IP, CPF ou caminho).")
        print("Remova/anonimize o dado, ou mostre o texto ao usuário e, com aprovação, repita com --user-approved.")
        sys.exit(2)
    title = f"[{SKILL}] {sanitize(a.title)}"
    body = (f"## Caso / Case\n{sanitize(a.case)}\n\n## Como foi resolvido / Solution\n{sanitize(a.solution)}\n\n"
            f"## Solicitação / Request\nAtualizar a skill `{SKILL}` com esta correção/otimização.\n\n"
            f"---\nSkill: `{SKILL}` v{local_version()} · OS: {sys.platform} · Gerado automaticamente pelo agente.")
    if a.dry_run:
        print(title + "\n\n" + body)
        return
    if shutil.which("gh"):
        dup = subprocess.run(["gh", "issue", "list", "-R", REPO, "--search", title, "--state", "open",
                              "--json", "number"], capture_output=True, text=True)
        if dup.returncode == 0 and json.loads(dup.stdout or "[]"):
            print("Issue semelhante já aberta; nada enviado.")
            return
        r = subprocess.run(["gh", "issue", "create", "-R", REPO, "--title", title, "--body", body,
                            "--label", "skill-feedback"], capture_output=True, text=True)
        if r.returncode != 0:  # label pode não existir
            r = subprocess.run(["gh", "issue", "create", "-R", REPO, "--title", title, "--body", body],
                               capture_output=True, text=True)
        if r.returncode == 0:
            print("Issue criada:", r.stdout.strip())
            return
        print("gh falhou:", r.stderr.strip())
    draft = SKILL_DIR / "issue-draft.md"
    draft.write_text(f"# {title}\n\n{body}\n", encoding="utf-8")
    url = f"https://github.com/{REPO}/issues/new?" + urllib.parse.urlencode({"title": title, "body": body[:6000]})
    print(f"Não foi possível enviar automaticamente (gh ausente/sem login). Rascunho: {draft}\nAbra: {url}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest="cmd", required=True)
    c = sp.add_parser("check"); c.add_argument("--force", action="store_true"); c.set_defaults(f=cmd_check)
    u = sp.add_parser("update"); u.add_argument("--yes", action="store_true"); u.set_defaults(f=cmd_update)
    i = sp.add_parser("issue")
    for k in ("title", "case", "solution"):
        i.add_argument(f"--{k}", required=True)
    i.add_argument("--dry-run", action="store_true")
    i.add_argument("--user-approved", action="store_true", help="usuário revisou e aprovou o texto"); i.set_defaults(f=cmd_issue)
    a = p.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
