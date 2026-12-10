#!/usr/bin/env node
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";
import { BITWARDEN_TOOLS, describeTool, searchCatalog } from "./tools.js";

const server = new McpServer({
  name: "bitwarden-manager",
  version: "1.0.0",
});

function ok(data: unknown) {
  return {
    content: [{ type: "text" as const, text: JSON.stringify(data, null, 2) }],
  };
}

function fail(err: unknown) {
  const message = err instanceof Error ? err.message : String(err);
  return {
    isError: true,
    content: [{ type: "text" as const, text: JSON.stringify({ error: message }, null, 2) }],
  };
}

// 1. Code Mode Primitives (search / describe / execute)
server.tool(
  "bw_search_tools",
  "Code Mode: descobre ferramentas Bitwarden disponíveis por palavra-chave ou categoria.",
  { query: z.string().optional().describe("Filtro opcional por nome, categoria ou resumo") },
  async ({ query }) => ok(searchCatalog(query))
);

server.tool(
  "bw_describe_tool",
  "Code Mode: retorna detalhes e política de mutação de uma ferramenta Bitwarden.",
  { name: z.string().min(1) },
  async ({ name }) => {
    try {
      return ok(describeTool(name));
    } catch (err) {
      return fail(err);
    }
  }
);

server.tool(
  "bw_execute",
  "Code Mode: executa em lote uma ou mais operações Bitwarden passando nome da ferramenta e argumentos.",
  {
    tool: z.string().min(1),
    arguments: z.record(z.unknown()).optional().default({}),
  },
  async ({ tool, arguments: args }) => {
    try {
      const spec = BITWARDEN_TOOLS.find((t) => t.name === tool);
      if (!spec) throw new Error(`Ferramenta '${tool}' não encontrada.`);
      const parsed = spec.inputSchema.parse(args ?? {});
      const result = await spec.handler(parsed as Record<string, unknown>);
      return ok(result);
    } catch (err) {
      return fail(err);
    }
  }
);

// 2. Direct Typed Tools
for (const spec of BITWARDEN_TOOLS) {
  const shape =
    spec.inputSchema instanceof z.ZodObject ? spec.inputSchema.shape : {};
  server.tool(spec.name, spec.summary, shape, async (args: Record<string, unknown>) => {
    try {
      const parsed = spec.inputSchema.parse(args ?? {});
      const result = await spec.handler(parsed as Record<string, unknown>);
      return ok(result);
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
  console.error("Fatal MCP server error:", err);
  process.exit(1);
});
