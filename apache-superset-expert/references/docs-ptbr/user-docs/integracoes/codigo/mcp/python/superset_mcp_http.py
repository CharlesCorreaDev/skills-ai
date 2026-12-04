"""Cliente MCP "cru" (JSON-RPC 2.0 sobre Streamable HTTP) usando só `requests`.
Útil para entender o protocolo ou para ambientes sem SDK MCP.

    pip install requests
    export SUPERSET_MCP_URL=http://localhost:5008/mcp
    export SUPERSET_MCP_TOKEN=<api key do Superset ou JWT>
    python superset_mcp_http.py
"""
import itertools
import json
import os

import requests


class SupersetMCP:
    PROTOCOL_VERSION = "2025-06-18"

    def __init__(self, url: str, token: str | None = None, timeout: int = 60):
        self.url = url
        self.timeout = timeout
        self.http = requests.Session()
        self.http.headers.update({
            "Content-Type": "application/json",
            # obrigatório: o servidor pode responder em JSON ou em SSE
            "Accept": "application/json, text/event-stream",
        })
        if token:
            self.http.headers["Authorization"] = f"Bearer {token}"
        self.session_id: str | None = None
        self._ids = itertools.count(1)

    # --- transporte -------------------------------------------------------
    def _post(self, payload: dict) -> dict | None:
        headers = {}
        if self.session_id:
            headers["Mcp-Session-Id"] = self.session_id
        r = self.http.post(self.url, json=payload, headers=headers, timeout=self.timeout)
        if r.status_code == 401:
            raise PermissionError("401: token ausente/inválido (veja MCP_AUTH_ENABLED / API key)")
        r.raise_for_status()
        if sid := r.headers.get("Mcp-Session-Id"):
            self.session_id = sid  # só aparece com MCP_STATELESS_HTTP = False
        if r.status_code == 202 or not r.content:
            return None  # notificações não têm corpo
        if r.headers.get("Content-Type", "").startswith("text/event-stream"):
            return self._parse_sse(r.text, payload.get("id"))
        return r.json()

    @staticmethod
    def _parse_sse(body: str, want_id) -> dict:
        data_lines: list[str] = []
        for line in body.splitlines() + [""]:
            if line.startswith("data:"):
                data_lines.append(line[5:].lstrip())
            elif line == "" and data_lines:
                msg = json.loads("\n".join(data_lines))
                data_lines = []
                if msg.get("id") == want_id:
                    return msg
        raise RuntimeError("resposta SSE sem a mensagem esperada")

    def _rpc(self, method: str, params: dict | None = None):
        msg = {"jsonrpc": "2.0", "id": next(self._ids), "method": method}
        if params is not None:
            msg["params"] = params
        resp = self._post(msg)
        if "error" in resp:
            raise RuntimeError(f"JSON-RPC {resp['error'].get('code')}: {resp['error'].get('message')}")
        return resp["result"]

    # --- API MCP ----------------------------------------------------------
    def initialize(self) -> dict:
        result = self._rpc("initialize", {
            "protocolVersion": self.PROTOCOL_VERSION,
            "capabilities": {},
            "clientInfo": {"name": "exemplo-python", "version": "1.0"},
        })
        self._post({"jsonrpc": "2.0", "method": "notifications/initialized"})
        return result

    def list_tools(self) -> list[dict]:
        tools, cursor = [], None
        while True:
            res = self._rpc("tools/list", {"cursor": cursor} if cursor else {})
            tools += res.get("tools", [])
            cursor = res.get("nextCursor")
            if not cursor:
                return tools

    def call(self, name: str, arguments: dict | None = None):
        res = self._rpc("tools/call", {"name": name, "arguments": arguments or {}})
        if res.get("isError"):
            raise RuntimeError(f"{name} falhou: {res.get('content')}")
        if "structuredContent" in res:
            return res["structuredContent"]
        text = "".join(c.get("text", "") for c in res.get("content", []))
        try:
            return json.loads(text)
        except ValueError:
            return text


if __name__ == "__main__":
    mcp = SupersetMCP(os.environ.get("SUPERSET_MCP_URL", "http://localhost:5008/mcp"),
                      os.environ.get("SUPERSET_MCP_TOKEN"))
    info = mcp.initialize()
    print("servidor:", info.get("serverInfo"))
    print("ferramentas:", [t["name"] for t in mcp.list_tools()][:10])
    print("health_check ->", mcp.call("health_check"))
    dash = mcp.call("list_dashboards", {"request": {"page": 1, "page_size": 5}})
    print("dashboards ->", [d["dashboard_title"] for d in dash["dashboards"]])
    sql = mcp.call("execute_sql", {"request": {"database_id": 1, "sql": "SELECT 1"}})
    print("execute_sql ->", sql.get("rows"))
