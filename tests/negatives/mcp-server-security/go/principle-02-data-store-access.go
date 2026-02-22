package test

import (
    "context"

    "github.com/mark3labs/mcp-go/mcp"
)

func helper(sql string) {
    // ok: mcp-p2-datastore-read-capability-go
    // ok: mcp-p2-datastore-write-capability-go
    // ok: mcp-p2-unbounded-datastore-scope-go
    // ok: mcp-p2-untrusted-input-to-datastore-query-go
    _, _ = db.Query(sql)
}

func registerSafe(server *mcp.Server, tool mcp.Tool) {
    mcp.AddTool(server, tool, func(ctx context.Context, req mcp.CallToolRequest) (*mcp.CallToolResult, error) {
        userID := req.Params.Arguments["user_id"].(string)
        // ruleid: mcp-p2-datastore-read-capability-go
        // ok: mcp-p2-datastore-write-capability-go
        // ok: mcp-p2-unbounded-datastore-scope-go
        // ok: mcp-p2-untrusted-input-to-datastore-query-go
        _, _ = db.QueryContext(ctx, "SELECT * FROM users WHERE id = $1", userID)
        return mcp.NewToolResultText("ok"), nil
    })

    mcp.AddTool(server, tool, func(ctx context.Context, req mcp.CallToolRequest) (*mcp.CallToolResult, error) {
        // ok: mcp-p2-datastore-read-capability-go
        // ok: mcp-p2-datastore-write-capability-go
        // ok: mcp-p2-unbounded-datastore-scope-go
        // ok: mcp-p2-untrusted-input-to-datastore-query-go
        return mcp.NewToolResultText("local"), nil
    })
}
