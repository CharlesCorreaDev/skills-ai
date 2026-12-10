#!/usr/bin/env node
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";
import { describeSshTool, searchSshCatalog, SSH_TOOLS } from "./tools.js";

const server = new McpServer({ name: "ssh-master", version: "0.1.0-beta" });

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
  "ssh_search_tools",
  "Code Mode: descobre ferramentas SSH disponíveis por categoria ou palavra-chave.",
  { query: z.string().optional() },
  async ({ query }) => ok(searchSshCatalog(query))
);

server.tool(
  "ssh_describe_tool",
  "Code Mode: retorna detalhes e política de mutação de uma ferramenta SSH.",
  { name: z.string().min(1) },
  async ({ name }) => {
    try { return ok(describeSshTool(name)); } catch (err) { return fail(err); }
  }
);

server.tool(
  "ssh_execute",
  "Code Mode: executa uma operação SSH pelo nome da ferramenta e argumentos.",
  { tool: z.string().min(1), arguments: z.record(z.unknown()).optional().default({}) },
  async ({ tool, arguments: args }) => {
    try {
      const spec = SSH_TOOLS.find((t) => t.name === tool);
      if (!spec) throw new Error(`Ferramenta '${tool}' não encontrada.`);
      const parsed = spec.inputSchema.parse(args ?? {});
      return ok(await spec.handler(parsed as Record<string, unknown>));
    } catch (err) {
      return fail(err);
    }
  }
);

for (const spec of SSH_TOOLS) {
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
  console.error("Fatal SSH MCP error:", err);
  process.exit(1);
});
