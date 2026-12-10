#!/usr/bin/env node
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";
import { describeRcsTool, RCS_TOOLS, searchRcsCatalog } from "./tools.js";

const server = new McpServer({ name: "rcs-manager", version: "1.0.0" });

function ok(data: unknown) {
  return { content: [{ type: "text" as const, text: JSON.stringify(data, null, 2) }] };
}

function fail(err: unknown) {
  return {
    isError: true,
    content: [{ type: "text" as const, text: JSON.stringify({ error: err instanceof Error ? err.message : String(err) }, null, 2) }],
  };
}

server.tool(
  "rcs_search_tools",
  "Code Mode: descobre ferramentas RCS disponíveis por categoria ou palavra-chave.",
  { query: z.string().optional() },
  async ({ query }) => ok(searchRcsCatalog(query))
);

server.tool(
  "rcs_describe_tool",
  "Code Mode: retorna detalhes e política de mutação de uma ferramenta RCS.",
  { name: z.string().min(1) },
  async ({ name }) => {
    try { return ok(describeRcsTool(name)); } catch (err) { return fail(err); }
  }
);

server.tool(
  "rcs_execute",
  "Code Mode: executa uma operação RCS pelo nome da ferramenta e argumentos.",
  { tool: z.string().min(1), arguments: z.record(z.unknown()).optional().default({}) },
  async ({ tool, arguments: args }) => {
    try {
      const spec = RCS_TOOLS.find((t) => t.name === tool);
      if (!spec) throw new Error(`Ferramenta '${tool}' não encontrada.`);
      const parsed = spec.inputSchema.parse(args ?? {});
      return ok(await spec.handler(parsed as Record<string, unknown>));
    } catch (err) {
      return fail(err);
    }
  }
);

for (const spec of RCS_TOOLS) {
  const shape = spec.inputSchema instanceof z.ZodObject ? spec.inputSchema.shape : {};
  server.tool(spec.name, spec.summary, shape, async (args: Record<string, unknown>) => {
    try {
      const parsed = spec.inputSchema.parse(args ?? {});
      return ok(await spec.handler(parsed as Record<string, unknown>));
    } catch (err) {
      return fail(err);
    }
  });
}

async function main() {
  const transport = new StdioServerTransport();
  await server.connect(transport);
}

main().catch((err) => {
  console.error("Fatal RCS MCP error:", err);
  process.exit(1);
});
