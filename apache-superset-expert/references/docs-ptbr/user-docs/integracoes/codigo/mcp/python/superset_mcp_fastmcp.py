"""Cliente do MCP server do Superset usando a biblioteca `fastmcp`
(a mesma que o Superset usa no servidor).

    pip install fastmcp
    export SUPERSET_MCP_URL=http://localhost:5008/mcp
    export SUPERSET_MCP_TOKEN=<api key do Superset ou JWT>
    python superset_mcp_fastmcp.py
"""
import asyncio
import json
import os

from fastmcp import Client

URL = os.environ.get("SUPERSET_MCP_URL", "http://localhost:5008/mcp")
TOKEN = os.environ.get("SUPERSET_MCP_TOKEN")  # None => modo dev (sem auth)


def as_data(result):
    """Prefere structuredContent; senão, tenta decodificar o texto como JSON."""
    if getattr(result, "structured_content", None):
        return result.structured_content
    text = "".join(getattr(c, "text", "") for c in result.content)
    try:
        return json.loads(text)
    except ValueError:
        return text


async def main() -> None:
    # auth="<token>" envia "Authorization: Bearer <token>" em toda requisição
    async with Client(URL, auth=TOKEN, timeout=60) as client:
        tools = await client.list_tools()
        print(f"{len(tools)} ferramentas:", ", ".join(t.name for t in tools[:10]), "...")

        print("health_check ->", as_data(await client.call_tool("health_check", {})))

        # As ferramentas do Superset recebem os parâmetros dentro de "request"
        dash = await client.call_tool(
            "list_dashboards", {"request": {"page": 1, "page_size": 5}}
        )
        for d in as_data(dash).get("dashboards", []):
            print(f"  #{d['id']} {d['dashboard_title']}")

        sql = await client.call_tool(
            "execute_sql",
            {"request": {"database_id": 1, "sql": "SELECT 'Sul' AS regiao, 10 AS total"}},
        )
        print("execute_sql ->", as_data(sql).get("rows"))


if __name__ == "__main__":
    asyncio.run(main())
