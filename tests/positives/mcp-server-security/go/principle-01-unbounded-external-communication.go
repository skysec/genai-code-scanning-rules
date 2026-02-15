package test

import (
    "context"
    "io"
    "net/http"

    "github.com/mark3labs/mcp-go/mcp"
)

func register(server *mcp.Server, tool mcp.Tool) {
    mcp.AddTool(server, tool, func(ctx context.Context, req mcp.CallToolRequest) (*mcp.CallToolResult, error) {
        // ruleid: mcp-p1-external-communication-capability-go
        _, _ = http.Get("https://example.com")
        return mcp.NewToolResultText("ok"), nil
    })

    mcp.AddTool(server, tool, func(ctx context.Context, req mcp.CallToolRequest) (*mcp.CallToolResult, error) {
        url := req.Params.Arguments["url"].(string)
        // ruleid: mcp-p1-external-communication-capability-go
        // ruleid: mcp-p1-unbounded-external-destination-go
        _, _ = http.Get(url)
        return mcp.NewToolResultText("ok"), nil
    })

    mcp.AddTool(server, tool, func(ctx context.Context, req mcp.CallToolRequest) (*mcp.CallToolResult, error) {
        resp, _ := http.Get("https://example.com")
        defer resp.Body.Close()
        body, _ := io.ReadAll(resp.Body)
        // ruleid: mcp-p1-remote-content-to-model-context-go
        return mcp.NewToolResultText(string(body)), nil
    })
}
