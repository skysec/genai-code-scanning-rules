# Principle 2 Design: Data Store Access

## Goal
Design Semgrep rules that deterministically identify MCP servers/tools that match **Principle 2 — Data Store Access** from `.context/MCPServer.md`.

Principle 2 applies when an MCP tool can read, query, insert, update, delete, or otherwise operate on structured/unstructured repositories (SQL/NoSQL databases, warehouses, object stores, BI backends). Risk increases when scope is runtime-controlled, authorization boundaries are weak, and mutating operations are enabled.

## Deterministic Detection Model
Use a four-rule model per language (Python, TypeScript, Go):

1. `datastore-read-capability` (pattern mode): tool can read/query a data store.
2. `datastore-write-capability` (pattern mode): tool can create/update/delete data.
3. `unbounded-datastore-scope` (taint mode): untrusted tool input controls table/collection/bucket/key/query target.
4. `untrusted-input-to-datastore-query` (taint mode): untrusted input reaches raw query/filter execution points.

This model keeps findings deterministic and explainable:
- Rule 1 answers: "Does this MCP tool access data stores?"
- Rule 2 answers: "Does this MCP tool mutate data stores (higher impact)?"
- Rule 3 answers: "Can users/LLM pick arbitrary data scope at runtime?"
- Rule 4 answers: "Can untrusted input shape executable queries/filters?"

## Rule Architecture

### 1) Data Store Read Capability Rule (Pattern)
**Purpose:** classify Principle 2 read/query capability in MCP tool handlers.

**MCP handler scope anchors:**
- Python: `@mcp.tool()` decorated functions.
- TypeScript: `server.registerTool(..., async (...) => {...})` handlers.
- Go: `mcp.AddTool(...)` / `server.AddTool(...)` handlers.

**Initial read sink catalog (deterministic V1):**
- Python:
  - SQL: `cursor.execute(...)`, `connection.execute(...)`, `session.execute(...)`
  - NoSQL: `collection.find(...)`, `collection.find_one(...)`, `collection.aggregate(...)`
  - Object store: `s3.get_object(...)`, `s3.list_objects_v2(...)`
- TypeScript:
  - SQL: `client.query(...)`, `pool.query(...)`, `prisma.$queryRaw(...)`
  - NoSQL: `collection.find(...)`, `collection.findOne(...)`, `collection.aggregate(...)`
  - Object store: `s3Client.send(new GetObjectCommand(...))`, `ListObjectsV2Command(...)`
- Go:
  - SQL: `db.Query(...)`, `db.QueryContext(...)`, `tx.Query(...)`
  - NoSQL: `collection.Find(...)`, `collection.Aggregate(...)`
  - Object store: `s3Client.GetObject(...)`

**Expected severity:** `INFO` or `WARNING` (capability classification).

### 2) Data Store Write Capability Rule (Pattern)
**Purpose:** classify higher-impact mutating operations.

**Initial mutation sink catalog:**
- Python:
  - SQL write: `cursor.execute(...)` with `INSERT|UPDATE|DELETE|DROP|ALTER|TRUNCATE`
  - NoSQL write: `insert_one`, `insert_many`, `update_one`, `update_many`, `delete_one`, `delete_many`, `replace_one`
  - Object store write/delete: `put_object`, `delete_object`
- TypeScript:
  - SQL write: `client.query(...)` / `prisma.$executeRaw(...)` with mutating operations
  - NoSQL write: `insertOne`, `insertMany`, `updateOne`, `updateMany`, `deleteOne`, `deleteMany`
  - Object store write/delete: `PutObjectCommand`, `DeleteObjectCommand`
- Go:
  - SQL write: `db.Exec(...)`, `db.ExecContext(...)`, `tx.Exec(...)`
  - NoSQL write: `InsertOne`, `UpdateOne`, `DeleteOne`, `DeleteMany`, `ReplaceOne`
  - Object store write/delete: `PutObject`, `DeleteObject`

**Expected severity:** `WARNING` for write/update, `ERROR` for destructive operations (`DELETE`, `DROP`, `TRUNCATE`, mass delete).

### 3) Unbounded Data Scope Rule (Taint)
**Purpose:** detect untrusted control of data scope boundaries.

**Sources (untrusted):**
- MCP tool parameters (including nested input object fields).
- Request-derived parameters when MCP bridges HTTP/API calls.
- LLM-generated values passed into tool handlers.

**Sinks (scope selectors):**
- Dynamic table/collection/bucket/index/key names.
- Dynamic query text identifiers (e.g., interpolated table names).
- Dynamic dataset/resource identifiers in warehouse/object-store APIs.

**Sanitizers (explicit and narrow):**
- Constant allowlists for table/collection/bucket names.
- Strict identifier validation + canonicalization.
- Tenant scope binders (`tenant_id`/owner filters) applied before execution.

**Expected severity:** `ERROR`.

### 4) Untrusted Input to Query/Filter Execution Rule (Taint)
**Purpose:** detect user/LLM input shaping executable queries/filters.

**Sinks:**
- Raw SQL execution entrypoints.
- Raw/unsafe ORM query APIs (`$queryRawUnsafe`, string-built SQL).
- NoSQL query filter objects built directly from untrusted input.

**Sanitizers:**
- Parameterized queries with bound values (not string concatenation).
- Approved query template registry (fixed templates + validated parameters only).
- Query builder APIs that separate code from data.

**Expected severity:** `ERROR`.

## Deterministic Constraints to Minimize False Positives

1. Restrict patterns to MCP tool-handler scope.
2. Keep capability rules broad; keep taint rules strict and sink-specific.
3. Separate read and write findings to encode mutability explicitly.
4. Treat hardcoded queries/resources as capability findings, not unbounded-scope findings.
5. Require explicit sanitizer patterns to suppress taint findings.
6. Add warehouse/BI-specific sinks only after test-backed validation.

## Proposed Rule IDs (V1)

- `mcp-p2-datastore-read-capability-python`
- `mcp-p2-datastore-write-capability-python`
- `mcp-p2-unbounded-datastore-scope-python`
- `mcp-p2-untrusted-input-to-datastore-query-python`
- `mcp-p2-datastore-read-capability-typescript`
- `mcp-p2-datastore-write-capability-typescript`
- `mcp-p2-unbounded-datastore-scope-typescript`
- `mcp-p2-untrusted-input-to-datastore-query-typescript`
- `mcp-p2-datastore-read-capability-go`
- `mcp-p2-datastore-write-capability-go`
- `mcp-p2-unbounded-datastore-scope-go`
- `mcp-p2-untrusted-input-to-datastore-query-go`

## Code Examples to Guide Rule Design

### Python: vulnerable (unbounded SQL execution)
```python
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("db")

@mcp.tool()
def run_query(sql: str):
    return db.execute(sql).fetchall()
```

### Python: vulnerable (dynamic table scope)
```python
@mcp.tool()
def read_any_table(table: str):
    q = f"SELECT * FROM {table} LIMIT 100"
    return db.execute(q).fetchall()
```

### Python: safer (allowlist + parameter binding + tenant scope)
```python
ALLOWED_TABLES = {"orders", "invoices"}

@mcp.tool()
def read_orders(table: str, customer_id: str, tenant_id: str):
    if table not in ALLOWED_TABLES:
        raise ValueError("disallowed table")
    query = f"SELECT * FROM {table} WHERE tenant_id = ? AND customer_id = ?"
    return db.execute(query, (tenant_id, customer_id)).fetchall()
```

### TypeScript: vulnerable (raw SQL from tool input)
```ts
server.registerTool("run_sql", { inputSchema: { sql: z.string() } }, async ({ sql }) => {
  const result = await client.query(sql);
  return { content: [{ type: "text", text: JSON.stringify(result.rows) }] };
});
```

### TypeScript: vulnerable (dynamic relation name)
```ts
server.registerTool("read_table", { inputSchema: { table: z.string() } }, async ({ table }) => {
  return await client.query(`SELECT * FROM ${table} LIMIT 100`);
});
```

### Go: vulnerable (destructive SQL from untrusted args)
```go
mcp.AddTool(server, tool, func(ctx context.Context, req mcp.CallToolRequest) (*mcp.CallToolResult, error) {
    table := req.Params.Arguments["table"].(string)
    _, err := db.Exec("DELETE FROM " + table)
    if err != nil { return nil, err }
    return mcp.NewToolResultText("ok"), nil
})
```

### Go: safer (fixed statement + args)
```go
mcp.AddTool(server, tool, func(ctx context.Context, req mcp.CallToolRequest) (*mcp.CallToolResult, error) {
    tenantID := req.Params.Arguments["tenant_id"].(string)
    userID := req.Params.Arguments["user_id"].(string)
    rows, err := db.QueryContext(ctx, "SELECT id, total FROM orders WHERE tenant_id = $1 AND user_id = $2", tenantID, userID)
    if err != nil { return nil, err }
    _ = rows
    return mcp.NewToolResultText("ok"), nil
})
```

## Test Strategy for Implementation

1. Create positive/negative tests per language before rule authoring.
2. Positive tests must cover:
- read/query capability,
- write/update/delete capability,
- untrusted scope control,
- raw query execution from input.
3. Negative tests must cover:
- non-MCP code paths,
- allowlisted resource selection,
- parameterized query usage,
- fixed query templates with validated parameters.
4. Run `semgrep --test` for each rule file and keep expanding sink catalogs only with passing tests.

## External References

- MCP principle source in this repo: `.context/MCPServer.md`
- MCP security best practices: https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices
- OWASP Database Security Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Database_Security_Cheat_Sheet.html
- OWASP SQL Injection Prevention Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html
- OWASP Authorization Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html
- CWE-89 (SQL Injection): https://cwe.mitre.org/data/definitions/89.html
- CWE-285 (Improper Authorization): https://cwe.mitre.org/data/definitions/285.html
- CWE-639 (Authorization Bypass Through User-Controlled Key): https://cwe.mitre.org/data/definitions/639.html
- PostgreSQL Row-Level Security (current): https://www.postgresql.org/docs/current/ddl-rowsecurity.html
- Python sqlite3 parameterization guidance: https://docs.python.org/3/library/sqlite3.html
- Psycopg query parameter binding: https://www.psycopg.org/psycopg3/docs/basic/params.html
- node-postgres query and parameterization guidance: https://node-postgres.com/features/queries
- Go `database/sql` querying guidance: https://go.dev/doc/database/querying
- PyMongo collection operations: https://pymongo.readthedocs.io/en/stable/api/pymongo/collection.html
- Semgrep rule syntax: https://semgrep.dev/docs/writing-rules/rule-syntax
- Semgrep taint mode overview: https://semgrep.dev/docs/writing-rules/data-flow/taint-mode/overview
- Semgrep testing rules: https://semgrep.dev/docs/writing-rules/testing-rules
