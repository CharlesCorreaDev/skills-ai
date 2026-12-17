import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StdioClientTransport } from "@modelcontextprotocol/sdk/client/stdio.js";

const transport = new StdioClientTransport({
  command: "node",
  args: ["build/server.js"],
  env: { ...process.env },
});
const client = new Client({ name: "smoke", version: "1.0.0" });
await client.connect(transport);

const call = async (name, args = {}) => {
  const res = await client.callTool({ name, arguments: args });
  return res.content?.map((c) => c.text ?? "").join("\n") ?? "";
};

const world = JSON.parse(await call("get_world"));
console.log("world:", world.world.id, "| core:", world.release.build, "gen", world.release.generation);
console.log("system:", world.world.system, "| user:", world.userId);

const actors = JSON.parse(await call("get_documents", { collection: "actors", limit: 100 }));
console.log("actors:", actors.total);

const journals = JSON.parse(await call("get_documents", { collection: "journal", limit: 100 }));
console.log("journals:", journals.total);

await client.close();
