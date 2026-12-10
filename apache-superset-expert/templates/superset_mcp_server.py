#!/usr/bin/env python3
"""Servidor MCP (code-mode) para Apache Superset: search / describe / execute.

Requer: pip install mcp   |  Env: SUPERSET_URL, SUPERSET_USERNAME+SUPERSET_PASSWORD ou SUPERSET_API_KEY
"""
import json
import os
import sys
import urllib.parse

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
from superset_client import SupersetClient  # noqa: E402
from mcp.server.fastmcp import FastMCP  # noqa: E402

mcp = FastMCP("superset-code-mode")
_client = None

CATALOG = {
    "dashboards.list": ("GET", "/api/v1/dashboard/", "Lista dashboards (Rison: q)"),
    "dashboards.get": ("GET", "/api/v1/dashboard/{id}", "Detalhe de dashboard"),
    "charts.list": ("GET", "/api/v1/chart/", "Lista charts"),
    "charts.data": ("POST", "/api/v1/chart/data", "Dados de um chart"),
    "datasets.list": ("GET", "/api/v1/dataset/", "Lista datasets"),
    "databases.list": ("GET", "/api/v1/database/", "Lista bancos"),
    "sqllab.execute": ("POST", "/api/v1/sqllab/execute/", "Executa SQL no SQL Lab"),
}


def client():
    global _client
    if _client is None:
        e = os.environ
        _client = SupersetClient(e["SUPERSET_URL"], e.get("SUPERSET_USERNAME"),
                                 e.get("SUPERSET_PASSWORD"), e.get("SUPERSET_API_KEY"))
    return _client


@mcp.tool()
def search(query: str) -> str:
    """Busca operações da API Superset por palavra-chave."""
    q = query.lower()
    hits = {k: v[2] for k, v in CATALOG.items() if q in k or q in v[2].lower()}
    return json.dumps(hits, ensure_ascii=False)


@mcp.tool()
def describe(operation: str) -> str:
    """Retorna método, caminho e descrição de uma operação."""
    m, p, d = CATALOG[operation]
    return json.dumps({"method": m, "path": p, "description": d})


@mcp.tool()
def execute(operation: str, path_params: dict | None = None, body: dict | None = None,
            rison: str | None = None) -> str:
    """Executa uma operação do catálogo. Escritas exigem confirmação do usuário no agente."""
    m, p, _ = CATALOG[operation]
    safe_params = {}
    for k, v in (path_params or {}).items():
        sv = str(v)
        if ".." in sv.replace("\\", "/").split("/"):
            raise ValueError("path_params inválido: '..' não é permitido.")
        safe_params[k] = urllib.parse.quote(sv, safe="")
    return json.dumps(client().request(m, p.format(**safe_params), body, rison),
                      ensure_ascii=False)[:20000]


if __name__ == "__main__":
    mcp.run()
