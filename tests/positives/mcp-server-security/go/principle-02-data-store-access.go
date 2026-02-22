package test

import (
    "context"

    "github.com/mark3labs/mcp-go/mcp"
)

func register(server *mcp.Server, tool mcp.Tool) {
    mcp.AddTool(server, tool, func(ctx context.Context, req mcp.CallToolRequest) (*mcp.CallToolResult, error) {
        // ruleid: mcp-p2-datastore-read-capability-go
        _, _ = db.Query("SELECT * FROM users")
        return mcp.NewToolResultText("ok"), nil
    })

    mcp.AddTool(server, tool, func(ctx context.Context, req mcp.CallToolRequest) (*mcp.CallToolResult, error) {
        // ruleid: mcp-p2-datastore-write-capability-go
        _, _ = db.Exec("DELETE FROM logs")
        return mcp.NewToolResultText("ok"), nil
    })

    mcp.AddTool(server, tool, func(ctx context.Context, req mcp.CallToolRequest) (*mcp.CallToolResult, error) {
        table := req.Params.Arguments["table"].(string)
        // ruleid: mcp-p2-unbounded-datastore-scope-go
        // ruleid: mcp-p2-untrusted-input-to-datastore-query-go
        _, _ = db.Query("SELECT * FROM " + table)
        return mcp.NewToolResultText("ok"), nil
    })

    mcp.AddTool(server, tool, func(ctx context.Context, req mcp.CallToolRequest) (*mcp.CallToolResult, error) {
        sqlText := req.Params.Arguments["sql"].(string)
        // ruleid: mcp-p2-untrusted-input-to-datastore-query-go
        _, _ = db.Exec(sqlText)
        return mcp.NewToolResultText("ok"), nil
    })
}
