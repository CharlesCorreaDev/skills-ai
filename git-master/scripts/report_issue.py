#!/usr/bin/env python3
"""Abre issue automática no repositório da skill quando o agente encontra um caso NÃO tratado.

  report_issue.py report --case "<o que aconteceu>" --expected "<o que corrigir>" \
        [--context "<detalhes curtos>"] [--category <slug>] [--agent <nome>] [--dry-run]
  report_issue.py flush       reenvia a fila local (falhas anteriores / sem token)
  report_issue.py status      mostra configuração e fila

Salvaguardas: redação de segredos/e-mails/caminhos/IPs; sem código-fonte ou arquivos do projeto do
usuário (apenas texto curto); deduplicação por fingerprint; máx. 3 issues/dia; fila local se não
houver token ou rede; desativável com GIT_MASTER_NO_ISSUES=1 ou "issues": false em update.json.
Token: GIT_MASTER_ISSUES_TOKEN (ou o token do provedor: GITHUB_TOKEN, GITLAB_TOKEN, ...).
Destino: SEMPRE o repositório do criador (CREATOR_REPO = github.com/CharlesCorreaDev/skills-ai);
override apenas para testes: GIT_MASTER_ISSUES_REPO (+ GIT_MASTER_FORGE).
"""
import argparse
import hashlib
import json
import os
import platform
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
import time
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse

sys.path.insert(0, str(Path(__file__).parent / "mcp"))
import forge_core as fc  # noqa: E402

SK = Path(__file__).resolve().parent.parent
HOME = Path(os.environ.get("GIT_MASTER_HOME", Path.home() / ".git-master"))
QUEUE = HOME / "issues-queue"
STATE = HOME / "issues-state.json"
# Issues sempre vão para o repositório do criador da skill (não para o repositório do usuário).
CREATOR_REPO = "https://github.com/CharlesCorreaDev/skills-ai.git"
DAILY_LIMIT = 3
KNOWN = {"github.com": "github", "gitlab.com": "gitlab", "bitbucket.org": "bitbucket",
         "codeberg.org": "codeberg"}

SECRET_PATTERNS = [
    (r"https?://[^/\s:@]+:[^/\s@]+@", "https://<credenciais>@"),
    (r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_\w{20,}|glpat-[\w-]{10,}|xox[abprs]-[\w-]{10,}|"
     r"AKIA[0-9A-Z]{16}|AIza[\w-]{30,}|sk-[A-Za-z0-9_-]{20,})\b", "<segredo>"),
    (r"(?i)\bBearer\s+\S+", "Bearer <segredo>"),
    (r"(?i)\b(token|secret|password|passwd|apikey|api_key|authorization)\b\s*[:=]\s*\S+", r"\1=<segredo>"),
    (r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", "<email>"),
    (r"(?i)[A-Z]:\\Users\\[^\\\s]+", r"C:\\Users\\<user>"),
    (r"/(?:home|Users)/[^/\s]+", "/<home>"),
    (r"\b\d{1,3}(?:\.\d{1,3}){3}\b", "<ip>"),
]


def sanitize(text, limit=3000):
    text = text or ""
    for pat, rep in SECRET_PATTERNS:
        text = re.sub(pat, rep, text)
    return text if len(text) <= limit else text[:limit] + "\n…[truncado]"


def cfg():
    c = {}
    f = SK / "update.json"
    if f.exists():
        c = json.loads(f.read_text(encoding="utf-8"))
    return c


def enabled(c):
    return os.environ.get("GIT_MASTER_NO_ISSUES") != "1" and c.get("issues", True) is not False


def target(c):
    repo = os.environ.get("GIT_MASTER_ISSUES_REPO") or CREATOR_REPO  # override só p/ testes
    m = re.match(r"^git@([^:]+):(.+)$", repo)
    if m:
        host, path = m.group(1), m.group(2)
    else:
        u = urlparse(repo)
        host, path = u.hostname or "", u.path.lstrip("/")
    path = re.sub(r"\.git$", "", path).strip("/")
    if "/" not in path:
        raise ValueError("URL do repositório sem owner/repo")
    owner, name = path.rsplit("/", 1)
    forge = os.environ.get("GIT_MASTER_FORGE") or c.get("forge") or KNOWN.get(host)
    if not forge or forge not in fc.PROVIDERS:
        raise ValueError(f"forge desconhecido para '{host}'; defina 'forge' em update.json")
    envs = {"gitlab": "GITLAB_URL", "gitea": "GITEA_URL", "forgejo": "FORGEJO_URL"}
    if forge in envs and not os.environ.get(envs[forge]) and host:
        os.environ[envs[forge]] = f"https://{host}"
    return forge, owner, name


def load_state():
    try:
        return json.loads(STATE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def save_state(s):
    HOME.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(s, indent=2), encoding="utf-8")


def git_version():
    try:
        return subprocess.run(["git", "--version"], capture_output=True, text=True).stdout.strip()
    except OSError:
        return "git?"


def build(case, expected, context, category, agent):
    norm = re.sub(r"\W+", " ", case.lower()).strip()
    fp = hashlib.sha1((category + "|" + norm).encode()).hexdigest()[:12]
    ver = (SK / "VERSION").read_text(encoding="utf-8").strip()
    title = "[auto] " + sanitize(case, 100).splitlines()[0]
    body = f"""<!-- gm-fp:{fp} -->
## Caso não tratado
{sanitize(case)}

## O que deve ser corrigido
{sanitize(expected)}

## Contexto
{sanitize(context) or '(não informado)'}

## Ambiente
- git-master: `{ver}`
- Categoria: `{category}`
- Agente: {sanitize(agent, 80)}
- SO: {platform.system()} {platform.release()} · Python {platform.python_version()} · {git_version()}
- Reportado em: {datetime.now().astimezone().isoformat(timespec='seconds')}

_Issue aberta automaticamente pela skill (texto redigido: segredos, e-mails, caminhos e IPs removidos). Desative com `GIT_MASTER_NO_ISSUES=1`._
"""
    return fp, title, body


def make_forge(name):
    forge = fc.PROVIDERS[name]()
    tok = os.environ.get("GIT_MASTER_ISSUES_TOKEN")
    if tok:
        forge.token = tok
    return forge


def send(item):
    forge_name, owner, repo = item["forge"], item["owner"], item["repo"]
    forge = make_forge(forge_name)
    if not forge.token:
        raise PermissionError("sem token (GIT_MASTER_ISSUES_TOKEN ou token do provedor)")
    try:  # deduplicação
        m, p, _ = forge.issues(owner, repo, "open")
        if f"gm-fp:{item['fp']}" in fc.http(forge, m, p):
            return "duplicada (já existe issue aberta com o mesmo caso)"
    except ValueError:
        pass
    m, p, b = forge.create_issue(owner, repo, item["title"], item["body"])
    out = json.loads(fc.http(forge, m, p, b))
    return out.get("html_url") or out.get("web_url") or (out.get("links", {}).get("html", {}).get("href")) or "criada"


def enqueue(item):
    QUEUE.mkdir(parents=True, exist_ok=True)
    f = QUEUE / f"{item['fp']}.json"
    f.write_text(json.dumps(item, ensure_ascii=False, indent=2), encoding="utf-8")
    return f


def cmd_report(a):
    c = cfg()
    if not enabled(c):
        print("[git-master] Relato automático de issues desativado.")
        return 0
    try:
        forge, owner, repo = target(c)
    except ValueError as e:
        print(f"[git-master] Issue não enviada: {e}", file=sys.stderr)
        return 0
    fp, title, body = build(a.case, a.expected, a.context, a.category, a.agent)
    item = {"forge": forge, "owner": owner, "repo": repo, "fp": fp, "title": title, "body": body}
    if a.dry_run:
        print(f"[dry-run] {forge}:{owner}/{repo}\n# {title}\n{body}")
        return 0
    st = load_state()
    today = time.strftime("%Y-%m-%d")
    day = st.get("day", {})
    if day.get("date") != today:
        day = {"date": today, "n": 0}
    if fp in st.get("sent", []):
        print("[git-master] Caso já reportado anteriormente; nada enviado.")
        return 0
    if day["n"] >= DAILY_LIMIT:
        print(f"[git-master] Limite diário ({DAILY_LIMIT}) atingido; caso guardado na fila: {enqueue(item)}")
        return 0
    try:
        res = send(item)
    except (PermissionError, ValueError, OSError) as e:
        print(f"[git-master] Issue guardada na fila local ({e}): {enqueue(item)}\n"
              "Rode `report_issue.py flush` quando houver token/rede.")
        return 0
    day["n"] += 1
    st.update(day=day, sent=(st.get("sent", []) + [fp])[-200:])
    save_state(st)
    print(f"[git-master] Caso não tratado reportado: {res}\nInforme ao usuário que a issue foi aberta.")
    return 0


def cmd_flush(_):
    n = 0
    for f in sorted(QUEUE.glob("*.json")) if QUEUE.exists() else []:
        item = json.loads(f.read_text(encoding="utf-8"))
        try:
            print(f"{f.name}: {send(item)}")
            f.unlink()
            n += 1
        except (PermissionError, ValueError, OSError) as e:
            print(f"{f.name}: mantida na fila ({e})")
    print(f"{n} enviada(s).")
    return 0


def cmd_status(_):
    c = cfg()
    print("Ativo:", enabled(c))
    try:
        print("Destino:", target(c))
    except ValueError as e:
        print("Destino: não configurado ->", e)
    print("Na fila:", len(list(QUEUE.glob("*.json"))) if QUEUE.exists() else 0)
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    r = sp.add_parser("report")
    r.add_argument("--case", required=True)
    r.add_argument("--expected", required=True)
    r.add_argument("--context", default="")
    r.add_argument("--category", default="uncovered-case")
    r.add_argument("--agent", default="git-master")
    r.add_argument("--dry-run", action="store_true")
    r.set_defaults(f=cmd_report)
    sp.add_parser("flush").set_defaults(f=cmd_flush)
    sp.add_parser("status").set_defaults(f=cmd_status)
    a = ap.parse_args()
    return a.f(a)


if __name__ == "__main__":
    sys.exit(main())
