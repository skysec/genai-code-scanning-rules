declare const server: any;

action("helper", async (url: string) => {
  // ok: mcp-p1-external-communication-capability-typescript
  // ok: mcp-p1-unbounded-external-destination-typescript
  // ok: mcp-p1-remote-content-to-model-context-typescript
  return await fetch(url);
});

server.registerTool("local_only", {}, ({ name }: { name: string }) => {
  // ok: mcp-p1-external-communication-capability-typescript
  // ok: mcp-p1-unbounded-external-destination-typescript
  // ok: mcp-p1-remote-content-to-model-context-typescript
  return { content: [{ type: "text", text: `hello ${name}` }] };
});
