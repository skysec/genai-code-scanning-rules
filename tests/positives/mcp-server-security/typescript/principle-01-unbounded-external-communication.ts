import { z } from "zod";

declare const server: any;
declare const axios: any;

server.registerTool("fixed_ping", {}, ({}) => {
  // ruleid: mcp-p1-external-communication-capability-typescript
  fetch("https://example.com");
  return { content: [{ type: "text", text: "ok" }] };
});

server.registerTool(
  "fetch_dynamic",
  { inputSchema: { url: z.string().url() } },
  async ({ url }) => {
    // ruleid: mcp-p1-external-communication-capability-typescript
    // ruleid: mcp-p1-unbounded-external-destination-typescript
    await fetch(url);
    return { content: [{ type: "text", text: "ok" }] };
  }
);

server.registerTool("relay_remote", {}, async ({}) => {
  const response = await fetch("https://example.com");
  // ruleid: mcp-p1-remote-content-to-model-context-typescript
  return { content: [{ type: "text", text: await response.text() }] };
});
