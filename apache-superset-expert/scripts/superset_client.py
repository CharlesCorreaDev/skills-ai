#!/usr/bin/env python3
"""Cliente mínimo da API REST do Apache Superset (stdlib apenas).

Uso / Usage:
  SUPERSET_URL=http://localhost:8088 SUPERSET_USERNAME=admin SUPERSET_PASSWORD=... \
  python superset_client.py GET /api/v1/dashboard/ --rison "(page:0,page_size:10)"
  python superset_client.py POST /api/v1/chart/data --json '{"datasource":{...}}'

Auth: JWT (usuário/senha) ou SUPERSET_API_KEY. Trata CSRF e cookies automaticamente.
"""
import argparse
import http.cookiejar
import json
import os
import sys
import urllib.parse
import urllib.request


class SupersetClient:
    def __init__(self, base_url, username=None, password=None, api_key=None):
        self.base = base_url.rstrip("/")
        parsed = urllib.parse.urlparse(self.base)
        if parsed.scheme != "https" and not (parsed.scheme == "http" and parsed.hostname in ("localhost", "127.0.0.1")):
            raise ValueError("SUPERSET_URL deve usar HTTPS (ou http://localhost).")
        self.jar = http.cookiejar.CookieJar()
        self.opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(self.jar))
        self.token = api_key
        self.csrf = None
        if not self.token:
            if not (username and password):
                raise ValueError("Defina SUPERSET_API_KEY ou SUPERSET_USERNAME/SUPERSET_PASSWORD")
            res = self._raw("POST", "/api/v1/security/login",
                            {"username": username, "password": password, "provider": "db", "refresh": True})
            self.token = res["access_token"]

    def _raw(self, method, path, body=None, headers=None):
        data = json.dumps(body).encode() if body is not None else None
        req = urllib.request.Request(self.base + path, data=data, method=method)
        req.add_header("Content-Type", "application/json")
        if getattr(self, "token", None):
            req.add_header("Authorization", f"Bearer {self.token}")
        for k, v in (headers or {}).items():
            req.add_header(k, v)
        with self.opener.open(req, timeout=60) as r:
            text = r.read().decode()
            return json.loads(text) if text else {}

    def request(self, method, path, body=None, rison=None):
        if rison:
            path += ("&" if "?" in path else "?") + "q=" + urllib.parse.quote(rison)
        headers = {}
        if method.upper() in ("POST", "PUT", "DELETE"):
            if not self.csrf:
                self.csrf = self._raw("GET", "/api/v1/security/csrf_token/")["result"]
            headers = {"X-CSRFToken": self.csrf, "Referer": self.base}
        return self._raw(method.upper(), path, body, headers)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("method")
    p.add_argument("path")
    p.add_argument("--json", help="corpo JSON")
    p.add_argument("--rison", help="parâmetro q (Rison), ex.: (page:0,page_size:5)")
    a = p.parse_args()
    env = os.environ
    if "SUPERSET_URL" not in env:
        sys.exit("Defina SUPERSET_URL")
    c = SupersetClient(env["SUPERSET_URL"], env.get("SUPERSET_USERNAME"),
                       env.get("SUPERSET_PASSWORD"), env.get("SUPERSET_API_KEY"))
    print(json.dumps(c.request(a.method, a.path, json.loads(a.json) if a.json else None, a.rison),
                     indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
