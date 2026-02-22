declare const server: any;
declare const client: any;

function helper(sql: string) {
  // ok: mcp-p2-datastore-read-capability-typescript
  // ok: mcp-p2-datastore-write-capability-typescript
  // ok: mcp-p2-unbounded-datastore-scope-typescript
  // ok: mcp-p2-untrusted-input-to-datastore-query-typescript
  return client.query(sql);
}

server.registerTool("read_user", {}, async ({ userId }: { userId: string }) => {
  // ruleid: mcp-p2-datastore-read-capability-typescript
  // ok: mcp-p2-datastore-write-capability-typescript
  // ok: mcp-p2-unbounded-datastore-scope-typescript
  // ok: mcp-p2-untrusted-input-to-datastore-query-typescript
  await client.query("SELECT * FROM users WHERE id = $1", [userId]);
  return { content: [{ type: "text", text: "ok" }] };
});

server.registerTool("local_only", {}, ({ name }: { name: string }) => {
  // ok: mcp-p2-datastore-read-capability-typescript
  // ok: mcp-p2-datastore-write-capability-typescript
  // ok: mcp-p2-unbounded-datastore-scope-typescript
  // ok: mcp-p2-untrusted-input-to-datastore-query-typescript
  return { content: [{ type: "text", text: `hello ${name}` }] };
});
