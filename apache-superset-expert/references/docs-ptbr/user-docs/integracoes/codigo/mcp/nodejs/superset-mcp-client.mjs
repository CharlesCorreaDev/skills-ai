// Cliente do MCP server do Superset com o SDK oficial (@modelcontextprotocol/sdk).
//
//   npm install
//   SUPERSET_MCP_URL=http://localhost:5008/mcp SUPERSET_MCP_TOKEN=<api key> node superset-mcp-client.mjs
import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StreamableHTTPClientTransport } from "@modelcontextprotocol/sdk/client/streamableHttp.js";

const url = process.env.SUPERSET_MCP_URL ?? "http://localhost:5008/mcp";
const token = process.env.SUPERSET_MCP_TOKEN; // API key do Superset ou JWT

const transport = new StreamableHTTPClientTransport(new URL(url), {
  requestInit: token ? { headers: { Authorization: `Bearer ${token}` } } : {},
});
const client = new Client({ name: "exemplo-node", version: "1.0.0" });

// Prefere structuredContent; senão, decodifica o texto (o Superset devolve JSON como texto por padrão)
function asData(result) {
  if (result.isError) throw new Error(JSON.stringify(result.content));
  if (result.structuredContent) return result.structuredContent;
  const text = (result.content ?? []).map((c) => c.text ?? "").join("");
  try { return JSON.parse(text); } catch { return text; }
}

try {
  await client.connect(transport); // initialize + notifications/initialized

  const { tools } = await client.listTools();
  console.log(`${tools.length} ferramentas:`, tools.slice(0, 10).map((t) => t.name).join(", "));

  console.log("health_check ->", asData(await client.callTool({ name: "health_check", arguments: {} })));

  // Os parâmetros das ferramentas do Superset vão dentro de "request"
  const dash = asData(await client.callTool({
    name: "list_dashboards",
    arguments: { request: { page: 1, page_size: 5 } },
  }));
  for (const d of dash.dashboards ?? []) console.log(`  #${d.id} ${d.dashboard_title}`);

  const sql = asData(await client.callTool({
    name: "execute_sql",
    arguments: { request: { database_id: 1, sql: "SELECT 1 AS um" } },
  }));
  console.log("execute_sql ->", sql.rows);
} finally {
  await client.close();
}
