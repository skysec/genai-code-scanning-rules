package test

import (
    "context"

    "github.com/mark3labs/mcp-go/mcp"
)

func helper(url string) string {
    // ok: mcp-p1-external-communication-capability-go
    // ok: mcp-p1-unbounded-external-destination-go
    // ok: mcp-p1-remote-content-to-model-context-go
    return url
}

func registerSafe(server *mcp.Server, tool mcp.Tool) {
    mcp.AddTool(server, tool, func(ctx context.Context, req mcp.CallToolRequest) (*mcp.CallToolResult, error) {
        // ok: mcp-p1-external-communication-capability-go
        // ok: mcp-p1-unbounded-external-destination-go
        // ok: mcp-p1-remote-content-to-model-context-go
        return mcp.NewToolResultText("local"), nil
    })
}
