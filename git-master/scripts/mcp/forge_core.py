"""Núcleo MCP (stdio, JSON-RPC 2.0) para forges Git. Somente stdlib. Autor: Charles Corrêa.

Provedores: github, gitlab, bitbucket, codeberg, gitea, forgejo.
Leitura por padrão; escrita (PR/MR, release/tag) exige confirm=true.
Tokens vêm do ambiente e nunca são impressos.
"""
import base64
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

MAX_OUT = 20000
PROTOCOL = "2024-11-05"


class Forge:
    name = ""
    env_token = ""
    default_url = ""

    def __init__(self):
        self.token = os.environ.get(self.env_token, "")
        self.base = self.api_base()

    def api_base(self):
        return self.default_url

    def headers(self):
        h = {"Accept": "application/json", "User-Agent": "git-master-mcp/0.1.0-beta"}
        if self.token:
            h.update(self.auth_header())
        return h

    def auth_header(self):
        return {"Authorization": f"Bearer {self.token}"}

    # operações: devolvem (método, caminho, corpo|None)
    def repo(self, o, r): raise NotImplementedError
    def branches(self, o, r): raise NotImplementedError
    def pulls(self, o, r, state): raise NotImplementedError
    def issues(self, o, r, state): raise NotImplementedError
    def file(self, o, r, path, ref): raise NotImplementedError
    def tags(self, o, r): raise NotImplementedError
    def create_pr(self, o, r, title, head, base, body): raise NotImplementedError
    def create_release(self, o, r, tag, name, body): raise NotImplementedError
    def create_issue(self, o, r, title, body): raise NotImplementedError


def q(s):
    return urllib.parse.quote(s, safe="")


class GitHub(Forge):
    name, env_token, default_url = "github", "GITHUB_TOKEN", "https://api.github.com"
    def headers(self):
        h = super().headers(); h["X-GitHub-Api-Version"] = "2022-11-28"; return h
    def repo(self, o, r): return "GET", f"/repos/{q(o)}/{q(r)}", None
    def branches(self, o, r): return "GET", f"/repos/{q(o)}/{q(r)}/branches", None
    def pulls(self, o, r, s): return "GET", f"/repos/{q(o)}/{q(r)}/pulls?state={s}", None
    def issues(self, o, r, s): return "GET", f"/repos/{q(o)}/{q(r)}/issues?state={s}", None
    def file(self, o, r, p, ref):
        return "GET", f"/repos/{q(o)}/{q(r)}/contents/{urllib.parse.quote(p)}" + (f"?ref={q(ref)}" if ref else ""), None
    def tags(self, o, r): return "GET", f"/repos/{q(o)}/{q(r)}/tags", None
    def create_pr(self, o, r, t, h, b, body):
        return "POST", f"/repos/{q(o)}/{q(r)}/pulls", {"title": t, "head": h, "base": b, "body": body}
    def create_release(self, o, r, tag, n, body):
        return "POST", f"/repos/{q(o)}/{q(r)}/releases", {"tag_name": tag, "name": n or tag, "body": body}
    def create_issue(self, o, r, title, body):
        return "POST", f"/repos/{q(o)}/{q(r)}/issues", {"title": title, "body": body}


class GitLab(Forge):
    name, env_token, default_url = "gitlab", "GITLAB_TOKEN", "https://gitlab.com"
    def api_base(self): return os.environ.get("GITLAB_URL", self.default_url).rstrip("/") + "/api/v4"
    def auth_header(self): return {"PRIVATE-TOKEN": self.token}
    def pid(self, o, r): return q(f"{o}/{r}")
    def repo(self, o, r): return "GET", f"/projects/{self.pid(o, r)}", None
    def branches(self, o, r): return "GET", f"/projects/{self.pid(o, r)}/repository/branches", None
    def pulls(self, o, r, s):
        st = {"open": "opened", "closed": "closed", "all": "all"}.get(s, s)
        return "GET", f"/projects/{self.pid(o, r)}/merge_requests?state={st}", None
    def issues(self, o, r, s):
        st = {"open": "opened", "closed": "closed", "all": "all"}.get(s, s)
        return "GET", f"/projects/{self.pid(o, r)}/issues?state={st}", None
    def file(self, o, r, p, ref):
        return "GET", f"/projects/{self.pid(o, r)}/repository/files/{q(p)}?ref={q(ref or 'HEAD')}", None
    def tags(self, o, r): return "GET", f"/projects/{self.pid(o, r)}/repository/tags", None
    def create_pr(self, o, r, t, h, b, body):
        return "POST", f"/projects/{self.pid(o, r)}/merge_requests", \
            {"title": t, "source_branch": h, "target_branch": b, "description": body}
    def create_release(self, o, r, tag, n, body):
        return "POST", f"/projects/{self.pid(o, r)}/releases", \
            {"tag_name": tag, "name": n or tag, "description": body}
    def create_issue(self, o, r, title, body):
        return "POST", f"/projects/{self.pid(o, r)}/issues", {"title": title, "description": body}


class Bitbucket(Forge):
    name, env_token, default_url = "bitbucket", "BITBUCKET_TOKEN", "https://api.bitbucket.org/2.0"
    def auth_header(self):
        user = os.environ.get("BITBUCKET_USERNAME")
        if user:  # app password
            return {"Authorization": "Basic " + base64.b64encode(f"{user}:{self.token}".encode()).decode()}
        return {"Authorization": f"Bearer {self.token}"}
    def repo(self, o, r): return "GET", f"/repositories/{q(o)}/{q(r)}", None
    def branches(self, o, r): return "GET", f"/repositories/{q(o)}/{q(r)}/refs/branches", None
    def pulls(self, o, r, s):
        st = {"open": "OPEN", "closed": "MERGED", "all": ""}.get(s, s.upper())
        return "GET", f"/repositories/{q(o)}/{q(r)}/pullrequests" + (f"?state={st}" if st else ""), None
    def issues(self, o, r, s): return "GET", f"/repositories/{q(o)}/{q(r)}/issues", None
    def file(self, o, r, p, ref):
        return "GET", f"/repositories/{q(o)}/{q(r)}/src/{q(ref or 'HEAD')}/{urllib.parse.quote(p)}", None
    def tags(self, o, r): return "GET", f"/repositories/{q(o)}/{q(r)}/refs/tags", None
    def create_pr(self, o, r, t, h, b, body):
        return "POST", f"/repositories/{q(o)}/{q(r)}/pullrequests", {
            "title": t, "description": body,
            "source": {"branch": {"name": h}}, "destination": {"branch": {"name": b}}}
    def create_release(self, o, r, tag, n, body):
        raise ValueError("Bitbucket não possui API de releases; use tags (git tag -a) e Downloads.")
    def create_issue(self, o, r, title, body):
        return "POST", f"/repositories/{q(o)}/{q(r)}/issues", {"title": title, "content": {"raw": body}}


class GiteaLike(Forge):
    """Gitea, Forgejo e Codeberg (Forgejo) compartilham a API /api/v1."""
    url_env = ""
    def api_base(self):
        url = os.environ.get(self.url_env, "") or self.default_url
        return (url.rstrip("/") + "/api/v1") if url else ""
    def auth_header(self): return {"Authorization": f"token {self.token}"}
    def repo(self, o, r): return "GET", f"/repos/{q(o)}/{q(r)}", None
    def branches(self, o, r): return "GET", f"/repos/{q(o)}/{q(r)}/branches", None
    def pulls(self, o, r, s): return "GET", f"/repos/{q(o)}/{q(r)}/pulls?state={s}", None
    def issues(self, o, r, s): return "GET", f"/repos/{q(o)}/{q(r)}/issues?type=issues&state={s}", None
    def file(self, o, r, p, ref):
        return "GET", f"/repos/{q(o)}/{q(r)}/contents/{urllib.parse.quote(p)}" + (f"?ref={q(ref)}" if ref else ""), None
    def tags(self, o, r): return "GET", f"/repos/{q(o)}/{q(r)}/tags", None
    def create_pr(self, o, r, t, h, b, body):
        return "POST", f"/repos/{q(o)}/{q(r)}/pulls", {"title": t, "head": h, "base": b, "body": body}
    def create_release(self, o, r, tag, n, body):
        return "POST", f"/repos/{q(o)}/{q(r)}/releases", {"tag_name": tag, "name": n or tag, "body": body}
    def create_issue(self, o, r, title, body):
        return "POST", f"/repos/{q(o)}/{q(r)}/issues", {"title": title, "body": body}


class Gitea(GiteaLike):
    name, env_token, url_env = "gitea", "GITEA_TOKEN", "GITEA_URL"


class Forgejo(GiteaLike):
    name, env_token, url_env = "forgejo", "FORGEJO_TOKEN", "FORGEJO_URL"


class Codeberg(GiteaLike):
    name, env_token, url_env, default_url = "codeberg", "CODEBERG_TOKEN", "CODEBERG_URL", "https://codeberg.org"


PROVIDERS = {c.name: c for c in (GitHub, GitLab, Bitbucket, Gitea, Forgejo, Codeberg)}


def http(forge, method, path, body=None):
    if not forge.base:
        raise ValueError("URL da instância não configurada (GITEA_URL / FORGEJO_URL).")
    url = forge.base + path
    parsed = urllib.parse.urlparse(url)
    is_local_http = parsed.scheme == "http" and parsed.hostname in ("localhost", "127.0.0.1")
    if parsed.scheme != "https" and not is_local_http:
        raise ValueError("Somente HTTPS (ou http://localhost / 127.0.0.1) é permitido.")
    data = json.dumps(body).encode() if body is not None else None
    h = forge.headers()
    if data:
        h["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=h, method=method)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            raw = r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        raw = e.read().decode("utf-8", "replace")
        raise ValueError(f"HTTP {e.code}: {raw[:500]}")
    except urllib.error.URLError as e:
        raise ValueError(f"Falha de rede: {e.reason}")
    return raw


def tools_schema(forge_name):
    own = {"owner": {"type": "string", "description": "Usuário/organização/workspace/grupo"},
           "repo": {"type": "string", "description": "Nome do repositório"}}
    def t(n, d, extra=None, req=()):
        props = dict(own); props.update(extra or {})
        return {"name": f"{forge_name}_{n}", "description": f"[{forge_name}] {d}",
                "inputSchema": {"type": "object", "properties": props,
                                "required": ["owner", "repo", *req]}}
    state = {"state": {"type": "string", "enum": ["open", "closed", "all"], "default": "open"}}
    confirm = {"confirm": {"type": "boolean", "description": "Deve ser true; confirme com o usuário antes."}}
    return [
        t("get_repo", "Metadados do repositório (somente leitura)."),
        t("list_branches", "Lista branches."),
        t("list_pull_requests", "Lista PRs/MRs.", state),
        t("list_issues", "Lista issues.", state),
        t("get_file", "Lê arquivo/conteúdo.", {"path": {"type": "string"}, "ref": {"type": "string"}}, ["path"]),
        t("list_tags", "Lista tags."),
        t("create_pull_request", "ESCRITA: abre PR/MR. Requer confirm=true.",
          {"title": {"type": "string"}, "head": {"type": "string"}, "base": {"type": "string"},
           "body": {"type": "string"}, **confirm}, ["title", "head", "base", "confirm"]),
        t("create_issue", "ESCRITA: abre issue. Requer confirm=true.",
          {"title": {"type": "string"}, "body": {"type": "string"}, **confirm}, ["title", "confirm"]),
        t("create_release", "ESCRITA: cria release/tag. Requer confirm=true.",
          {"tag": {"type": "string", "description": "Tag SemVer, ex.: v1.2.3"}, "name": {"type": "string"},
           "body": {"type": "string"}, **confirm}, ["tag", "confirm"]),
    ]


def call_tool(forge, short, a):
    o, r = a.get("owner"), a.get("repo")
    if not o or not r:
        raise ValueError("owner e repo são obrigatórios.")
    st = a.get("state", "open")
    if st not in ("open", "closed", "all"):
        raise ValueError("state deve ser 'open', 'closed' ou 'all'.")
    if short == "get_file":
        raw_path = str(a.get("path", ""))
        if ".." in raw_path.replace("\\", "/").split("/"):
            raise ValueError("path inválido: segmentos '..' não são permitidos.")
    if short in ("create_pull_request", "create_release", "create_issue") and a.get("confirm") is not True:
        raise ValueError("Operação de escrita bloqueada: confirm=true é obrigatório após aprovação do usuário.")
    if short == "create_release":
        import re
        if not re.match(r"^v?\d+\.\d+\.\d+(-[0-9A-Za-z.-]+)?(\+[0-9A-Za-z.-]+)?$", a.get("tag", "")):
            raise ValueError("tag deve seguir SemVer 2.0.0 (ex.: v1.2.3, 1.0.0-beta.1).")
    ops = {
        "get_repo": lambda: forge.repo(o, r),
        "list_branches": lambda: forge.branches(o, r),
        "list_pull_requests": lambda: forge.pulls(o, r, st),
        "list_issues": lambda: forge.issues(o, r, st),
        "get_file": lambda: forge.file(o, r, a["path"], a.get("ref")),
        "list_tags": lambda: forge.tags(o, r),
        "create_pull_request": lambda: forge.create_pr(o, r, a["title"], a["head"], a["base"], a.get("body", "")),
        "create_issue": lambda: forge.create_issue(o, r, a["title"], a.get("body", "")),
        "create_release": lambda: forge.create_release(o, r, a["tag"], a.get("name"), a.get("body", "")),
    }
    if short not in ops:
        raise ValueError(f"Ferramenta desconhecida: {short}")
    method, path, body = ops[short]()
    out = http(forge, method, path, body)
    return out if len(out) <= MAX_OUT else out[:MAX_OUT] + "\n…[truncado]"


def serve(forge_name):
    forge = PROVIDERS[forge_name]()
    tools = tools_schema(forge_name)
    prefix = forge_name + "_"

    def send(obj):
        sys.stdout.write(json.dumps(obj) + "\n"); sys.stdout.flush()

    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            m = json.loads(line)
        except json.JSONDecodeError:
            continue
        if not isinstance(m, dict):
            continue
        mid, method, params = m.get("id"), m.get("method"), m.get("params") or {}
        if mid is None:  # notificação
            continue
        if method == "initialize":
            send({"jsonrpc": "2.0", "id": mid, "result": {
                "protocolVersion": PROTOCOL, "capabilities": {"tools": {}},
                "serverInfo": {"name": f"git-master-{forge_name}", "version": "0.1.0-beta"}}})
        elif method == "tools/list":
            send({"jsonrpc": "2.0", "id": mid, "result": {"tools": tools}})
        elif method == "tools/call":
            name = params.get("name", "")
            try:
                if not name.startswith(prefix):
                    raise ValueError(f"Ferramenta desconhecida: {name}")
                text = call_tool(forge, name[len(prefix):], params.get("arguments") or {})
                send({"jsonrpc": "2.0", "id": mid, "result": {"content": [{"type": "text", "text": text}]}})
            except (ValueError, KeyError, TypeError) as e:
                msg = str(e).replace(forge.token, "***") if forge.token else str(e)
                send({"jsonrpc": "2.0", "id": mid, "result": {
                    "isError": True, "content": [{"type": "text", "text": msg}]}})
        elif method == "ping":
            send({"jsonrpc": "2.0", "id": mid, "result": {}})
        else:
            send({"jsonrpc": "2.0", "id": mid, "error": {"code": -32601, "message": "Method not found"}})
