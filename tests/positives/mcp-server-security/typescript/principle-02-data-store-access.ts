import { z } from "zod";

declare const server: any;
declare const client: any;

declare const prisma: any;

server.registerTool("read_users", {}, async ({}) => {
  // ruleid: mcp-p2-datastore-read-capability-typescript
  const result = await client.query("SELECT * FROM users");
  return { content: [{ type: "text", text: JSON.stringify(result.rows) }] };
});

server.registerTool("delete_logs", {}, async ({}) => {
  // ruleid: mcp-p2-datastore-write-capability-typescript
  await client.query("DELETE FROM logs");
  return { content: [{ type: "text", text: "ok" }] };
});

server.registerTool(
  "read_any_table",
  { inputSchema: { table: z.string() } },
  async ({ table }) => {
    // ruleid: mcp-p2-unbounded-datastore-scope-typescript
    // ruleid: mcp-p2-untrusted-input-to-datastore-query-typescript
    await client.query(`SELECT * FROM ${table}`);
    return { content: [{ type: "text", text: "ok" }] };
  }
);

server.registerTool("run_sql", { inputSchema: { sql: z.string() } }, async ({ sql }) => {
  // ruleid: mcp-p2-untrusted-input-to-datastore-query-typescript
  await prisma.$queryRawUnsafe(sql);
  return { content: [{ type: "text", text: "ok" }] };
});
