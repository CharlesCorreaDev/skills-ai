#!/usr/bin/env node
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";
import { describeDexterTool, DEXTER_TOOLS, searchDexterCatalog } from "./tools.js";

const server = new McpServer({ name: "dexter-architect", version: "0.1.0-beta" });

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
  "dexter_search_tools",
  "Code Mode: descobre ferramentas do Dexter Architect por categoria ou palavra-chave.",
  { query: z.string().optional() },
  async ({ query }) => ok(searchDexterCatalog(query))
);

server.tool(
  "dexter_describe_tool",
  "Code Mode: retorna detalhes e política de mutação de uma ferramenta do Dexter.",
  { name: z.string().min(1) },
  async ({ name }) => {
    try { return ok(describeDexterTool(name)); } catch (err) { return fail(err); }
  }
);

server.tool(
  "dexter_execute",
  "Code Mode: executa uma ferramenta do Dexter pelo nome e argumentos.",
  { tool: z.string().min(1), arguments: z.record(z.unknown()).optional().default({}) },
  async ({ tool, arguments: args }) => {
    try {
      const spec = DEXTER_TOOLS.find((t) => t.name === tool);
      if (!spec) throw new Error(`Ferramenta '${tool}' não encontrada.`);
      const parsed = spec.inputSchema.parse(args ?? {});
      return ok(await spec.handler(parsed as Record<string, unknown>));
    } catch (err) {
      return fail(err);
    }
  }
);

for (const spec of DEXTER_TOOLS) {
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
  console.error("Fatal Dexter MCP error:", err);
  process.exit(1);
});
